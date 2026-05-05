#!/usr/bin/env python3
"""Package the skill into dist/intent-compiler.zip using only stdlib."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path


INCLUDE_ROOT_FILES = {
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "Makefile",
    "pyproject.toml",
    "package.json",
}

INCLUDE_DIRS = {"bin", "references", "examples", "evals", "scripts"}
EXCLUDE_DIRS = {".git", "__pycache__", ".pytest_cache", "dist", "workspace", "output", ".venv", "venv"}


def should_include(path: Path, repo: Path) -> bool:
    relative = path.relative_to(repo)
    parts = set(relative.parts)
    if parts & EXCLUDE_DIRS:
        return False
    if path.is_dir():
        return False
    if relative.parts[0] in INCLUDE_DIRS:
        return True
    return str(relative) in INCLUDE_ROOT_FILES


def package(repo: Path) -> Path:
    dist = repo / "dist"
    dist.mkdir(exist_ok=True)
    zip_path = dist / "intent-compiler.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(repo.rglob("*")):
            if should_include(path, repo):
                archive.write(path, path.relative_to(repo))
    return zip_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Package the intent-compiler skill.")
    parser.add_argument("repo", nargs="?", default=".", help="Repository path, default current directory")
    args = parser.parse_args()
    zip_path = package(Path(args.repo).resolve())
    print(zip_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
