from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "dialectical-paper-writing"


class SkillStructureTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        self.assertTrue((SKILL / "SKILL.md").is_file())
        self.assertTrue((SKILL / "agents" / "openai.yaml").is_file())
        self.assertTrue((SKILL / "scripts" / "validate_work_product.py").is_file())

    def test_frontmatter_and_size(self) -> None:
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        placeholder_marker = "[" + "TO" + "DO"
        self.assertNotIn(placeholder_marker, text)
        self.assertLessEqual(len(text.splitlines()), 500)
        match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        self.assertIsNotNone(match)
        frontmatter = match.group(1)
        self.assertRegex(frontmatter, r"(?m)^name:\s*dialectical-paper-writing\s*$")
        self.assertRegex(frontmatter, r"(?m)^description:\s*\S.+$")

    def test_openai_yaml(self) -> None:
        text = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn('display_name: "Dialectical Paper Writing"', text)
        self.assertIn("short_description:", text)
        self.assertIn("$dialectical-paper-writing", text)

    def test_markdown_links_resolve(self) -> None:
        pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
        failures: list[str] = []
        for markdown in ROOT.rglob("*.md"):
            text = markdown.read_text(encoding="utf-8")
            for target in pattern.findall(text):
                target = target.strip("<>").split("#", 1)[0]
                if not target or re.match(r"^[a-z]+://", target):
                    continue
                resolved = (markdown.parent / target).resolve()
                if not resolved.exists():
                    failures.append(f"{markdown.relative_to(ROOT)} -> {target}")
        self.assertEqual([], failures)

    def test_long_references_have_contents(self) -> None:
        failures: list[str] = []
        for reference in (SKILL / "references").glob("*.md"):
            text = reference.read_text(encoding="utf-8")
            if len(text.splitlines()) > 100 and "## Contents" not in text:
                failures.append(reference.name)
        self.assertEqual([], failures)


if __name__ == "__main__":
    unittest.main()
