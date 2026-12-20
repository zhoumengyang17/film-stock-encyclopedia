#!/usr/bin/env python3
"""Rebuild skill/film-stock-encyclopedia-skill.zip from the skill directory.

Cross-platform (Windows / macOS / Linux); uses only the Python standard library.
"""

from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skill" / "film-stock-encyclopedia"
OUT = ROOT / "skill" / "film-stock-encyclopedia-skill.zip"


def main() -> None:
    count = 0
    with ZipFile(OUT, "w", ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(SKILL_DIR.rglob("*")):
            if not path.is_file():
                continue
            if "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            arcname = PurePosixPath("film-stock-encyclopedia") / path.relative_to(SKILL_DIR).as_posix()
            zf.write(path, str(arcname))
            count += 1
    print(f"rebuilt {OUT.relative_to(ROOT)} ({count} files, {OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()