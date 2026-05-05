import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from scripts import validate_skill


class ValidateSkillTests(unittest.TestCase):
    def test_valid_frontmatter_parsing(self):
        text = """---
name: intent-compiler
description: Converts intent.
metadata:
  version: "0.1.0"
---

# Body
"""
        parsed = validate_skill.parse_frontmatter(text)
        self.assertEqual(parsed["name"], "intent-compiler")
        self.assertEqual(parsed["description"], "Converts intent.")
        self.assertEqual(parsed["metadata"]["version"], "0.1.0")

    def test_invalid_name(self):
        self.assertIsNone(validate_skill.NAME_RE.match("Intent--Compiler"))

    def test_missing_description_reports_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "SKILL.md").write_text("---\nname: intent-compiler\n---\n", encoding="utf-8")
            reporter = validate_skill.Reporter()
            with redirect_stdout(StringIO()):
                validate_skill.validate_frontmatter(repo, strict_name=False, reporter=reporter)
            self.assertTrue(any("description" in failure for failure in reporter.failures))

    def test_eval_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            eval_dir = repo / "evals"
            eval_dir.mkdir()
            data = [
                {
                    "id": f"case-{index}",
                    "prompt": "ack with sounds good",
                    "expected_output": "Sounds good.",
                    "success_criteria": ["short"],
                    "anti_criteria": ["long"],
                }
                for index in range(12)
            ]
            (eval_dir / "evals.json").write_text(json.dumps(data), encoding="utf-8")
            reporter = validate_skill.Reporter()
            with redirect_stdout(StringIO()):
                validate_skill.validate_evals(repo, reporter)
            self.assertEqual([], reporter.failures)

    def test_required_path_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            reporter = validate_skill.Reporter()
            with redirect_stdout(StringIO()):
                validate_skill.validate_paths(repo, reporter)
            self.assertTrue(any("SKILL.md exists" in failure for failure in reporter.failures))


if __name__ == "__main__":
    unittest.main()
