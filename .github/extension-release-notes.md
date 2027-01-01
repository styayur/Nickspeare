# Nickspeare Browser Extension v0.1.0-alpha.3

This Chromium and Edge pre-release fixes **Coronation 1413**. With numbers enabled, choose that inscription and forge names again. Existing date preferences still work. The popup now shows the release name, and **Data rights** opens the attribution file inside the package.

## Install

1. Download `nickspeare-extension-chromium-v0.1.0-alpha.3.zip` and `SHA256SUMS`. Compare the ZIP’s SHA-256 with its entry before extracting it. Stop if they differ.
2. Open `chrome://extensions` or `edge://extensions`. Enable **Developer mode**.
3. Choose **Load unpacked** and select the folder containing `manifest.json`. Its numeric version is `0.1.2`.

## Local generation and page access

You can generate and copy names offline. Filters may leave fewer than four results. Nickspeare does not check username availability or submit forms. With **Use on page**, choose a field explicitly. Check the label before replacing existing text. A site can read the name immediately, and a copied name may remain on your clipboard.

Permissions are unchanged. `storage` saves preferences locally. The toolbar action grants temporary `activeTab` access and `scripting` runs the field chooser on demand. There are no permanent host permissions. Fields inside iframes and closed shadow roots remain outside the chooser. See the [privacy policy](https://styayur.github.io/Nickspeare/privacy-policy.html).

## Verification

- Chromium {{CHROMIUM_VERSION}} and Microsoft Edge {{EDGE_VERSION}} ran the extension suite. The [acceptance report](https://github.com/styayur/Nickspeare/releases/download/extension-v0.1.0-alpha.3/extension-acceptance.json) gives the individual results.
- Branded Chrome blocks automated command-line loading of unpacked extensions. It was not tested by that method. Firefox and store distribution remain outside this pre-release.
- Acceptance status **{{ACCEPTANCE_STATUS}}**. The project’s own score was **{{QUALITY_SCORE}} / 100**.
- [Source commit](https://github.com/styayur/Nickspeare/tree/{{COMMIT}})
- ZIP SHA-256 `{{ZIP_SHA256}}`

## Rights

Code is **AGPL-3.0-or-later**. The Folger-derived atlas retains **CC BY-NC 3.0** attribution and noncommercial restrictions. See `licenses/LICENSE`, `licenses/DATA_SOURCES.md` and `licenses/SECURITY.md` in the ZIP.

## 中文摘要

本次预发布修复了选择 **Coronation 1413** 后无法生成名字的问题。允许使用数字，选择该日期，再点击 **Forge names**。原有日期偏好会保留。弹窗显示的版本号已更正，**Data rights** 也能打开包内的来源与授权说明。

解压前请用 `SHA256SUMS` 核对压缩包。打开 Chromium 或 Edge 的扩展管理页，启用开发者模式，加载含 `manifest.json` 的目录。清单版本号为 0.1.2。浏览器验收结果见 `extension-acceptance.json`。此版本不通过扩展商店发布。

权限保持不变。生成与复制均可离线完成。网站在名字填入时就能读取它，剪贴板也可能保留副本。代码采用 AGPL-3.0-or-later，Folger 衍生语料仍须遵守 CC BY-NC 3.0 的署名和非商业使用条件。
