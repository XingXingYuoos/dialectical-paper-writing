# Auditable Artifact Templates

## Contents

1. [Source ledger](#source-ledger)
2. [Dialectical argument map](#dialectical-argument-map)
3. [Claim-evidence matrix](#claim-evidence-matrix)
4. [Section blueprints](#section-blueprints)
5. [Rewrite matrix](#rewrite-matrix)
6. [Reviewer report](#reviewer-report)
7. [Revision response](#revision-response)
8. [Translation artifacts](#translation-artifacts)
9. [Final audit](#final-audit)

Use these templates for long-form or multi-round tasks. Adapt rows to the project, but preserve the scientific function of each field.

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

## Object and Scope

- Object/unit:
- Population, dataset, task, or domain:
- Stage and information setting:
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

Omit empty issue categories only after the corresponding audit has run.

## Revision Response

Save each round as `research_writing_output/review_cycles/round_XX/revision_response.md`.

```markdown
# Revision Response

| Issue ID | Diagnosis | Decision | Action | Location | Evidence/source | Claim change | Status |
|---|---|---|---|---|---|---|---|

## Logic Changes

| Section | Previous logic | Revised logic | Why it changed |
|---|---|---|---|

## Deferred or Evidence-Blocked Items

| Item | Why prose cannot solve it | Required input | Effect on verdict |
|---|---|---|---|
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
- Training/inference assumptions explicit:
- Leakage and fairness checked:

## Argument Closure

- Object and expectation recoverable:
- Real tension or alternative represented:
- Mechanism and conditions testable:
- Introduction promises match Results:
- Discussion returns to the opening puzzle:
- Bounded synthesis and falsifier visible:

## Display-First Language

- Core findings and evidence lead:
- Empty defense and repeated disclaimers removed:
- Hedge stacks removed:
- Concrete boundaries preserved:
- No unsupported claim strengthening:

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
