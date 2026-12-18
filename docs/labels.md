# Labels and tiers

Notes, aliases, families, facets, browse groups and facet vectors say how we know them through `basis`. This page explains each label with a row from the data. Where a label is not used in this release, the table says so. Translation rows instead use `status`: all are `draft` in v1.0.0, with no accuracy claim. See [translations](translations.md).

```mermaid
flowchart TD
    Q{"Who made the value?"}
    Q -->|"a person or our editing passes wrote it"| SET["set"]
    Q -->|"a person reviewed it and ruled"| DEC["decided"]
    Q -->|"a fixed method worked it out from other facts"| DER["derived"]
    Q -->|"a model estimated it"| GUE["guessed: with model, version and tier"]
```

## The four labels

| Label | Plain meaning | Example from the data |
|---|---|---|
| `set` | Written by a person or by our editing passes | The note `note:rose` has the name "Rose" with `basis: set` |
| `decided` | A person reviewed it and ruled that a word means a note | The alias "Absinthe" of a note, `basis: decided`, method `manual` |
| `derived` | Worked out from other facts by a fixed method | No stored row in this release carries it. The member list of the group `browse:allspice` (1 note(s)) is worked out from links |
| `guessed` | A model's estimate. Never a fact | The alias "Absinthe Accord", made by Flash-Next, Haiku, Sonnet, tier `language_model_alone`; and every facet vector, for example `note:rose` by Claude Opus (version unrecorded), tier `language_model_alone` |

A guess is never shown as a fact. It always names its model and its tier.

## Evidence tiers

The tier says what a model had read before it made a guess. From the most evidence to the least:

| Tier | What the model had |
|---|---|
| `measured_materials` | Measured data on the materials involved |
| `predicted_materials` | Predicted data on the materials involved |
| `reviews` | Reviews of perfumes |
| `notes_only` | Only the notes of perfumes |
| `cited_evidence` | A dossier of cited sources |
| `language_model_alone` | Nothing but what a language model knows |

Every guess in this release has the tier `language_model_alone`: the model made it from what a language model knows, not from measurements or reviews.

```mermaid
flowchart LR
    A["measured_materials"] --> B["predicted_materials"] --> C["reviews"] --> D["notes_only"] --> E["cited_evidence"] --> F["language_model_alone"]
```

More evidence is to the left. A tier describes the evidence, not how accurate the guess is.

## Models named in this release

| Model | Version | Rows |
|---|---|---|
| Claude Opus | version unrecorded | 1,419 |
| Claude Sonnet | 5.5 | 35 |
| Fable | claude-fable | 43 |
| Fable, Sonnet | claude-fable, claude-sonnet-5-5 | 9 |
| Fable, Sonnet, Haiku, Flash-Next | claude-fable, claude-sonnet-5-5, claude-haiku-5-5, Qwen3.8-Flash-Next-Gufo | 40 |
| Flash-Next, Haiku, Sonnet | Flash-Next-Gufo, claude-haiku-5-5, claude-sonnet-5-5 | 1,138 |
| Flash-Next, Luna, Sonnet | Flash-Next-Gufo, luna-medium, claude-sonnet-5-5 | 13 |
| Haiku, Sonnet | claude-haiku-5-5, claude-sonnet-5-5 | 7 |
| Luna, Flash-Next, Sonnet | luna-medium, Flash-Next-Gufo, claude-sonnet-5-5 | 900 |
| ScentVerdict pipeline, model unrecorded | unrecorded | 1,846 |
| Sonnet, Fable | claude-sonnet-5-5, Fable | 160 |
| unrecorded language model | unrecorded | 436 |

A model recorded as "unrecorded" is one whose name we do not know, and we do not claim more.

See [docs/facet-vectors.md](facet-vectors.md) for how to use the vectors.
