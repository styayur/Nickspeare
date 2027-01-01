# Nickspeare

从莎士比亚剧中的词语拼出一个昵称。遇到索引收录的词，点开来源就能查看人物和台词出处。你可以在网页上试写，也可以用浏览器扩展离线生成。

[English](README.md) · [在线演示](https://styayur.github.io/Nickspeare/) · [Python v1.0.0](https://github.com/styayur/Nickspeare/releases/tag/v1.0.0) · [浏览器扩展下载](https://github.com/styayur/Nickspeare/releases)

**实验阶段。** Python 包和浏览器版已有自动化测试，尚未完成独立用户的长期试用验证。Python 源码版本为 1.1.0，最新正式版为 v1.0.0。浏览器扩展单独发布，当前源码对应 0.1.0-alpha.3，清单版本号为 0.1.2。

![实际运行的浏览器创作界面：生成昵称、生成设置和语料覆盖范围](docs/screenshot.png)

## 功能

- 用莎士比亚文本中的词汇材料生成新昵称，查看人物关联、原文位置、构词选择和历史日期解释。
- 证据索引涵盖《亨利四世（上）》《亨利四世（下）》和《亨利五世》的 195 个词，保留来源哈希与 XML 标识。
- 比较排序后的融合词和字符 Markov 候选；带种子的记录可在同一引擎与版本内复现。
- 网页创作界面在本地生成，不需要生成 API 或密钥，可检查四步构词过程、选择候选、分享重放设置并导出 JSON。
- Manifest V3 扩展在本机生成用户名。每次可选择生成 4–6 个，筛选条件严格时可能更少。弹窗会记住长度和字符偏好。你可以复制名字，也可以选定当前网页上的输入框再填入。
- 扩展会排除识别出的密码、邮箱、一次性验证码和支付字段。替换已有文字需要确认。扩展不会自动提交表单，也不申请永久站点权限。

证据支持词汇材料的来源，不证明新昵称曾出现在原文中。评分与编辑选择见[方法说明](docs/METHODOLOGY.md)。

## 安装 / 快速开始

### 网页创作界面

打开[在线演示](https://styayur.github.io/Nickspeare/)，点击 **FORGE NAME**；复制昵称或导出记录前，可查看来源与构词步骤。要本地运行：

```sh
git clone https://github.com/styayur/Nickspeare.git
cd Nickspeare
python -m http.server 8765 --bind 127.0.0.1 --directory docs
```

打开 `http://127.0.0.1:8765`。Python 只提供文件服务，昵称生成发生在浏览器内。仓库已包含证据索引，日常生成无需下载完整语料。

网页只在内存中保留当前结果。导出的 JSON 供查阅，无法作为项目重新导入。重放链接会在网址中显示规则、样式、后缀、种子、倾向值和所选候选编号。分享前请核对这些内容。重放依赖浏览器引擎与版本。

### 浏览器扩展（Chromium 与 Edge）

在[发行列表](https://github.com/styayur/Nickspeare/releases)中选择最新发布的 **Browser Extension** 预发布版，下载该版本的 `nickspeare-extension-chromium-v<版本号>.zip` 和 `SHA256SUMS`。解压前请核对同名压缩包的 SHA-256 摘要，若不一致请停止安装。文件夹根目录应直接包含 `manifest.json`。

1. 在 Chrome/Chromium 打开 `chrome://extensions`，或在 Microsoft Edge 打开 `edge://extensions`。
2. 启用**开发者模式**。
3. 点击**加载已解压的扩展程序**，选择解压后的文件夹。
4. 打开工具栏中的 Nickspeare 弹窗，生成名字后可复制候选，或点击 **Use on page** 明确选择要填入的字段。

即使当前页面没有用户名字段，也可正常生成和复制；普通生成与复制无需网络。扩展只申请 `activeTab`、`scripting` 和 `storage`：页面访问发生在用户点击扩展之后，生成使用内置数据，偏好保存在 `chrome.storage.local`。选择 **Use on page** 后，扩展会读取字段标签，判断输入框是否为空。即使没有提交表单，网站也能立即读取填入的名字。详见[扩展说明](docs/EXTENSION.md)与[浏览器扩展隐私政策](https://styayur.github.io/Nickspeare/privacy-policy.html)。

已发布的 alpha.2 压缩包中，选择 **Coronation 1413** 可能无法生成名字，**Data rights** 链接也指向了错误的目录。请改选其他日期，并在解压目录中打开 `licenses/DATA_SOURCES.md`。alpha.3 源码已修复这两处问题，并保留原有的日期偏好。

从源码构建时，请先安装 Node.js 20 及以上版本和 npm，再在仓库根目录运行以下命令。

```sh
npm ci
npm run build:extension
```

在浏览器中加载 `dist/extension`。本版本不发布 Firefox、移动浏览器或应用商店版本。

### 从源码安装 Python 包

使用 Python 3.9 及以上，没有第三方运行时依赖；建议使用虚拟环境。

```sh
git clone https://github.com/styayur/Nickspeare.git
cd Nickspeare
python -m pip install -e .
python -m nickspeare generate -n 10 --seed 42
python -m nickspeare generate -n 5 --rule rogue_to_king --year-theme agincourt --royal-affinity 0.85 --json
python -m nickspeare generate -n 5 --rule markov_coin --suffix none --seed 42
```

Python 提供 `rogue_to_king`、`quote_splice`、`archaic_coinage`、`markov_coin` 和 `markov_epithet`，浏览器提供前四种。`--suffix none` 不附加年份，`number` 添加无历史含义的装饰数字，`both` 在历史与数字后缀之间选择。

```python
from nickspeare import NicknameGenerator

engine = NicknameGenerator(seed=42, royal_affinity=0.85)
name = engine.generate_one(rule="rogue_to_king", year_theme="agincourt")
print(name.variant)
print(name.as_dict()["provenance"])
```

如需固定的 Python 发布包，请下载 [v1.0.0](https://github.com/styayur/Nickspeare/releases/tag/v1.0.0) 附带的 wheel。本说明不表示 PyPI 可用，也不表示 1.1.0 已发布。

```sh
python -m pip install ./nickspeare-1.0.0-py3-none-any.whl
```

[扩展验证](docs/EXTENSION.md#verification) · [开发指南](docs/DEVELOPMENT.md)

## 已知限制

- 昵称是新造词，不是莎士比亚原句或历史语音重建。人物分组属于编辑判断，低频词关联具有不确定性。
- Python 与浏览器的随机数生成器和变换规则不同；种子只在同一引擎与版本内复现。
- 来源索引限于三部剧作、195 个词。补充训练语料不会自动扩充已提交的证据索引。
- 浏览器扩展 v0.1 不访问 iframe 或 closed shadow root，不显示自动页内建议，也不向远程服务检查用户名是否可用。
- 扩展以 Chromium 和 Edge 为目标；Firefox 是未来兼容目标，不是 v0.1 发布目标。本预发布不包含商店提交。
- R 是可选分析工具，其探索性输出不是正式证据索引。持续性的独立用户验收尚未完成。

## 贡献

阅读 [CONTRIBUTING.md](CONTRIBUTING.md)和[开发说明](docs/DEVELOPMENT.md)。报告生成问题时，请提供引擎名称、版本、种子、规则和后缀。分享导出记录前请先移除私人信息。可复现问题提交 [Issue](https://github.com/styayur/Nickspeare/issues)，漏洞按 [SECURITY.md](SECURITY.md) 报告。新增语料证据需要审核哈希和署名。

## 许可证

代码采用 [AGPL-3.0-or-later](LICENSE)。缓存的 Folger 版本及其衍生索引保留 **CC BY-NC 3.0** 署名与非商业限制，代码许可证不重新许可这些数据。版本署名、哈希和可选语料见[来源与权利](DATA_SOURCES.md)。扩展不提供无限制商业数据或命名服务。感谢 Folger Shakespeare Library 及编辑和编码人员；Markov 方法参考也记录在该文档中。
