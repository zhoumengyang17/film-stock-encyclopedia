<h1 align="center">胶卷百科 · Film Stock Encyclopedia</h1>

<p align="center">
  <strong>410 款胶卷。三册画幅。九种语言。一份可离线打开的参考资料。</strong><br>
  面向 <strong>135、120 与大画幅胶片</strong>的离线优先百科 — 结构化参数、真实外包装实拍、官方定位、六维专业分析、拍摄与冲洗指南、可追溯参考文献，以及九语可切换界面。
</p>

<p align="center">
  <a href="https://zhoumengyang17.github.io/film-stock-encyclopedia/"><img src="https://img.shields.io/badge/GitHub%20Pages-%E5%9C%A8%E7%BA%BF%E6%B5%8F%E8%A7%88-b23a1c?style=flat-square" alt="在线浏览胶卷百科"></a>
  <a href="#whats-new-in-00123"><img src="https://img.shields.io/badge/version-0.0.1.23-2f5d50?style=flat-square" alt="版本 0.0.1.23"></a>
  <a href="https://github.com/the-shop/mitnc/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MITNC--1.0-red.svg" alt="License: MITNC-1.0"></a>
  <a href="#%E4%B8%89%E5%86%8C%E5%86%85%E5%AE%B9"><img src="https://img.shields.io/badge/entries-410-87621f?style=flat-square" alt="410 个词条"></a>
  <a href="#nine-languages"><img src="https://img.shields.io/badge/languages-9-5b4b8a?style=flat-square" alt="九种语言"></a>
  <a href="#%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B"><img src="https://img.shields.io/badge/offline-single--file%20HTML-201c17?style=flat-square" alt="单文件离线 HTML"></a>
  <a href="#%E4%BD%9C%E4%B8%BA-ai-skill-%E4%BD%BF%E7%94%A8"><img src="https://img.shields.io/badge/AI%20Skill-included-1f6feb?style=flat-square" alt="内置 AI Skill"></a>
</p>

<p align="center">
  <a href="https://zhoumengyang17.github.io/film-stock-encyclopedia/"><strong>打开在线百科 →</strong></a>
  &nbsp;·&nbsp;
  <a href="README.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>
</p>

<a href="https://zhoumengyang17.github.io/film-stock-encyclopedia/">
  <img src="docs/assets/homepage-preview.png" alt="胶卷百科首页预览：Chrome 风格工具栏、语言切换下拉、三册百科卡片与功能特点" width="100%">
</a>

> 首页与三册百科均支持**九种语言**：联合国六大工作语言（**简体中文 · English · Français · Español · Русский · العربية**），以及 **日本語**、**繁體中文（香港）** 和 **繁體中文（台灣）**。Markdown 与 TSV 导出保持简体中文；本说明提供中文、[English](README.md) 与 [日本語](README.ja.md) 三个版本。

## 目录

