# Nickspeare

Invent a nickname from Shakespeare’s words in the browser. For words in the index, follow the source links to explore the speakers and passages. You can also try the offline-first extension.

[简体中文](README.zh-CN.md) · [Live demo](https://styayur.github.io/Nickspeare/) · [Python v1.0.0](https://github.com/styayur/Nickspeare/releases/tag/v1.0.0) · [Extension downloads](https://github.com/styayur/Nickspeare/releases)

**Stage: Experimental.** Python and browser workflows have automated checks; sustained independent user acceptance remains outstanding. Python source declares 1.1.0 while the latest published Python release is v1.0.0. The extension has a separate pre-release series. The current source targets 0.1.0-alpha.3 (manifest 0.1.2).

![Running browser composing room with a generated name, generation controls and corpus coverage](docs/screenshot.png)

## Features

- Generate invented names from Shakespearean ingredients and inspect speaker ties, source locations, formation choices and historical date explanations.
- The evidence atlas indexes 195 words from *Henry IV, Part 1*, *Henry IV, Part 2* and *Henry V*, with source hashes and XML identifiers.
- Compare ranked blends and character Markov candidates. Seeded records make runs replayable within one engine/version.
- The web composing room runs locally without a generation API or key. Inspect the four-stage formation, select alternatives, share replay settings and export JSON.
- The Manifest V3 extension lets you request 4–6 usernames in a popup. Strict filters may yield fewer. It applies length and character constraints, remembers local preferences, copies names and can fill a user-selected username field on the active page.
- Field insertion excludes password, email, OTP and payment-like fields, protects non-empty text and never submits a form. It does not request permanent host permissions.

Evidence attests the ingredients, not the invented name. The scoring and editorial choices are explained in [Methodology](docs/METHODOLOGY.md).

## Installation / Quick Start

### Web composing room

Open the [live demo](https://styayur.github.io/Nickspeare/) and choose **FORGE NAME**. Inspect the paper trail and formation steps before copying a name or exporting its record. To serve the same static UI locally:

```sh
git clone https://github.com/styayur/Nickspeare.git
cd Nickspeare
python -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Open `http://127.0.0.1:8765`. The packaged atlas is included, so a corpus download is not needed for ordinary generation.

The web app keeps current results in memory, without a saved-history store. Export JSON to keep a record; replay links expose the rule, style, suffix, seed, affinity and selected impression in their URL. They are not private backups. Exported JSON is a record, not an importable project file; replay is tied to the browser engine/version.

### Browser extension (Chromium and Edge)

Open [Releases](https://github.com/styayur/Nickspeare/releases) and choose the newest published **Browser Extension** pre-release. Download its `nickspeare-extension-chromium-v<version>.zip` and `SHA256SUMS`. Compare the ZIP’s SHA-256 digest against the matching entry before extracting it. Stop if they differ. The folder must contain `manifest.json` at its root.

1. Open `chrome://extensions` in Chrome/Chromium or `edge://extensions` in Microsoft Edge.
2. Enable **Developer mode**.
3. Choose **Load unpacked** and select the extracted folder.
4. Open the Nickspeare toolbar popup, forge names, then copy a candidate or choose **Use on page** to select a field explicitly.

The popup works without a page field and without a network connection. It requests `activeTab`, `scripting` and `storage` only: page access occurs after the toolbar action, generation runs from bundled data, and preferences stay in `chrome.storage.local`. The extension reads field labels and checks whether a field is empty when you choose **Use on page**. The site can read an inserted name immediately, even before you submit a form. See [Extension details](docs/EXTENSION.md) and the [browser extension Privacy Policy](https://styayur.github.io/Nickspeare/privacy-policy.html).

In the published alpha.2 ZIP, **Coronation 1413** can return no names and the **Data rights** link points to the wrong folder. Choose another date and open `licenses/DATA_SOURCES.md` in the extracted folder. The alpha.3 source fixes both issues and preserves your existing date preference.

To build the unpacked extension from a checkout, use Node.js 20+ and npm in the repository root.

```sh
npm ci
npm run build:extension
```

Load `dist/extension` as the unpacked extension. Android browsers, Firefox and browser stores are not distributed in this release.

### Python from source

Use Python 3.9+; there are no third-party runtime dependencies. A virtual environment is recommended.

```sh
git clone https://github.com/styayur/Nickspeare.git
cd Nickspeare
python -m pip install -e .
python -m nickspeare generate -n 10 --seed 42
python -m nickspeare generate -n 5 --rule rogue_to_king --year-theme agincourt --royal-affinity 0.85 --json
python -m nickspeare generate -n 5 --rule markov_coin --suffix none --seed 42
```

Python offers `rogue_to_king`, `quote_splice`, `archaic_coinage`, `markov_coin` and `markov_epithet`; the browser offers the first four. `--suffix none` adds no year, `number` adds a nonhistorical ornament, and `both` chooses a historical or numeric suffix. Run `python -m nickspeare generate --help` for styles and other options.

```python
from nickspeare import NicknameGenerator

engine = NicknameGenerator(seed=42, royal_affinity=0.85)
name = engine.generate_one(rule="rogue_to_king", year_theme="agincourt")
print(name.variant)
print(name.as_dict()["provenance"])
```

For a fixed published Python package, download the wheel attached to [v1.0.0](https://github.com/styayur/Nickspeare/releases/tag/v1.0.0) and install that local file. No PyPI availability or 1.1.0 release is implied.

```sh
python -m pip install ./nickspeare-1.0.0-py3-none-any.whl
```

Corpus rebuilding and optional R/RStudio analysis are covered in [Development](docs/DEVELOPMENT.md).

[Test the extension](docs/EXTENSION.md#verification) · [Development](docs/DEVELOPMENT.md)

## Known Limitations

- Generated names are neologisms, not Shakespeare quotations or historical pronunciation reconstructions. Speaker groups are editorial interpretations, and rare-word associations remain uncertain.
- Python and browser use different RNGs and transformation rules. Seeds replay within an engine/version, not across engines.
- The provenance atlas covers three plays and 195 words. Supplemental training corpora do not automatically extend the committed evidence index.
- The browser extension v0.1 does not inspect iframes or closed shadow roots, does not display automatic in-page suggestions, and does not check username availability with a remote service.
- The extension targets Chromium and Edge. Firefox is retained as a future compatibility goal, not a v0.1 release target. Store submission is not part of this pre-release.
- R is optional analysis tooling; its exploratory output is not the published evidence atlas. Sustained independent acceptance has not been audited.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [Development](docs/DEVELOPMENT.md). For generation bugs, include the engine/version, seed, rule and suffix. Remove private details before sharing an exported record. Use [Issues](https://github.com/styayur/Nickspeare/issues) for reproducible bugs and [SECURITY.md](SECURITY.md) for vulnerabilities. New corpus evidence needs reviewed hashes and attribution.

## License

Code is [AGPL-3.0-or-later](LICENSE). The cached Folger edition and its derived atlas retain **CC BY-NC 3.0** attribution and noncommercial restrictions; the code license does not relicense those data. See [Sources and rights](DATA_SOURCES.md) for edition credits, hashes and optional corpora. The extension is not offered as an unrestricted commercial dataset or naming service. Thanks to the Folger Shakespeare Library and its editors/encoders; Markov influences are recorded there.
