# Osmo crosswalk, term by term

Every mapping between the [Osmo Scent Taxonomy v1.2](https://github.com/osmoai/taxonomy/tree/v1.2) and the ScentPrism Standard, in plain tables. This page is made from `osmo-v1.2-to-scentprism.sssom.tsv` ([SSSOM](https://mapping-commons.github.io/sssom/) format), so the two never differ. How it was made is in [docs/osmo-crosswalk.md](../../docs/osmo-crosswalk.md).

Contains information from [The Osmo Scent Taxonomy](https://github.com/osmoai/taxonomy/tree/v1.2), (c) 2025-26 Osmo Lab, PBC, made available under the [ODbL v1.0](https://opendatacommons.org/licenses/odbl/1-0/). This folder is licensed under the ODbL too. "Osmo" and "Osmo Scent Taxonomy" are trademarks of Osmo, Inc.

## Summary

The crosswalk has 406 mappings.

| Level | Mappings |
|---|---|
| grand family | 11 |
| subfamily | 45 |
| descriptor | 72 |
| example smell | 278 |

| How it was matched | Mappings |
|---|---|
| Same name as our note | 225 |
| Same as an alias of our note | 57 |
| Same as our note once an adjective ending is taken off (Lemony to Lemon) | 68 |
| Fitted: where most of the notes Osmo files here fall in our scheme | 56 |

Agreement, measured on the 278 Osmo example smells that match one of our notes: our family against Osmo's grand family 48% (133 of 278); our facet against Osmo's subfamily 52% (126 of 240). This is route agreement, not accuracy: Osmo says any subfamily may combine with any grand family, so there is no single right answer to score against. It counts how often our scheme and Osmo's end up in the same place.

Confidence on a fitted row is the share of Osmo's notes under that term that fall in the match. On a name row it is an ordering of the route (0.9 exact name, 0.8 alias a person decided, 0.6 alias a model guessed or an adjective ending taken off), not a probability. Name matches are the same word, not a checked meaning: Osmo prints no definitions.

Jump to: [grand families](#grand-families), [descriptors](#descriptors), [Osmo terms we do not match](#osmo-terms-we-do-not-match).

## Grand families

Each Osmo grand family has its fitted match first, then its subfamilies, each with the example smells that matched one of our notes.

### Animalic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Animalic | grand family | Amber · Musk · Leather (family) | Fitted: where most of the notes Osmo files here fall in our scheme (6 of 12) | 0.5 |

#### Animalic / Barny/Fecal

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Barny/Fecal | subfamily | Amber (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 2) | 0.5 |
| Ambergris | example smell | Ambergris (note) | Same name as our note | 0.9 |
| Civetty | example smell | Civet (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |

#### Animalic / Hairy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Hairy | subfamily | Animalic (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 1) | 1.0 |
| Costus | example smell | Costus (note) | Same name as our note | 0.9 |

#### Animalic / Leathery

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Leathery | subfamily | Amber (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 3) | 0.3333 |
| Castoreum | example smell | Castoreum (note) | Same name as our note | 0.9 |
| Labdanumy (and Ciste) | example smell | Labdanum (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Leather | example smell | Leather (note) | Same name as our note | 0.9 |

#### Animalic / Musky

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Musky | subfamily | Musk (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 1) | 1.0 |
| Galaxolide | example smell | Galaxolide (note) | Same name as our note | 0.9 |

#### Animalic / Smoldering

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Bacon | example smell | Bacon (note) | Same name as our note | 0.9 |

#### Animalic / Sulfury

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Egg (Rotten) | example smell | Egg (note) | Same name as our note | 0.9 |
| Garlic | example smell | Garlic (note) | Same name as our note | 0.9 |
| Skunk | example smell | Skunk Accord (note) | Same as an alias of our note | 0.6 |

#### Animalic / Yeasty/Fermented

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cheese | example smell | Cheese (note) | Same name as our note | 0.9 |

### Citrus

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Citrus | grand family | Fresh & Citrus (family) | Fitted: where most of the notes Osmo files here fall in our scheme (8 of 12) | 0.6667 |

#### Citrus / Citrus Cologne

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Citrus Cologne | subfamily | White Floral (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 4) | 0.5 |
| Bergamotty | example smell | Bergamot (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Neroli | example smell | Neroli (note) | Same name as our note | 0.9 |
| Petitgrain | example smell | Petitgrain (note) | Same name as our note | 0.9 |

#### Citrus / Grapefruity

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Grapefruity | subfamily | Citrus (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 1) | 1.0 |
| Grapefruit | example smell | Grapefruit (note) | Same name as our note | 0.9 |

#### Citrus / Herbal

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Citronella | example smell | Citronella (note) | Same name as our note | 0.9 |

#### Citrus / Lemony/Limey

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Lemony/Limey | subfamily | Citrus (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (5 of 6) | 0.8333 |
| Citral | example smell | Citral (note) | Same name as our note | 0.9 |
| Cola | example smell | Cola (note) | Same name as our note | 0.9 |
| Lemon | example smell | Lemon (note) | Same name as our note | 0.9 |
| Lime | example smell | Lime (note) | Same name as our note | 0.9 |

#### Citrus / Orange/Mandarin

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Orange/Mandarin | subfamily | Citrus (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 2) | 1.0 |
| Orange | example smell | Orange (note) | Same name as our note | 0.9 |
| Tangerine | example smell | Tangerine (note) | Same name as our note | 0.9 |

#### Citrus / Rosy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Geranium | example smell | Geranium (note) | Same name as our note | 0.9 |

### Floral

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Floral | grand family | Floral (family) | Fitted: where most of the notes Osmo files here fall in our scheme (18 of 34) | 0.5294 |

#### Floral / Anisic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Hawthorn | example smell | Hawthorn (note) | Same name as our note | 0.9 |

#### Floral / Chemical/Solventy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Ink | example smell | Ink (note) | Same name as our note | 0.9 |

#### Floral / Citrus Cologne

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Orange Flower | example smell | Orange Blossom (note) | Same as an alias of our note | 0.8 |

#### Floral / Fruity

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Marigold | example smell | Marigold (note) | Same name as our note | 0.9 |

#### Floral / Green

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Chrysanthemum | example smell | Chrysanthemum (note) | Same name as our note | 0.9 |

#### Floral / Green Stemmy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Narcissus (Absolute) | example smell | Narcissus (note) | Same name as our note | 0.9 |

#### Floral / Industrial

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Indole | example smell | Indole (note) | Same name as our note | 0.9 |

#### Floral / Muguet

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Muguet | subfamily | Floral (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 1) | 1.0 |
| Freesia | example smell | Freesia (note) | Same name as our note | 0.9 |

#### Floral / Peachy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Osmanthus | example smell | Osmanthus (note) | Same name as our note | 0.9 |

#### Floral / Powdery

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Clover | example smell | Clover (note) | Same name as our note | 0.9 |
| Mimosa | example smell | Mimosa (note) | Same name as our note | 0.9 |

#### Floral / Rosy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Rosy | subfamily | Floral (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (5 of 14) | 0.3571 |
| Almond Blossom | example smell | Almond Blossom (note) | Same name as our note | 0.9 |
| Apple Blossom | example smell | Apple Blossom (note) | Same name as our note | 0.9 |
| Carnation | example smell | Carnation (note) | Same name as our note | 0.9 |
| Cherry Blossom | example smell | Cherry Blossom (note) | Same name as our note | 0.9 |
| Frangipani | example smell | Frangipani (note) | Same name as our note | 0.9 |
| Hyacinth | example smell | Hyacinth (note) | Same name as our note | 0.9 |
| Lilac | example smell | Lilac (note) | Same name as our note | 0.9 |
| Linden Blossom | example smell | Linden Tree (note) | Same as an alias of our note | 0.8 |
| Lotus | example smell | Lotus (note) | Same name as our note | 0.9 |
| Magnolia | example smell | Magnolia (note) | Same name as our note | 0.9 |
| Peony | example smell | Peony (note) | Same name as our note | 0.9 |
| Plum Blossom | example smell | Plum Blossom (note) | Same name as our note | 0.9 |
| Roses | example smell | Rose (note) | Same as an alias of our note | 0.6 |

#### Floral / Spicy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Rosewood | example smell | Rosewood (note) | Same name as our note | 0.9 |

#### Floral / Violetty/Orris

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Violetty/Orris | subfamily | Vanilla (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 1) | 1.0 |
| Candies (Violet) | example smell | Sweet Notes (note) | Same as an alias of our note | 0.8 |

#### Floral / White Floral

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| White Floral | subfamily | White Floral (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (5 of 8) | 0.625 |
| Casablanca Lily | example smell | Lily (note) | Same as an alias of our note | 0.8 |
| Gardenia | example smell | Gardenia (note) | Same name as our note | 0.9 |
| Honeysuckle | example smell | Honeysuckle (note) | Same name as our note | 0.9 |
| Jasmine | example smell | Jasmine (note) | Same name as our note | 0.9 |
| Monoi | example smell | Monoï (note) | Same name as our note | 0.9 |
| Tiare | example smell | Tiare Flower (note) | Same as an alias of our note | 0.8 |
| Tuberose | example smell | Tuberose (note) | Same name as our note | 0.9 |
| Ylang Ylang | example smell | Ylang-Ylang (note) | Same name as our note | 0.9 |

### Fruity

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Fruity | grand family | Fruity (family) | Fitted: where most of the notes Osmo files here fall in our scheme (36 of 54) | 0.6667 |

#### Fruity / Appley/Peary

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Appley/Peary | subfamily | Fruity (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 3) | 0.6667 |
| Apple | example smell | Apple (note) | Same name as our note | 0.9 |
| Cherimoya | example smell | Cherimoya (note) | Same name as our note | 0.9 |
| Pear | example smell | Pear (note) | Same name as our note | 0.9 |

#### Fruity / Berries

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Berries | subfamily | Fruity (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (10 of 10) | 1.0 |
| Blackberry | example smell | Blackberry (note) | Same name as our note | 0.9 |
| Blackcurrant | example smell | Blackcurrant (note) | Same name as our note | 0.9 |
| Blueberry | example smell | Blueberry (note) | Same name as our note | 0.9 |
| Cranberry | example smell | Cranberry (note) | Same name as our note | 0.9 |
| Grape | example smell | Grape (note) | Same name as our note | 0.9 |
| Persimmon | example smell | Persimmon (note) | Same name as our note | 0.9 |
| Prune | example smell | Plum (note) | Same as an alias of our note | 0.8 |
| Raspberry | example smell | Raspberry (note) | Same name as our note | 0.9 |
| Redcurrant | example smell | Red Currant (note) | Same as an alias of our note | 0.8 |
| Strawberry | example smell | Strawberry (note) | Same name as our note | 0.9 |

#### Fruity / Cherry/Almondy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cherry/Almondy | subfamily | Fruity (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 2) | 0.5 |
| Cherry | example smell | Cherry (note) | Same name as our note | 0.9 |

#### Fruity / Floral

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Lychee | example smell | Litchi (note) | Same as an alias of our note | 0.8 |

#### Fruity / Gourmand

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Date | example smell | Date (note) | Same name as our note | 0.9 |
| Fig (Dry) | example smell | Fig (note) | Same name as our note | 0.9 |
| Fruit (Candied) | example smell | Fruity Notes (note) | Same as an alias of our note | 0.6 |
| Jammy | example smell | Jam (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |

#### Fruity / Green

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Boxwood | example smell | Buxus (note) | Same as an alias of our note | 0.8 |
| Carrot (Fresh) | example smell | Carrot Seeds (note) | Same as an alias of our note | 0.8 |
| Rhubarb | example smell | Rhubarb (note) | Same name as our note | 0.9 |

#### Fruity / Green Stemmy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Chili | example smell | Chili (note) | Same name as our note | 0.9 |

#### Fruity / Lactonic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Coconut | example smell | Coconut (note) | Same name as our note | 0.9 |

#### Fruity / Liquor-like

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cognac | example smell | Cognac (note) | Same name as our note | 0.9 |
| Davana | example smell | Davana (note) | Same name as our note | 0.9 |
| Liquor | example smell | Liquor (note) | Same name as our note | 0.9 |

#### Fruity / Peachy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Peachy | subfamily | Fruity (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (4 of 6) | 0.6667 |
| Apricot | example smell | Apricot (note) | Same name as our note | 0.9 |
| Nectarine | example smell | Nectarine (note) | Same name as our note | 0.9 |
| Peach | example smell | Peach (note) | Same name as our note | 0.9 |
| Plum | example smell | Plum (note) | Same name as our note | 0.9 |

#### Fruity / Starchy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Banana (Skin) | example smell | Banana (note) | Same name as our note | 0.9 |
| Jackfruit | example smell | Jackfruit (note) | Same name as our note | 0.9 |
| Pumpkin | example smell | Pumpkin (note) | Same name as our note | 0.9 |
| Umami | example smell | Umami (note) | Same name as our note | 0.9 |
| Zucchini | example smell | Zucchini (note) | Same name as our note | 0.9 |

#### Fruity / Tropical

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Tropical | subfamily | Fruity (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (4 of 8) | 0.5 |
| Durian | example smell | Durian (note) | Same name as our note | 0.9 |
| Fruit Punch | example smell | Punch (note) | Same as an alias of our note | 0.8 |
| Guava | example smell | Guava (note) | Same name as our note | 0.9 |
| Mango | example smell | Mango (note) | Same name as our note | 0.9 |
| Papaya | example smell | Papaya (note) | Same name as our note | 0.9 |
| Passion Fruit | example smell | Passionfruit (note) | Same as an alias of our note | 0.8 |
| Pina Colada | example smell | Piña Colada (note) | Same name as our note | 0.9 |
| Pineapple | example smell | Pineapple (note) | Same name as our note | 0.9 |

#### Fruity / Wet

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cantaloupe | example smell | Cantaloupe (note) | Same name as our note | 0.9 |
| Honeydew | example smell | Honeydew Melon (note) | Same as an alias of our note | 0.6 |
| Kiwi | example smell | Kiwi (note) | Same name as our note | 0.9 |
| Starfruit | example smell | Starfruit (note) | Same name as our note | 0.9 |
| Watermelon | example smell | Watermelon (note) | Same name as our note | 0.9 |

#### Fruity / Woody

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Beetroot | example smell | Beetroot (note) | Same name as our note | 0.9 |

#### Fruity / Yeasty/Fermented

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Yeasty/Fermented | subfamily | Boozy (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (4 of 8) | 0.5 |
| Beer | example smell | Beer (note) | Same name as our note | 0.9 |
| Brandy | example smell | Brandy (note) | Same name as our note | 0.9 |
| Vinegar | example smell | Vinegar (note) | Same name as our note | 0.9 |
| Wine (Red) | example smell | Boozy Notes (note) | Same as an alias of our note | 0.8 |

### Green

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Green | grand family | Green & Aromatic (family) | Fitted: where most of the notes Osmo files here fall in our scheme (15 of 18) | 0.8333 |

#### Green / Aldehydic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cilantro | example smell | Cilantro (note) | Same name as our note | 0.9 |

#### Green / Greasy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Olive Oil | example smell | Olive (note) | Same as an alias of our note | 0.8 |

#### Green / Green Stemmy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Green Stemmy | subfamily | Green (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (11 of 13) | 0.8462 |
| Artichoke | example smell | Artichoke (note) | Same name as our note | 0.9 |
| Asparagus | example smell | Asparagus (note) | Same name as our note | 0.9 |
| Celery | example smell | Celery (note) | Same name as our note | 0.9 |
| Fig leaf | example smell | Fig Leaf (note) | Same name as our note | 0.9 |
| Galbanum | example smell | Galbanum (note) | Same name as our note | 0.9 |
| Green Tea | example smell | Green Tea (note) | Same name as our note | 0.9 |
| Parsley | example smell | Parsley (note) | Same name as our note | 0.9 |
| Pepper (Green) | example smell | Pepper (note) | Same name as our note | 0.9 |
| Tomato Leaf | example smell | Tomato Leaf (note) | Same name as our note | 0.9 |
| Watercress | example smell | Watercress (note) | Same name as our note | 0.9 |

#### Green / Starchy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Potato (Raw) | example smell | Potato (note) | Same name as our note | 0.9 |

#### Green / Sulfury

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Shiso Leaf (Shisoy) | example smell | Shiso (note) | Same as an alias of our note | 0.6 |

#### Green / Wet

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cucumber | example smell | Cucumber (note) | Same name as our note | 0.9 |
| Cut Grass | example smell | Grass (note) | Same as an alias of our note | 0.8 |
| Lettuce | example smell | Lettuce (note) | Same name as our note | 0.9 |
| Margarita | example smell | Margarita (note) | Same name as our note | 0.9 |

### Herbal

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Herbal | grand family | Green & Aromatic (family) | Fitted: where most of the notes Osmo files here fall in our scheme (14 of 31) | 0.4516 |

#### Herbal / Anisic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Anisic | subfamily | Vanilla (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (3 of 6) | 0.5 |
| Anethole | example smell | Anethole (note) | Same name as our note | 0.9 |
| Dill | example smell | Dill (note) | Same name as our note | 0.9 |
| Fennel | example smell | Fennel (note) | Same name as our note | 0.9 |

#### Herbal / Coumarinic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Hay | example smell | Hay (note) | Same name as our note | 0.9 |
| Sage (Clary) | example smell | Sage (note) | Same name as our note | 0.9 |

#### Herbal / Floral

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Marjoram | example smell | Marjoram (note) | Same name as our note | 0.9 |
| Oregano | example smell | Oregano (note) | Same name as our note | 0.9 |

#### Herbal / Fruity

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Immortelle | example smell | Immortelle (note) | Same name as our note | 0.9 |
| Tagette | example smell | Marigold (note) | Same as an alias of our note | 0.6 |

#### Herbal / Green

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Basil | example smell | Basil (note) | Same name as our note | 0.9 |
| Chervil | example smell | Chervil (note) | Same name as our note | 0.9 |

#### Herbal / Green Stemmy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Tarragon | example smell | Tarragon (note) | Same name as our note | 0.9 |

#### Herbal / Industrial

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Camphor | example smell | Camphor (note) | Same name as our note | 0.9 |
| Eucalyptus (Oil) | example smell | Eucalyptus (note) | Same name as our note | 0.9 |
| Thyme | example smell | Thyme (note) | Same name as our note | 0.9 |
| Turpentine | example smell | Turpentine (note) | Same name as our note | 0.9 |
| Wintergreen | example smell | Wintergreen (note) | Same name as our note | 0.9 |

#### Herbal / Lavendery

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Lavendery | subfamily | Aromatic (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 3) | 0.6667 |
| Chamomile (Oil) | example smell | Chamomile (note) | Same name as our note | 0.9 |
| Lavandin | example smell | Lavandin (note) | Same name as our note | 0.9 |
| Lavender | example smell | Lavender (note) | Same name as our note | 0.9 |

#### Herbal / Lemony/Limey

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Lemongrass | example smell | Lemongrass (note) | Same name as our note | 0.9 |
| Verbena | example smell | Lemon Verbena (note) | Same as an alias of our note | 0.6 |

#### Herbal / Minty

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Minty | subfamily | Cooling (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 3) | 0.6667 |
| Menthol | example smell | Menthol (note) | Same name as our note | 0.9 |
| Peppermint | example smell | Peppermint (note) | Same name as our note | 0.9 |
| Spearmint | example smell | Spearmint (note) | Same name as our note | 0.9 |

#### Herbal / Powdery

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Fougery | example smell | Fougère Accord (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |

#### Herbal / Resinous/Piney

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Labdanum | example smell | Labdanum (note) | Same name as our note | 0.9 |
| Rosemary | example smell | Rosemary (note) | Same name as our note | 0.9 |

#### Herbal / Spicy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Caraway | example smell | Caraway (note) | Same name as our note | 0.9 |
| Laurel | example smell | Bay Leaf (note) | Same as an alias of our note | 0.8 |
| Nutmeg | example smell | Nutmeg (note) | Same name as our note | 0.9 |

### Industrial

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Industrial | grand family | Sweet & Gourmand (family) | Fitted: where most of the notes Osmo files here fall in our scheme (3 of 6) | 0.5 |

#### Industrial / Chemical/Solventy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Chemical/Solventy | subfamily | Vanilla (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 6) | 0.3333 |
| Ether (Medical) | example smell | Ether (note) | Same name as our note | 0.9 |
| Glue | example smell | Glue (note) | Same name as our note | 0.9 |
| Plastic | example smell | Vinyl (note) | Same as an alias of our note | 0.6 |
| Rubber (Synthetic) | example smell | Rubber (note) | Same name as our note | 0.9 |

#### Industrial / Mineral

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Sulfur | example smell | Sulphur (note) | Same as an alias of our note | 0.6 |

#### Industrial / Smoldering

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Wax (Hot) | example smell | Wax (note) | Same name as our note | 0.9 |

### Mineral

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Mineral | grand family | Fresh & Citrus (family) | Fitted: where most of the notes Osmo files here fall in our scheme (7 of 14) | 0.5 |

#### Mineral / Aldehydic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Aldehydic | subfamily | Green (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 1) | 1.0 |

#### Mineral / Anisic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Licorice (Black) | example smell | Licorice (note) | Same name as our note | 0.9 |

#### Mineral / Fruity

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Dragonfruit | example smell | Pitahaya (note) | Same as an alias of our note | 0.8 |

#### Mineral / Herbal

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Tequila | example smell | Tequila (note) | Same name as our note | 0.9 |

#### Mineral / Marine

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Marine | subfamily | Aquatic (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (5 of 6) | 0.8333 |
| Algae | example smell | Seaweed (note) | Same as an alias of our note | 0.6 |
| Iodine | example smell | Iodine (note) | Same name as our note | 0.9 |
| Ozone | example smell | Ozonic Notes (note) | Same as an alias of our note | 0.8 |
| Salty | example smell | Salt (note) | Same as an alias of our note | 0.6 |
| Seashells | example smell | Sea Shells (note) | Same as an alias of our note | 0.6 |
| Seaweed | example smell | Seaweed (note) | Same name as our note | 0.9 |

#### Mineral / Metallic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Metallic | subfamily | Mineral (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 3) | 0.6667 |
| Blood | example smell | Blood (note) | Same name as our note | 0.9 |
| Metal (Hot) | example smell | Metal (note) | Same name as our note | 0.9 |
| Vodka | example smell | Vodka (note) | Same name as our note | 0.9 |

#### Mineral / Sulfury

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Sulfury | subfamily | Sulphurous (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (3 of 4) | 0.75 |

#### Mineral / Wet

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Wet | subfamily | Fruity (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (4 of 11) | 0.3636 |
| Rain | example smell | Rain (note) | Same name as our note | 0.9 |
| Water | example smell | Aquatic (note) | Same as an alias of our note | 0.8 |

### Soulful

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Soulful | grand family | Sweet & Gourmand (family) | Fitted: where most of the notes Osmo files here fall in our scheme (6 of 11) | 0.5455 |

#### Soulful / Greasy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Greasy | subfamily | Green (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 3) | 0.3333 |
| Avocado | example smell | Avocado (note) | Same name as our note | 0.9 |
| Butter (Rancid) | example smell | Butter (note) | Same name as our note | 0.9 |

#### Soulful / Roasted

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Meat (Roasted) | example smell | Meat (note) | Same name as our note | 0.9 |

#### Soulful / Starchy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Starchy | subfamily | Nutty (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (6 of 15) | 0.4 |
| Bread | example smell | Bread (note) | Same name as our note | 0.9 |
| Cereals | example smell | Cereals (note) | Same name as our note | 0.9 |
| Corn | example smell | Corn (note) | Same name as our note | 0.9 |
| Dough (Raw Potato) | example smell | Dough (note) | Same name as our note | 0.9 |
| Popcorn | example smell | Popcorn (note) | Same name as our note | 0.9 |
| Pretzel | example smell | Pretzel (note) | Same name as our note | 0.9 |
| Rice (White) | example smell | Rice (note) | Same name as our note | 0.9 |

#### Soulful / Yeasty/Fermented

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Malt | example smell | Malt (note) | Same name as our note | 0.9 |

### Sweet/Balsamic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Sweet/Balsamic | grand family | Sweet & Gourmand (family) | Fitted: where most of the notes Osmo files here fall in our scheme (19 of 31) | 0.6129 |

#### Sweet/Balsamic / Anisic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Myrrh | example smell | Myrrh (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Balsamic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Balsamic | subfamily | Amber (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (3 of 5) | 0.6 |
| Balsam (Peru) | example smell | Balsam (note) | Same name as our note | 0.9 |
| Benzoin | example smell | Benzoin (note) | Same name as our note | 0.9 |
| Bourbon (Vanilla) | example smell | Bourbon (note) | Same name as our note | 0.9 |
| Elemi | example smell | Elemi (note) | Same name as our note | 0.9 |
| Opoponax | example smell | Opoponax (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Chemical/Solventy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Styrax | example smell | Styrax (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Cherry/Almondy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Marzipan | example smell | Marzipan (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Coumarinic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Coumarinic | subfamily | Tobacco & Hay (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (3 of 5) | 0.6 |
| Tonka | example smell | Tonka Bean (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Gourmand

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Gourmand | subfamily | Vanilla (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (7 of 19) | 0.3684 |
| Brown Sugar | example smell | Brown Sugar (note) | Same name as our note | 0.9 |
| Cocoa Powder | example smell | Cocoa Powder (note) | Same name as our note | 0.9 |
| Coumarin | example smell | Coumarin (note) | Same name as our note | 0.9 |
| Cream | example smell | Cream (note) | Same name as our note | 0.9 |
| Eggnog | example smell | Eggnog (note) | Same name as our note | 0.9 |
| Hot Chocolate | example smell | Hot Chocolate (note) | Same name as our note | 0.9 |
| Macaron | example smell | Macaron (note) | Same name as our note | 0.9 |
| Maple Syrup | example smell | Maple (note) | Same as an alias of our note | 0.8 |
| Praline | example smell | Praline (note) | Same name as our note | 0.9 |
| Sugar (Burnt) | example smell | Sugar (note) | Same name as our note | 0.9 |
| Toffee | example smell | Toffee (note) | Same name as our note | 0.9 |
| Vanilla Beans (Black) | example smell | Vanilla (note) | Same as an alias of our note | 0.6 |
| Vanillin | example smell | Vanillin (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Lactonic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Lactonic | subfamily | Lactonic (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 4) | 0.5 |
| Coconut Milk | example smell | Coconut (note) | Same as an alias of our note | 0.8 |
| Milk | example smell | Milk (note) | Same name as our note | 0.9 |
| Yogurt | example smell | Yogurt (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Liquor-like

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Rum (Dark) | example smell | Rum (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Powdery

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Powdery | subfamily | Musk (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 7) | 0.2857 |
| Baby Powder | example smell | Baby Powder (note) | Same name as our note | 0.9 |
| Marshmallow | example smell | Marshmallow (note) | Same name as our note | 0.9 |
| Muscenone | example smell | Muscenone (note) | Same name as our note | 0.9 |
| Musk (Nitro) | example smell | Musk (note) | Same name as our note | 0.9 |

#### Sweet/Balsamic / Yeasty/Fermented

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Whisky | example smell | Whisky (note) | Same name as our note | 0.9 |

### Woody

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Woody | grand family | Woody & Earthy (family) | Fitted: where most of the notes Osmo files here fall in our scheme (18 of 55) | 0.3273 |

#### Woody / Cedarwoody

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cedarwoody | subfamily | Dry Wood (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 1) | 1.0 |
| Cedar | example smell | Cedar (note) | Same name as our note | 0.9 |

#### Woody / Coumarinic

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Fir Balsam | example smell | Canadian Fir Balsam (note) | Same as an alias of our note | 0.8 |
| Straw | example smell | Straw (note) | Same name as our note | 0.9 |

#### Woody / Driftwoody

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Driftwoody | subfamily | Amber (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 5) | 0.2 |
| Ambrette | example smell | Ambrette (note) | Same name as our note | 0.9 |
| Ambroxan | example smell | Ambroxan (note) | Same name as our note | 0.9 |
| Orris (Iris Root) | example smell | Iris (note) | Same as an alias of our note | 0.8 |
| Sandalwood | example smell | Sandalwood (note) | Same name as our note | 0.9 |
| Wood (Soft) | example smell | Woody Notes (note) | Same as an alias of our note | 0.6 |

#### Woody / Earthy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Earthy | subfamily | Earthy (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (4 of 7) | 0.5714 |
| Dirt | example smell | Soil (note) | Same as an alias of our note | 0.6 |
| Ginger | example smell | Ginger (note) | Same name as our note | 0.9 |
| Ginseng | example smell | Ginseng (note) | Same name as our note | 0.9 |
| Mildew | example smell | Mildew (note) | Same name as our note | 0.9 |
| Radish | example smell | Radish (note) | Same name as our note | 0.9 |
| Turmeric | example smell | Turmeric (note) | Same name as our note | 0.9 |
| Vetiver | example smell | Vetiver (note) | Same name as our note | 0.9 |

#### Woody / Floral

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Coriander (Seeds) | example smell | Coriander (note) | Same name as our note | 0.9 |

#### Woody / Gourmand

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Chocolate | example smell | Chocolate (note) | Same name as our note | 0.9 |
| Saffron | example smell | Saffron (note) | Same name as our note | 0.9 |

#### Woody / Herbal

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Cardamom | example smell | Cardamom (note) | Same name as our note | 0.9 |
| Tea (Black) | example smell | Tea (note) | Same name as our note | 0.9 |
| Yerba Mate (Paraguay) | example smell | Mate (note) | Same as an alias of our note | 0.8 |

#### Woody / Liquor-like

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Liquor-like | subfamily | Boozy (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 5) | 0.4 |
| Oak | example smell | Oak (note) | Same name as our note | 0.9 |

#### Woody / Nutty

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Nutty | subfamily | Nutty (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (7 of 9) | 0.7778 |
| Grain | example smell | Cereals (note) | Same as an alias of our note | 0.6 |
| Hazelnut | example smell | Hazelnut (note) | Same name as our note | 0.9 |
| Peanut (Shells) | example smell | Peanut (note) | Same name as our note | 0.9 |
| Peanuts (Fresh) | example smell | Peanut (note) | Same as an alias of our note | 0.6 |
| Pecan | example smell | Pecan (note) | Same name as our note | 0.9 |
| Pistacchio | example smell | Pistachio (note) | Same as an alias of our note | 0.6 |
| Sesame | example smell | Sesame (note) | Same name as our note | 0.9 |
| Truffle (Black) | example smell | Truffle (note) | Same name as our note | 0.9 |
| Walnut | example smell | Walnut (note) | Same name as our note | 0.9 |

#### Woody / Oudy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Oudy | subfamily | Dry Wood (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (3 of 3) | 1.0 |
| Cypriol | example smell | Cypriol Oil or Nagarmotha (note) | Same as an alias of our note | 0.6 |
| Gurjum | example smell | Gurjun Balsam (note) | Same as an alias of our note | 0.6 |
| Oud | example smell | Oud (note) | Same name as our note | 0.9 |

#### Woody / Peachy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Carrot Seed | example smell | Carrot Seeds (note) | Same as an alias of our note | 0.8 |

#### Woody / Resinous/Piney

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Resinous/Piney | subfamily | Amber (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 7) | 0.2857 |
| Cypress | example smell | Cypress (note) | Same name as our note | 0.9 |
| Frankincense | example smell | Frankincense (note) | Same name as our note | 0.9 |
| Gin | example smell | Gin (note) | Same name as our note | 0.9 |
| Hinoki | example smell | Hinoki Wood (note) | Same as an alias of our note | 0.8 |
| Juniper Berries | example smell | Juniper (note) | Same as an alias of our note | 0.8 |

#### Woody / Roasted

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Roasted | subfamily | Animalic (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (1 of 2) | 0.5 |
| Coffee | example smell | Coffee (note) | Same name as our note | 0.9 |

#### Woody / Smoldering

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Smoldering | subfamily | Smoky (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (2 of 7) | 0.2857 |
| Amber Xtreme | example smell | Amber Xtreme (note) | Same name as our note | 0.9 |
| Ash | example smell | Ash (note) | Same name as our note | 0.9 |
| Charcoal (Soot) | example smell | Charcoal (note) | Same name as our note | 0.9 |
| Gaiacwood | example smell | Guaiac Wood (note) | Same as an alias of our note | 0.6 |
| Norlimbanol | example smell | Norlimbanol (note) | Same name as our note | 0.9 |

#### Woody / Spicy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Spicy | subfamily | Warm Spice (facet) | Fitted: where most of the notes Osmo files here fall in our scheme (6 of 10) | 0.6 |
| Bay | example smell | Bay Leaf (note) | Same as an alias of our note | 0.8 |
| Cinnamon (Ceylon/Sri Lanka) | example smell | Cinnamon (note) | Same name as our note | 0.9 |
| Clove | example smell | Clove (note) | Same name as our note | 0.9 |
| Cumin | example smell | Cumin (note) | Same name as our note | 0.9 |
| Eugenol | example smell | Eugenol (note) | Same name as our note | 0.9 |
| Olive (Black) | example smell | Olive (note) | Same name as our note | 0.9 |

#### Woody / Starchy

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Chestnut (Boiled) | example smell | Chestnut (note) | Same name as our note | 0.9 |
| Chickpea | example smell | Chickpeas (note) | Same as an alias of our note | 0.6 |

#### Woody / Yeasty/Fermented

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Yeast | example smell | Yeast (note) | Same name as our note | 0.9 |

## Descriptors

Osmo's descriptors sit outside its family tree, so they are listed together. Only the ones whose word is the name or an alias of one of our notes are mapped.

| Osmo term | Level | Our match | How it was matched | Confidence |
|---|---|---|---|---|
| Almondy | descriptor | Almond (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Appley | descriptor | Apple (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Apricotty | descriptor | Apricot (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Artichoky | descriptor | Artichoke (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Bergamotty | descriptor | Bergamot (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Bready | descriptor | Bread (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Buttery | descriptor | Butter (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Cheesy | descriptor | Cheese (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Chocolaty | descriptor | Chocolate (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Civetty | descriptor | Civet (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Clovy | descriptor | Clove (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Coconutty | descriptor | Coconut (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Creamy | descriptor | Cream (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Cucumbery | descriptor | Cucumber (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Cuminic | descriptor | Cumin (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Doughy | descriptor | Dough (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Dried Fruity | descriptor | Dried Fruits (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Eggy | descriptor | Egg (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Fougery | descriptor | Fougère Accord (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Frankincensy | descriptor | Frankincense (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Gingery | descriptor | Ginger (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Grapy | descriptor | Grape (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Hyacinthy | descriptor | Hyacinth (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Immortellic | descriptor | Immortelle (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Inky | descriptor | Ink (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Jammy | descriptor | Jam (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Jasminy | descriptor | Jasmine (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Labdanumy | descriptor | Labdanum (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Lemongrassy | descriptor | Lemongrass (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Lemony | descriptor | Lemon (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Limey | descriptor | Lime (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Lipsticky | descriptor | Lipstick (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Malty | descriptor | Malt (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Mandariny | descriptor | Mandarin (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Maply | descriptor | Maple (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Meaty | descriptor | Meat (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Melony | descriptor | Melon (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Milky | descriptor | Milk (note) | Same as an alias of our note | 0.6 |
| Mossy | descriptor | Mossy Notes (note) | Same as an alias of our note | 0.6 |
| Mushroomy | descriptor | Mushroom (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Nutmeggy | descriptor | Nutmeg (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Oaky | descriptor | Oak (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Orange-Blossomy | descriptor | Orange Blossom (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Orangey | descriptor | Orange (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Orrisy | descriptor | Iris (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Ozonic | descriptor | Ozonic Notes (note) | Same name as our note | 0.9 |
| Papery | descriptor | Paper (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Peanutty | descriptor | Peanut (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Peary | descriptor | Pear (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Peppery | descriptor | Peppery Notes (note) | Same as an alias of our note | 0.6 |
| Pineappley | descriptor | Pineapple (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Piney | descriptor | Pine (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Plummy | descriptor | Plum (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Popcorny | descriptor | Popcorn (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Resinous | descriptor | Resins (note) | Same as an alias of our note | 0.6 |
| Rhubarby | descriptor | Rhubarb (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Ricey | descriptor | Rice (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Saffrony | descriptor | Saffron (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Salty | descriptor | Salt (note) | Same as an alias of our note | 0.6 |
| Shisoic | descriptor | Shiso (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Smoky | descriptor | Smoke (note) | Same as an alias of our note | 0.8 |
| Soapy | descriptor | Soap (note) | Same as an alias of our note | 0.6 |
| Sweaty | descriptor | Sweat (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Thymey | descriptor | Thyme (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Tuberosy | descriptor | Tuberose (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Turpentiny | descriptor | Turpentine (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Vanillic | descriptor | Vanilla (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Violet Leaf | descriptor | Violet Leaf (note) | Same name as our note | 0.9 |
| Violetty | descriptor | Violet (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Waxy | descriptor | Wax (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Winey | descriptor | Boozy Notes (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |
| Yuzuy | descriptor | Yuzu (note) | Same as our note once an adjective ending is taken off (Lemony to Lemon) | 0.6 |

## Osmo terms we do not match

No mapping means no labelled example of ours fell there, or no word of Osmo's is the name or an alias of one of our notes. It does not mean either side is wrong.

**Grand families:** none, every grand family has a fitted match

**Subfamilies with no example of ours (18 of 63):** Animalic Others, Cassis, Citrus Others, Cucumbery/Violet Leaf, Floral Others, Fruity Others, Grassy, Green Others, Green Pineappley, Herbal Others, Industrial/Mechanical Others, Mimosic, Mineral Others, Ozonic/Electric, Sandalwoody, Skin-like, Soulful Others, Woody Others

**Descriptors that are not the name or alias of a note (66 of 138):** Acidic/Sour, Alliaceous, Ambery Sweet, Baby-like, Baked Pastry-like, Banana-like, Basilic/Oreganic, Bittery, Bland/Dull, Butterscotch/Caramellic, Butyric, Camphoraceous, Carnation/Lily-like, Celeric, Cherry-like, Chlorinated/Swimming Pool, Chypriesque, Cinnamic, Coffee-like, Cranberric, Curry-like, Electric, Figgy/Tomato Leaf, Fishy/Sea Creatures, Foliaged, Fuel-like, Gassy, Green Pea/Green Beany, Green Spinachy, Hammy, Hay/Tobacco-like, Honey-like, Horsey, Incense Stick-like, Kashmiry/Wooly, Mango-like, Medicinal, Methylic, Mukhalaty, Musty, Overripe, Patchouliesque, Peonic, Perfumey, Plastery/Dusty, Pyrazinic, Raspberric, Rooty, Rotten, Rubbery/Olivy, Seediesque, Sesame-like, Slimy, Sooty, Strawberric, Sugary Brown, Sugary White, Tarmacky, Tea-like, Thujony, Toasted, Tomato Pulpy, Tutti Fruity, Ureal, Walnutty/Hazelnutty, Weedy

**Example smells that are not one of our notes (112), by Osmo grand family:**

- Animalic: Ammonia, Cashmeran Wool, Cat Urine, Deer Musc, Dog (Wet), Fecal, Game, Horsey, Manure, Onion, Tonalid, Urine
- Citrus: Mandarin Tangerin
- Floral: Chanel No5, Cosmetic, Cyclamen Aldehyde, Iris Blossom, Lily of the Valley=Muguet, OSMO 4467, OSMO 780, Salicylates, Waterlilies
- Fruity: Carrot Puree, Eggplant, Fermented, OSMO 391B, Pizza Sauce, Pommegranate, Red Bull, Sauvignon Blanc, Squash, Tomato Juice
- Green: Cabbage, Fir Tree (Coniferous), Garden, Green Pea/Bean, Hexenyl Acetate cis-3, Horseradish, Leaf (Violet), Pond, Turnip (Cooked), Vegetable, Weed
- Herbal: Armoise/Artemisia/Wormwood, Chamomille (Blue), Chives, Cleaning Products, Curry Masala, Leek, Methyl Salicylate (Methylic), Mustard, Scallions, Tiger Balm, Turpentine/Terpenes
- Industrial: Bleach (Chlorine), Cold Wax, Diesel, Floor Cleaner, Ketones, Mercaptans, Paint Thinner, Terpentine/Terpenes, Tert-Butyl Mercaptan (TBM)
- Mineral: Anis Seeds, Beef (Raw), Clean Soap, Fish, Fresh Air, Frog, Low Tide, Nitriles, Pharmacy (EU), Pond Snail, Red Meat (Raw), Seabreeze, Shrimp
- Soulful: Chicken Soup, Fat, Ham (Cooked), Pasta, Quinoa, Yarn
- Sweet/Balsamic: Almond Milk, Bakery, Butterscotch/Caramel, Heliotrop Flower, Macademia, Maple Syrup Glaze, OSMO 216, Tobacco Box, Tonalid/Galaxolide
- Woody: Barbeque, Bark Moss, Cardboard, Chypriesque (Chypre), Damp, Fennugreek, Fireplace, Incense Sticks, Lentil, Mold, Mukhalat, OSMO 728, Patchouli, Roasted Peanuts, Sewage, Shamama, Smoked, Smoked Fish, Sunflower Seeds, Tarmac/Asphalt, Toasted

The same list, with Osmo's subfamily labels, is in `unresolved-terms.csv`. Osmo's taxonomy is deliberately wider than perfumery, so many of these are not notes we should hold.
