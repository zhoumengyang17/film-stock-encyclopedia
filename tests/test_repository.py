"""Automated repository checks for Film Stock Encyclopedia.

Run from the repository root:
    python -m unittest discover -s tests -v
"""

from __future__ import annotations

import gzip
import json
import re
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skill" / "film-stock-encyclopedia"
DATA = SKILL / "data"
SCRIPTS = SKILL / "scripts"
VERSION = "0.0.1.23"
LANGS = ["zh-CN", "zh-HK", "zh-TW", "ja", "en", "fr", "es", "ru", "ar"]
VOLUMES = {
    "135胶卷百科": ("135", 269, 66),
    "120胶卷百科": ("120", 105, 68),
    "大画幅胶卷百科": ("LF", 36, 68),
}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_films():
    with gzip.open(DATA / "films.jsonl.gz", "rt", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


class RepositoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.films = load_films()
        cls.refs = read_json(DATA / "refs.json")
        cls.guides = read_json(DATA / "guides.json")
        cls.meta = read_json(DATA / "meta.json")

    def test_only_latest_patch_editions_in_root(self):
        editions = list(ROOT.glob("*胶卷百科_*.*"))
        self.assertEqual(len(editions), 9, f"expected 9 root edition files, got {[p.name for p in editions]}")
        versions = set()
        for p in editions:
            m = re.search(r"_(\d+\.\d+\.\d+\.\d+)\.(html|md|tsv)$", p.name)
            self.assertIsNotNone(m, p.name)
            versions.add(m.group(1))
        self.assertEqual(versions, {VERSION})
        for stem in VOLUMES:
            for ext in ("html", "md", "tsv"):
                self.assertTrue((ROOT / f"{stem}_{VERSION}.{ext}").is_file())

    def test_meta_matches_data(self):
        self.assertEqual(self.meta["version"], VERSION)
        self.assertEqual(self.meta["updated"], "2026-12-21")
        self.assertEqual(self.meta["total"], 410)
        self.assertEqual(len(self.films), 410)
        self.assertEqual(self.meta["guide_chunks"], len(self.guides))
        self.assertEqual(len(self.guides), 141)
        self.assertEqual(self.meta["reference_count"], len(self.refs))
        self.assertEqual(len(self.refs), 346)

    def test_films_unique_and_urls_current(self):
        uids = [f["uid"] for f in self.films]
        self.assertEqual(len(uids), len(set(uids)))
        self.assertEqual(
            {f["volume"] for f in self.films}, {"135", "120", "LF"}
        )
        for f in self.films:
            self.assertRegex(
                f.get("url", ""),
                rf"^https://zhoumengyang17\.github\.io/film-stock-encyclopedia/.+_{re.escape(VERSION)}\.html#film=\d+$",
                f["uid"],
            )

    def test_references_complete_and_clean(self):
        ids = set(self.refs)
        self.assertTrue({"R401", "R402", "R403", "R404", "R405"}.issubset(ids))
        for rid, ref in self.refs.items():
            self.assertTrue(ref.get("text"), rid)
            url = ref.get("url", "")
            self.assertTrue(url.startswith("http://") or url.startswith("https://"), rid)
            self.assertNotIn("（访问日期", url, rid)
            self.assertNotIn("访问日期", url, rid)
        used = set()
        for f in self.films:
            used.update(re.findall(r"R\d+", f.get("refs", "")))
        missing = used - ids
        self.assertFalse(missing, f"cited references missing from refs.json: {sorted(missing)[:20]}")

    def test_guides_sources_exist(self):
        for g in self.guides:
            self.assertTrue(g.get("id"), g)
            src = SKILL / "references" / "guides" / g["source"]
            self.assertTrue(src.is_file(), f"missing guide source {g['source']}")
            self.assertTrue(g.get("text", "").strip(), g["id"])

    def test_tsv_shapes(self):
        for stem, (_, count, cols) in VOLUMES.items():
            p = ROOT / f"{stem}_{VERSION}.tsv"
            rows = p.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(rows[0].split("\t")), cols, p.name)
            self.assertEqual(len(rows) - 1, count, p.name)
            bad = [i + 1 for i, line in enumerate(rows) if len(line.split("\t")) != cols]
            self.assertFalse(bad[:5], f"{p.name}: rows with wrong column count: {bad[:5]}")

    def test_html_pages_offline_and_current(self):
        pages = [ROOT / "index.html"] + [ROOT / f"{s}_{VERSION}.html" for s in VOLUMES]
        for p in pages:
            t = p.read_text(encoding="utf-8")
            self.assertIn(VERSION, t, p.name)
            self.assertNotIn("0.0.0.18", t, f"stale 0.0.0.18 label in {p.name}")
            self.assertNotIn("0.0.1.22", t, f"stale 0.0.1.22 string in {p.name}")
            self.assertIsNone(re.search(r"<script[^>]+\bsrc\s*=", t, re.I), p.name)
            self.assertIsNone(
                re.search(r"<link[^>]+rel=[\"']stylesheet", t, re.I), p.name
            )
            for lang in LANGS:
                self.assertIn(lang, t, f"{p.name} missing language marker {lang}")
        index = (ROOT / "index.html").read_text(encoding="utf-8")
        for stem in VOLUMES:
            self.assertIn(f"{stem}_{VERSION}.html", unquote(index))

    def test_readmes_current_and_links_exist(self):
        for name in ("README.md", "README.zh-CN.md", "README.ja.md"):
            p = ROOT / name
            t = p.read_text(encoding="utf-8")
            self.assertIn(VERSION, t, name)
            self.assertIn(f"whats-new-in-00123", t, name)
            for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", t):
                target = m.group(1).strip().strip("<>")
                if target.startswith(("http://", "https://", "//", "mailto:", "#")):
                    continue
                path = target.split("#", 1)[0]
                if not path:
                    continue
                self.assertTrue((ROOT / unquote(path)).exists(), f"{name}: broken local link {target}")

    def test_skill_metadata_and_zip_consistent(self):
        skill_md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn(VERSION, skill_md)
        self.assertIn("346", skill_md)
        zp = ROOT / "skill" / "film-stock-encyclopedia-skill.zip"
        self.assertTrue(zp.is_file())
        expected = {
            (PurePosixPath("film-stock-encyclopedia") / p.relative_to(SKILL).as_posix()): p
            for p in SKILL.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
        }
        with zipfile.ZipFile(zp) as z:
            names = {PurePosixPath(n) for n in z.namelist() if not n.endswith("/")}
            self.assertEqual(names, set(expected))
            for arc, src in expected.items():
                self.assertEqual(z.read(str(arc)), src.read_bytes(), f"zip mismatch: {arc}")

    def test_skill_cli_core_behaviour(self):
        cli = SCRIPTS / "filmstock.py"

        def run(*args):
            r = subprocess.run(
                [sys.executable, str(cli), *args],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=120,
            )
            self.assertEqual(r.returncode, 0, f"CLI failed: {args}\n{r.stderr}")
            return r.stdout

        rec = json.loads(
            run(
                "recommend", "--for", "阴天人像", "--format", "135",
                "--type", "彩色负片", "--in-production", "--limit", "4", "--json",
            )
        )
        self.assertTrue(rec)
        self.assertEqual(rec[0]["film"]["uid"], "135-136")

        rec_en = json.loads(
            run(
                "recommend", "--for", "overcast portrait", "--format", "135",
                "--type", "彩色负片", "--in-production", "--limit", "2", "--json",
            )
        )
        self.assertTrue(rec_en)
        self.assertEqual(rec_en[0]["film"]["uid"], "135-136")

        stats = json.loads(run("stats", "--json"))
        self.assertEqual(stats.get("version"), VERSION)

        refs_out = run("refs", "R401", "R405")
        self.assertIn("R401", refs_out)
        self.assertIn("R405", refs_out)

        search_out = run("search", "富士100", "彩色负片")
        self.assertIn("135-91", search_out)

    def test_readme_screenshot_assets_all_used(self):
        referenced_assets = set()
        for name in ("README.md", "README.zh-CN.md", "README.ja.md"):
            t = (ROOT / name).read_text(encoding="utf-8")
            referenced_assets.update(re.findall(r"docs/assets/([A-Za-z0-9._-]+)", t))
        actual_assets = {p.name for p in (ROOT / "docs" / "assets").iterdir() if p.is_file()}
        self.assertEqual(referenced_assets, actual_assets)

    def test_skill_docs_current_version(self):
        for rel in (
            "SKILL.md", "INSTALL.md",
            "adapters/chatgpt-instructions.md",
            "adapters/generic-knowledge-prompt.md",
        ):
            t = (SKILL / rel).read_text(encoding="utf-8")
            self.assertNotIn("0.0.0.18", t, rel)
            self.assertNotIn("2026-12-20", t, rel)
        for rel in ("adapters/chatgpt-instructions.md", "adapters/generic-knowledge-prompt.md"):
            self.assertIn("v0.0.1.23", (SKILL / rel).read_text(encoding="utf-8"), rel)
        self.assertIn("2026-12-21", (SKILL / "SKILL.md").read_text(encoding="utf-8"))

    def test_repository_governance_files(self):
        for rel in (
            "LICENSE", "THIRD-PARTY-NOTICES.md", "CONTRIBUTING.md",
            "CODE_OF_CONDUCT.md", "SECURITY.md", "CHANGELOG.md",
            ".gitignore", "requirements.txt", "examples/queries.md",
            ".github/workflows/ci.yml", ".github/pull_request_template.md",
            ".github/ISSUE_TEMPLATE/bug_report.yml",
            ".github/ISSUE_TEMPLATE/data_correction.yml",
        ):
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT + NO CLAUDE License (MITNC-1.0)", lic)
        self.assertIn("SPDX-License-Identifier: LicenseRef-MITNC-1.0", lic)
        self.assertIn("Copyright (c) 2026 zhoumengyang17", lic)
        self.assertIn("NO CLAUDE EXCLUSION", lic)
        skill_lic = SKILL / "LICENSE"
        self.assertTrue(skill_lic.is_file(), "skill package must bundle LICENSE")
        self.assertEqual(skill_lic.read_bytes(), (ROOT / "LICENSE").read_bytes())
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        for crawler in ("ClaudeBot", "Claude-Web", "Claude-User", "Claude-SearchBot", "anthropic-ai"):
            self.assertIn(f"User-agent: {crawler}", robots)
        for name in ("README.md", "README.zh-CN.md", "README.ja.md"):
            self.assertIn("MITNC-1.0", (ROOT / name).read_text(encoding="utf-8"), name)
        self.assertEqual(self.meta.get("license"), "LicenseRef-MITNC-1.0")


if __name__ == "__main__":
    unittest.main()