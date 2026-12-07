# Auditable Artifact Templates

## Contents

1. [Source ledger](#source-ledger)
2. [Dialectical argument map](#dialectical-argument-map)
3. [Experiment guardrail](#experiment-guardrail)
4. [Claim-evidence matrix](#claim-evidence-matrix)
5. [Section blueprints](#section-blueprints)
6. [Rewrite matrix](#rewrite-matrix)
7. [Reviewer report](#reviewer-report)
8. [Revision response](#revision-response)
9. [Rebuttal package](#rebuttal-package)
10. [Translation artifacts](#translation-artifacts)
11. [Final audit](#final-audit)

Use these templates for long-form or multi-round tasks. Adapt rows to the project, but preserve the scientific function and heading names of each field so `validate_work_product.py` can verify the package cleanly.

## Source Ledger

Save as `research_writing_output/source_ledger.md`.

```markdown
# Source Ledger

## Source and Provenance

| ID | Source | Location | Role | Provenance R/U/S/A | Reliability | Allowed use |
|---|---|---|---|---|---|---|

## Epistemic Status

| Proposition ID | Proposition | Status | Evidence location | Scope | Notes |
|---|---|---|---|---|---|

## Conflicts and Missing Evidence

| ID | Conflicting propositions | Different premises or levels | Evidence needed | Current treatment |
|---|---|---|---|---|
```

## Dialectical Argument Map

Save as `research_writing_output/dialectical_argument_map.md`.

```markdown
# Dialectical Argument Map

## Gate 0 Value Check

- Real-world demand / pain point:
- Community core question (one sentence for non-specialists):
- Anti-residual check (not an ultra-thin gap between prior papers):
- Ecological prevalence / coverage baseline:
- Gate 0 verdict: PASS / PIVOT / KILL

## Object and Scope

- Object/unit:
- Population, dataset, task, or domain:
- Stage and information setting (training vs. inference):
- Current evidence boundary:

## Dominant Expectation

- Strongest fair statement:
- What it explains correctly:
- Required premise:

## Contradiction or Competing Explanation

- Concrete observation or counterevidence:
- Strongest competing account:
- Relationship: conflict / complement / different level / different condition / transition / trade-off / unresolved

## Mechanism

| Account | Stepwise process | Observable intermediate state | Evidence | Falsifier |
|---|---|---|---|---|

## Conditions

| Condition | Type | Prediction | Evidence/status | Failure or reversal meaning |
|---|---|---|---|---|

## Discriminating Evidence

| Test | Preferred-account prediction | Competing-account prediction | Observed result | Interpretation |
|---|---|---|---|---|

## Bounded Synthesis

- What is resolved:
- What remains valid in each account:
- What is rejected or weakened:
- Tested scope:
- Remaining alternative:
- Falsifier or required future evidence:
```

## Experiment Guardrail

Save as `research_writing_output/experiment_guardrail.md` (required for `--route experiment`).

```markdown
# Experiment Guardrail

## Gate 0 Value Check

- Real-world demand / pain point:
- Community core question:
- Anti-residual verdict: PASS / PIVOT / KILL
- Fail-fast cheap falsification gate (compute & target time):

## Hypothesis-Experiment-Decision Matrix

| Hypothesis / Competing accounts | Minimum discriminating test | Metric & ecological coverage | HARD GO | PIVOT | HARD KILL |
|---|---|---|---|---|---|

## Data Funnel and Ecological Coverage

| Step | Filtering / deduplication rule | Removed count | Retained count (`n`) | Share of raw population (`%`) |
|---|---|---|---|---|

## Pre-Emptive Controls

- Confounder-decoupling orthogonal arm:
- Structural negative control (expected Delta ~ 0):
- Selectivity / complementarity control (zero harm on clean inputs):
- Closed-loop diagnostic re-measurement:

## Raw-Sample and Parser Audit

- Random + extreme/error sample inspection status:
- Parser failure / invalid-output rate:
- Anomalous jump audit (bug/leakage check):

## Protocol and Compliance Guardrails

- Training-time vs. inference-time naming separation:
- Partitioning / per-fold isolation / hash verification:
- DUA / privacy compliance (local-only vs. authorized API):
```

## Claim-Evidence Matrix

Save as `research_writing_output/claim_evidence_matrix.md`.

```markdown
# Claim-Evidence Matrix

| ID | Claim | Provenance/status | Evidence source | Counterevidence | Allowed strength | Boundary | Experiment/result | Manuscript location |
|---|---|---|---|---|---|---|---|---|

## Unsupported or Downgraded Claims

| Claim | Problem | Delete/downgrade/test | Required evidence |
|---|---|---|---|
```

## Section Blueprints

Save as `research_writing_output/section_blueprints.md`.

```markdown
# Section Blueprints

| Section | Reader question | Argument job | Target move sequence | Evidence/counterevidence | Boundary | Required structural changes |
|---|---|---|---|---|---|---|

## Introduction Promises

| Promise | Results test | Discussion resolution | Status |
|---|---|---|---|

## Paragraph Plan

| Section | Slot | Paragraph function | Main proposition | Evidence | Transition dependency |
|---|---:|---|---|---|---|
```

## Rewrite Matrix

Save as `research_writing_output/rewrite_matrix.md`.

```markdown
# Rewrite Matrix

| Section | Original unit | Current job | Logic defect | Action | Target job | Evidence preserved | Claim change | New location/status |
|---|---|---|---|---|---|---|---|---|
```

Use `REWRITE`, `SPLIT`, `MERGE`, `DELETE`, `MOVE`, `ADD`, or `KEEP`. Justify `KEEP`. Stop and rebuild when `ADD` or superficial `KEEP` dominates a task described as deep revision.

## Reviewer Report

Save each round as `research_writing_output/review_cycles/round_XX/reviewer_report.md`.

```markdown
# Reviewer Report

## Summary

## Overall Assessment

## Significance vs Soundness

- Significance verdict (real demand, ecological coverage, community core question):
- Soundness verdict (controls, leakage, statistics, protocol fidelity):
- Anti-defensive-bonsai & critique-inflation check:

## Strengths

## Fatal Issues

| Location | Issue | Why fatal | Required resolution |
|---|---|---|---|

## Major Issues

| Location | Issue | Evidence | Required resolution |
|---|---|---|---|

## Minor Issues

## Expression Issues

## Dialectical Audit

## Evidence and Reproducibility Audit

## Required Revisions

## Narrative Verdict

## Submission Verdict

## Translation Verdict
```

Omit empty optional issue categories only after the corresponding audit has run.

## Revision Response

Save each round as `research_writing_output/review_cycles/round_XX/revision_response.md`.

```markdown
# Revision Response

| Issue ID | Dimension | Diagnosis | Decision | Action | Location | Evidence/source | Claim change | Status |
|---|---|---|---|---|---|---|---|---|

## Logic Changes

| Section | Previous logic | Revised logic | Why it changed |
|---|---|---|---|

## Deferred or Evidence-Blocked Items

| Item | Why prose cannot solve it | Required input | Effect on verdict |
|---|---|---|---|
```

## Rebuttal Package

Save under `research_writing_output/` for `--route rebuttal`.

### `rebuttal_matrix.md`

```markdown
# Rebuttal Issue Matrix

## Issue Triage Ledger

| Issue ID | Reviewers | Dimension | Severity | Core objection | Decision | Target response | Status |
|---|---|---|---|---|---|---|---|

## Shared Experiments and Controls

| Table ID | Reviewers addressed | Experiment / control | Metric (Mean ± 95% CI / SD) | Protocol / scope | Raw-sample audit |
|---|---|---|---|---|---|
```

### `rebuttal_response.md`

```markdown
# Rebuttal Response Draft

## Global Response

## Reviewer Responses

## Manuscript Changes
```

## Translation Artifacts

Save under `research_writing_output/translation/`.

### `term_ledger.md`

```markdown
# Terminology Ledger

| Source term | Approved target term | Definition/context | User override | Locations checked |
|---|---|---|---|---|
```

### `fidelity_audit.md`

```markdown
# Translation Fidelity Audit

## Semantic Fidelity

| Unit | Omission/addition | Meaning or strength drift | Resolution | Status |
|---|---|---|---|---|

## Logic and Boundary

| Unit | Source relation | Target relation | Scope/unit/stage preserved? | Status |
|---|---|---|---|---|

## Terminology

## LaTeX Integrity

## Defensive Language Cleanup

## Final Verdict
```

## Final Audit

Save as `research_writing_output/final_audit.md`.

```markdown
# Final Audit

## Scientific Integrity

- Provenance preserved:
- Evidence status preserved:
- No invented results or citations:
- Training/inference assumptions and naming explicit:
- Leakage, raw-sample parsing, and DUA/privacy checked:

## Argument Closure

- Gate 0 value check passed (not an ultra-thin residual):
- Object and expectation recoverable:
- Real tension or alternative represented:
- Mechanism and conditions testable:
- Introduction promises match Results:
- Discussion returns to the opening puzzle:
- Bounded synthesis and falsifier visible:

## Anti-Goodhart and Ecological Audit

- Significance and Soundness verdicts kept separate:
- Data funnel and ecological coverage verified (no defensive bonsai):
- No technical complexity masking weak problem value:
- Author sovereignty tradeoffs logged and approved:

## Display-First Language

- Core findings and evidence lead:
- Concrete physical/behavioral mechanisms replace hollow abstract nouns:
- Abstract within venue budget (2-3 contrast numbers, zero engineering defenses):
- AI-template openers, empty defense, and hedge stacks removed:
- Concrete boundaries preserved without unsupported claim strengthening:

## Translation Integrity

- Source back-check passed, if applicable:
- Terms, numbers, citations, symbols, and LaTeX preserved:

## Unresolved Items

| Item | Type | Required owner/input | Effect on narrative or submission verdict |
|---|---|---|---|

## Final Verdicts

- Narrative verdict:
- Submission verdict:
- Translation verdict, if applicable:
```
