"""The crosswalk between the ScentPrism Standard and the Osmo Scent Taxonomy (v1.2), and the measure of how far they agree.

This file ships in the public repository as `code/osmo_crosswalk.py` (MIT). It uses the Python standard library only, and it reads only files
of the repository, so anyone can run it again and get the same bytes:

    python code/osmo_crosswalk.py REPO_DIR

It reads `data/notes.jsonl`, `data/facets.json`, `data/families.json`, `data/note-facet-vectors.jsonl` and, under `crosswalks/osmo/source/`,
Osmo's `taxonomy.json` and `taxonomy.xlsx` (v1.2, as Osmo printed them) and the examples of v1.1. It writes the other files of `crosswalks/osmo/`,
including `CROSSWALK.md`, which is made from the SSSOM file so that the two never differ.

How the measure works (the method of an earlier run in August 2026 on Osmo v1.1):

1. Osmo's Examples sheet lists "object smells" (a smell as a thing: Lemon, Ambergris) with the labels Osmo gave each: a grand
   family, a mandatory subfamily, an optional subfamily and descriptors. Each object smell is split at commas and normalised
   (NFKD fold, lower case, parentheses dropped, punctuation to spaces). Each distinct normalised term is one data point.
2. A term resolves to one of our notes by, in order: `exact_name` (the note's name, or its slug read as words), `alias` (one of
   the note's aliases), `stem_name` (the term with an adjective ending taken off: Bergamotty to bergamot). A term that two
   different notes could claim stays unresolved.
3. A resolved note's strongest facet (the highest of its 34 scores; a tie goes to the lower facet index) and that facet's family
   are compared with Osmo's labels. The headline numbers are the share of notes that fall in the modal cell when grouped by our family
   (family against grand family), and when grouped by Osmo's mandatory subfamily, over the subfamilies with four or more notes
   (facet against subfamily).
4. A fitted row of the crosswalk says, for one Osmo class, which of our classes most of its resolved notes fall in, and how many.

Agreement here is route agreement, not accuracy. Osmo states that any subfamily may combine with any grand family and that
one smell has several valid routes, so there is no single right answer to score against.
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

OSMO_URL = "https://github.com/osmoai/taxonomy/tree/v1.2"
ODBL_URL = "https://opendatacommons.org/licenses/odbl/1-0/"
SSSOM_URL = "https://mapping-commons.github.io/sssom/"
SKOS_URL = "https://www.w3.org/TR/skos-reference/"
SCENTVERDICT_URL = "https://scentverdict.com"
PREFIX = "https://github.com/scentverdict/scentprism-standard/id/"
OSMO_PREFIX = "https://github.com/osmoai/taxonomy/v1.2/"
SET_ID = PREFIX + "crosswalks/osmo/osmo-v1.2-to-scentprism"
LICENCE_URL = ODBL_URL
# How a lexical route is trusted, as an ordering. These are not measured probabilities (README).
RULE_CONFIDENCE = {"exact_name": 0.9, "alias_decided": 0.8, "alias_guessed": 0.6, "stem_name": 0.6}
MIN_GROUP = 4          # the August run kept the Osmo subfamilies that hold four or more notes
SUFFIXES = ("esque", "ish", "like", "y", "ey", "ic")
# What the August run published, on v1.1 with 28 facets and 8 families and ScentVerdict's note table (Finding 3 and 4).
AUGUST_2026 = {
    "taxonomy": "Osmo v1.1 (11 grand families, 64 subfamilies)", "our_model": "28 facets, 8 families",
    "terms": 395, "terms_resolved": 231, "notes_with_vector": 224,
    "family_against_grand_family": {"agree": 126, "of": 224, "share": 0.56},
    "facet_against_subfamily": {"agree": 110, "of": 182, "share": 0.60},
}


def norm(text: str) -> str:
    s = unicodedata.normalize("NFKD", text)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"\([^)]*\)", " ", s).replace("&", " and ")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()).strip("-")


def stems(term: str) -> list[str]:
    out: list[str] = []
    for suf in SUFFIXES:
        if term.endswith(suf) and len(term) - len(suf) >= 3:
            base = term[: -len(suf)]
            for c in (base, base + "e", base[:-1] if len(base) > 3 and base[-1] == base[-2] else None):
                if c and c not in out:
                    out.append(c)
    return out


# --- reading Osmo's files ---

def read_xlsx(data: bytes) -> dict[str, list[dict[str, str | None]]]:
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main", "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    z = zipfile.ZipFile(io.BytesIO(data))
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
            shared.append("".join(t.text or "" for t in si.iter("{%s}t" % ns["m"])))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out: dict[str, list] = {}
    for s in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", ns):
        target = rels[s.get("{%s}id" % ns["r"])].lstrip("/")
        target = target if target.startswith("xl/") else "xl/" + target
        rows = []
        for row in ET.fromstring(z.read(target)).iter("{%s}row" % ns["m"]):
            cells = {}
            for c in row.findall("m:c", ns):
                col = re.match(r"[A-Z]+", c.get("r")).group(0)
                v = c.find("m:v", ns)
                if c.get("t") == "s" and v is not None:
                    cells[col] = shared[int(v.text)]
                elif c.get("t") == "inlineStr":
                    cells[col] = "".join(x.text or "" for x in c.iter("{%s}t" % ns["m"]))
                else:
                    cells[col] = v.text if v is not None else None
            rows.append(cells)
        out[s.get("name")] = rows
    return out


EXAMPLE_COLUMNS = ("grand_family", "subfamily_mandatory", "subfamily_optional", "descriptors", "object_smell")


def examples_from_xlsx(data: bytes) -> list[dict[str, str]]:
    rows = read_xlsx(data)["Examples"]
    out = []
    for r in rows[1:]:
        vals = [(r.get(c) or "").strip() for c in "ABCDE"]
        if vals[0] and vals[4]:
            out.append(dict(zip(EXAMPLE_COLUMNS, vals)))
    return out


def examples_csv(rows: list[dict[str, str]]) -> bytes:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=EXAMPLE_COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def examples_from_csv(data: bytes) -> list[dict[str, str]]:
    return [{c: (r.get(c) or "").strip() for c in EXAMPLE_COLUMNS} for r in csv.DictReader(io.StringIO(data.decode("utf-8")))]


# --- resolving terms to notes ---

class Lexicon:
    def __init__(self, notes: list[dict]):
        self.by_name: dict[str, set[str]] = defaultdict(set)
        self.by_alias: dict[str, dict[str, str]] = defaultdict(dict)       # normalised alias -> {note key: basis}
        for n in notes:
            self.by_name[norm(n["name"])].add(n["key"])
            self.by_name[norm(n["slug"].replace("-", " "))].add(n["key"])
            for a in n["aliases"]:
                self.by_alias[norm(a["text"])][n["key"]] = a["basis"]

    def _lookup(self, t: str):
        """(note key, how, confidence) for a normalised term, or ('ambiguous', ...) or None."""
        names = self.by_name.get(t)
        if names:
            return (next(iter(names)), "exact_name", RULE_CONFIDENCE["exact_name"]) if len(names) == 1 else "ambiguous"
        al = self.by_alias.get(t)
        if al:
            if len(al) > 1:
                return "ambiguous"
            key, basis = next(iter(al.items()))
            return key, "alias", RULE_CONFIDENCE["alias_decided" if basis == "decided" else "alias_guessed"]
        return None

    def resolve(self, term: str):
        t = norm(term)
        if not t:
            return None
        hit = self._lookup(t)
        if hit is None:
            for s in stems(t):
                got = self._lookup(s)
                if got not in (None, "ambiguous") and got[1] == "exact_name":
                    return got[0], "stem_name", RULE_CONFIDENCE["stem_name"]
                if got not in (None, "ambiguous") and got[1] == "alias":
                    return got[0], "stem_name", RULE_CONFIDENCE["stem_name"]
            return None
        return None if hit == "ambiguous" else hit


# --- the measure ---

def data_points(examples: list[dict], lex: Lexicon):
    """One point for each distinct normalised term (the first row that has it), and the terms that did not resolve."""
    seen: dict[str, dict] = {}
    for r in examples:
        for part in r["object_smell"].split(","):
            t = norm(part)
            if t and t not in seen:
                seen[t] = {"term": part.strip(), "norm": t, "grand": r["grand_family"], "sub": r["subfamily_mandatory"]}
    points, unresolved = [], []
    for t in sorted(seen):
        p = seen[t]
        got = lex.resolve(p["term"])
        if got:
            p["note"], p["how"], p["confidence"] = got
            points.append(p)
        else:
            unresolved.append(p)
    return seen, points, unresolved


def argmax(scores: list[float]) -> int | None:
    best = max(scores)
    return None if best <= 0 else scores.index(best)


def modal(counter: Counter):
    """The most common key, a tie going to the key that sorts first."""
    return sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[0]


def measure(points: list[dict], vectors: dict[str, list[float]], facet_family: list[str], facet_keys: list[str]):
    for p in points:
        i = argmax(vectors[p["note"]]) if p["note"] in vectors else None
        p["facet"] = facet_keys[i] if i is not None else None
        p["family"] = facet_family[i] if i is not None else None
    used = [p for p in points if p["facet"]]
    by_family: dict[str, Counter] = defaultdict(Counter)
    by_grand: dict[str, Counter] = defaultdict(Counter)
    by_sub: dict[str, Counter] = defaultdict(Counter)
    by_facet: dict[str, Counter] = defaultdict(Counter)
    for p in used:
        by_family[p["family"]][p["grand"]] += 1
        by_grand[p["grand"]][p["family"]] += 1
        if p["sub"]:        # a few v1.1 rows print no mandatory subfamily
            by_sub[p["sub"]][p["facet"]] += 1
            by_facet[p["facet"]][p["sub"]] += 1

    def purity(groups: dict[str, Counter], min_group: int = 0):
        kept = {k: c for k, c in groups.items() if sum(c.values()) >= min_group}
        total = sum(sum(c.values()) for c in kept.values())
        agree = sum(modal(c)[1] for c in kept.values())
        return {"agree": agree, "of": total, "share": round(agree / total, 4) if total else None, "groups": len(kept)}

    return {
        "notes_used": len(used),
        "family_against_grand_family": purity(by_family),
        "facet_against_subfamily": purity(by_sub, MIN_GROUP),
        "grand_family_against_family": purity(by_grand),
        "subfamily_against_facet": purity(by_facet, MIN_GROUP),
        "per_our_family": {f: {"n": sum(c.values()), "modal": modal(c)[0], "agree": modal(c)[1]} for f, c in sorted(by_family.items())},
        "per_osmo_subfamily": {s: {"n": sum(c.values()), "modal_facet": modal(c)[0], "agree": modal(c)[1]} for s, c in sorted(by_sub.items())},
    }, by_family, by_grand, by_sub


# --- the files ---

def jline(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def tsv_cell(v) -> str:
    return "" if v is None else str(v).replace("\t", " ").replace("\n", " ")


def unique_slugs(labels: list[str]) -> dict[str, str]:
    out, taken = {}, set()
    for label in sorted(labels):
        s = slug(label) or "x"
        base, i = s, 2
        while s in taken:
            s, i = f"{base}-{i}", i + 1
        taken.add(s)
        out[label] = s
    return out


COLUMNS = ("subject_id", "subject_label", "predicate_id", "object_id", "object_label", "mapping_justification", "confidence", "comment",
           "sp_how_made", "sp_support_n", "sp_support_total", "sp_osmo_kind", "sp_osmo_grand_family", "sp_osmo_subfamily")
JUSTIFICATION = {"exact_name": "semapv:LexicalMatching", "alias": "semapv:LexicalMatching", "stem_name": "semapv:LexicalMatching",
                 "fitted": "semapv:InstanceBasedMatching", "manual": "semapv:ManualMappingCuration", "model": "semapv:CompositeMatching"}


def build(repo_files: dict[str, bytes], release_date: str | None = None, release: str | None = None) -> dict[str, bytes]:
    """The files of `crosswalks/osmo/` (but for those under `source/`, which the caller supplies) from the public files of the repository.
    `repo_files` maps a path in the repository to its bytes. Returns path -> bytes."""
    def lines(path):
        return [json.loads(x) for x in repo_files[path].decode("utf-8").splitlines() if x.strip()]

    notes = lines("data/notes.jsonl")
    facets = json.loads(repo_files["data/facets.json"])
    families = json.loads(repo_files["data/families.json"])
    facets = sorted(facets, key=lambda f: f["index"])
    facet_keys = [f["key"] for f in facets]
    facet_family = [f["family"] for f in facets]
    facet_name = {f["key"]: f["name"] for f in facets}
    family_name = {f["key"]: f["name"] for f in families}
    note_name = {n["key"]: n["name"] for n in notes}
    vectors = {v["key"]: v["scores"] for v in lines("data/note-facet-vectors.jsonl")}
    lex = Lexicon(notes)

    src = "crosswalks/osmo/source/"
    taxonomy = json.loads(repo_files[src + "taxonomy.json"])
    ex12 = examples_from_xlsx(repo_files[src + "taxonomy.xlsx"])
    ex11 = examples_from_csv(repo_files[src + "osmo-examples-v1.1.csv"])
    out: dict[str, bytes] = {src + "osmo-examples-v1.2.csv": examples_csv(ex12)}

    results = {}
    for label, ex in (("v1.2", ex12), ("v1.1_examples_on_current_standard", ex11)):
        seen, points, unresolved = data_points(ex, lex)
        m, by_family, by_grand, by_sub = measure(points, vectors, facet_family, facet_keys)
        hows = Counter(p["how"] for p in points)
        results[label] = {
            "example_rows": len(ex), "distinct_terms": len(seen), "terms_resolved": len(points), "terms_unresolved": len(unresolved),
            "resolved_by": dict(sorted(hows.items())), **m}
        if label == "v1.2":
            main = (seen, points, unresolved, by_family, by_grand, by_sub)

    seen, points, unresolved, by_family, by_grand, by_sub = main
    grand_slug = unique_slugs(taxonomy["GRAND_FAMILIES"])
    sub_slug = unique_slugs(taxonomy["SUBFAMILIES"])
    desc_slug = unique_slugs(taxonomy["DESCRIPTORS"])
    ex_slug = unique_slugs([p["norm"] for p in points])

    rows: list[tuple] = []

    def row(kind, order, subject, s_label, predicate, obj, o_label, how, conf, comment, n=None, total=None, grand="", sub=""):
        rows.append((order, subject, obj, [subject, s_label, predicate, obj, o_label, JUSTIFICATION[how], conf, comment, how, n, total, kind, grand, sub]))

    # Osmo grand family -> our family, fitted: of the notes Osmo labelled with that grand family, where most of them fall.
    for g in taxonomy["GRAND_FAMILIES"]:
        c = by_grand.get(g)
        if not c:
            continue
        fam, n = modal(c)
        total = sum(c.values())
        row("grand_family", 1, f"osmo:gf/{grand_slug[g]}", g, "skos:relatedMatch", fam, family_name[fam], "fitted", round(n / total, 4),
            f"{n} of {total} notes labelled {g} by Osmo have {family_name[fam]} as the family of their strongest facet. Route agreement, not accuracy.", n, total, g)
    # Osmo subfamily -> our facet, fitted.
    for s in taxonomy["SUBFAMILIES"]:
        c = by_sub.get(s)
        if not c:
            continue
        fac, n = modal(c)
        total = sum(c.values())
        low = " Fewer than four notes: indicative only." if total < MIN_GROUP else ""
        row("subfamily", 2, f"osmo:sf/{sub_slug[s]}", s, "skos:relatedMatch", fac, facet_name[fac], "fitted", round(n / total, 4),
            f"{n} of {total} notes labelled {s} by Osmo have {facet_name[fac]} as their strongest facet.{low}", n, total,
            taxonomy["SUB_TO_GRAND"].get(s, ""), s)
    # Osmo descriptor -> note, by name.
    for d in taxonomy["DESCRIPTORS"]:
        got = lex.resolve(d)
        if got:
            key, how, conf = got
            row("descriptor", 3, f"osmo:d/{desc_slug[d]}", d, "skos:closeMatch", key, note_name[key], how, conf,
                "Same word, not checked by hand: Osmo prints no definitions to check the sense against.")
    # Osmo example object smell -> note, by name.
    for p in points:
        row("example_term", 4, f"osmo:example/{ex_slug[p['norm']]}", p["term"], "skos:closeMatch", p["note"], note_name[p["note"]], p["how"], p["confidence"],
            "Same word, not checked by hand: Osmo prints no definitions to check the sense against.", grand=p["grand"], sub=p["sub"])
    rows.sort(key=lambda r: (r[0], r[1], r[2]))

    head = [
        "# mapping_set_id: " + SET_ID,
        "# mapping_set_title: The Osmo Scent Taxonomy v1.2 to the ScentPrism Standard",
        "# mapping_set_description: Osmo's grand families, subfamilies, descriptors and example smells mapped to ScentPrism families, facets and notes. A fitted row says where most of the notes Osmo labelled with a class fall in our scheme. A lexical row says that Osmo's word is the name or an alias of one of our notes. It is route agreement, not accuracy: Osmo states that any subfamily may combine with any grand family.",
        "# license: " + LICENCE_URL,
        "# creator_label: ScentVerdict",
        *(["# mapping_date: " + release_date] if release_date else []),
        *(["# mapping_set_version: " + release] if release else []),
        "# curie_map:",
        "#   skos: http://www.w3.org/2004/02/skos/core#",
        "#   semapv: https://w3id.org/semapv/vocab/",
        "#   osmo: " + OSMO_PREFIX,
        "#   family: " + PREFIX + "family/",
        "#   facet: " + PREFIX + "facet/",
        "#   note: " + PREFIX + "note/",
        "# extension_definitions:",
        "#   - slot_name: sp_how_made",
        "#     property: https://github.com/scentverdict/scentprism-standard/crosswalks/osmo/README.md#how-made",
        "#   - slot_name: sp_support_n",
        "#     property: https://github.com/scentverdict/scentprism-standard/crosswalks/osmo/README.md#support",
        "#   - slot_name: sp_support_total",
        "#     property: https://github.com/scentverdict/scentprism-standard/crosswalks/osmo/README.md#support",
        "#   - slot_name: sp_osmo_kind",
        "#     property: https://github.com/scentverdict/scentprism-standard/crosswalks/osmo/README.md#kinds",
        "#   - slot_name: sp_osmo_grand_family",
        "#     property: https://github.com/scentverdict/scentprism-standard/crosswalks/osmo/README.md#kinds",
        "#   - slot_name: sp_osmo_subfamily",
        "#     property: https://github.com/scentverdict/scentprism-standard/crosswalks/osmo/README.md#kinds",
        "# attribution: Contains information from The Osmo Scent Taxonomy (https://github.com/osmoai/taxonomy), (c) 2025-26 Osmo Lab, PBC, made available under the ODbL v1.0.",
    ]
    body = ["\t".join(COLUMNS)] + ["\t".join(tsv_cell(v) for v in r[3]) for r in rows]
    out["crosswalks/osmo/osmo-v1.2-to-scentprism.sssom.tsv"] = ("\n".join(head + body) + "\n").encode("utf-8")

    # The confusion matrices.
    fam_keys = [f["key"] for f in families]
    grands = taxonomy["GRAND_FAMILIES"]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["our_family", "our_family_name", "n"] + grands)
    for fk in fam_keys:
        c = by_family.get(fk, Counter())
        w.writerow([fk, family_name[fk], sum(c.values())] + [c.get(g, 0) for g in grands])
    out["crosswalks/osmo/confusion-family.csv"] = buf.getvalue().encode("utf-8")
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["osmo_subfamily", "our_facet", "our_facet_name", "n"])
    for s in sorted(by_sub):
        for fk in facet_keys:
            if by_sub[s].get(fk):
                w.writerow([s, fk, facet_name[fk], by_sub[s][fk]])
    out["crosswalks/osmo/confusion-subfamily-facet.csv"] = buf.getvalue().encode("utf-8")

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["term", "osmo_grand_family", "osmo_subfamily"])
    for p in unresolved:
        w.writerow([p["term"], p["grand"], p["sub"]])
    out["crosswalks/osmo/unresolved-terms.csv"] = buf.getvalue().encode("utf-8")

    measures = {
        "what": "Agreement between the ScentPrism Standard and the Osmo Scent Taxonomy, measured by the method in code/osmo_crosswalk.py. Route agreement, not accuracy.",
        "osmo_taxonomy": {"version": "v1.2", "grand_families": len(taxonomy["GRAND_FAMILIES"]), "subfamilies": len(taxonomy["SUBFAMILIES"]),
                          "descriptors": len(taxonomy["DESCRIPTORS"])},
        "our_model": {"families": len(families), "facets": len(facets), "notes": len(notes)},
        "published_august_2026": AUGUST_2026,
        "results": results,
        "osmo_grand_families_without_a_fit": [g for g in grands if g not in by_grand],
        "osmo_subfamilies_without_a_fit": [s for s in taxonomy["SUBFAMILIES"] if s not in by_sub],
        "osmo_subfamilies_with_four_or_more_notes": sum(1 for c in by_sub.values() if sum(c.values()) >= MIN_GROUP),
        "mapping_rows": dict(sorted(Counter(r[3][11] for r in rows).items())),
        "mapping_rows_by_how_made": dict(sorted(Counter(r[3][8] for r in rows).items())),
    }
    out["crosswalks/osmo/measures.json"] = (json.dumps(measures, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    out["crosswalks/osmo/CROSSWALK.md"] = crosswalk_md(out["crosswalks/osmo/osmo-v1.2-to-scentprism.sssom.tsv"].decode("utf-8"), taxonomy, measures, unresolved, family_name)
    return out


# --- CROSSWALK.md, made from the SSSOM file ---

LEVEL_WORDS = {"grand_family": "grand family", "subfamily": "subfamily", "descriptor": "descriptor", "example_term": "example smell"}
HOW_WORDS = {
    "exact_name": "Same name as our note",
    "alias": "Same as an alias of our note",
    "stem_name": "Same as our note once an adjective ending is taken off (Lemony to Lemon)",
    "fitted": "Fitted: where most of the notes Osmo files here fall in our scheme",
    "manual": "Matched by hand",
    "model": "Matched by a model",
}
KIND_WORDS = {"family": "family", "facet": "facet", "note": "note"}


def parse_sssom(text: str) -> list[dict]:
    body = [line for line in text.splitlines() if not line.startswith("#")]
    return list(csv.DictReader(io.StringIO("\n".join(body)), delimiter="\t"))


def cell(text: str) -> str:
    return text.replace("|", "/").replace("\n", " ").strip()


def match_cell(r: dict) -> str:
    return f"{cell(r['object_label'])} ({KIND_WORDS[r['object_id'].split(':', 1)[0]]})"


def how_cell(r: dict) -> str:
    how = HOW_WORDS[r["sp_how_made"]]
    if r["sp_how_made"] == "fitted":
        how += f" ({r['sp_support_n']} of {r['sp_support_total']})"
    return how


def md_row(r: dict) -> str:
    return f"| {cell(r['subject_label'])} | {LEVEL_WORDS[r['sp_osmo_kind']]} | {match_cell(r)} | {how_cell(r)} | {r['confidence']} |"


MD_HEAD = ("| Osmo term | Level | Our match | How it was matched | Confidence |", "|---|---|---|---|---|")


def crosswalk_md(sssom: str, taxonomy: dict, measures: dict, unresolved: list[dict], family_name: dict) -> bytes:
    rows = parse_sssom(sssom)
    by_kind = Counter(r["sp_osmo_kind"] for r in rows)
    by_how = Counter(r["sp_how_made"] for r in rows)
    r12 = measures["results"]["v1.2"]
    pct = lambda d: "no data" if d["share"] is None else f"{round(100 * d['share'])}% ({d['agree']} of {d['of']})"
    grands = taxonomy["GRAND_FAMILIES"]
    sub_to_grand = taxonomy["SUB_TO_GRAND"]
    L = [
        "# Osmo crosswalk, term by term", "",
        f"Every mapping between the [Osmo Scent Taxonomy v1.2]({OSMO_URL}) and the ScentPrism Standard, in plain tables. This page is made from "
        f"`osmo-v1.2-to-scentprism.sssom.tsv` ([SSSOM]({SSSOM_URL}) format), so the two never differ. How it was made is in [docs/osmo-crosswalk.md](../../docs/osmo-crosswalk.md).", "",
        f"Contains information from [The Osmo Scent Taxonomy]({OSMO_URL}), (c) 2025-26 Osmo Lab, PBC, made available under the [ODbL v1.0]({ODBL_URL}). "
        "This folder is licensed under the ODbL too. \"Osmo\" and \"Osmo Scent Taxonomy\" are trademarks of Osmo, Inc.", "",
        "## Summary", "",
        f"The crosswalk has {len(rows)} mappings.", "",
        "| Level | Mappings |", "|---|---|",
        *[f"| {LEVEL_WORDS[k]} | {by_kind[k]} |" for k in ("grand_family", "subfamily", "descriptor", "example_term")], "",
        "| How it was matched | Mappings |", "|---|---|",
        *[f"| {HOW_WORDS[k]} | {by_how[k]} |" for k in HOW_WORDS if by_how.get(k)], "",
        f"Agreement, measured on the {r12['notes_used']} Osmo example smells that match one of our notes: our family against Osmo's grand family {pct(r12['family_against_grand_family'])}; "
        f"our facet against Osmo's subfamily {pct(r12['facet_against_subfamily'])}. "
        "This is route agreement, not accuracy: Osmo says any subfamily may combine with any grand family, so there is no single right answer to score against. "
        "It counts how often our scheme and Osmo's end up in the same place.", "",
        "Confidence on a fitted row is the share of Osmo's notes under that term that fall in the match. On a name row it is an ordering of the route (0.9 exact name, 0.8 alias a person decided, "
        "0.6 alias a model guessed or an adjective ending taken off), not a probability. Name matches are the same word, not a checked meaning: Osmo prints no definitions.", "",
        "Jump to: [grand families](#grand-families), [descriptors](#descriptors), [Osmo terms we do not match](#osmo-terms-we-do-not-match).", "",
        "## Grand families", "",
        "Each Osmo grand family has its fitted match first, then its subfamilies, each with the example smells that matched one of our notes.", "",
    ]
    for g in grands:
        L += [f"### {g}", "", *MD_HEAD]
        L += [md_row(r) for r in rows if r["sp_osmo_kind"] == "grand_family" and r["sp_osmo_grand_family"] == g]
        L.append("")
        subs = sorted({r["sp_osmo_subfamily"] for r in rows if r["sp_osmo_grand_family"] == g} |
                      {s for s, gg in sub_to_grand.items() if gg == g and any(r["sp_osmo_kind"] == "subfamily" and r["sp_osmo_subfamily"] == s for r in rows)})
        for sub in subs:
            sel = [r for r in rows if r["sp_osmo_subfamily"] == sub and r["sp_osmo_grand_family"] == g and r["sp_osmo_kind"] in ("subfamily", "example_term")]
            if not sel:
                continue
            sub_title = sub or "no subfamily given"
            sel.sort(key=lambda r: (r["sp_osmo_kind"] != "subfamily", r["subject_label"].lower(), r["subject_id"]))
            L += [f"#### {g} / {sub_title}", "", *MD_HEAD, *[md_row(r) for r in sel], ""]
    L += ["## Descriptors", "", "Osmo's descriptors sit outside its family tree, so they are listed together. Only the ones whose word is the name or an alias of one of our notes are mapped.", "", *MD_HEAD]
    L += [md_row(r) for r in sorted((r for r in rows if r["sp_osmo_kind"] == "descriptor"), key=lambda r: (r["subject_label"].lower(), r["subject_id"]))]
    L.append("")
    matched_desc = {r["subject_label"] for r in rows if r["sp_osmo_kind"] == "descriptor"}
    matched_sub = {r["subject_label"] for r in rows if r["sp_osmo_kind"] == "subfamily"}
    L += ["## Osmo terms we do not match", "",
          "No mapping means no labelled example of ours fell there, or no word of Osmo's is the name or an alias of one of our notes. It does not mean either side is wrong.", ""]
    miss_g = [g for g in grands if g not in {r["subject_label"] for r in rows if r["sp_osmo_kind"] == "grand_family"}]
    L += [f"**Grand families:** {', '.join(miss_g) if miss_g else 'none, every grand family has a fitted match'}", ""]
    miss_s = [s for s in taxonomy["SUBFAMILIES"] if s not in matched_sub]
    L += [f"**Subfamilies with no example of ours ({len(miss_s)} of {len(taxonomy['SUBFAMILIES'])}):** {', '.join(miss_s)}", ""]
    miss_d = [d for d in taxonomy["DESCRIPTORS"] if d not in matched_desc]
    L += [f"**Descriptors that are not the name or alias of a note ({len(miss_d)} of {len(taxonomy['DESCRIPTORS'])}):** {', '.join(miss_d)}", ""]
    L += [f"**Example smells that are not one of our notes ({len(unresolved)}), by Osmo grand family:**", ""]
    for g in grands:
        terms = sorted({cell(p["term"]) for p in unresolved if p["grand"] == g}, key=str.lower)
        if terms:
            L += [f"- {g}: {', '.join(terms)}"]
    L += ["", "The same list, with Osmo's subfamily labels, is in `unresolved-terms.csv`. Osmo's taxonomy is deliberately wider than perfumery, so many of these are not notes we should hold.", ""]
    return "\n".join(L).encode("utf-8")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python code/osmo_crosswalk.py REPO_DIR", file=sys.stderr)
        return 2
    root = Path(argv[1])
    files = {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file() and ".git/" not in str(p)}
    manifest = json.loads(files["MANIFEST.json"]) if "MANIFEST.json" in files else {}
    made = build(files, manifest.get("release_date"), manifest.get("release"))
    for path, data in sorted(made.items()):
        (root / path).write_bytes(data)
    print(f"wrote {len(made)} files under {root}/crosswalks/osmo")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
