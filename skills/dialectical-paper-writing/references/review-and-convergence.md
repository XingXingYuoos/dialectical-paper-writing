# Peer Review and Convergence

## Contents

1. [Independent review stance](#independent-review-stance)
2. [Review dimensions](#review-dimensions)
3. [Severity classes](#severity-classes)
4. [Review cycle](#review-cycle)
5. [Revision response](#revision-response)
6. [Convergence rules](#convergence-rules)
7. [Reviewer-report contract](#reviewer-report-contract)

## Independent Review Stance

Review the current version from a fresh position. Do not inherit the previous round's verdict before reading the new draft.

Be strict, fair, specific, and best-faith. State the strongest version of the paper's claim and the strongest credible objection. Strictness means identifying decision-relevant defects, not using hostile language.

Keep three verdicts separate:

- **Narrative verdict:** Is the problem, mechanism, evidence, scope, and section logic coherent?
- **Submission verdict:** Do implementation, experiments, reproducibility, ethics, and policy support submission or acceptance?
- **Translation verdict:** Does the target language preserve the approved scientific meaning and read naturally?

Never improve the submission verdict merely because the prose became persuasive.

## Review Dimensions

Audit:

1. **Research question:** Is there a real puzzle or capability pressure?
2. **Originality:** Is the contribution more than renamed or concatenated known components?
3. **Dialectical integrity:** Are competing explanations represented fairly?
4. **Method necessity:** Does each component solve a distinct, relevant problem?
5. **Soundness:** Are definitions, assumptions, mathematics, and implementation consistent?
6. **Evidence:** Does every major claim map to a valid test?
7. **Fairness:** Are baselines, information, data, compute, and tuning budgets comparable?
8. **Leakage:** Are partitioning, preprocessing, model selection, and test-time access valid?
9. **Interpretation:** Are utility, association, mechanism, and causality distinguished?
10. **Scope:** Are datasets, subjects, populations, tasks, stages, and failure regions explicit?
11. **Reproducibility:** Can an informed reader reconstruct training and evaluation?
12. **Writing:** Can a reviewer recover the paper's argument without guessing?
13. **Venue fit:** Are format, page budget, anonymity, disclosures, and current official rules satisfied?
14. **Ethics and safety:** Are clinical or deployment implications bounded by evidence?

Point to the paragraph, equation, table, figure, experiment, or code location responsible for each issue.

## Severity Classes

| Class | Meaning | Typical action |
|---|---|---|
| `FATAL` | The central claim is invalid, unsupported, leaked, or contradicted by implementation | Redesign, obtain evidence, or replace the claim |
| `MAJOR` | A decision-relevant logic, evidence, baseline, reproducibility, or scope defect | Structural revision or targeted experiment |
| `MINOR` | Local clarity, terminology, reporting, or secondary-analysis issue | Local correction |
| `EXPRESSION` | Meaning is valid but wording or organization obscures it | Direct rewrite |
| `EXTERNAL-EVIDENCE` | Prose cannot solve the issue without new data, computation, author decision, or policy input | Record the blocker and required input |

Do not label a missing mechanism experiment as a wording issue. Do not demand a new experiment when a claim downgrade fully resolves the mismatch.

## Review Cycle

For each round:

1. freeze the current manuscript version;
2. summarize the paper in four to six sentences from the draft alone;
3. compare that summary with the intended argument;
4. audit all review dimensions;
5. test the phenomenon-mechanism-conditions chain and competing predictions;
6. classify issues by severity;
7. write a reviewer report;
8. create a revision response mapping each issue to action, location, evidence, or downgrade;
9. rebuild affected sections from their blueprints;
10. run fidelity checks when bilingual;
11. run final display-first language cleanup;
12. begin the next review from the revised draft rather than the previous report.

For substantive full-paper work, run at least two review passes. Stop automatic rewriting after four rounds without new evidence; report the repeated blocker instead of generating stylistic variants.

## Revision Response

Use one row per decision-relevant comment:

| Review issue | Agreement or diagnosis | Action | Manuscript location | Evidence/source | Claim change | Status |
|---|---|---|---|---|---|---|

Actions may be:

- revise the argument;
- correct implementation or reporting;
- add a targeted experiment;
- replace an unfair comparison;
- narrow or remove a claim;
- state a concrete boundary;
- reject the comment with evidence;
- defer because evidence or author input is missing.

Do not answer a methodological objection with “we clarified the text” unless the method was already valid and only its description was unclear.

In reviewer-facing prose, use:

```text
concern -> action -> evidence -> exact manuscript change -> remaining boundary
```

Avoid emotional defense, excessive gratitude, or claims that a revision “fully addresses” an issue without showing how.

## Convergence Rules

Consider the narrative converged only when:

- two consecutive fresh reviews identify no unresolved fatal or major narrative defect;
- a reviewer can recover the puzzle, mechanism, conditions, method, evidence, and bounded conclusion;
- every major claim has evidence or explicit hypothesis status;
- the strongest alternative and a falsifier remain visible;
- Introduction promises match Results tests and Discussion closure;
- closest-work descriptions and terminology are accurate;
- the final text passes display-first cleanup;
- translation passes a fresh source back-check when applicable;
- remaining blockers require external evidence, implementation work, policy resolution, or an author decision.

Convergence does not mean likely acceptance. Report narrative and submission verdicts separately.

Stop prose-only iteration when:

- the same major issue survives two rounds for the same reason;
- the missing element is an experiment, code correction, source, or author choice;
- another rewrite would only change synonyms or sentence order;
- venue rules or page limits require a user decision.

## Reviewer-Report Contract

Use this structure:

```markdown
# Reviewer Report

## Summary

## Overall Assessment

## Strengths

## Fatal Issues

## Major Issues

## Minor Issues

## Expression Issues

## Dialectical Audit

## Evidence and Reproducibility Audit

## Required Revisions

## Narrative Verdict

## Submission Verdict

## Translation Verdict
```

Omit empty categories. Never invent an official score scale. When a target venue is named, verify current official guidance before representing the review as venue-specific.
