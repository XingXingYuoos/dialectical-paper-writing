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


def build_fixture(root: Path) -> None:
    for relative, content in FILES.items():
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


if __name__ == "__main__":
    unittest.main()