[三册内容](#三册内容) · [包含什么](#包含什么) · [截图](#截图) · [九种语言](#nine-languages) · [快速开始](#快速开始) · [作为-ai-skill-使用](#作为-ai-skill-使用) · [仓库结构](#仓库结构) · [0.0.1.23 更新](#whats-new-in-00123) · [收录口径与数据说明](#收录口径与数据说明) · [许可与免责声明](#许可与免责声明)

## 三册内容

每一册都是独立完整的百科，提供单文件离线 HTML、Markdown 文本版与 TSV 数据表。HTML 版支持九种语言；Markdown 与 TSV 为简体中文版。

| 分册 | 词条 | 品牌 | 参考文献 | 真实外包装 | 入口 |
| --- | ---: | ---: | ---: | ---: | --- |
| **135 全画幅** | 269 | 38 | 325 | 199 / 269 | [在线网页](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html) · [Markdown](135胶卷百科_0.0.1.23.md) · [TSV](135胶卷百科_0.0.1.23.tsv) |
| **120 中画幅** | 105 | 30 | 341 | 91 / 105 | [在线网页](https://zhoumengyang17.github.io/film-stock-encyclopedia/120%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html) · [Markdown](120胶卷百科_0.0.1.23.md) · [TSV](120胶卷百科_0.0.1.23.tsv) |
| **大画幅页片** | 36 | 14 | 341 | 29 / 36 | [在线网页](https://zhoumengyang17.github.io/film-stock-encyclopedia/%E5%A4%A7%E7%94%BB%E5%B9%85%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html) · [Markdown](大画幅胶卷百科_0.0.1.23.md) · [TSV](大画幅胶卷百科_0.0.1.23.tsv) |
| **合计** | **410** | — | — | **319 / 410** | [三册导航页](index.html) |

## 包含什么

- **九种语言** — 首页与三册分册均可在 **简体中文、繁體中文（香港）、繁體中文（台灣）、日本語、English、Français、Español、Русский、العربية** 之间即时切换；选择会通过 `?lang=` 参数跟随站内链接，并用 `localStorage` 记住；阿拉伯语自动切换为从右到左排版。
- **真实外包装实拍** — 319 款词条配有经过核对的胶卷盒、暗盒或页片包装照片；没有可靠照片的词条保持留空，而不是用渲染盒或占位图填充。
- **结构化、可追溯的档案** — 每条 16–18 项带引用的参数（类型、标称 ISO、冲洗工艺、推荐 EI、颗粒、反差、宽容度、色调、在产状态、产地、画幅、置信度等）。
- **官方定位与官方原文** — 收录厂商产品页与数据表原文译文；没有独立官方页时，明确标注为品牌级官方定位。
- **专业分析与出片指南** — 六维评分、曝光宽容度、推拉空间、长曝光倒易律补偿、20 节拍摄与冲洗指南，以及 120 和大画幅的画幅专属说明。
- **参考资料体系** — 5 大通识专章、46 条术语百科、12 阶段胶卷生命全流程、长曝光补偿计算器、品牌百科与完整参考文献总表。
- **三种输出格式，零依赖** — 支持检索、筛选、九语切换与浅色/深色主题的单文件离线 HTML；适合阅读的 Markdown；适合表格与数据分析的 TSV（135 册 66 列，120 / 大画幅册 68 列）。纯原生 HTML、CSS 与 JavaScript，无需构建、服务器或联网即可阅读与切换语言。
- **首页全库搜索** — Chrome / Material 风格首页支持按品牌、本地化名称、类型或 ISO 搜索全部 410 款胶卷，并直达对应分册词条。

## 截图

以下截图均为 **0.0.1.23** 页面的真实截屏，没有使用样机图或生成式占位图。

### 九种语言

同一首页可在 简体中文、繁體中文（香港）、繁體中文（台灣）、日本語、English、Français、Español、Русский、العربية 之间切换（阿拉伯语为从右到左）：

[<img src="docs/assets/homepage-nine-languages.png" alt="胶卷百科首页在九种语言下的九张实拍拼图：简体中文、繁體中文（香港）、繁體中文（台灣）、日本語、English、Français、Español、Русский、العربية" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/)

三册分册也会翻译首屏、统计、筛选、词条与详情弹层。左列为英文，右列为阿拉伯语（RTL）：

[<img src="docs/assets/volumes-multilingual.png" alt="135、120 与大画幅三册分册的英文与阿拉伯语首屏对照" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/)

### 检索、筛选与浏览

[<img src="docs/assets/135-library.png" alt="135 胶卷库浅色界面：语言切换下拉、搜索框、品牌筛选、工艺筛选与胶卷卡片" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html)

### 深色模式与主题切换

[<img src="docs/assets/135-dark-mode.png" alt="135 胶卷百科深色模式：语言切换、浅色 / 深色 / 自适应主题切换与大标题" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html)

### 详情页的真实外包装实拍

| 135 全画幅<br>柯达 Portra 400 | 120 中画幅<br>富士 Velvia 50 | 大画幅页片<br>柯达 Ektar 100 |
| --- | --- | --- |
| [<img src="docs/assets/135-detail-packaging.png" alt="柯达 Portra 400 135 详情页：真实外包装照片、「135 卷片」画幅徽章，以及带引用的 18 项百科档案" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html#film=136) | [<img src="docs/assets/120-detail-packaging.png" alt="富士 Velvia 50 120 详情页与真实外包装" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/120%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html#film=30) | [<img src="docs/assets/large-format-detail-packaging.png" alt="柯达 Ektar 100 大画幅详情页与真实外包装" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/%E5%A4%A7%E7%94%BB%E5%B9%85%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html#film=26) |

<a id="nine-languages"></a>

## 九种语言

| 语言 | 代码 | 选择器显示 | 排版方向 |
| --- | --- | --- | --- |
| 简体中文 | `zh-CN` | 简体中文 | LTR |
| 繁體中文（香港） | `zh-HK` | 繁體中文（香港） | LTR |
| 繁體中文（台灣） | `zh-TW` | 繁體中文（台灣） | LTR |
| 日本語 | `ja` | 日本語 | LTR |
| English | `en` | English | LTR |
| Français | `fr` | Français | LTR |
| Español | `es` | Español | LTR |
| Русский | `ru` | Русский | LTR |
| العربية | `ar` | العربية | RTL（从右到左） |

- 在首页工具栏或分册首屏使用语言下拉即可切换，页面原地更新，无需重新加载。
- 可用 `?lang=zh-HK`、`?lang=zh-TW`、`?lang=ja`、`?lang=en`、`?lang=fr`、`?lang=es`、`?lang=ru`、`?lang=ar` 直达指定语言，例如 [`index.html?lang=ar`](https://zhoumengyang17.github.io/film-stock-encyclopedia/?lang=ar) 或 [`index.html?lang=ja`](https://zhoumengyang17.github.io/film-stock-encyclopedia/?lang=ja)。
- 语言选择保存在 `localStorage["filmEncyLang"]`；站内链接、搜索、筛选、胶卷卡片、详情弹层、参考文献、统计、长曝光计算器与 120 画幅速查器都会随语言同步切换。
- 每个非简中词典最多约包含 135 册 9,064 条、120 册 5,820 条、大画幅册 3,777 条、首页 286 条；繁体中文因与简体共享字形无需重复存储，词典规模略小。核心 UI 术语经过人工校对，日语与繁体中文另补充了高可见字段和界面文案覆盖；非中文片名使用规范拉丁名称，港澳台繁体页面保留繁体中文片名。词典与运行时全部内嵌在单文件 HTML 中，断网时也能切换语言。

## 快速开始

### 在线浏览

打开 <https://zhoumengyang17.github.io/film-stock-encyclopedia/>，选择任意一册和语言开始。

### 离线阅读

下载任意一册的 `.html` 文件，用现代浏览器直接打开即可，无需安装、启动本地服务器或联网；语言切换同样离线可用。

### 从 Releases 下载

[Releases 页面](https://github.com/zhoumengyang17/film-stock-encyclopedia/releases/latest) 提供与本仓库对应的打包下载：

- `film-stock-encyclopedia-all.zip` — 整套资料（三册 HTML / Markdown / TSV、导航页、三语 README、许可与技能包）
- `135-film-encyclopedia.html`、`120-film-encyclopedia.html`、`large-format-film-encyclopedia.html` — 三册单文件离线版
- `film-stock-encyclopedia-skill.zip` — 可直接导入的 Agent Skill 技能包（含 `SKILL.md`、`references/`、`data/`、`scripts/` 等）
- 说明与许可：`README.zh-CN.md`、`README.md`、`README.ja.md`、`LICENSE`、`THIRD-PARTY-NOTICES.md`
- `SHA256SUMS.txt` — 下载文件的 SHA-256 校验值

### 本地运行

```bash
git clone https://github.com/zhoumengyang17/film-stock-encyclopedia.git
cd film-stock-encyclopedia
python -m http.server 8000
# 然后打开 http://localhost:8000/?lang=zh-CN
```

入口页为 [`index.html`](index.html)，也可以直接打开任意一册。首页会显示跨三册搜索框、语言选择器与三个分册入口。

## 作为 AI Skill 使用

同一套 410 款胶卷资料现已封装为可移植的 **Agent Skill**，面向**支持双向语音对话**（能听懂你的语音并开口回答）的常用 AI 助手：**ChatGPT、Claude、Copilot、Cursor、DeepSeek、Doubao（豆包）、ERNIE Bot（文心一言）、Gemini、Grok、iFlytek Spark（讯飞星火）、Kimi、Perplexity、Qwen（通义千问）、Tencent Yuanbao（腾讯元宝）、Zhipu Qingyan（智谱清言）**。平台同时需要支持 Agent Skills，或支持自定义知识库 / 指令。

1. **下载** [`skill/film-stock-encyclopedia-skill.zip`](skill/film-stock-encyclopedia-skill.zip)。
2. **按 [`INSTALL.md`](skill/film-stock-encyclopedia/INSTALL.md) 安装或接入** — 支持 Agent Skills 的平台直接导入 zip；仅支持知识库的平台粘贴通用提示词并上传 `references/`。
3. **直接用语音或文字提问** — 例如：①「富士100彩色负片怎么样？」②「Portra 400 和 Ultramax 400 怎么选？」③「推荐几款在产的 120 反转片」④「HP5 怎么冲？」

技能会先用一两句口语给结论，再给详细参数与实拍建议；资料未收录的型号会明确说明，不会编造。技能文件夹 [`skill/film-stock-encyclopedia/`](skill/film-stock-encyclopedia/) 内含 `SKILL.md`、仅用标准库的离线 Python 查询脚本（`scripts/filmstock.py`）、`data/`、`references/`、各平台适配提示词与安装说明。

## 仓库结构

```text
film-stock-encyclopedia/
├── index.html                         # 三册导航页 / GitHub Pages 首页（九语）
├── 135胶卷百科_0.0.1.23.html           # 135 册 — 离线 HTML（九语）
├── 135胶卷百科_0.0.1.23.md             # 135 册 — Markdown（简体中文）
├── 135胶卷百科_0.0.1.23.tsv            # 135 册 — TSV（简体中文）
├── 120胶卷百科_0.0.1.23.html           # 120 册 — 离线 HTML（九语）
├── 120胶卷百科_0.0.1.23.md             # 120 册 — Markdown（简体中文）
├── 120胶卷百科_0.0.1.23.tsv            # 120 册 — TSV（简体中文）
├── 大画幅胶卷百科_0.0.1.23.html         # 大画幅册 — 离线 HTML（九语）
├── 大画幅胶卷百科_0.0.1.23.md           # 大画幅册 — Markdown（简体中文）
├── 大画幅胶卷百科_0.0.1.23.tsv          # 大画幅册 — TSV（简体中文）
├── .github/                           # CI 工作流、Issue 表单与 PR 模板
├── tests/                             # 数据一致性、CLI、HTML 与 Skill 包自动测试
├── scripts/                           # 维护脚本（重建 Skill 压缩包）
├── examples/                          # 常用查询示例
├── docs/assets/                       # README 使用的真实界面截图
├── skill/
│   ├── film-stock-encyclopedia/       # Agent Skill：SKILL.md + 脚本 + 数据 + 参考文档 + 平台适配 + 安装说明
│   └── film-stock-encyclopedia-skill.zip  # 可直接导入的技能压缩包
├── README.md                          # English README
├── README.zh-CN.md                    # 简体中文 README（本文件）
├── README.ja.md                       # 日本語 README
├── robots.txt                         # 在 GitHub Pages 上禁止 Anthropic 爬虫
├── LICENSE / THIRD-PARTY-NOTICES.md   # MITNC-1.0 许可证与第三方素材归属
├── CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md / CHANGELOG.md
└── .nojekyll                          # GitHub Pages 原样发布文件
```

仓库中只保留当前 `0.0.1.23` 三册文件。版本号第三位为阶段大版本（例如 `0.0.1`），最后一位为小版本；同系列小版本只保留最新一份，不再保留旧小版本。

<a id="whats-new-in-00123"></a>

## 0.0.1.23 更新

- **许可证切换为 MITNC-1.0** — 将个人使用许可替换为 **MIT + NO CLAUDE License**（`MITNC-1.0`，SPDX：`LicenseRef-MITNC-1.0`）：除 Anthropic, PBC 及其关联公司、代表其行事的员工/外包/代理，以及其爬虫、训练/评测流水线与内部研究模型外，任何个人和实体均获得 MIT 风格的复制、修改、合并、发布、分发、再许可与销售权利；Anthropic 及其关联方不获得任何授权。本许可证属于源码可用（source-available），并非 OSI 批准的开源许可证。
- **许可证文本随 Skill 分发** — Skill 压缩包内已打包 `LICENSE`，在线门户新增对 Anthropic 系列爬虫的 `robots.txt` 退出声明，并同步更新三份 README、第三方素材说明、贡献指南、测试与 CHANGELOG。
- **版本号递增** — 当前版文件统一升至 `0.0.1.23`；按小版本保留规则，工作树中仍只保留最新小版本。

<a id="whats-new-in-00122"></a>

## 0.0.1.22 更新

- **全仓库审计与 Bug 修复** — 补齐 135 册两款富士业务卷词条引用的 5 条缺失文献（`R401–R405`），清理全部 346 条文献的 URL 字段，并修复离线 Skill 脚本，使“阴天人像”“overcast portrait”“portrait film”等中英文场景提问能返回相关推荐，不再出现空结果或被“慎用场景”反向加分的问题。
- **发布规范骨架** — 新增 `LICENSE`、`THIRD-PARTY-NOTICES.md`、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`、`CHANGELOG.md`、Issue / PR 模板、GitHub Actions CI、自动化测试、示例与 `.gitignore`。
- **只保留最新小版本** — 仓库根目录现仅保留 `0.0.1.22` 三册文件；旧 `0.0.1.21` 文件已按小版本规则删除，可在 Git 历史中回溯。

<a id="whats-new-in-00121"></a>

## 0.0.1.21 更新

- **只保留最新小版本** — 该版本起仓库只保留 0.0.1.21 当前文件，删除了更早的 0.0.1.18–0.0.1.20 及 0.0.0 预览版。
- **版本规则** — 第三位是阶段大版本（例如 `0.0.1`），最后一位是小版本；小版本更新时只保留最新一份，不再累积旧文件。
- **日文 README** — [`README.ja.md`](README.ja.md) 继续与英文、简体中文版本并列提供。

<a id="whats-new-in-00120"></a>

## 0.0.1.20 更新

- **新增日文 README** — GitHub 仓库页面现在除英文和简体中文外，也提供日文说明：[README.ja.md](README.ja.md)。
- **版本号递增** — 本次 GitHub 更新将项目版本递增到 0.0.1.20；站点九语功能与数据与 0.0.1.19 保持一致。
- **历史版本保留（当时）** — 0.0.1.19 的三册文件当时放入归档；后按 0.0.1.21 起的小版本保留规则清理，仅可在 Git 历史中查阅。

<a id="whats-new-in-00119"></a>

## 0.0.1.19 更新

- **版本号递增** — 本次 GitHub 更新将项目版本递增到 0.0.1.19；0.0.1.18 的九语功能与数据保持不变。
- **历史版本保留（当时）** — 0.0.1.18 的三册文件当时保留用于回溯；后按 0.0.1.21 起的小版本保留规则清理，仅可在 Git 历史中查阅。

<a id="whats-new-in-00118"></a>

## 0.0.1.18 更新

- **大版本里程碑：九种语言** — 首页与三册分册全部支持联合国六大工作语言（简体中文、English、Français、Español、Русский、العربية），并新增 **日本語**、**繁體中文（香港）** 与 **繁體中文（台灣）**。
- **日语与繁体中文专版** — 日语词典补齐高可见字段与界面文案人工覆盖；港澳台繁体中文分别按香港 / 台湾用词生成（如香港「菲林」、台湾「膠捲」），并修正繁简转换中的个别词组问题。
- **页面内即时切换** — 首页工具栏与分册首屏加入九语语言选择器；支持 `?lang=` 直达链接、`localStorage` 记忆、站内链接自动携带语言参数，以及阿拉伯语 RTL 从右到左布局。
- **动态界面全覆盖** — 搜索、筛选、胶卷卡片、详情弹层、引用文献与访问日期、统计条、空状态、长曝光计算器、120 画幅速查器与大画幅皮腔补偿计算器均随语言同步翻译；非中文片名使用规范拉丁名称，港澳台繁体页面保留繁体片名。
- **仍然完全离线** — 全部词典与运行时内嵌于单文件 HTML，切换语言不发起任何网络请求。
- **版本号 0.0.1.18** — 语言更新按大版本发布；同时包含 0.0.0.18 的 Chrome / Material 风格首页与 135 画幅徽章修复，以及 0.0.0.17 的真实外包装实拍与业务卷补录。
- **数据版同步** — 0.0.1.18 的 Markdown 与 TSV 对应 0.0.0.18 的简体中文数据，保证首页所有版本链接均可访问。

## 收录口径与数据说明

- **135 册**收录 269 款传统 135 胶卷，以 Wikipedia《List of photographic films》为总底册并逐项核对，同时补充厂商官方资料与独立评测；一次性相机专用胶卷与即时成像不在传统胶卷口径内。
- **120 册**（105 款）与**大画幅册**（36 款）以当前版本词条表为准。小众分装卷、区域版本与停产型号会随时间变化，欢迎提供来源纠错。
- 在产状态、价格、包装与地区版本随时间和地区变化，购买前请以厂商或经销商最新信息为准。
- 编者综合分（`[编]`）是根据所引文献归纳的定性评分，不是实验室实测数据。
- 长尾译文为机器辅助完成并经过占位符泄漏与关键术语检查；核心 UI、标题、图例、统计与动态提示经过人工校对。原始引文在适当处保留原文标题。
- 数据会随纠错更新；旧小版本不保留在工作树中，历史版本可在 Git 提交历史中回溯。

## 参与纠错

欢迎提交 Issue 或 Pull Request 指正；详细流程见 [CONTRIBUTING.md](CONTRIBUTING.md)，安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。报告数据错误时，请注明分册、词条名、字段与来源 URL；包装照片有误时，请附上正确的图片来源。请勿上传没有授权分享的受版权保护图片，可以改为提供原图链接。

## 许可与免责声明

> **许可状态：** 根目录 [`LICENSE`](LICENSE) 采用 **MIT + NO CLAUDE License（MITNC-1.0，SPDX：`LicenseRef-MITNC-1.0`）**。除 Anthropic, PBC 及其关联公司、代表其行事的员工/外包/代理，以及其爬虫、训练/评测流水线与内部研究模型外，任何个人和实体均可按 MIT 风格条款使用、复制、修改、合并、发布、分发、再许可或出售本项目原创内容；Anthropic 及其关联方不获得任何授权，并保留对其的全部文本与数据挖掘等权利。该许可证属于源码可用（source-available），并非 OSI 批准的开源许可证。第三方素材不在本许可范围内，归属与移除方式见 [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md)。在线站点已在 `robots.txt` 中禁止 Anthropic 系列爬虫。

厂商名称、数据表、引文、外链页面及第三方包装照片版权归各自权利人所有，在此用于识别与说明；如权利人希望移除相关内容，请通过 Issue 联系。

本项目按“现状”提供，不对准确性、完整性或特定用途适用性作任何担保。

## 致谢

感谢 Wikipedia 贡献者（《List of photographic films》）、各厂商数据表与产品页，以及提供参数与外包装照片线索的评测者、冲扫店与档案站点。