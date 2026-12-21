<h1 align="center">Film Stock Encyclopedia</h1>

<p align="center">
  <strong>410 film stocks. Three formats. Nine languages. One offline reference.</strong><br>
  A curated, offline-first guide to <strong>135, 120 and large-format photographic film</strong> — structured specs, real packaging photos, manufacturer positioning, six-axis analysis, shooting &amp; processing guides, cited references, and a nine-language interface.
</p>

<p align="center">
  <a href="https://zhoumengyang17.github.io/film-stock-encyclopedia/"><img src="https://img.shields.io/badge/GitHub%20Pages-open%20live-b23a1c?style=flat-square" alt="Open the live encyclopedia"></a>
  <a href="#whats-new-in-00123"><img src="https://img.shields.io/badge/version-0.0.1.23-2f5d50?style=flat-square" alt="Version 0.0.1.23"></a>
  <a href="https://github.com/the-shop/mitnc/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MITNC--1.0-red.svg" alt="License: MITNC-1.0"></a>
  <a href="#the-three-volumes"><img src="https://img.shields.io/badge/entries-410-87621f?style=flat-square" alt="410 entries"></a>
  <a href="#nine-languages"><img src="https://img.shields.io/badge/languages-9-5b4b8a?style=flat-square" alt="Nine languages"></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/offline-single--file%20HTML-201c17?style=flat-square" alt="Offline single-file HTML"></a>
  <a href="#use-as-an-ai-skill"><img src="https://img.shields.io/badge/AI%20Skill-included-1f6feb?style=flat-square" alt="AI Skill included"></a>
</p>

<p align="center">
  <a href="https://zhoumengyang17.github.io/film-stock-encyclopedia/"><strong>Open the live encyclopedia →</strong></a>
  &nbsp;·&nbsp;
  <a href="README.zh-CN.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>
</p>

<a href="https://zhoumengyang17.github.io/film-stock-encyclopedia/">
  <img src="docs/assets/homepage-preview-en.png" alt="Film Stock Encyclopedia landing page in English with the Chrome-style toolbar, language selector, three volume cards and feature overview" width="100%">
</a>

> The landing page and all three volumes are available in **nine languages**: the six working languages of the United Nations (**简体中文 · English · Français · Español · Русский · العربية**), plus **日本語**, **繁體中文（香港）** and **繁體中文（台灣）**. Markdown and TSV exports remain in Simplified Chinese. This README is available in English, [简体中文](README.zh-CN.md) and [日本語](README.ja.md).

## Contents

