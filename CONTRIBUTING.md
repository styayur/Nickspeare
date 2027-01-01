# Contributing

Use Python 3.9+ and Node 20+; the generators have no runtime dependencies.

```sh
python -m pip install -e '.[dev]'
python -m unittest discover -s tests -v
npm test
python -m build
```

For browser checks, install Chromium with `python -m playwright install chromium`,
serve `docs` with `python -m http.server 8765 --bind 127.0.0.1 --directory docs`, and run
`python scripts/check_browser.py` in a second terminal.

To rebuild the evidence atlas, first fetch the corpus with `python -m nickspeare data`.
Run `python scripts/build_features.py` followed by `python scripts/build_atlas.py`.
Commit both atlas copies and review source hashes, cohort counts and evidence
changes. Do not fabricate speaker attributions or label generated words as quotes.
Check DATA_SOURCES.md before adding or redistributing a corpus.

R users can run `source('R/setup.R')` in RStudio, then
`Rscript R/extract_features.R --out work/r-features`. Keep exploratory output out
of packaged data until it has been compared with the Python build. Update
`nickspeare/data/extraction.json` when changing Python exclusions or cohorts.

For generation bugs, include the engine/version, seed, rule and suffix. Share only
a redacted example if the exported JSON contains private details.
New algorithms should include deterministic regression tests and document their
limits. Browser and Python seeds are intentionally engine-specific.

Browser-extension changes additionally require:

```sh
npm ci
npm run test:coverage
npm run test:extension
npm run audit:extension
npm run package:extension
```

Install Chromium as above. On Linux run `xvfb-run -a npm run test:extension`
in place of `npm run test:extension`. On Windows, verify actual
Edge with `python scripts/test_extension.py --browser msedge`. The production
manifest must not gain permanent host permissions, automatically injected
content scripts, remote code, telemetry or access to password/email/OTP/payment
fields without an explicit security and product decision.
