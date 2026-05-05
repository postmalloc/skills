#!/usr/bin/env python3
"""Validate the intent-compiler skill repository using only stdlib."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    ".gitignore",
    "Makefile",
    "pyproject.toml",
    "package.json",
    "evals/evals.json",
    "bin/intent-compiler.js",
    "scripts/validate_skill.py",
    "scripts/package_skill.py",
    "tests/test_validate_skill.py",
    ".github/workflows/ci.yml",
]

REFERENCE_FILES = [
    "references/philosophy.md",
    "references/depth-ladder.md",
    "references/artifact-recipes.md",
    "references/prior-art.md",
    "references/usability-principles.md",
    "references/future-work.md",
]

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class Reporter:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []

    def pass_(self, message: str) -> None:
        print(f"PASS {message}")

    def warn(self, message: str) -> None:
        self.warnings.append(message)
        print(f"WARN {message}")

    def fail(self, message: str) -> None:
        self.failures.append(message)
        print(f"FAIL {message}")


def parse_frontmatter(text: str) -> dict[str, object]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("frontmatter must start with ---")

    end_index = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end_index = index
            break
    if end_index is None:
        raise ValueError("frontmatter must end with ---")

    data: dict[str, object] = {}
    stack: list[tuple[int, dict[str, object]]] = [(-1, data)]

    for raw_line in lines[1:end_index]:
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        stripped = raw_line.strip()
        if ":" not in stripped:
            continue
        key, value = stripped.split(":", 1)
        key = key.strip()
        value = value.strip()
        while stack and indent <= stack[-1][0]:
            stack.pop()
        current = stack[-1][1]
        if value == "":
            nested: dict[str, object] = {}
            current[key] = nested
            stack.append((indent, nested))
        else:
            current[key] = value.strip("'\"")
    return data


def validate_frontmatter(repo: Path, strict_name: bool, reporter: Reporter) -> None:
    skill_path = repo / "SKILL.md"
    if not skill_path.exists():
        reporter.fail("SKILL.md exists")
        return

    text = skill_path.read_text(encoding="utf-8")
    try:
        frontmatter = parse_frontmatter(text)
    except ValueError as exc:
        reporter.fail(str(exc))
        return

    reporter.pass_("frontmatter parses")
    name = str(frontmatter.get("name", ""))
    description = str(frontmatter.get("description", ""))

    if not name:
        reporter.fail("frontmatter has name")
    elif not NAME_RE.match(name):
        reporter.fail("name uses lowercase letters, numbers, and single hyphens only")
    elif len(name) > 64:
        reporter.fail("name length <= 64")
    else:
        reporter.pass_("name is valid")

    if not description:
        reporter.fail("frontmatter has description")
    elif len(description) > 1024:
        reporter.fail("description length <= 1024")
    else:
        reporter.pass_("description is valid")

    if name and repo.resolve().name != name:
        message = f"parent directory basename {repo.resolve().name!r} differs from skill name {name!r}"
        if strict_name:
            reporter.fail(message)
        else:
            reporter.warn(message)
    elif name:
        reporter.pass_("parent directory matches skill name")


def validate_paths(repo: Path, reporter: Reporter) -> None:
    for relative in REQUIRED_FILES + REFERENCE_FILES:
        if (repo / relative).exists():
            reporter.pass_(f"{relative} exists")
        else:
            reporter.fail(f"{relative} exists")

    examples = sorted((repo / "examples").glob("*.md")) if (repo / "examples").exists() else []
    example_count = len([path for path in examples if path.name != "README.md"])
    if example_count >= 10:
        reporter.pass_("examples directory has at least 10 markdown examples")
    else:
        reporter.fail("examples directory has at least 10 markdown examples")


def validate_evals(repo: Path, reporter: Reporter) -> None:
    eval_path = repo / "evals" / "evals.json"
    if not eval_path.exists():
        reporter.fail("evals/evals.json exists")
        return
    try:
        data = json.loads(eval_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        reporter.fail(f"evals/evals.json parses as JSON: {exc}")
        return

    if not isinstance(data, list):
        reporter.fail("evals/evals.json contains a list")
        return
    if len(data) < 12:
        reporter.fail("evals/evals.json contains at least 12 evals")
    else:
        reporter.pass_("evals/evals.json contains at least 12 evals")

    required_keys = {"id", "prompt", "expected_output", "success_criteria", "anti_criteria"}
    seen: set[str] = set()
    for index, item in enumerate(data):
        if not isinstance(item, dict):
            reporter.fail(f"eval {index} is an object")
            continue
        missing = sorted(required_keys - set(item))
        if missing:
            reporter.fail(f"eval {item.get('id', index)!r} missing keys: {', '.join(missing)}")
        else:
            reporter.pass_(f"eval {item['id']} has required keys")
        eval_id = str(item.get("id", ""))
        if eval_id in seen:
            reporter.fail(f"eval id {eval_id!r} is unique")
        elif eval_id:
            seen.add(eval_id)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate an Agent Skill repository.")
    parser.add_argument("repo", nargs="?", default=".", help="Repository path, default current directory")
    parser.add_argument("--strict-name", action="store_true", help="Fail if parent directory basename differs from skill name")
    args = parser.parse_args(argv)

    repo = Path(args.repo).resolve()
    reporter = Reporter()

    validate_frontmatter(repo, args.strict_name, reporter)
    validate_paths(repo, reporter)
    validate_evals(repo, reporter)

    if reporter.failures:
        print(f"\nFAIL {len(reporter.failures)} failure(s), {len(reporter.warnings)} warning(s)")
        return 1
    print(f"\nPASS validation complete with {len(reporter.warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
