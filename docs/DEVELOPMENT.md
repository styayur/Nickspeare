# Development

Start with [English](../README.md) or [简体中文](../README.zh-CN.md) for installation. The Python package, browser engine and R analysis have distinct roles; their outputs are not interchangeable.

## Corpus rebuild

From the repository root:

```sh
python -m nickspeare data
python scripts/build_features.py
python scripts/build_atlas.py
```

The download command caches Tiny Shakespeare, Gutenberg and the full Folger set under `.cache/corpus/`. The two builders read only the Folger XML for `1H4`, `2H4` and `H5`. Missing XML files stop the build. The atlas builder records each file's SHA-256 digest without comparing it to the previous edition. Before committing, compare the `sources` entries with the previous atlas, investigate any changed hashes, and check both copies, cohort counts and exclusions.

The published index has 195 words across three plays. Supplemental `--corpus PATH` inputs train the word Markov model from Folger XML or line-oriented text; they do not silently extend the source-evidence index. Word Markov otherwise trains on individual quotes. Adding a play follows the [corpus extension workflow](corpus-extension.md), including source rights and acceptance rules.

## R / RStudio

R is optional for generation. In RStudio, run `source("R/setup.R")` from the repository root to install missing `xml2` and `jsonlite` packages. Then run in a terminal:

```sh
Rscript R/extract_features.R --out work/r-features
```

The R pass uses shared exclusions and speaker cohorts and the same add-half smoothed log-odds formula for characteristic words. Exploratory R output stays separate from the published atlas; the Python builder adds evidence records and source hashes. Compare results before promoting data, and update `nickspeare/data/extraction.json` when changing Python exclusions or cohorts.

## Project map

| Path | Responsibility |
|---|---|
| `nickspeare/generator.py` | Generation, suffixes and structured records |
| `nickspeare/corpus.py` | Markov engines and TEI parsing |
| `nickspeare/provenance.py` | Evidence lookup, blend ranking and date explanations |
| `nickspeare/data/provenance.json` | Packaged evidence atlas |
| `scripts/build_atlas.py` | Reproducible source-evidence build |
| `R/` | RStudio setup and feature extraction |
| `packages/core/` | Shared browser naming engine, username policy and preference migration |
| `extension/` | Manifest V3 popup, service worker, on-demand field bridge and icons |
| `scripts/build-extension.mjs` | Assemble the standalone extension runtime under `dist/extension` |
| `scripts/audit_extension.py` | Fail-closed permission, code, licence and package audit |
| `scripts/package_extension.py` | Build and verify the installable ZIP |
| `docs/` | Static UI, browser engine mirror, extension notes and shared atlas |
| `tests/` | Python, JavaScript, extension-policy and browser-fixture regression tests |

Keep code and data rights distinct: [Sources and rights](../DATA_SOURCES.md) records the Folger edition and optional inputs. Follow [Contributing](../CONTRIBUTING.md) and [Security](../SECURITY.md). Release maintainers use the [release workflow](../.github/workflows/release.yml); a source version change alone does not publish a package. The [extension workflow](../.github/workflows/extension-release.yml) checks a separate tag, ZIP and browser results.

## Browser core

The browser engine is canonical in `packages/core/engine.js`; `docs/engine.js` is a byte-identical mirror so the existing Pages server can stay rooted at `docs/`. After changing the engine, run `npm run sync:core` and `npm test`. Username policy and preference migration live beside it in `packages/core/`. The extension build copies this shared core rather than maintaining a second naming implementation.

## Browser extension

The release build is assembled with `npm ci && npm run build:extension`; the runtime is `dist/extension`, and `dist/extension-test` is a loopback-only test build that never ships. After installing the Python development dependencies and running `python -m playwright install chromium`, use `npm run test:extension` for the Chromium suite. On Windows add `python scripts/test_extension.py --browser msedge` for actual Edge coverage. Linux extension tests require a headed browser session under `xvfb-run -a`.

Every extension change must preserve the production permission set (`activeTab`, `scripting`, `storage`), the absence of permanent host permissions, the on-demand content-script injection boundary, sensitive-field exclusions, non-empty protection and no-auto-submit behavior. Run `npm run test:coverage`, `npm run audit:extension` and `npm run package:extension` before release. See [Browser extension](EXTENSION.md) for architecture and limitations.


## Testing / CI / Platform Support

[![Verify](https://github.com/styayur/Nickspeare/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/styayur/Nickspeare/actions/workflows/ci.yml)

From the repository root, use Python 3.9+ and Node.js 22 (CI; the manifest allows Node 20+):

```sh
python -m pip install -e '.[dev]'
python -m unittest discover -s tests -v
npm ci
npm test
npm run test:coverage
python -m build
```

See [browser extension checks](EXTENSION.md#verification). On Linux use a headed session under Xvfb. On Windows use `python scripts/test_extension.py --browser msedge` to test Edge.
