from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "dialectical-paper-writing" / "scripts" / "validate_work_product.py"


FILES = {
    "source_ledger.md": """# Source Ledger
## Source and Provenance
## Epistemic Status
""",
    "dialectical_argument_map.md": """# Dialectical Argument Map
## Object and Scope
## Dominant Expectation
## Contradiction or Competing Explanation
## Mechanism
## Conditions
## Discriminating Evidence
## Bounded Synthesis
""",
    "claim_evidence_matrix.md": """# Claim-Evidence Matrix
""",
    "section_blueprints.md": """# Section Blueprints
## Introduction Promises
""",
    "rewrite_matrix.md": """# Rewrite Matrix
""",
    "final_audit.md": """# Final Audit
## Scientific Integrity
## Argument Closure
## Display-First Language
## Unresolved Items
""",
    "review_cycles/round_01/reviewer_report.md": """# Reviewer Report
## Summary
## Overall Assessment
## Fatal Issues
## Major Issues
## Minor Issues
## Narrative Verdict
## Submission Verdict
""",
    "review_cycles/round_01/revision_response.md": """# Revision Response
## Deferred or Evidence-Blocked Items
""",
    "review_cycles/round_02/reviewer_report.md": """# Reviewer Report
## Summary
## Overall Assessment
## Fatal Issues
## Major Issues
## Minor Issues
## Narrative Verdict
## Submission Verdict
""",
    "review_cycles/round_02/revision_response.md": """# Revision Response
## Deferred or Evidence-Blocked Items
""",
    "translation/term_ledger.md": """# Terminology Ledger
""",
    "translation/fidelity_audit.md": """# Translation Fidelity Audit
## Semantic Fidelity
## Logic and Boundary
## Terminology
## LaTeX Integrity
## Defensive Language Cleanup
## Final Verdict
""",
}

V2_ADDITIONS = {
    "dialectical_argument_map.md": FILES["dialectical_argument_map.md"]
    + "## Gate 0 Value Check\n",
    "final_audit.md": FILES["final_audit.md"]
    + "## Anti-Goodhart and Ecological Audit\n",
    "review_cycles/round_01/reviewer_report.md": FILES["review_cycles/round_01/reviewer_report.md"]
    + "## Significance vs Soundness\n",
    "review_cycles/round_02/reviewer_report.md": FILES["review_cycles/round_02/reviewer_report.md"]
    + "## Significance vs Soundness\n",
    "experiment_guardrail.md": """# Experiment Guardrail
## Gate 0 Value Check
## Hypothesis-Experiment-Decision Matrix
## Data Funnel and Ecological Coverage
## Pre-Emptive Controls
## Raw-Sample and Parser Audit
## Protocol and Compliance Guardrails
""",
    "rebuttal_matrix.md": """# Rebuttal Issue Matrix
## Issue Triage Ledger
## Shared Experiments and Controls
""",
    "rebuttal_response.md": """# Rebuttal Response Draft
## Global Response
## Reviewer Responses
## Manuscript Changes
""",
}


def build_fixture(root: Path, overrides: dict[str, str] | None = None) -> None:
    dataset = dict(FILES)
    if overrides:
        dataset.update(overrides)
    for relative, content in dataset.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


class WorkProductValidatorTests(unittest.TestCase):
    def test_full_translation_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build_fixture(root)
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    str(root),
                    "--route",
                    "full",
                    "--translation",
                    "--min-review-rounds",
                    "2",
                ],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertIn("Validation passed", result.stdout)

    def test_missing_argument_map_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build_fixture(root)
            (root / "dialectical_argument_map.md").unlink()
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(root), "--route", "full"],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(1, result.returncode)
            self.assertIn("missing file: dialectical_argument_map.md", result.stderr)

    def test_strict_v2_passes_with_v2_headings(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build_fixture(root, V2_ADDITIONS)
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    str(root),
                    "--route",
                    "full",
                    "--translation",
                    "--min-review-rounds",
                    "2",
                    "--strict-v2",
                ],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertIn("strict_v2=True", result.stdout)

    def test_strict_v2_rejects_missing_v2_headings(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build_fixture(root)
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    str(root),
                    "--route",
                    "full",
                    "--min-review-rounds",
                    "2",
                    "--strict-v2",
                ],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(1, result.returncode)
            self.assertIn("gate 0 value check", result.stderr)
            self.assertIn("significance vs soundness", result.stderr)
            self.assertIn("anti-goodhart and ecological audit", result.stderr)

    def test_experiment_route_validation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build_fixture(root, V2_ADDITIONS)
            ok = subprocess.run(
                [sys.executable, str(SCRIPT), str(root), "--route", "experiment", "--strict-v2"],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(0, ok.returncode, ok.stderr)

            (root / "experiment_guardrail.md").write_text("# Experiment Guardrail\n## Gate 0 Value Check\n", encoding="utf-8")
            bad = subprocess.run(
                [sys.executable, str(SCRIPT), str(root), "--route", "experiment", "--strict-v2"],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(1, bad.returncode)
            self.assertIn("hypothesis-experiment-decision matrix", bad.stderr)

    def test_rebuttal_route_validation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build_fixture(root, V2_ADDITIONS)
            ok = subprocess.run(
                [sys.executable, str(SCRIPT), str(root), "--route", "rebuttal"],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(0, ok.returncode, ok.stderr)

            (root / "rebuttal_response.md").write_text("# Rebuttal Response Draft\n## Global Response\n", encoding="utf-8")
            bad = subprocess.run(
                [sys.executable, str(SCRIPT), str(root), "--route", "rebuttal"],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(1, bad.returncode)
            self.assertIn("manuscript changes", bad.stderr)


if __name__ == "__main__":
    unittest.main()
