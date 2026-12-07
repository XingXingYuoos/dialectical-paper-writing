from __future__ import annotations

import re
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ENGLISH_PATH = ROOT / "README.md"
CHINESE_PATH = ROOT / "README.zh-CN.md"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def prose_paragraphs(text: str) -> list[str]:
    without_fences = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    paragraphs: list[str] = []
    for block in re.split(r"\n\s*\n", without_fences):
        block = re.sub(r"\s+", " ", block.strip())
        if len(block) < 50 or block.startswith(("#", "|", "- ", ">")):
            continue
        paragraphs.append(re.sub(r"[^\w\u4e00-\u9fff]+", " ", block.lower()).strip())
    return paragraphs


class ReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.english = read(ENGLISH_PATH)
        cls.chinese = read(CHINESE_PATH)

    def test_bilingual_files_and_navigation(self) -> None:
        self.assertTrue(ENGLISH_PATH.is_file())
        self.assertTrue(CHINESE_PATH.is_file())
        self.assertIn("[简体中文](README.zh-CN.md)", self.english)
        self.assertIn("[English](README.md)", self.chinese)

    def test_core_logic_is_visible_in_both_languages(self) -> None:
        english_terms = (
            "Concrete object",
            "Dominant expectation",
            "competing account",
            "Phenomenon",
            "Mechanism",
            "Conditions",
            "Discriminating evidence",
            "Bounded synthesis",
            "Falsifier",
            "Display the research",
            "Review that converges",
        )
        chinese_terms = (
            "具体对象",
            "主流预期",
            "竞争解释",
            "现象",
            "机制",
            "条件",
            "区分性证据",
            "有边界的综合",
            "可证伪条件",
            "展示研究",
            "多轮审稿",
        )
        for term in english_terms:
            self.assertIn(term.lower(), self.english.lower())
        for term in chinese_terms:
            self.assertIn(term, self.chinese)

    def test_product_value_precedes_method_detail(self) -> None:
        contracts = (
            (
                self.english,
                "## Installation: 30-second quick start",
                "## Before → After",
                "## The core logic chain",
                "Stop asking AI to polish weak research",
            ),
            (
                self.chinese,
                "## 安装：30 秒快速开始",
                "## 使用前 → 使用后",
                "## 核心逻辑链",
                "别再让 AI 把薄弱的科研逻辑写得更漂亮",
            ),
        )
        for text, installation, transformation, method, promise in contracts:
            self.assertLess(text.index(installation), text.index(method))
            self.assertLess(text.index(transformation), text.index(method))
            first_screen = "\n".join(text.splitlines()[:140])
            self.assertIn(promise, first_screen)
            self.assertIn("$dialectical-paper-writing", first_screen)
            self.assertIn("examples/01_problem_diagnosis/README.md", first_screen)

    def test_conversion_assets_exist(self) -> None:
        self.assertTrue((ROOT / "assets" / "social-preview.svg").is_file())
        self.assertTrue((ROOT / "assets" / "social-preview.png").is_file())
        self.assertTrue((ROOT / "examples" / "01_problem_diagnosis" / "input.md").is_file())
        self.assertTrue((ROOT / "examples" / "01_problem_diagnosis" / "analysis.md").is_file())
        self.assertTrue((ROOT / "examples" / "01_problem_diagnosis" / "output.md").is_file())
        self.assertTrue((ROOT / ".github" / "workflows" / "tests.yml").is_file())

    def test_structural_parity(self) -> None:
        def metrics(text: str) -> tuple[int, int, int]:
            headings = len(re.findall(r"(?m)^#{2,3} ", text))
            fences = len(re.findall(r"(?m)^```", text))
            tables = len(re.findall(r"(?m)^\|(?:\s*:?-+:?\s*\|)+$", text))
            return headings, fences, tables

        self.assertEqual(metrics(self.english), metrics(self.chinese))
        self.assertEqual(0, metrics(self.english)[1] % 2)

    def test_core_diagram_design_contract(self) -> None:
        phases = ("GROUND", "DEPTH", "TEST", "BOUND", "DISPLAY", "REVIEW")
        for text in (self.english, self.chinese):
            for phase in phases:
                self.assertIn(f"subgraph {phase}", text)
            self.assertIn("classDef ground", text)
            self.assertIn("classDef evidence", text)
            self.assertIn("classDef synthesis", text)
            self.assertIn("classDef blocker", text)
            self.assertIn("GROUND ==> DEPTH ==> TEST ==> BOUND ==> DISPLAY ==> REVIEW", text)

    def test_no_duplicate_prose_paragraphs(self) -> None:
        for text in (self.english, self.chinese):
            counts = Counter(prose_paragraphs(text))
            duplicates = [paragraph for paragraph, count in counts.items() if count > 1]
            self.assertEqual([], duplicates)

    def test_no_generated_language_boilerplate(self) -> None:
        forbidden_english = (
            "it is worth noting that",
            "it should be emphasized that",
            "rapidly evolving landscape",
            "groundbreaking approach",
            "findings underscore",
            "pave the way for",
            "unlock the potential",
            "robust and powerful solution",
            "should be interpreted with caution",
            "cannot rule out other explanations",
        )
        forbidden_chinese = (
            "值得注意的是",
            "需要强调的是",
            "具有里程碑意义",
            "应谨慎解释",
            "不能排除其他解释",
        )
        lower_english = self.english.lower()
        for phrase in forbidden_english:
            self.assertNotIn(phrase, lower_english)
        for phrase in forbidden_chinese:
            self.assertNotIn(phrase, self.chinese)

    def test_readmes_are_complete_but_bounded(self) -> None:
        placeholder_marker = "[" + "TO" + "DO"
        for text in (self.english, self.chinese):
            self.assertNotIn(placeholder_marker, text)
            self.assertLessEqual(len(text.splitlines()), 500)
            self.assertGreaterEqual(len(re.findall(r"(?m)^## ", text)), 12)

    def test_v2_highlights_and_ecosystem_links(self) -> None:
        shared_tokens = (
            "v2.0",
            "Gate 0",
            "Significance",
            "Soundness",
            "XingXingYuoos/dialectical-paper-writing",
            "XingXingYuoos/academic-visual-craft",
            "XingXingYuoos/paper-workbench",
            "scientific-taste-and-anti-goodhart.md",
            "rebuttal-playbook.md",
            "--strict-v2",
        )
        for text in (self.english, self.chinese):
            for token in shared_tokens:
                self.assertIn(token, text)


if __name__ == "__main__":
    unittest.main()
