# The model: notes, facets, families and groups

The Standard has 1,902 notes. Each note has a facet vector: 34 scores, one for each facet. Each facet sits in one family. Notes are also gathered into browse groups so a reader can find them. This page shows how the pieces link.

```mermaid
erDiagram
    FAMILY ||--|{ FACET : "contains"
    NOTE ||--o{ ALIAS : "has"
    NOTE ||--|| FACET_VECTOR : "is scored by"
    FACET_VECTOR }|--|{ FACET : "one score for each"
    BROWSE_GROUP }o--o{ NOTE : "gathers"
    BROWSE_GROUP |o--o| NOTE : "umbrella note"
```

## Keys

Every record has a permanent key made of a kind and a slug: `note:rose`, `facet:citrus`, `family:fresh`, `browse:citrus`. Keys do not change. Use them to join the files.

## Notes

A note is a smell as people name it, for example `note:rose` (Rose). A note has a name, a referent type (botanical, prepared, molecule, abstract, animal or mineral), a colour, and its aliases. The lexicon is [`data/notes.jsonl`](../data/notes.jsonl).

## Aliases

An alias is another name that points to one note. There are 5,723. The basis can be `set` (an editorial entry), `decided` (a person ruled on it) or `guessed` (a model made it, and the model is named). The note `note:rose` has 111 alias(es), for example "A Touch of Rose" (guessed).

## Families and facets

There are 10 families and 34 facets. A facet is one smell axis, and it has a fixed place in the order (`index` 0 to 33). The order never changes, because the scores in a vector follow it. Each facet is in exactly one family. For example the facet `facet:sulphurous` (Sulphurous) is in the family `family:elemental`.

```mermaid
flowchart TD
    F["family: Elemental"] --> A["facet: Sulphurous"]
    F --> B["its other facets"]
    N["note"] -->|"scored on every facet"| A
    N -->|"scored on every facet"| B
```

A note's value for a family is the highest score among that family's facets. It is worked out when you need it and is not stored.

## Browse groups

A browse group gathers notes for navigation. There are 63, of two kinds.

| Kind | Count | What it is | Overlap |
|---|---|---|---|
| `navigation` | 41 | A shelf of related notes | A note is in at most one |
| `umbrella` | 22 | Named by a note that stands for a family of notes, set in `umbrella_note` | Groups may overlap |

Example, navigation: `browse:ambergris` (Ambergris) holds 9 note(s), such as `note:amber-xtreme`, `note:amberwood`, `note:ambrarome`.

Example, umbrella: `browse:umbrella.animalic` is named by the note `note:animalic` and holds 5 note(s), such as `note:ambergris`, `note:castoreum`, `note:civet`.

The member lists are worked out from links between notes and groups. There are 367 memberships in all. A group never links notes to each other: a note has no parent note.

```mermaid
flowchart LR
    U["umbrella note"] -->|"names"| G["umbrella group"]
    G -->|"gathers"| M1["note"]
    G -->|"gathers"| M2["note"]
    S["navigation group"] -->|"gathers"| M2
```

See [docs/facet-vectors.md](facet-vectors.md) for the scores and [docs/files.md](files.md) for the files.
