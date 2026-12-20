# Changelog

All notable changes to Film Stock Encyclopedia are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses four-part versions where the third number is the major line and the fourth is the patch version. Only the latest patch edition is kept in the working tree.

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
