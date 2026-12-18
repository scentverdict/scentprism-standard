# Changelog and versions

A release is named by its version and its date. This is release 1.0.0, 2026-12-18. The [CHANGELOG](../CHANGELOG.md) lists what each release holds.

```mermaid
flowchart TD
    C{"What changed?"}
    C -->|"a field or a file is removed or renamed, or the facet order changes"| MAJ["new major version"]
    C -->|"a file, a field, or a set of rows is added"| MIN["new minor version"]
    C -->|"a value is corrected, nothing else"| PAT["new patch version"]
```

## How versions are numbered

Versions have three numbers, major, minor and patch.

| Number | Goes up when |
|---|---|
| Major | A field or file is removed or renamed, or the facet order changes. Code written for the old release may break |
| Minor | A file, a field or a set of rows is added. Code written for the old release still works |
| Patch | A value is corrected and nothing else changes |

Before 1.0.0 the Standard may still change its shape. Each release says what changed in the changelog.

## What a release holds

Each release is the whole of the files, taken at one time. `MANIFEST.json` lists the version, the date, the counts and the hash of every file. Two exports of the same state give the same bytes.

## Citing a release

Cite the version and the date, as the README shows. The key `note:rose` and the other keys are permanent: a later release may add keys, and does not reuse one.
