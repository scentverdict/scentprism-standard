# Files

Every file in release 1.0.0, and the schema that describes it. The six data files are described by [JSON Schema](https://json-schema.org/) (draft 2020-12).

```mermaid
flowchart TD
    ROOT["repository"] --> DATA["data/"]
    ROOT --> SCH["schemas/"]
    ROOT --> XW["crosswalks/osmo/ (ODbL)"]
    ROOT --> CODE["code/"]
    ROOT --> DOCS["docs/"]
    ROOT --> TOP["README, CHANGELOG, CITATION, MANIFEST, licences"]
    SCH -->|"describes"| DATA
    CODE -->|"makes"| XW
```

| File | What it holds | Schema |
|---|---|---|
| [`CHANGELOG.md`](../CHANGELOG.md) | What each release holds |  |
| [`CITATION.cff`](../CITATION.cff) | How to cite the data set |  |
| [`LICENSE-CODE`](../LICENSE-CODE) | MIT, the licence of the code |  |
| [`LICENSE-DATA`](../LICENSE-DATA) | CC BY 4.0, the licence of the data |  |
| [`LICENSE.md`](../LICENSE.md) | Which licence covers which folder |  |
| [`MANIFEST.json`](../MANIFEST.json) | SHA-256 hash and size of every other file |  |
| [`README.md`](../README.md) | Start here |  |
| [`code/osmo_crosswalk.py`](../code/osmo_crosswalk.py) | Makes `crosswalks/osmo/` from the files above. Standard library only |  |
| [`crosswalks/osmo/CROSSWALK.md`](../crosswalks/osmo/CROSSWALK.md) | Every mapping in plain tables |  |
| [`crosswalks/osmo/LICENSE`](../crosswalks/osmo/LICENSE) | ODbL 1.0, the licence of this folder |  |
| [`crosswalks/osmo/README.md`](../crosswalks/osmo/README.md) | How the crosswalk is made and read |  |
| [`crosswalks/osmo/confusion-family.csv`](../crosswalks/osmo/confusion-family.csv) | Our family against Osmo's grand family, counts of notes |  |
| [`crosswalks/osmo/confusion-subfamily-facet.csv`](../crosswalks/osmo/confusion-subfamily-facet.csv) | Osmo's subfamily against our strongest facet, counts of notes |  |
| [`crosswalks/osmo/measures.json`](../crosswalks/osmo/measures.json) | Every agreement number, and the earlier run's for comparison |  |
| [`crosswalks/osmo/osmo-v1.2-to-scentprism.sssom.tsv`](../crosswalks/osmo/osmo-v1.2-to-scentprism.sssom.tsv) | The mapping, in SSSOM format |  |
| [`crosswalks/osmo/source/LICENSE.md`](../crosswalks/osmo/source/LICENSE.md) | Osmo's licence notice as printed |  |
| [`crosswalks/osmo/source/SOURCE.json`](../crosswalks/osmo/source/SOURCE.json) | The Osmo repository, tag, commit and licence |  |
| [`crosswalks/osmo/source/osmo-examples-v1.1.csv`](../crosswalks/osmo/source/osmo-examples-v1.1.csv) | The v1.1 examples, for the comparison |  |
| [`crosswalks/osmo/source/osmo-examples-v1.2.csv`](../crosswalks/osmo/source/osmo-examples-v1.2.csv) | The v1.2 examples, read from Osmo's spreadsheet |  |
| [`crosswalks/osmo/source/taxonomy.json`](../crosswalks/osmo/source/taxonomy.json) | Osmo's taxonomy as printed at tag v1.2 |  |
| [`crosswalks/osmo/source/taxonomy.xlsx`](../crosswalks/osmo/source/taxonomy.xlsx) | Osmo's spreadsheet as printed at tag v1.2 |  |
| [`crosswalks/osmo/unresolved-terms.csv`](../crosswalks/osmo/unresolved-terms.csv) | Osmo example smells that are not one of our notes |  |
| [`data/browse-groups.json`](../data/browse-groups.json) | The browse groups with their member notes | [`schemas/browse-groups.schema.json`](../schemas/browse-groups.schema.json) |
| [`data/facets.json`](../data/facets.json) | The facets in their fixed order | [`schemas/facets.schema.json`](../schemas/facets.schema.json) |
| [`data/families.json`](../data/families.json) | The families, each with its facets | [`schemas/families.schema.json`](../schemas/families.schema.json) |
| [`data/note-facet-vectors.jsonl`](../data/note-facet-vectors.jsonl) | One facet vector for each note: scores, spreads, confidence, breadth, label | [`schemas/note-facet-vectors.schema.json`](../schemas/note-facet-vectors.schema.json) |
| [`data/notes.jsonl`](../data/notes.jsonl) | The notes lexicon, one note a line, with aliases | [`schemas/notes.schema.json`](../schemas/notes.schema.json) |
| [`data/translations.jsonl`](../data/translations.jsonl) | Draft translations of public English fields, one field and locale per line | [`schemas/translations.schema.json`](../schemas/translations.schema.json) |
| [`docs/changelog-and-versions.md`](../docs/changelog-and-versions.md) | How releases are named |  |
| [`docs/facet-vectors.md`](../docs/facet-vectors.md) | Scores, spreads, confidence, breadth |  |
| [`docs/files.md`](../docs/files.md) | This page |  |
| [`docs/labels.md`](../docs/labels.md) | Labels and tiers |  |
| [`docs/model.md`](../docs/model.md) | Notes, facets, families and groups |  |
| [`docs/osmo-crosswalk.md`](../docs/osmo-crosswalk.md) | How the crosswalk was made |  |
| [`docs/translations.md`](../docs/translations.md) | Translation fields, draft status and English fallback |  |
| [`schemas/browse-groups.schema.json`](../schemas/browse-groups.schema.json) | Schema of `data/browse-groups.json` |  |
| [`schemas/facets.schema.json`](../schemas/facets.schema.json) | Schema of `data/facets.json` |  |
| [`schemas/families.schema.json`](../schemas/families.schema.json) | Schema of `data/families.json` |  |
| [`schemas/note-facet-vectors.schema.json`](../schemas/note-facet-vectors.schema.json) | Schema of one line of `data/note-facet-vectors.jsonl` |  |
| [`schemas/notes.schema.json`](../schemas/notes.schema.json) | Schema of one line of `data/notes.jsonl` |  |
| [`schemas/translations.schema.json`](../schemas/translations.schema.json) | Schema of one line of `data/translations.jsonl` |  |

`MANIFEST.json` holds the SHA-256 hash and size of every other file, so you can check a copy. The data files are plain UTF-8 text. `.jsonl` files hold one JSON object a line.
