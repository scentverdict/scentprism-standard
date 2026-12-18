# Translations

This release includes 29,974 translation rows in [`data/translations.jsonl`](../data/translations.jsonl), described by [`schemas/translations.schema.json`](../schemas/translations.schema.json). English remains in the main data files. All translations in v1.0.0 have `status: draft`. They have not been accepted as reviewed translations, and no accuracy claim is made.

The locales are `fr`, `de`, `es`, `it`, `pt-BR`, `nl`, `pl`, `ro`, `tr`, `ar`, `hi`, `ja`, `zh-Hans` and `ko`. Use these tags as written. A translation does not change a record's permanent key, the facet order or a score.

```mermaid
flowchart TD
    EN["English record and field"] --> ROW["Translation: key, field and lang"]
    ROW --> CHECK{"Present, current and acceptable status?"}
    CHECK -->|"yes"| TEXT["Use translated text"]
    CHECK -->|"no"| FALLBACK["Use English field"]
```

## Public fields

Only fields in the public English files are translated. A row identifies one record, field and locale. Translations are separate from the aliases in the notes file.

| `kind` | Key prefix | Fields | English file |
|---|---|---|---|
| `note` | `note:` | `name` | `data/notes.jsonl` |
| `family` | `family:` | `name`, `short_label`, `summary`, `definition` | `data/families.json` |
| `facet` | `facet:` | `name`, `summary`, `definition`, `boundary` | `data/facets.json` |
| `browse_group` | `browse:` | `name` | `data/browse-groups.json` |

## Row fields

| Field | Meaning |
|---|---|
| `key` | Permanent key of the English record, for example `note:rose` |
| `kind` | `note`, `family`, `facet` or `browse_group` |
| `field` | Name of the English field being translated |
| `lang` | Locale tag |
| `text` | Translated text |
| `en_sha256` | SHA-256 fingerprint of the exact UTF-8 English source text, used to detect a changed source |
| `status` | Translation review status; every row in v1.0.0 is `draft` |
| `article`, `gender`, `plural`, `plural_form` | Grammatical metadata; null means no value is supplied |

## English fallback

Use the English field when a translation is absent, its English source has changed, or its status does not meet your review policy. The example below keeps draft translations out of display text by default. Set `allow_draft=True` only when you choose to show drafts; label them as drafts in your application. The files must come from the same release.

Run this from the top of the repository:

```python
import hashlib
import json

notes = {n["key"]: n for n in map(json.loads, open("data/notes.jsonl", encoding="utf-8"))}
translations = {(r["key"], r["field"], r["lang"]): r
                for r in map(json.loads, open("data/translations.jsonl", encoding="utf-8"))}

def display_name(key, lang, allow_draft=False):
    english = notes[key]["name"]
    row = translations.get((key, "name", lang))
    current_hash = hashlib.sha256(english.encode("utf-8")).hexdigest()
    if (row is not None and allow_draft and row["status"] == "draft"
            and row["en_sha256"] == current_hash):
        return row["text"]
    return english

print(display_name("note:rose", "fr"))  # English fallback by default
```

If you combine releases or change the English text, check `en_sha256` against the source before using a translation. Draft grammatical metadata needs the same review as the translated text.
