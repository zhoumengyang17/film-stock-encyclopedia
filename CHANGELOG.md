# Changelog

All notable changes to Film Stock Encyclopedia are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses four-part versions where the third number is the major line and the fourth is the patch version. Only the latest patch edition is kept in the working tree.

## [0.0.1.23] - 2026-12-21

### Changed

- Replaced the proprietary personal-use license with the **MIT + NO CLAUDE License (MITNC-1.0, SPDX `LicenseRef-MITNC-1.0`)**: MIT-style permissions apply to everyone except Anthropic, PBC and its affiliates, personnel, agents, crawlers, training/evaluation pipelines and internal research models, which receive no rights; source-available, not OSI-approved open source.
- Updated the three READMEs, third-party notices, contributing guide, security policy, skill metadata and automated tests for the new license; added a README license badge and `robots.txt` opting out the Anthropic crawlers from the GitHub Pages site.
- Bundled `LICENSE` inside the `film-stock-encyclopedia` skill directory so the distributed skill zip carries the required copyright and permission notice.
- Bumped the portal, three volumes (HTML/Markdown/TSV), skill data and package to `0.0.1.23`; earlier patch editions remain removed from the working tree.

## [0.0.1.22] - 2026-12-21

### Fixed

- Restored five missing 135-volume citations `R401–R405` referenced by the two Fujicolor Industrial business-roll entries (`135-91`, `135-93`); `refs.json` now contains 346 references.
- Cleaned all 346 reference URL fields by removing appended Chinese access-date text.
- Updated all 410 skill film `url` values and stale `0.0.0.18` UI labels in `index.html` and the three volume HTMLs to `0.0.1.22`.
- Fixed the offline skill CLI: Chinese/English scene queries such as `阴天人像`, `overcast portrait`, and `portrait film` now return relevant recommendations; added CJK longest-match tokenization, synonym expansion, and a penalty for warning-only (`avoid`) matches.
- Updated `SKILL.md` reference count (346) and data verification date.

### Added

- Repository publishing baseline: `LICENSE`, `THIRD-PARTY-NOTICES.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CHANGELOG.md`, `.gitignore`, `requirements.txt`, `examples/`.
- GitHub automation and templates: `.github/workflows/ci.yml`, issue forms (bug report, data correction), and pull request template.
- Automated repository checks in `tests/test_repository.py` covering data integrity, references, links, HTML/offline constraints, CLI behavior, version consistency, and skill zip consistency.

### Changed

- Bumped the three volumes, portal, READMEs (English / Simplified Chinese / Japanese), skill metadata, and package to `0.0.1.22`; removed old `0.0.1.21` root editions under the patch-retention rule.
- Rebuilt `skill/film-stock-encyclopedia-skill.zip` from the updated skill directory.
- Refreshed README screenshots and removed two obsolete six-language assets.

## [0.0.1.21] - 2026-12-21

### Changed

- Kept only the current `0.0.1.21` patch at repository root and removed older patch and preview editions.
- Rebuilt the skill package and synchronized version strings across portal, volumes, READMEs, and metadata.

## [0.0.1.20] - 2026-12-20

### Added

- Added `README.ja.md` as the Japanese README alongside English and Simplified Chinese.

### Changed

- Bumped the site and data version to `0.0.1.20` without changing the nine-language feature set or data.

## [0.0.1.19] - 2026-12-20

### Changed

- Bumped the site and data version to `0.0.1.19` while retaining the nine-language feature set introduced in `0.0.1.18`.

## [0.0.1.18] - 2026-12-20

### Added

- Major nine-language release: portal and all three volumes support Simplified Chinese, English, French, Spanish, Russian, Arabic (RTL), Japanese, Traditional Chinese (Hong Kong), and Traditional Chinese (Taiwan).
- In-page language switcher with `?lang=` deep links and `localStorage` persistence; dynamic UI (search, filters, cards, dialogs, glossary, tools) translated.
- Japanese and Hong Kong/Taiwan terminology dictionaries; single-file offline HTML remains the primary deliverable.
