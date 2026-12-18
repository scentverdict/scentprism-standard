# The Osmo crosswalk

[The Osmo Scent Taxonomy](https://github.com/osmoai/taxonomy/tree/v1.2) is an open vocabulary of smell from Osmo: 11 grand families, 63 subfamilies and 138 descriptors (v1.2, 11 August 2026). The crosswalk says how it lines up with this Standard. Credit: Osmo Lab, PBC, under the [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/). Thank you to Osmo for publishing it openly. The mapping itself is in [SSSOM](https://mapping-commons.github.io/sssom/) format, and every row is listed in [crosswalks/osmo/CROSSWALK.md](../crosswalks/osmo/CROSSWALK.md).

## How it was made

```mermaid
flowchart TD
    EX["Osmo Examples sheet: object smells with Osmo labels"] --> SPLIT["Split at commas and normalise each term"]
    SPLIT --> RES{"Does the term resolve to one of our notes?"}
    RES -->|"no"| UN["unresolved-terms.csv"]
    RES -->|"yes"| VEC["Take the note strongest facet and its family"]
    VEC --> CMP["Compare with Osmo grand family and subfamily"]
    CMP --> CM["Confusion matrices"]
    CMP --> FIT["Fitted rows: the most common cell for each Osmo class"]
    RES -->|"yes"| LEX["Name rows: Osmo word is the name or an alias of a note"]
    FIT --> SS["SSSOM file"]
    LEX --> SS
    SS --> MD["CROSSWALK.md"]
```

Run `python code/osmo_crosswalk.py .` at the top of the repository to make every file again, byte for byte.

## The match methods

| Method | What it means | Rows |
|---|---|---|
| `exact_name` | The Osmo word is the name of one of our notes | 225 |
| `alias` | The Osmo word is an alias of one of our notes | 57 |
| `stem_name` | The word matches once an adjective ending is taken off (Bergamotty to bergamot) | 68 |
| `fitted` | Where most of the notes Osmo files under a term fall in our scheme | 56 |
| `manual`, `model` | Matched by hand or by a model | 0: none in this release |

A term that two different notes could claim is left unmatched. Name matches are the same word, not a checked meaning: Osmo prints no definitions to check against.

## Route agreement, not accuracy

Osmo states that any subfamily can be combined with any grand family, and that the same smell can be described by more than one route. So Osmo's labels are not a function of the smell, and there is no single right answer to score against. The numbers say how often our scheme and Osmo's end up in the same place. They do not say which is right.

## The numbers

| | Earlier run, Osmo v1.1 (28 facets, 8 families) | v1.1 examples, today's Standard | v1.2 examples, today's Standard |
|---|---|---|---|
| Distinct example terms | 395 | 395 | 390 |
| Terms that match a note | 231 | 279 | 278 |
| Our family against Osmo grand family | 56% (126 of 224) | 48% (133 of 279) | 48% (133 of 278) |
| Our facet against Osmo subfamily (four or more notes) | 60% (110 of 182) | 53% (126 of 238) | 52% (126 of 240) |

The first figure counts, for each of our families, the notes that fall in the most common Osmo grand family, and divides by all notes. The second does the same for each Osmo subfamily with four or more notes. The earlier run used the same grouping on v1.1 with our older scheme. The middle column runs the same method on the v1.1 examples with today's Standard, so a change of scheme can be told apart from a change in Osmo's examples. The samples are small, and most Osmo subfamilies have fewer than six matched notes, so only the totals are solid.

## The confusion matrix in words

The full matrix is [`crosswalks/osmo/confusion-family.csv`](../crosswalks/osmo/confusion-family.csv). In words, for each of our families, where its notes fall in Osmo's grand families:

- Elemental (14 notes): the most common Osmo grand family is Animalic, with 3 of 14.
- Floral (26 notes): the most common Osmo grand family is Floral, with 18 of 26.
- Fresh & Citrus (28 notes): the most common Osmo grand family is Citrus, with 8 of 28.
- Fruity (42 notes): the most common Osmo grand family is Fruity, with 36 of 42.
- Green & Aromatic (48 notes): the most common Osmo grand family is Green, with 15 of 48.
- Amber · Musk · Leather (28 notes): the most common Osmo grand family is Sweet/Balsamic, with 9 of 28.
- Spicy (10 notes): the most common Osmo grand family is Woody, with 6 of 10.
- Sweet & Gourmand (58 notes): the most common Osmo grand family is Sweet/Balsamic, with 19 of 58.
- Waxy & Fatty (2 notes): the most common Osmo grand family is Industrial, with 1 of 2.
- Woody & Earthy (22 notes): the most common Osmo grand family is Woody, with 18 of 22.

Our families that agree most with Osmo's grand families, among those with ten or more notes: Fruity (86%), Woody & Earthy (82%). Those that agree least: Fresh & Citrus (29%), Elemental (21%). Osmo has no Fresh and no Amber or Musk family of its own, and has families (Soulful, Mineral, Industrial) that our scheme has no direct match for, so a spread of this kind is expected.

## Why it is a separate ODbL file

Osmo's taxonomy is under the [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/). Its licence says that a derivative database you share must also be shared under the ODbL. A mapping that re-uses the whole of a small vocabulary is such a derivative. So the crosswalk is its own folder under the ODbL, with Osmo's attribution, and the rest of this repository stays under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and [MIT](https://opensource.org/license/mit). The ODbL share-alike condition reaches `crosswalks/osmo/` and nothing else.

The files are described in [docs/files.md](files.md). [ScentVerdict](https://scentverdict.com) publishes the Standard.
