#!/usr/bin/env python3
"""Validate auditable outputs produced by dialectical-paper-writing."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


BASE_FILES = {
    "source_ledger.md": ("source and provenance", "epistemic status"),
    "dialectical_argument_map.md": (
        "object and scope",
        "dominant expectation",
        "contradiction or competing explanation",
        "mechanism",
        "conditions",
        "discriminating evidence",
        "bounded synthesis",
    ),
    "final_audit.md": (
        "scientific integrity",
        "argument closure",
        "display-first language",
        "unresolved items",
    ),
}

STRICT_V2_BASE_HEADINGS = {
    "dialectical_argument_map.md": ("gate 0 value check",),
    "final_audit.md": ("anti-goodhart and ecological audit",),
}

REWRITE_FILES = {
    "claim_evidence_matrix.md": ("claim-evidence matrix",),
    "section_blueprints.md": ("section blueprints", "introduction promises"),
    "rewrite_matrix.md": ("rewrite matrix",),
}

EXPERIMENT_FILES = {
    "experiment_guardrail.md": (
        "gate 0 value check",
        "hypothesis-experiment-decision matrix",
        "data funnel and ecological coverage",
        "pre-emptive controls",
        "raw-sample and parser audit",
        "protocol and compliance guardrails",
    ),
}

REBUTTAL_FILES = {
    "source_ledger.md": ("source and provenance", "epistemic status"),
    "rebuttal_matrix.md": (
        "issue triage ledger",
        "shared experiments and controls",
    ),
    "rebuttal_response.md": (
        "global response",
        "reviewer responses",
        "manuscript changes",
    ),
}

REVIEW_HEADINGS = (
    "summary",
    "overall assessment",
    "fatal issues",
    "major issues",
    "minor issues",
    "narrative verdict",
    "submission verdict",
)

STRICT_V2_REVIEW_HEADINGS = ("significance vs soundness",)

RESPONSE_HEADINGS = ("revision response", "deferred or evidence-blocked items")

TRANSLATION_FILES = {
    "term_ledger.md": ("terminology ledger",),
    "fidelity_audit.md": (
        "semantic fidelity",
        "logic and boundary",
        "terminology",
        "latex integrity",
        "defensive language cleanup",
        "final verdict",
    ),
}


def normalized_headings(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    headings: set[str] = set()
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if match:
            value = re.sub(r"[`*_]", "", match.group(1)).strip().casefold()
            headings.add(value)
    return headings


def require_file(root: Path, relative: str, headings: tuple[str, ...], errors: list[str]) -> None:
    path = root / relative
    if not path.is_file():
        errors.append(f"missing file: {relative}")
        return
    actual = normalized_headings(path)
    for heading in headings:
        if heading.casefold() not in actual:
            errors.append(f"{relative}: missing heading '{heading}'")


def validate_reviews(root: Path, minimum: int, strict_v2: bool, errors: list[str]) -> None:
    rounds_root = root / "review_cycles"
    if not rounds_root.is_dir():
        errors.append("missing directory: review_cycles")
        return

    rounds = sorted(path for path in rounds_root.glob("round_*") if path.is_dir())
    if len(rounds) < minimum:
        errors.append(f"review_cycles: expected at least {minimum} round(s), found {len(rounds)}")

    required_review_headings = REVIEW_HEADINGS + (
        STRICT_V2_REVIEW_HEADINGS if strict_v2 else ()
    )

    for round_path in rounds:
        prefix = round_path.relative_to(root).as_posix()
        report = round_path / "reviewer_report.md"
        response = round_path / "revision_response.md"
        if not report.is_file():
            errors.append(f"missing file: {prefix}/reviewer_report.md")
        else:
            actual = normalized_headings(report)
            for heading in required_review_headings:
                if heading not in actual:
                    errors.append(f"{prefix}/reviewer_report.md: missing heading '{heading}'")
        if not response.is_file():
            errors.append(f"missing file: {prefix}/revision_response.md")
        else:
            actual = normalized_headings(response)
            for heading in RESPONSE_HEADINGS:
                if heading not in actual:
                    errors.append(f"{prefix}/revision_response.md: missing heading '{heading}'")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="research_writing_output directory")
    parser.add_argument(
        "--route",
        choices=("diagnose", "experiment", "rewrite", "review", "rebuttal", "full"),
        default="full",
        help="artifact set to validate",
    )
    parser.add_argument("--translation", action="store_true", help="require translation artifacts")
    parser.add_argument("--min-review-rounds", type=int, default=2)
    parser.add_argument(
        "--strict-v2",
        action="store_true",
        help="require v2.0 Gate 0, Significance vs Soundness, and Anti-Goodhart audit headings",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    errors: list[str] = []

    if not root.is_dir():
        print(f"ERROR: not a directory: {root}", file=sys.stderr)
        return 2
    if args.min_review_rounds < 1:
        print("ERROR: --min-review-rounds must be at least 1", file=sys.stderr)
        return 2

    if args.route == "rebuttal":
        for relative, headings in REBUTTAL_FILES.items():
            require_file(root, relative, headings, errors)
    else:
        for relative, headings in BASE_FILES.items():
            extra = STRICT_V2_BASE_HEADINGS.get(relative, ()) if args.strict_v2 else ()
            require_file(root, relative, headings + extra, errors)

    if args.route == "experiment":
        for relative, headings in EXPERIMENT_FILES.items():
            require_file(root, relative, headings, errors)

    if args.route in {"rewrite", "full"}:
        for relative, headings in REWRITE_FILES.items():
            require_file(root, relative, headings, errors)

    if args.route in {"review", "full"}:
        validate_reviews(root, args.min_review_rounds, args.strict_v2, errors)

    if args.translation:
        for name, headings in TRANSLATION_FILES.items():
            require_file(root, f"translation/{name}", headings, errors)

    if errors:
        print("Validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(
        f"Validation passed: {root} "
        f"(route={args.route}, translation={args.translation}, strict_v2={args.strict_v2})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
