# Facet vectors

A facet vector says how strongly a note loads on each of the 34 facets. Every note has one, in [`data/note-facet-vectors.jsonl`](../data/note-facet-vectors.jsonl). A vector is a model's estimate, never a measurement.

```mermaid
flowchart LR
    NOTE["note"] --> VEC["facet vector"]
    VEC --> S["scores: 34 numbers from 0 to 1"]
    VEC --> SP["spreads: 34 error bars, one for each score"]
    VEC --> CO["confidence: 0 to 1, for the whole vector"]
    VEC --> BR["breadth: 0 to 1, for the whole vector"]
    VEC --> LB["label: guessed, with model and tier"]
```

## The fields

| Field | Meaning |
|---|---|
| `scores` | 34 numbers from 0 to 1, in the order of `index` in `data/facets.json`. Higher means the note loads more on that facet |
| `spreads` | An error bar for each score, from the model that made it. A larger spread means the model was less sure of that score |
| `confidence` | A number from 0 to 1 for the whole vector |
| `breadth` | A number from 0 to 1 for the whole vector, about how broad the note's profile is. In this release the correlation between breadth and the number of non-zero scores is 0.68. |
| `scored_at` | When the vector was made |
| `basis`, `tier`, `model`, `model_version` | The label: always `guessed`, with the evidence tier and the model that made it |

## A zero is a value

Every note has all 34 scores. A score of 0 means the model scored the facet as zero. It does not mean the score is missing. In this release 49,803 of 64,668 scores are zero (77%), and none is missing.

## An example

The note `note:rose` (Rose), highest three scores:

| Facet | Score | Spread | Score plus or minus spread, kept between 0 and 1 |
|---|---|---|---|
| Floral | 0.85 | 0.12 | 0.73 to 0.97 |
| Honey | 0.48 | 0.12 | 0.36 to 0.6 |
| Green | 0.32 | 0.12 | 0.2 to 0.44 |

Its confidence is 0.91 and its breadth is 0.3425. The label is `guessed`, tier `language_model_alone`, model Claude Opus (version unrecorded).

## Using the spread

A way to read it: two scores whose ranges overlap should not be ranked apart. Treat a difference smaller than the spreads as no difference.

```mermaid
flowchart TD
    A["Two scores for the same facet"] --> B{"Do score plus or minus spread overlap?"}
    B -->|"yes"| C["Treat them as tied"]
    B -->|"no"| D["Rank them"]
```

```python
import json

facets = json.load(open("data/facets.json", encoding="utf-8"))
vectors = {v["key"]: v for v in map(json.loads, open("data/note-facet-vectors.jsonl", encoding="utf-8"))}
v = vectors["note:rose"]
for facet, score, spread in zip(facets, v["scores"], v["spreads"]):
    if score > 0:
        print(facet["key"], max(0, score - spread), min(1, score + spread))
```

No accuracy figure for the scores is claimed here. See [docs/labels.md](labels.md) for what the label means.
