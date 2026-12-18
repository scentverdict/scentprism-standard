# ScentPrism Standard

An open taxonomy of smell for perfumery, with a crosswalk to the Osmo Scent Taxonomy

![version 1.0.0](https://img.shields.io/badge/version-1.0.0-blue) ![data CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey) ![code MIT](https://img.shields.io/badge/code-MIT-green) ![Osmo crosswalk ODbL 1.0](https://img.shields.io/badge/Osmo%20crosswalk-ODbL%201.0-orange)

Release 1.0.0, 2026-12-18. The ScentPrism Standard names 1,902 perfume notes and places each one in a scheme of 34 facets and 10 families. It is built from ScentPrism's master database and published by [ScentVerdict](https://scentverdict.com) as plain files that any language can read. The crosswalk uses [The Osmo Scent Taxonomy](https://github.com/osmoai/taxonomy/tree/v1.2) (tag v1.2), (c) 2025-26 Osmo Lab, PBC, under the [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/). Thank you to Osmo for publishing it openly.

## What is in it

| What | Count | File |
|---|---|---|
| Notes, each with a key such as `note:rose` | 1,902 | [`data/notes.jsonl`](data/notes.jsonl) |
| Aliases (other names that point to a note) | 5,723 | inside `data/notes.jsonl` |
| Families | 10 | [`data/families.json`](data/families.json) |
| Facets (smell axes, in a fixed order) | 34 | [`data/facets.json`](data/facets.json) |
| Browse groups (41 navigation, 22 umbrella) | 63 | [`data/browse-groups.json`](data/browse-groups.json) |
| Facet vectors, one per note (34 scores each, zeros included) | 1,902 | [`data/note-facet-vectors.jsonl`](data/note-facet-vectors.jsonl) |
| Draft translations | 29,974 | [`data/translations.jsonl`](data/translations.jsonl) |
| JSON Schemas, one per data file | 6 | [`schemas/`](schemas/) |
| Osmo crosswalk mappings ([term by term](crosswalks/osmo/CROSSWALK.md)) | 406 | [`crosswalks/osmo/`](crosswalks/osmo/) |

## Quick start

The examples use only the Python standard library. Run them from the top of this repository.

Load the notes:

```python
import json

notes = [json.loads(line) for line in open("data/notes.jsonl", encoding="utf-8")]
by_key = {n["key"]: n for n in notes}
print(len(notes), by_key["note:rose"]["name"])
```

Look up a note's facet vector. The scores follow the order of `data/facets.json`:

```python
facets = json.load(open("data/facets.json", encoding="utf-8"))
vectors = {v["key"]: v for v in map(json.loads, open("data/note-facet-vectors.jsonl", encoding="utf-8"))}
v = vectors["note:rose"]
for facet, score, spread in sorted(zip(facets, v["scores"], v["spreads"]), key=lambda t: -t[1])[:3]:
    print(facet["name"], score, "+/-", spread)
```

Read the Osmo crosswalk, which is a tab separated file with comment lines at the top:

```python
import csv

with open("crosswalks/osmo/osmo-v1.2-to-scentprism.sssom.tsv", encoding="utf-8") as f:
    rows = list(csv.DictReader((line for line in f if not line.startswith("#")), delimiter="\t"))
for r in rows:
    if r["sp_osmo_kind"] == "grand_family":
        print(r["subject_label"], "->", r["object_label"], r["confidence"])
```

## How it fits together

```mermaid
flowchart LR
    DB["ScentPrism master database"] -->|"export"| DATA["data/: notes, families, facets, browse groups, facet vectors, translations"]
    DB -->|"export"| SCH["schemas/: JSON Schema for each file"]
    OSMO["Osmo Scent Taxonomy v1.2"] --> CODE
    DATA --> CODE["code/osmo_crosswalk.py"]
    CODE --> XW["crosswalks/osmo/: SSSOM mapping, term by term page, measures"]
```

A note belongs to the scheme through its facet vector: 34 scores, one for each facet. Each facet sits in one family. Notes are also gathered into browse groups for navigation. [docs/model.md](docs/model.md) draws this out.

## How to read the labels

Notes, aliases, families, facets, browse groups and facet vectors say how we know them through the `basis` field. Translation rows use `status` instead of `basis`. All are `draft` in v1.0.0 and carry no accuracy claim. See [docs/translations.md](docs/translations.md).

| Label | Plain meaning | In this release |
|---|---|---|
| `set` | A value that a person, or our own editing passes, wrote | 2,008 rows covering notes, aliases, families, facets and browse groups |
| `decided` | A person reviewed it and ruled that a word means a note | 1,580 aliases |
| `derived` | Worked out from other facts by a fixed method | No stored row. Browse group member lists and a family's value on a note are worked out |
| `guessed` | A model's estimate. Never a fact | 6,046 rows covering note records, facet vectors and aliases |

A guess also names its model, the model's version and an evidence tier. The tier says what the model had read. From most evidence to least: `measured_materials`, `predicted_materials`, `reviews`, `notes_only`, `cited_evidence`, `language_model_alone`. Every guess in this release has the tier `language_model_alone`: the model made it from what a language model knows, not from measurements or reviews. See [docs/labels.md](docs/labels.md).

## Documentation

- [docs/model.md](docs/model.md): notes, aliases, facets, families and browse groups, and how they link
- [docs/facet-vectors.md](docs/facet-vectors.md): what a score, its spread, confidence and breadth mean
- [docs/labels.md](docs/labels.md): the labels and tiers, with an example of each
- [docs/osmo-crosswalk.md](docs/osmo-crosswalk.md): how the crosswalk was made and what it shows
- [crosswalks/osmo/CROSSWALK.md](crosswalks/osmo/CROSSWALK.md): every mapping, term by term
- [docs/files.md](docs/files.md): every file and its schema
- [docs/changelog-and-versions.md](docs/changelog-and-versions.md): how releases are named
- [docs/translations.md](docs/translations.md): draft translations, status and English fallback

## The Osmo crosswalk

[`crosswalks/osmo/`](crosswalks/osmo/) maps [The Osmo Scent Taxonomy v1.2](https://github.com/osmoai/taxonomy/tree/v1.2) (11 grand families, 63 subfamilies, 138 descriptors) to our families, facets and notes, in [SSSOM](https://mapping-commons.github.io/sssom/) format. 278 of 390 Osmo example smells match one of our notes. On those, our family agrees with Osmo's grand family 48% (133 of 278) of the time and our facet with Osmo's subfamily 52% (126 of 240). That is route agreement, not accuracy: Osmo says any subfamily may combine with any grand family. Read [docs/osmo-crosswalk.md](docs/osmo-crosswalk.md) before you use the numbers.

## Licences

| Folder or file | Licence |
|---|---|
| `data/`, `schemas/`, `docs/`, `README.md`, `CHANGELOG.md` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([`LICENSE-DATA`](LICENSE-DATA)) |
| `code/` | [MIT](https://opensource.org/license/mit) ([`LICENSE-CODE`](LICENSE-CODE)) |
| `crosswalks/osmo/` only | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) ([`crosswalks/osmo/LICENSE`](crosswalks/osmo/LICENSE)), because it adapts Osmo's taxonomy, which is ODbL. It stays a separate folder so the share-alike condition reaches that folder and nothing else |

## How to cite

Name the data set, the release and the date. A [`CITATION.cff`](CITATION.cff) ([format](https://citation-file-format.github.io/)) sits at the top of the repository, and GitHub turns it into a citation for you.

```bibtex
@dataset{scentprism_standard_1_0_0,
  title   = {The ScentPrism Standard},
  author  = {ScentVerdict},
  version = {1.0.0},
  date    = {2026-12-18},
  url     = {https://github.com/scentverdict/scentprism-standard}
}
```

If you use the crosswalk, also credit [The Osmo Scent Taxonomy](https://github.com/osmoai/taxonomy/tree/v1.2) as its licence asks.

"Osmo" and "Osmo Scent Taxonomy" are trademarks of Osmo, Inc. This repository is not affiliated with Osmo.
