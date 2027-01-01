# Adding a play or corpus

Nickspeare accepts new source material only when provenance, rights, extraction, and publication boundaries are explicit. The current committed atlas covers three plays and 195 indexed words; it should not be described as a general Early Modern corpus.

## Stable workflow

1. Read [DATA_SOURCES.md](../DATA_SOURCES.md) and [METHODOLOGY.md](METHODOLOGY.md).
2. Document the edition, stable identifier, URL and rights in [DATA_SOURCES.md](../DATA_SOURCES.md). Verify the XML digest before use. For a new Folger play, update the play codes in `scripts/build_features.py` and the `PLAYS` mapping in `scripts/build_atlas.py`. The latter generates the source manifest.
3. Keep full source files in ignored `.cache/`; do not commit copyrighted editions unless redistribution is permitted.
4. Define exclusions and speaker cohorts before extracting features.
5. Run:

```sh
python -m nickspeare data
python scripts/build_features.py
python scripts/build_atlas.py
python -m unittest discover -s tests -v
python -m build
```

6. Review both Python and browser atlas copies, source hashes, cohort counts, evidence labels, chronology, and generated provenance.
7. Update [METHODOLOGY.md](METHODOLOGY.md), [DATA_SOURCES.md](../DATA_SOURCES.md), and the [changelog](../CHANGELOG.md) when coverage or interpretation changes.

## Acceptance rules

- The builders fail on missing XML files. They do not reject a changed edition automatically. Compare the generated `sources[].sha256` values with the previously reviewed version. Stop and review the source and rights if a digest differs.
- Source evidence must point to the actual play, speaker identity, line label/XML identifier, and source hash.
- Generated names remain labelled as new coinages.
- Supplemental corpora can train a model but do not silently extend the committed source-evidence index.
- New sources must not leak private files, inaccessible editions, or unlicensed text into releases.

Maintainers decide when a corpus expansion is large enough to warrant a release and version bump.
