<a href="https://zhoumengyang17.github.io/film-stock-encyclopedia/">
  <img src="docs/assets/homepage-preview.png" alt="Film Stock Encyclopedia — Chrome-style landing page with hero, three volume cards and feature overview" width="100%">
</a>

# Film Stock Encyclopedia

**English** | [简体中文](README.zh-CN.md)

[![Live site](https://img.shields.io/badge/GitHub%20Pages-live-b23a1c?style=flat-square)](https://zhoumengyang17.github.io/film-stock-encyclopedia/)
[![Version](https://img.shields.io/badge/version-0.0.0.18-2f5d50?style=flat-square)](#whats-new-in-00018)
[![Entries](https://img.shields.io/badge/entries-410-87621f?style=flat-square)](#the-three-volumes)
[![Offline](https://img.shields.io/badge/offline-single--file%20HTML-201c17?style=flat-square)](#quick-start)

A curated, offline-first reference for **135, 120 and large-format photographic film** — **410 film stocks** with structured parameter tables, real packaging photographs, manufacturer positioning, six-axis analysis, shooting and processing guides, and cited references.

**Browse online:** <https://zhoumengyang17.github.io/film-stock-encyclopedia/>

> The encyclopedia entries and interface are written in Simplified Chinese. This README is available in English and [简体中文](README.zh-CN.md).

## The three volumes

Each volume is a self-contained encyclopedia with its own offline HTML file, Markdown text edition and TSV data table.

| Volume | Entries | Brands | References | Real packaging | Open |
| --- | ---: | ---: | ---: | ---: | --- |
| **135 / 35 mm** | 269 | 38 | 325 | 199 / 269 | [Web](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html) · [Markdown](135胶卷百科_0.0.0.18.md) · [TSV](135胶卷百科_0.0.0.18.tsv) |
| **120 / medium format** | 105 | 30 | 341 | 91 / 105 | [Web](https://zhoumengyang17.github.io/film-stock-encyclopedia/120%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html) · [Markdown](120胶卷百科_0.0.0.18.md) · [TSV](120胶卷百科_0.0.0.18.tsv) |
| **Large format / sheet** | 36 | 14 | 341 | 29 / 36 | [Web](https://zhoumengyang17.github.io/film-stock-encyclopedia/%E5%A4%A7%E7%94%BB%E5%B9%85%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html) · [Markdown](大画幅胶卷百科_0.0.0.18.md) · [TSV](大画幅胶卷百科_0.0.0.18.tsv) |
| **Total** | **410** | — | — | **319 / 410** | [Volume portal](index.html) |

## What's inside

- **Real packaging photographs** — 319 entries include a verified box, canister or sheet-film package photo. Entries without a reliable photo are left intentionally empty rather than filled with rendered boxes.
- **Structured archive** — 16–18 cited fields per entry (type, nominal ISO, process, recommended EI, grain, contrast, latitude, tone, status, origin, formats, confidence, etc.).
- **Official positioning** — manufacturer product pages and datasheet excerpts with Chinese translations; brand-level fallback is marked explicitly when no standalone product page exists.
- **Analysis and field guide** — six-axis scoring, exposure latitude, push/pull range, long-exposure reciprocity, a 20-section shooting and processing guide, and format-specific notes for 120 and sheet film.
- **Reference apparatus** — five general chapters, 46 glossary terms, a 12-stage film life-cycle overview, a long-exposure calculator, brand wiki and full bibliography.
- **Three output formats** — offline single-file HTML with search, filters and light/dark responsive UI; Markdown for reading; TSV for spreadsheet and data work (66 columns for 135, 68 for 120 and large format).
- **Zero dependencies** — vanilla HTML, CSS and JavaScript. No build step, server or network connection is required to read the encyclopedia.
- **Cross-volume search on the landing page** — the Chrome / Material-style homepage searches all 410 entries by brand, Chinese or English name, category or ISO, then jumps straight to the matching entry.

## Screenshots

All screenshots below are real captures of the 0.0.0.18 pages — no mockups or generated placeholder images.

### Search, filter and browse

[<img src="docs/assets/135-library.png" alt="135 film library in light mode with search bar, brand filter, process filters and film stock cards" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html)

### Dark mode with theme switch

[<img src="docs/assets/135-dark-mode.png" alt="135 Film Encyclopedia in dark mode showing the light / dark / auto theme switch and the main title" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html)

### Real packaging photographs on detail pages

| 135 / 35 mm<br>Kodak Portra 400 | 120 / medium format<br>Fujifilm Velvia 50 | Large-format sheet film<br>Kodak Ektar 100 |
| --- | --- | --- |
| [<img src="docs/assets/135-detail-packaging.png" alt="Kodak Portra 400 135 entry with a real box photograph, a 135 卷片 badge and a cited 18-field archive table" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/135%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html#film=136) | [<img src="docs/assets/120-detail-packaging.png" alt="Fujifilm Velvia 50 120 entry with real packaging" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/120%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html#film=30) | [<img src="docs/assets/large-format-detail-packaging.png" alt="Kodak Ektar 100 large-format entry with real packaging" width="100%">](https://zhoumengyang17.github.io/film-stock-encyclopedia/%E5%A4%A7%E7%94%BB%E5%B9%85%E8%83%B6%E5%8D%B7%E7%99%BE%E7%A7%91_0.0.0.18.html#film=26) |

## Quick start

```bash
git clone https://github.com/zhoumengyang17/film-stock-encyclopedia.git
cd film-stock-encyclopedia
```

Or download just the `.html` file for a volume and open it in any modern browser. No installation or local server is needed. If you prefer a server:

```bash
python -m http.server 8000
# then open http://localhost:8000/
```

Start at [`index.html`](index.html) for the volume portal, or open a volume directly.

## Use as an AI Skill

The same 410-entry encyclopedia is also packaged as a portable **Agent Skill** for common AI assistants that support **two-way voice conversation** (you can speak to them and hear spoken replies): **ChatGPT, Claude, Copilot, Cursor, DeepSeek, Doubao, ERNIE Bot, Gemini, Grok, iFlytek Spark, Kimi, Perplexity, Qwen, Tencent Yuanbao, Zhipu Qingyan**. As long as the platform also supports Agent Skills or custom knowledge/instructions, you can simply ask by voice or text.

- **Download:** [`skill/film-stock-encyclopedia-skill.zip`](skill/film-stock-encyclopedia-skill.zip)
- **Skill folder:** [`skill/film-stock-encyclopedia/`](skill/film-stock-encyclopedia/) — `SKILL.md`, offline Python query CLI (`scripts/filmstock.py`, standard library only), `data/`, `references/`, platform adapters and install guide
- **Installation & voice examples:** [`skill/film-stock-encyclopedia/INSTALL.md`](skill/film-stock-encyclopedia/INSTALL.md)

Try saying: “富士100彩色负片怎么样？” / “Portra 400 和 Ultramax 400 怎么选？” / “推荐几款在产的 120 反转片” / “HP5 怎么冲？”. The skill answers with a short spoken conclusion first, then detailed parameters and practical notes, and clearly says when an entry is not in the dataset instead of guessing.

## Repository layout

```text
film-stock-encyclopedia/
├── index.html                         # Volume portal / GitHub Pages landing page
├── 135胶卷百科_0.0.0.18.html           # 135 volume — offline HTML
├── 135胶卷百科_0.0.0.18.md             # 135 volume — Markdown
├── 135胶卷百科_0.0.0.18.tsv            # 135 volume — TSV
├── 120胶卷百科_0.0.0.18.html           # 120 volume — offline HTML
├── 120胶卷百科_0.0.0.18.md             # 120 volume — Markdown
├── 120胶卷百科_0.0.0.18.tsv            # 120 volume — TSV
├── 大画幅胶卷百科_0.0.0.18.html         # Large-format volume — offline HTML
├── 大画幅胶卷百科_0.0.0.18.md           # Large-format volume — Markdown
├── 大画幅胶卷百科_0.0.0.18.tsv          # Large-format volume — TSV
├── docs/assets/                       # Real UI screenshots used in the READMEs
├── skill/
│   ├── film-stock-encyclopedia/       # Agent Skill: SKILL.md + scripts + data + references + adapters + INSTALL.md
│   └── film-stock-encyclopedia-skill.zip  # Ready-to-import skill package
├── README.md                          # English README (this file)
├── README.zh-CN.md                    # 简体中文 README
└── .nojekyll                          # Serve files on GitHub Pages without Jekyll
```

## What's new in 0.0.0.18

- **Homepage redesigned** — the landing page now uses a Chrome / Material-inspired layout with an omnibox-style search across all 410 entries and direct deep links into each volume.
- **135 format badge fixed** — every 135 detail header and library card now shows the `135 卷片` format badge, matching `120 卷片` and `大画幅页片` in the other two volumes.
- **From 0.0.0.17 — real packaging** — 135 detail pages use real packaging photographs instead of CSS-rendered boxes; 199 of 269 entries have a real photo.
- **From 0.0.0.17 — business films added** — 135 adds Fujicolor Industrial 100 and Fujicolor Industrial 400 (Japanese domestic business films) under Fujifilm at No.091 and No.093, in brand order.
- **From 0.0.0.17 — consistent rebuild** — numbering and all 38 brand indexes were rebuilt; stale counts, references and export ordering from the 267-entry base were corrected across HTML, Markdown and TSV.

## Coverage and data notes

- The **135** volume covers 269 traditional 135 films. It was checked against Wikipedia's *List of photographic films* and expanded with manufacturer sources and independent reviews. Disposable-camera-only stocks and instant film are outside the traditional roll-film scope.
- The **120** (105 entries) and **large-format** (36 entries) volumes follow the current volume tables. Niche repacks, regional variants and discontinued stocks change over time; sourced corrections are welcome.
- Availability, prices, packaging and production status vary by region and date. Verify with the manufacturer or dealer before buying.
- Editorial scores (`[编]`) are qualitative summaries derived from the cited sources, not laboratory measurements.
- Figures can change as corrections arrive; versioned files are kept separate and never overwritten in place.

## Contributing and corrections

Issues and sourced corrections are welcome. When reporting a data error, please include the volume, entry name, field and a source URL. For a wrong packaging photo, include the corrected image source. Please do not upload copyrighted images you do not have permission to share — link to the source instead.

## License and disclaimer

No open-source license is declared. Original editorial text, page layout and code are shared for personal study, reference and photographic research; contact the author before commercial republication. Manufacturer names, datasheets, quoted text, linked pages and third-party packaging photos remain the property of their respective owners and appear for identification and commentary. If you are a rights holder and would like something removed, please open an Issue.

This project is provided “as is”, without warranty of accuracy, completeness or fitness for a particular purpose.

## Acknowledgements

Thanks to Wikipedia contributors (*List of photographic films*), manufacturer datasheets and product pages, and the reviewers, shops and archives whose public pages helped cross-check specifications and packaging photographs.