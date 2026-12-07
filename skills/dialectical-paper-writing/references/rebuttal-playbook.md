# Rebuttal Playbook

## Contents

1. [Core stance](#core-stance)
2. [Step 1: triage and cross-reviewer issue ledger](#step-1-triage-and-cross-reviewer-issue-ledger)
3. [Step 2: decision-first, evidence-first response anatomy](#step-2-decision-first-evidence-first-response-anatomy)
4. [Step 3: handling genuine flaws and anti-bonsai limits](#step-3-handling-genuine-flaws-and-anti-bonsai-limits)
5. [Step 4: budget strategy under venue character limits](#step-4-budget-strategy-under-venue-character-limits)
6. [Step 5: rebuttal audit checklist](#step-5-rebuttal-audit-checklist)
7. [Ecosystem integration](#ecosystem-integration)

## Core Stance

A top-venue rebuttal is a compact, verifiable engineering and scientific response—not a persuasion essay.

Follow five non-negotiable rules:

1. **Conclusion and evidence first:** Lead every item with the direct answer, measured result (table with sample size and uncertainty), and exact manuscript change.
2. **Zero sycophancy and zero defensiveness:** Omit repetitive gratitude formulas, emotional self-defense, and hollow assurances ("we believe this fully addresses the concern").
3. **Strict numbering alignment:** Mirror reviewer item IDs (`W1`, `W2`, `Q1`, `Q2`, or `R1-W1`) verbatim so reviewers and area chairs can verify every point in seconds.
4. **Honesty under pressure:** When a reviewer finds a real gap, report unfavorable or mixed numbers transparently and apply a clean fix or claim narrowing.
5. **Never fabricate or over-promise:** Report only experiments that actually finished and passed raw-sample verification; mark unrun items clearly as out of rebuttal scope or planned camera-ready/future work if the venue permits.

## Step 1: Triage and Cross-Reviewer Issue Ledger

Before drafting any reply, parse all reviews into one unified ledger (`rebuttal_matrix.md` for long tasks):

| Issue ID | Reviewers | Dimension (`Significance` / `Soundness`) | Severity (`FATAL` / `MAJOR` / `MINOR` / `CLARIFICATION` / `MISUNDERSTANDING`) | Core objection | Decision (`EXPERIMENT` / `REVISE-CLAIM` / `CLARIFY` / `DISAGREE-WITH-EVIDENCE`) | Target response (`Global` / `Per-Reviewer`) | Status |
|---|---|---|---|---|---|---|---|

Triage rules:

- **Deduplicate shared objections:** If two or more reviewers ask for the same baseline, ablation, statistical test, or protocol clarification, run it once, place the concise table in the **Global Response** (when the venue provides one), and cross-reference it (`see Global Table G1`) in each individual reply.
- **Separate `Significance` from `Soundness`:**
  - *Soundness objections* (missing control, unfair split, metric check, clarity of notation) are solved with targeted controls, exact numbers, and crisp manuscript edits.
  - *Significance objections* (scope, ecological prevalence, relationship to closest work) are solved by surfacing real-world demand, structural differences from prior assumptions, and decisive contrast numbers—not by burying the reviewer in auxiliary ablations.
- **Prioritize by decision leverage:** Allocate compute to `FATAL` and `MAJOR` issues that distinguish competing explanations or remove a validity threat. Do not spend 80% of rebuttal compute on a `MINOR` cosmetic tweak.

## Step 2: Decision-First, Evidence-First Response Anatomy

Use this exact micro-structure for every numbered point (`W1`, `Q1`):

```markdown
**W1 [short label of concern].**
**Response:** [1-sentence direct conclusion or action: what was tested, changed, or clarified.]

| Setting / Variant | Metric (Mean ± 95% CI or SD) | Delta vs. Base | Protocol / Scope |
|---|---|---|---|
| Baseline | ... | — | ... |
| + Control / Fix | ... | ... | ... |

**Manuscript change:** [Exact location, e.g., Section 4.2, Table 2, Appendix B.1: quote or state the concrete addition/narrowing.]
**Boundary:** [Only when needed: exact remaining scope condition in one sentence.]
```

Rules for compact evidence tables:

- Report exact `n`, evaluation unit (subject/dataset/item), protocol regime (training-time vs. inference-time information), and uncertainty (`95% CI`, paired p-value, or multi-seed `mean ± SD`).
- Never paste raw logs or 10-column dumps; distill each table to the exact comparison that settles the reviewer's question.
- Never reply to a methodological defect with `"We have clarified this in the text"` unless the method was already valid and only the explanation was ambiguous.

## Step 3: Handling Genuine Flaws and Anti-Bonsai Limits

### When the reviewer is right about a genuine flaw

1. Acknowledge the defect cleanly in one sentence—no excuses.
2. Present the exact updated numbers, even if the margin shrinks or a secondary claim no longer holds.
3. Narrow the manuscript claim directly to match the verified evidence, and state the exact revised sentence and section.

### When the reviewer's premise is factually mistaken

1. Cite the exact table, equation, line number, or protocol detail in the submission neutrally.
2. Explain where the misunderstanding likely arose and make a minimal clarity edit in the manuscript so future readers do not hit the same friction.
3. Never use condescending or confrontational phrasing.

### Anti-Rebuttal-Bonsai Guardrail

Reviewers occasionally demand aggressive sample exclusions or restrictive assumptions to eliminate an edge-case counterexample. Apply the Anti-Defensive-Bonsai rule from [scientific-taste-and-anti-goodhart.md](scientific-taste-and-anti-goodhart.md):

- **Audit ecological coverage cost** before deleting real-world samples.
- **Prefer an orthogonal control arm + stratified breakdown** (showing results on both the full realistic cohort and the restricted clean subset side by side) instead of throwing away the realistic cohort.
- If a requested change would undermine the study's real-world demand or core thesis, present the side-by-side stratified evidence and keep the realistic primary evaluation intact.

## Step 4: Budget Strategy Under Venue Character Limits

Many venues enforce strict character or page caps (for example, OpenReview character limits for NeurIPS/ICLR/ICML, ACL Rolling Review response limits, or AAAI fixed-word/fixed-character rebuttals).

1. **Check current official venue limits** before drafting; never guess character caps, link policies, or whether new figures/PDFs are allowed.
2. **Use Global Response for shared assets:** Place shared control tables, unified protocol clarifications, and the summary of manuscript changes in the Global Response, then reference them concisely from per-reviewer threads.
3. **Compress prose, preserve numbers:** Cut introductory politeness and restatements of the reviewer's entire paragraph; spend characters on numbered headers, compact tables, exact deltas, and section pointers.
4. **Verify every number against finished scripts:** Every rebuttal number must match a completed, raw-sample-audited run and match any updated manuscript table or text 1-to-1.

## Step 5: Rebuttal Audit Checklist

Before submitting any rebuttal, verify:

- [ ] Every reviewer `W*` and `Q*` item is explicitly addressed under its matching ID.
- [ ] Every quantitative claim includes exact sample size/unit, protocol condition, and uncertainty estimate.
- [ ] Every new experiment passed raw-sample and parser inspection (no silent bug or leakage).
- [ ] No methodological objection is answered solely with "we clarified the text."
- [ ] Unfavorable or null results are disclosed honestly and matched by narrowed claims.
- [ ] No defensive-bonsai deletion silently destroyed real-world ecological coverage.
- [ ] Every promised manuscript change names its exact section, table, figure, or appendix location.
- [ ] Gratitude padding, defensive hedges, and unverified assurances are stripped out.
- [ ] Response stays strictly within official venue length, anonymity, and link/PDF policies.

## Ecosystem Integration

`dialectical-paper-writing` works completely standalone for diagnosing arguments, designing experiments, rewriting manuscripts, and drafting rebuttals. When you also want dedicated tooling for publication visuals or LaTeX/build/rebuttal workspace management, it pairs cleanly with two companion open-source repositories:

- **[XingXingYuoos/academic-visual-craft](https://github.com/XingXingYuoos/academic-visual-craft):** Publication-grade statistical charts, restrained conceptual/architecture diagrams, and `booktabs` LaTeX table standards (useful for camera-ready figure redesign and rebuttal PDF figures when permitted).
- **[XingXingYuoos/paper-workbench](https://github.com/XingXingYuoos/paper-workbench):** Structured LaTeX workspace, compilation/audit scripts, and rebuttal management workflow aligned with numbered `W1/Q1` tracking.
