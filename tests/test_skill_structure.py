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

    def test_v2_references_and_core_guards_exist(self) -> None:
        expected_refs = (
            "scientific-taste-and-anti-goodhart.md",
            "dialectical-core.md",
            "evidence-and-experiments.md",
            "section-playbook.md",
            "review-and-convergence.md",
            "rebuttal-playbook.md",
            "translation-and-language.md",
            "artifact-templates.md",
        )
        skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for ref_name in expected_refs:
            ref_path = SKILL / "references" / ref_name
            self.assertTrue(ref_path.is_file(), f"missing reference: {ref_name}")
            self.assertIn(f"references/{ref_name}", skill_text)

        for marker in (
            "Gate 0",
            "Significance",
            "Soundness",
            "Anti-Defensive-Bonsai",
            "No Complexity-Masking",
            "--strict-v2",
        ):
            self.assertIn(marker, skill_text)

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

    def test_public_redaction_hygiene(self) -> None:
        forbidden_patterns = (
            re.compile(r"[A-Za-z]:\\Users\\"),
            re.compile(r"(?<!\w)/Users/[A-Za-z0-9._-]+/"),
            re.compile(r"(?<!\w)/home/[A-Za-z0-9._-]+/"),
            re.compile(r"(?<!\w)/data/[A-Za-z0-9._-]+/"),
            re.compile(r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})\b"),
            re.compile(r"\b(?:" + "ghp" + r"_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b"),
            re.compile(r"BEGIN (?:RSA |OPENSSH )?PRIVATE KEY"),
        )
        text_suffixes = {".md", ".py", ".yaml", ".yml", ".svg", ".txt", ".json"}
        leaks: list[str] = []
        for path in ROOT.rglob("*"):
            if (
                ".git" in path.parts
                or "__pycache__" in path.parts
                or not path.is_file()
                or path.suffix.lower() not in text_suffixes
                or path.resolve() == Path(__file__).resolve()
            ):
                continue
            content = path.read_text(encoding="utf-8")
            for pattern in forbidden_patterns:
                match = pattern.search(content)
                if match:
                    leaks.append(f"{path.relative_to(ROOT)} matched '{match.group(0)}'")
        self.assertEqual([], leaks)


if __name__ == "__main__":
    unittest.main()
