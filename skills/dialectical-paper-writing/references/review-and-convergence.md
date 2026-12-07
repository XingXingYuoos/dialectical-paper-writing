# Peer Review and Convergence

## Contents

1. [Independent review stance](#independent-review-stance)
2. [Separating significance from soundness](#separating-significance-from-soundness)
3. [Anti-Goodhart and critique-inflation brake](#anti-goodhart-and-critique-inflation-brake)
4. [Review dimensions](#review-dimensions)
5. [Severity classes](#severity-classes)
6. [Review cycle](#review-cycle)
7. [Revision response and rebuttals](#revision-response-and-rebuttals)
8. [Convergence rules](#convergence-rules)
9. [Reviewer-report contract](#reviewer-report-contract)

## Independent Review Stance

Review the current version from a fresh position. Do not inherit the previous round's verdict before reading the new draft.

Be strict, fair, specific, and best-faith. State the strongest version of the paper's claim and the strongest credible objection. Strictness means identifying decision-relevant defects, not using hostile language.

Keep three verdicts separate:

- **Narrative verdict:** Is the problem, mechanism, evidence, scope, and section logic coherent?
- **Submission verdict:** Do implementation, experiments, reproducibility, ethics, and policy support submission or acceptance?
- **Translation verdict:** Does the target language preserve the approved scientific meaning and read naturally?

Never improve the submission verdict merely because the prose became persuasive.

## Separating Significance From Soundness

Respect AI's asymmetric scientific analysis boundary ([scientific-taste-and-anti-goodhart.md](scientific-taste-and-anti-goodhart.md)): **AI is a reliable Soundness Checker, not a reliable Significance or Taste Compass.**

Every review round must evaluate and report two axes separately:

| Axis | Core question | Typical defects |
|---|---|---|
| **Significance** | Does the problem enter from real-world demand and pose a persuasive core question to the target community, with meaningful ecological prevalence? | Ultra-thin historical incremental residual; complexity masking thin value; defensive bonsai pruning that shrinks real-world coverage to a sterile edge case. |
| **Soundness** | Are assumptions, splits, controls, metrics, statistical units, raw-sample parsing, and claim bounds internally valid? | Data leakage, unfair baselines, confounded dual-variable metrics, missing negative/selectivity controls, code–prose mismatch, overclaimed verbs. |

Never conflate a polished soundness score with genuine scientific significance, and never approve a soundness patch that quietly destroys ecological coverage or core significance.

## Anti-Goodhart and Critique-Inflation Brake

Iterative LLM self-review suffers from **critique inflation** (generating marginal objections out of review obligation) and **Goodhart collapse** (optimizing for simulated reviewer scores until defenses become thick while scientific tension and ecological scope flatten).

Enforce three brakes in every review cycle:

1. **Gate 0 veto check:** If the core premise turns out to be an ultra-thin historical incremental residual, STOP recommending methodological patches or extra ablations; flag `PIVOT / KILL` and hand problem-level re-anchoring to the human author.
2. **Ecological coverage audit (Anti-Defensive-Bonsai):** Before recommending any new filter, exclusion rule, or scope restriction, audit its ecological coverage cost. Prefer orthogonal control arms and honest scope boundaries over deleting realistic cases.
3. **Human sovereignty stop rule:** Halt automatic narrowing whenever a revision trades away real-world demand, ecological prevalence, or core scientific framing, and present the explicit tradeoff to the human author.

## Review Dimensions

Audit:

1. **Gate 0 value and ecological relevance:** Does the problem enter from real-world demand and pose a persuasive community core question, rather than an ultra-thin residual or defensive bonsai?
2. **Research question:** Is there a real puzzle or capability pressure?
3. **Originality:** Is the contribution more than renamed or concatenated known components?
4. **Dialectical integrity:** Are competing explanations represented fairly?
5. **Method necessity:** Does each component solve a distinct, relevant problem without masking thin value with complexity?
6. **Soundness:** Are definitions, assumptions, mathematics, protocol naming (training vs. inference), and implementation consistent?
7. **Evidence and pre-emptive controls:** Does every major claim map to a valid discriminating test, including confounder-decoupling, structural negative, and selectivity controls where applicable?
8. **Fairness:** Are baselines, information, data, compute, and tuning budgets comparable?
9. **Leakage and data governance:** Are partitioning, per-fold preprocessing, model selection, test-time access, raw-sample parsing, and DUA/privacy rules valid?
10. **Interpretation:** Are utility, association, mechanism, and causality distinguished?
11. **Scope:** Are datasets, subjects, data funnel coverage, populations, tasks, stages, and failure regions explicit?
12. **Reproducibility:** Can an informed reader reconstruct training and evaluation?
13. **Writing taste:** Can a reviewer recover the argument without wading through AI templates, abstract noun stacks, or defensive padding?
14. **Venue fit, ethics, and safety:** Are format, page/abstract budgets, anonymity, disclosures, and clinical/deployment implications bounded by evidence?

Point to the exact paragraph, equation, table, figure, experiment, or code location responsible for each issue.

## Severity Classes

| Class | Meaning | Typical action |
|---|---|---|
| `FATAL` | The central premise fails Gate 0, or the central claim is invalid, unsupported, leaked, or contradicted by implementation | `PIVOT / KILL`, redesign, obtain evidence, or replace the claim |
| `MAJOR` | A decision-relevant logic, evidence, control, baseline, ecological-coverage, reproducibility, or scope defect | Structural revision, orthogonal control, or targeted experiment |
| `MINOR` | Local clarity, terminology, reporting, or secondary-analysis issue | Local correction |
| `EXPRESSION` | Meaning is valid but wording, AI boilerplate, or organization obscures it | Direct rewrite |
| `EXTERNAL-EVIDENCE` | Prose cannot solve the issue without new data, computation, author decision, or policy input | Record the blocker and required input |

Do not label a missing mechanism experiment as a wording issue. Do not demand a new experiment when a direct claim downgrade resolves the mismatch.

## Review Cycle

For each round:

1. freeze the current manuscript version;
2. run the Gate 0 value and ecological-coverage check;
3. summarize the paper in four to six sentences from the draft alone;
4. compare that summary with the intended argument;
5. audit all review dimensions while separating `Significance` from `Soundness`;
6. test the phenomenon–mechanism–conditions chain and competing predictions;
7. classify issues by severity and check every proposed fix for defensive-bonsai or critique-inflation risk;
8. write a reviewer report;
9. create a revision response mapping each issue to action, location, evidence, or downgrade;
10. rebuild affected sections from their blueprints;
11. run fidelity checks when bilingual;
12. run final display-first surgical cleanup;
13. begin the next review from the revised draft rather than the previous report.

For substantive full-paper work, run at least two review passes. Stop automatic rewriting after four rounds without new evidence; report the repeated blocker instead of generating stylistic variants or inflating caveats.

## Revision Response and Rebuttals

Use one row per decision-relevant comment:

| Review issue | Dimension | Agreement or diagnosis | Action | Manuscript location | Evidence/source | Claim change | Status |
|---|---|---|---|---|---|---|---|

Actions may be:

- revise the argument or re-anchor the problem (with author sign-off);
- correct implementation, parser, or reporting;
- add a targeted discriminating experiment or orthogonal control;
- replace an unfair comparison;
- narrow or remove a claim;
- state a concrete boundary;
- reject the comment with evidence (including rejecting defensive-bonsai deletions);
- defer because evidence or author input is missing.

Do not answer a methodological objection with "we clarified the text" unless the method was already valid and only its description was unclear.

For live peer-review rebuttals (OpenReview, ACL, NeurIPS, ICLR, ICML, AAAI, journals), follow [rebuttal-playbook.md](rebuttal-playbook.md).

## Convergence Rules

Consider the narrative converged only when:

- Gate 0 passes and ecological coverage remains intact (no silent defensive-bonsai collapse);
- two consecutive fresh reviews identify no unresolved fatal or major narrative defect;
- a reviewer can recover the puzzle, mechanism, conditions, method, evidence, and bounded conclusion;
- every major claim has evidence or explicit hypothesis status;
- the strongest alternative and a falsifier remain visible;
- Introduction promises match Results tests and Discussion closure;
- closest-work descriptions and terminology are accurate;
- the final text passes display-first surgical cleanup;
- translation passes a fresh source back-check when applicable;
- remaining blockers require external evidence, implementation work, policy resolution, or an author decision.

Convergence does not mean likely acceptance. Report narrative and submission verdicts separately.

Stop prose-only iteration when:

- Gate 0 flags a thin residual that requires human re-anchoring or termination;
- the same major issue survives two rounds for the same reason;
- the missing element is an experiment, code correction, source, or author choice;
- another rewrite would only rotate synonyms or add defensive padding (critique inflation);
- venue rules or page limits require a user decision.

## Reviewer-Report Contract

Use this structure (keep core headings intact for `validate_work_product.py`; include `## Significance vs Soundness` for v2 audits and `--strict-v2`):

```markdown
# Reviewer Report

## Summary

## Overall Assessment

## Significance vs Soundness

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

Omit empty optional categories only after running the corresponding audit. Never invent an official score scale. When a target venue is named, verify current official guidance before representing the review as venue-specific.