[The three volumes](#the-three-volumes) · [What's inside](#whats-inside) · [Screenshots](#screenshots) · [Nine languages](#nine-languages) · [Quick start](#quick-start) · [Use as an AI Skill](#use-as-an-ai-skill) · [Repository layout](#repository-layout) · [What's new in 0.0.1.23](#whats-new-in-00123) · [Coverage and data notes](#coverage-and-data-notes) · [License and disclaimer](#license-and-disclaimer)

## The three volumes

Each volume is a self-contained encyclopedia with its own offline HTML file, Markdown text edition and TSV data table. The HTML editions support nine languages; the Markdown and TSV editions are Simplified Chinese.

| Volume | Entries | Brands | References | Real packaging | Open |
| --- | ---: | ---: | ---: | ---: | --- |
| **135 / 35 mm** | 269 | 38 | 325 | 199 / 269 | [Web](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html) · [Markdown](135胶卷百科_0.0.1.23.md) · [TSV](135胶卷百科_0.0.1.23.tsv) |
| **120 / medium format** | 105 | 30 | 341 | 91 / 105 | [Web](https://zhoumengyang17.github.io/film-stock-encyclopedia/120%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html) · [Markdown](120胶卷百科_0.0.1.23.md) · [TSV](120胶卷百科_0.0.1.23.tsv) |
| **Large format / sheet** | 36 | 14 | 341 | 29 / 36 | [Web](https://zhoumengyang17.github.io/film-stock-encyclopedia/%E5%A4%A7%E7%94%BB%E5%B9%85%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html) · [Markdown](大画幅胶卷百科_0.0.1.23.md) · [TSV](大画幅胶卷百科_0.0.1.23.tsv) |
| **Total** | **410** | — | — | **319 / 410** | [Volume portal](index.html) |

## What's inside

- **Nine languages** — every page (the portal and all three volumes) switches instantly between **简体中文, 繁體中文（香港）, 繁體中文（台灣）, 日本語, English, Français, Español, Русский and العربية**. The choice follows you through internal links via `?lang=`, is remembered in `localStorage`, and Arabic switches the layout to right-to-left.
- **Real packaging photographs** — 319 entries include a verified box, canister or sheet-film package photo. Entries without a reliable photo are left intentionally empty rather than filled with rendered boxes or placeholders.
- **Structured, sourced archive** — 16–18 cited fields per entry: type, nominal ISO, process, recommended EI, grain, contrast, latitude, tone, status, origin, formats, confidence, and more.
- **Official positioning** — manufacturer product pages and datasheet excerpts with translated summaries; brand-level fallback is marked explicitly when no standalone product page exists.
- **Analysis and field guide** — six-axis scoring, exposure latitude, push/pull range, long-exposure reciprocity, a 20-section shooting and processing guide, and format-specific notes for 120 and sheet film.
- **Reference apparatus** — five general chapters, 46 glossary terms, a 12-stage film life-cycle overview, a long-exposure calculator, a brand wiki and a full bibliography.
- **Three output formats, zero dependencies** — single-file offline HTML with search, filters, nine-language switching and a light/dark responsive UI; Markdown for reading; TSV for spreadsheet and data work (66 columns for 135, 68 for 120 and large format). Vanilla HTML, CSS and JavaScript — no build step, server or network connection is required to read the encyclopedia.
- **Cross-volume search on the landing page** — the Chrome / Material-style homepage searches all 410 entries by brand, localized name, category or ISO, then jumps straight to the matching entry in the current language.

## Screenshots

All screenshots below are real captures of the **0.0.1.23** pages — no mockups or generated placeholder images.

### Nine languages

The same portal switches across 简体中文, 繁體中文（香港）, 繁體中文（台灣）, 日本語, English, Français, Español, Русский and العربية (right-to-left):

[<img src="docs/assets/homepage-nine-languages.png" alt="Film Stock Encyclopedia portal captured in nine languages: Simplified Chinese, Traditional Chinese (Hong Kong and Taiwan), Japanese, English, French, Spanish, Russian and Arabic" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/)

Each volume translates its hero, stats, filters, entries and detail dialogs. Left column: English; right column: Arabic (RTL):

[<img src="docs/assets/volumes-multilingual.png" alt="135, 120 and large-format volumes shown in English and Arabic side by side" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/)

### Search, filter and browse

[<img src="docs/assets/135-library.png" alt="135 film library in light mode with language selector, search bar, brand filter, process filters and film stock cards" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html)

### Dark mode with theme switch

[<img src="docs/assets/135-dark-mode.png" alt="135 Film Encyclopedia in dark mode showing the language selector, light / dark / auto theme switch and the main title" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html)

### Real packaging photographs on detail pages

| 135 / 35 mm<br>Kodak Portra 400 | 120 / medium format<br>Fujifilm Velvia 50 | Large-format sheet film<br>Kodak Ektar 100 |
| --- | --- | --- |
| [<img src="docs/assets/135-detail-packaging.png" alt="Kodak Portra 400 135 entry with a real box photograph, a 135 卷片 badge and a cited 18-field archive table" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html#film=136) | [<img src="docs/assets/120-detail-packaging.png" alt="Fujifilm Velvia 50 120 entry with real packaging" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/120%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html#film=30) | [<img src="docs/assets/large-format-detail-packaging.png" alt="Kodak Ektar 100 large-format entry with real packaging" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/%E5%A4%A7%E7%94%BB%E5%B9%85%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.1.23.html#film=26) |

<a id="nine-languages"></a>

## Nine languages

| Language | Code | Selector label | Layout |
| --- | --- | --- | --- |
| 简体中文 | `zh-CN` | 简体中文 | LTR |
| 繁體中文（香港） | `zh-HK` | 繁體中文（香港） | LTR |
| 繁體中文（台灣） | `zh-TW` | 繁體中文（台灣） | LTR |
| 日本語 | `ja` | 日本語 | LTR |
| English | `en` | English | LTR |
| Français | `fr` | Français | LTR |
| Español | `es` | Español | LTR |
| Русский | `ru` | Русский | LTR |
| العربية | `ar` | العربية | RTL |

- Switch from the language selector in the portal toolbar or the volume hero; the page updates in place without reloading.
- Deep-link any language with `?lang=zh-HK`, `?lang=zh-TW`, `?lang=ja`, `?lang=en`, `?lang=fr`, `?lang=es`, `?lang=ru` or `?lang=ar` (for example [`index.html?lang=ar`](https://zhoumengyang17.github.io/film-stock-encyclopedia/?lang=ar) or [`index.html?lang=ja`](https://zhoumengyang17.github.io/film-stock-encyclopedia/?lang=ja)).
- The choice is persisted under `localStorage["filmEncyLang"]`; internal links, search, filters, film cards, detail dialogs, citations, statistics, long-exposure calculator and 120 format helper all follow the selected language.
- Each non-Simplified-Chinese dictionary contains up to about 9,064 strings for 135, 5,820 for 120, 3,777 for large format and 286 for the portal, with hand-curated UI terminology, Japanese field-label overrides and Hong Kong / Taiwan wording. Film titles use canonical Latin names in non-CJK locales and Traditional Chinese titles in Hong Kong and Taiwan. Dictionaries and runtime are embedded in the single HTML file, so switching languages works fully offline.

## Quick start

### Read online

Open <https://zhoumengyang17.github.io/film-stock-encyclopedia/> and choose a volume and a language.

### Read offline

Download any volume's `.html` file and open it in a modern browser. No installation, local server or network connection is needed — including language switching.

### Download from Releases

The [Releases page](https://github.com/zhoumengyang17/film-stock-encyclopedia/releases/latest) provides packaged downloads matching this repository:

- `film-stock-encyclopedia-all.zip` — complete set (three volumes in HTML / Markdown / TSV, portal page, three-language READMEs, licenses and the skill package)
- `135-film-encyclopedia.html`, `120-film-encyclopedia.html`, `large-format-film-encyclopedia.html` — single-file offline editions of the three volumes
- `film-stock-encyclopedia-skill.zip` — importable Agent Skill package (`SKILL.md`, `references/`, `data/`, `scripts/`, and more)
- Documentation and licenses: `README.zh-CN.md`, `README.md`, `README.ja.md`, `LICENSE`, `THIRD-PARTY-NOTICES.md`
- `SHA256SUMS.txt` — SHA-256 checksums for the downloads

### Run locally

```bash
git clone https://github.com/zhoumengyang17/film-stock-encyclopedia.git
cd film-stock-encyclopedia
python -m http.server 8000
# open http://localhost:8000/?lang=en
```

Start at [`index.html`](index.html) for the three-volume portal, or open a volume directly. The portal opens with the cross-volume search bar, language selector and links to all three volumes.

## Use as an AI Skill

The same 410-entry encyclopedia is also packaged as a portable **Agent Skill** for common AI assistants that support **two-way voice conversation** (you can speak to them and hear spoken replies): **ChatGPT, Claude, Copilot, Cursor, DeepSeek, Doubao, ERNIE Bot, Gemini, Grok, iFlytek Spark, Kimi, Perplexity, Qwen, Tencent Yuanbao, Zhipu Qingyan**. The platform also needs to support Agent Skills or custom knowledge / instructions.

1. **Download** [`skill/film-stock-encyclopedia-skill.zip`](skill/film-stock-encyclopedia-skill.zip).
2. **Install or connect** using [`INSTALL.md`](skill/film-stock-encyclopedia/INSTALL.md) — import the zip where Agent Skills are supported, or paste the generic prompt and upload `references/` for knowledge-base-only assistants.
3. **Ask by voice or text** — for example: “富士100彩色负片怎么样？” / “Portra 400 和 Ultramax 400 怎么选？” / “推荐几款在产的 120 反转片” / “HP5 怎么冲？”

The skill answers with a short spoken conclusion first, then detailed parameters and practical notes, and clearly says when an entry is not in the dataset instead of guessing. The folder [`skill/film-stock-encyclopedia/`](skill/film-stock-encyclopedia/) contains `SKILL.md`, a standard-library Python query CLI (`scripts/filmstock.py`), `data/`, `references/`, platform adapters and the install guide.

## Repository layout

```text
film-stock-encyclopedia/
├── index.html                         # Volume portal / GitHub Pages landing page (nine languages)
├── 135胶卷百科_0.0.1.23.html           # 135 volume — offline HTML (nine languages)
├── 135胶卷百科_0.0.1.23.md             # 135 volume — Markdown (Simplified Chinese)
├── 135胶卷百科_0.0.1.23.tsv            # 135 volume — TSV (Simplified Chinese)
├── 120胶卷百科_0.0.1.23.html           # 120 volume — offline HTML (nine languages)
├── 120胶卷百科_0.0.1.23.md             # 120 volume — Markdown (Simplified Chinese)
├── 120胶卷百科_0.0.1.23.tsv            # 120 volume — TSV (Simplified Chinese)
├── 大画幅胶卷百科_0.0.1.23.html         # Large-format volume — offline HTML (nine languages)
├── 大画幅胶卷百科_0.0.1.23.md           # Large-format volume — Markdown (Simplified Chinese)
├── 大画幅胶卷百科_0.0.1.23.tsv          # Large-format volume — TSV (Simplified Chinese)
├── .github/                           # CI workflow, issue forms and PR template
├── tests/                             # Automated data, CLI, HTML and skill-package checks
├── scripts/                           # Maintenance scripts (rebuild the skill package zip)
├── examples/                          # Copy-paste query examples
├── docs/assets/                       # Real UI screenshots used in the READMEs
├── skill/
│   ├── film-stock-encyclopedia/       # Agent Skill: SKILL.md + scripts + data + references + adapters + INSTALL.md
│   └── film-stock-encyclopedia-skill.zip  # Ready-to-import skill package
├── README.md                          # English README (this file)
├── README.zh-CN.md                    # 简体中文 README
├── README.ja.md                       # 日本語 README
├── robots.txt                         # Disallow Anthropic crawlers on GitHub Pages
├── LICENSE / THIRD-PARTY-NOTICES.md   # MITNC-1.0 license and third-party attribution
├── CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md / CHANGELOG.md
└── .nojekyll                          # Serve files on GitHub Pages without Jekyll
```

Only the current `0.0.1.23` editions are kept in the repository. The third number marks the major line (for example `0.0.1`) and the last number is the patch version; within a major line, only the newest patch is kept.

<a id="whats-new-in-00123"></a>

## What's new in 0.0.1.23

- **License switched to MITNC-1.0** — replaced the personal-use license with the **MIT + NO CLAUDE License** (`MITNC-1.0`, SPDX `LicenseRef-MITNC-1.0`): MIT-style rights for everyone except Anthropic, PBC and its affiliates, personnel, agents, crawlers and training/evaluation pipelines, which receive no rights. The project is source-available, not OSI-approved open source.
- **License text shipped with the skill** — the Skill package now bundles `LICENSE`, the portal ships a `robots.txt` opting out the Anthropic crawlers, and the READMEs, third-party notices, contributing guide, tests and changelog were updated.
- **Patch bump** — all current-edition files move to `0.0.1.23`; earlier patch editions remain removed from the working tree under the patch-retention rule.

<a id="whats-new-in-00122"></a>

## What's new in 0.0.1.22

- **Repository audit and bug fixes** — restored the five missing 135-volume citations (`R401–R405`, cited by the two Fujicolor Industrial business-roll entries), cleaned all 346 reference URL fields, and fixed the offline skill CLI so Chinese and English scene queries such as `阴天人像`, `overcast portrait` and `portrait film` return relevant recommendations instead of empty or inverted results.
- **Publishing baseline** — added `LICENSE`, `THIRD-PARTY-NOTICES.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CHANGELOG.md`, issue/PR templates, GitHub Actions CI, automated tests, examples and `.gitignore`.
- **Only the latest patch is kept** — repository root now contains only the `0.0.1.22` editions; the previous `0.0.1.21` files were removed under the patch-retention rule and remain available in Git history.

<a id="whats-new-in-00121"></a>

## What's new in 0.0.1.21

- **Only the latest patch is kept** — at that release the repository kept just the 0.0.1.21 editions and removed older patch editions (0.0.1.18–0.0.1.20) and earlier 0.0.0 preview builds.
- **Versioning rule** — the third number is the major line (for example `0.0.1`); the last number is the patch version. Patch releases replace the current file set instead of accumulating old copies.
- **Japanese README** — [`README.ja.md`](README.ja.md) remains available alongside English and Simplified Chinese.

<a id="whats-new-in-00120"></a>

## What's new in 0.0.1.20

- **Japanese README** — GitHub's repository page now offers a Japanese guide alongside English and Simplified Chinese: [README.ja.md](README.ja.md).
- **Patch version bump** — bumps the project version to 0.0.1.20 for this GitHub update; the nine-language site and data are unchanged from 0.0.1.19.
- **Archived history preserved (at the time)** — the 0.0.1.19 editions were later deleted from the working tree under the 0.0.1.21 patch-retention rule and remain available in Git history.

<a id="whats-new-in-00119"></a>

## What's new in 0.0.1.19

- **Patch version bump** — increments the project version to 0.0.1.19 for this GitHub update; the nine-language feature set from 0.0.1.18 is unchanged.
- **Archived history preserved (at the time)** — the 0.0.1.18 editions were later deleted from the working tree under the 0.0.1.21 patch-retention rule and remain available in Git history.

<a id="whats-new-in-00118"></a>

## What's new in 0.0.1.18

- **Major milestone: nine languages** — the landing page and all three volumes now support the six UN working languages (简体中文, English, Français, Español, Русский, العربية), plus 日本語, 繁體中文（香港） and 繁體中文（台灣）.
- **Japanese and Traditional Chinese editions** — complete Japanese dictionaries with curated field-label and UI overrides, plus Hong Kong and Taiwan Traditional Chinese dictionaries using region-appropriate wording (for example 菲林 in Hong Kong and 膠捲 in Taiwan).
- **In-page instant switching** — a nine-option language selector on the portal toolbar and every volume hero; `?lang=` deep links, `localStorage` persistence, translated internal links and automatic right-to-left layout for Arabic.
- **Full dynamic UI coverage** — search, filters, film cards, detail dialogs, citations and access dates, statistics, empty states, the long-exposure calculator, the 120 format helper and the large-format bellows helper all translate with the page. Film titles use canonical Latin names in non-CJK locales and Traditional Chinese titles in Hong Kong and Taiwan.
- **Still fully offline** — all dictionaries and the runtime are embedded in the single HTML files; no network request is made when switching languages.
- **Version 0.0.1.18** — the multilingual update is treated as a major release. It includes the 0.0.0.18 Chrome / Material-style homepage and 135 format-badge fixes, plus the 0.0.0.17 real packaging photographs and business-film additions.
- **Data editions aligned** — the 0.0.1.18 Markdown and TSV files mirror the 0.0.0.18 data in Simplified Chinese, so all links on the portal resolve to the current version.

## Coverage and data notes

- The **135** volume covers 269 traditional 135 films. It was checked against Wikipedia's *List of photographic films* and expanded with manufacturer sources and independent reviews. Disposable-camera-only stocks and instant film are outside the traditional roll-film scope.
- The **120** (105 entries) and **large-format** (36 entries) volumes follow the current volume tables. Niche repacks, regional variants and discontinued stocks change over time; sourced corrections are welcome.
- Availability, prices, packaging and production status vary by region and date. Verify with the manufacturer or dealer before buying.
- Editorial scores (`[编]`) are qualitative summaries derived from the cited sources, not laboratory measurements.
- Long-tail translations are machine-assisted and checked for leakage and key terminology; the core UI, headings, legends, statistics and dynamic prompts are hand-curated. Source citations keep their original titles where appropriate.
- Figures can change as corrections arrive; old patch editions are removed from the working tree and remain available in Git history.

## Contributing and corrections

Issues and sourced corrections are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow and [SECURITY.md](SECURITY.md) for private vulnerability reports. When reporting a data error, please include the volume, entry name, field and a source URL. For a wrong packaging photo, include the corrected image source. Please do not upload copyrighted images you do not have permission to share — link to the source instead.

## License and disclaimer

> **License status:** see [`LICENSE`](LICENSE). Original editorial text, page layout, code and skill data are released under the **MIT + NO CLAUDE License (MITNC-1.0, SPDX `LicenseRef-MITNC-1.0`)**: MIT-style permission to use, copy, modify, merge, publish, distribute, sublicense and sell the work for everyone **except Anthropic, PBC** and its affiliates, personnel, agents, crawlers, training/evaluation pipelines and internal research models, which receive no rights and are reserved all text-and-data-mining rights. This is a source-available license, not an OSI-approved open-source license. Third-party material is excluded and covered in [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md). The GitHub Pages site additionally disallows Anthropic crawlers in `robots.txt`.

Manufacturer names, datasheets, quoted text, linked pages and third-party packaging photos remain the property of their respective owners and appear for identification and commentary. If you are a rights holder and would like something removed, please open an Issue.

This project is provided “as is”, without warranty of accuracy, completeness or fitness for a particular purpose.

## Acknowledgements

Thanks to Wikipedia contributors (*List of photographic films*), manufacturer datasheets and product pages, and the reviewers, shops and archives whose public pages helped cross-check specifications and packaging photographs.