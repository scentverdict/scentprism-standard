# Crosswalk to the Osmo Scent Taxonomy v1.2

This folder maps [The Osmo Scent Taxonomy](https://github.com/osmoai/taxonomy/tree/v1.2) v1.2 (11 grand families, 63 subfamilies, 138 descriptors; released 11 August 2026) to the ScentPrism Standard's families, facets and notes. It is licensed under the **ODbL 1.0** (see `LICENSE`), as Osmo's taxonomy is, and it is the only part of this repository that is.

Contains information from The Osmo Scent Taxonomy (https://github.com/osmoai/taxonomy), (c) 2025-26 Osmo Lab, PBC, made available under the [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/). Thank you to Osmo for publishing it openly. Every mapping is listed term by term in [CROSSWALK.md](CROSSWALK.md). "Osmo" and "Osmo Scent Taxonomy" are trademarks of Osmo, Inc.

## Read this first: route agreement, not accuracy

Osmo states that any subfamily can be combined with any grand family and that the same smell can be described by more than one route. So Osmo's labels are not a function of the smell, and there is no single right answer to score against. The numbers below say how often our scheme and Osmo's end up in the same place, not how often either is right. The agreement is low for structural reasons: Osmo has no Fresh family and no Amber or Musk family, and has three families (Soulful, Mineral, Industrial) that we have no match for.

## Files

| File | What it holds |
|---|---|
| `osmo-v1.2-to-scentprism.sssom.tsv` | The mapping, in [SSSOM](https://mapping-commons.github.io/sssom/) format. Subject is the Osmo term, object is ours. |
| `confusion-family.csv` | Confusion matrix: our family (rows) against Osmo's grand family (columns), as counts of notes. |
| `confusion-subfamily-facet.csv` | Osmo's mandatory subfamily against our strongest facet, as counts of notes, non-zero cells only. |
| `unresolved-terms.csv` | The Osmo example terms that do not resolve to a note of ours, with Osmo's labels. |
| `measures.json` | Every number below, and the earlier run's figures for comparison. |
| `CROSSWALK.md` | Every mapping in plain tables, grouped by Osmo grand family and subfamily, made from the SSSOM file. Start here to read it. |
| `source/` | Osmo's files as printed at tag v1.2 (`taxonomy.json`, `taxonomy.xlsx`, `LICENSE.md`, `SOURCE.json` with the commit), the examples read from the sheet (`osmo-examples-v1.2.csv`), and the examples of v1.1 (`osmo-examples-v1.1.csv`) used by the earlier run. |

## How it is made

The method is that of an earlier run in August 2026 on Osmo v1.1. The code is `code/osmo_crosswalk.py`; run `python code/osmo_crosswalk.py .` at the top of the repository to make every file here again, byte for byte.

1. Each Osmo example (an "object smell" with Osmo's labels) is split at commas and normalised. Each distinct normalised term is one data point.
2. A term resolves to one of our notes by, in order: `exact_name` (the note's name or its slug read as words), `alias` (an alias of a note), `stem_name` (an adjective ending taken off, so Bergamotty finds bergamot). A term that two different notes could claim stays unresolved.
3. A resolved note's strongest facet (a tie goes to the lower facet index) and that facet's family are set against Osmo's grand family and mandatory subfamily.

## The mapping rows

<a id="kinds"></a>

Each row says how it was made in `sp_how_made` and how far to trust it in `confidence`.

| `sp_osmo_kind` | Subject | Object | `sp_how_made` | Predicate | `confidence` is |
|---|---|---|---|---|---|
| `grand_family` | An Osmo grand family | The family of ours most of its notes fall in | `fitted` | `skos:relatedMatch` | The share of Osmo's notes under that grand family that fall there |
| `subfamily` | An Osmo subfamily | The facet of ours most of its notes fall in | `fitted` | `skos:relatedMatch` | The share of Osmo's notes under that subfamily that fall there |
| `descriptor` | An Osmo descriptor | A note of ours with the same name or alias | `exact_name`, `alias`, `stem_name` | `skos:closeMatch` | A fixed ordering (below) |
| `example_term` | An Osmo example smell | A note of ours with the same name or alias | `exact_name`, `alias`, `stem_name` | `skos:closeMatch` | A fixed ordering (below) |

<a id="support"></a>For a fitted row, `sp_support_n` is the number of notes in the winning cell and `sp_support_total` the number of notes Osmo labelled with that class. A row with fewer than four notes is marked in its comment as indicative only.

<a id="how-made"></a>`sp_how_made` is one of `exact_name`, `alias`, `stem_name`, `fitted`, `manual` or `model`. In this release no row is `manual` or `model`: no mapping was made by a person's hand or by a model. A name match is the same word, not a checked meaning: Osmo prints no definitions, so a match such as "Tea" has not been checked against what Osmo means by it.

The `confidence` of a lexical row is an ordering of how much to trust the route, not a measured probability: 0.9 for an exact name, 0.8 for an alias a person decided, 0.6 for an alias a model guessed or a stem match.

A class with no labelled example in our notes has no row. `measures.json` lists them.

## The numbers

| | Earlier run, Osmo v1.1 (28 facets, 8 families) | Osmo v1.1 examples, today's Standard (399 rows) | Osmo v1.2 examples, today's Standard (395 rows) |
|---|---|---|---|
| Distinct example terms | 395 | 395 | 390 |
| Terms that resolve to a note | 231 | 279 | 278 |
| Notes used in the measure | 224 | 279 | 278 |
| Our family against Osmo grand family | 56% (126 of 224) | 48% (133 of 279) | 48% (133 of 278) |
| Our facet against Osmo mandatory subfamily (subfamilies with four or more notes) | 60% (110 of 182) | 53% (126 of 238) | 52% (126 of 240) |
| Osmo grand family against our family (the other direction) | not published | 54% (151 of 279) | 54% (150 of 278) |
| Osmo subfamily against our facet (the other direction) | not published | 39% (101 of 260) | 39% (101 of 260) |

How to read it: the first figure counts, for each of our families, the notes that fall in the most common Osmo grand family, and divides by all notes. The second does the same for each Osmo subfamily with four or more notes and our facets. Both are the earlier run's groupings. The middle column is the same method on the August examples with today's Standard (34 facets, 10 families, the current note names and aliases), so that the change from the earlier figures can be split into a change of Standard and a change of Osmo's examples. The first column is the figure that earlier run published, on our older scheme.

On today's Standard, the v1.2 figures differ from the v1.1 figures by 0 points (family) and 0 points (facet). So the change since the earlier run is not explained by Osmo's update from v1.1 to v1.2. It follows our own side: 34 facets and 10 families instead of 28 and 8, and a larger lexicon with aliases to match against (278 terms resolve now, against 231 in the earlier run).

These are small samples. Most Osmo subfamilies have fewer than six matched notes, so per-class figures are indicative and only the aggregates are solid. Taking each note's single strongest facet discards the fact that a note loads on several, so these figures are a floor for membership-based agreement; no membership-based score is claimed here.
