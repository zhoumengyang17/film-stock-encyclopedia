# Contributing to Film Stock Encyclopedia

Thanks for helping improve the accuracy and usefulness of this offline film reference. This project is maintained as an independent, source-available reference; contributions to original project content are accepted under the repository's [`LICENSE`](LICENSE) (`MITNC-1.0`). Third-party material is covered in [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md).

## Ways to contribute

- **Data correction** — open a “Data correction” issue with the volume, entry ID or name, field, current value, proposed value, and a verifiable source URL.
- **Bug report** — open a “Bug report” issue with the page (portal, 135, 120, or large format), language, browser, steps to reproduce, and a screenshot if possible.
- **Code or documentation** — open a pull request that keeps changes focused and explains what was checked.

Please read [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Report security issues privately as described in [`SECURITY.md`](SECURITY.md), not in a public issue.

## Data standards

- Every factual change needs a source: manufacturer datasheet/product page, reputable review, or clearly identified community post.
- Keep existing entry IDs (`135-136`, `120-01`, etc.) stable; other pages and citations link to them.
- Do not fabricate dates, prices, or packaging photographs. If a verified photo is unavailable, leave the image empty rather than using a rendered placeholder.
- Editorial scores marked `[编]` are qualitative summaries, not laboratory measurements.
- If you change `skill/film-stock-encyclopedia/data/`, update `meta.json` counts and dates, keep `references/` consistent, and rebuild `skill/film-stock-encyclopedia-skill.zip` (see below).

## Versioning and patch retention

Versions use four numbers: `0.0.1.N`. The third number is the major line (for example `0.0.1`); the fourth number is the patch version. **Only the latest patch edition is kept in the repository root.** When publishing a new patch:

1. Bump the version in the three volumes (HTML/Markdown/TSV), `index.html`, `README*.md`, `skill/film-stock-encyclopedia/SKILL.md`, and `data/meta.json`.
2. Remove older patch editions from the repository root (Git history keeps them).
3. Update `README*.md` version links and add a `CHANGELOG.md` entry.
4. Rebuild the skill package zip.

## Local checks

The project has no runtime third-party dependencies; Python 3.9+ is sufficient.

```bash
python -m unittest discover -s tests -v
```

Rebuild the skill zip from the repository root (works in PowerShell and bash):

```bash
python scripts/rebuild_skill_zip.py
```

## Pull requests

- Keep one logical change per pull request.
- Describe the source and scope of data changes.
- Confirm tests pass locally and note any page/language you manually checked.
- Do not upload copyrighted images you do not have permission to share; link to the source instead.
