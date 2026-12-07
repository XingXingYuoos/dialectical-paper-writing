# Evidence, Methods, and Experiments

## Contents

1. [Pre-registered falsification and decision matrix](#pre-registered-falsification-and-decision-matrix)
2. [Data funnel transparency and ecological coverage](#data-funnel-transparency-and-ecological-coverage)
3. [Claim-test mapping](#claim-test-mapping)
4. [Method necessity](#method-necessity)
5. [Three pre-emptive reviewer-proof controls](#three-pre-emptive-reviewer-proof-controls)
6. [Experiment specification](#experiment-specification)
7. [Fair comparison, protocol separation, and leakage](#fair-comparison-protocol-separation-and-leakage)
8. [Ablation, sensitivity, and robustness](#ablation-sensitivity-and-robustness)
9. [Mandatory raw-sample and parser audit](#mandatory-raw-sample-and-parser-audit)
10. [Statistics and interpretation](#statistics-and-interpretation)
11. [Reproducibility and data governance](#reproducibility-and-data-governance)
12. [Minimum evidence planning](#minimum-evidence-planning)
13. [Failure modes](#failure-modes)

## Pre-Registered Falsification and Decision Matrix

Never jump straight into writing scripts or scaling multi-GPU sweeps without first clearing Gate 0 ([scientific-taste-and-anti-goodhart.md](scientific-taste-and-anti-goodhart.md)) and locking a **Hypothesis–Experiment–Decision Matrix**:

| Hypothesis / Competing accounts | Dedicated discriminating test | Primary metric & ecological coverage | `HARD GO` (scale up) | `PIVOT` (re-anchor) | `HARD KILL` (stop investment) |
|---|---|---|---|---|---|
| Preferred account vs. strongest competing account(s) | Single test whose predictions diverge between accounts | Quantitative effect size, uncertainty, and retained raw-population share | Quantitative threshold + statistical significance + intact ecological coverage | Mixed/reversed signal or thin residual signal requiring problem-level re-anchoring | Threshold unmet, core premise falsified, or effect shrinks to negligible residual |

Enforce two execution gates before committing large compute:

1. **Gate 0 Value Veto:** If stripping away prior papers leaves only an ultra-thin historical incremental residual, flag `PIVOT / KILL` immediately. Do not add extra ablations, extra baselines, or heavier math to disguise weak real-world value.
2. **Fail-Fast Cheap Falsification Gate:** Before scaling across multiple backbones, full datasets, or large benchmarks, run the cheapest de-confounding probe (CPU or short single-GPU sanity check) designed to kill a wrong or brittle hypothesis within hours rather than weeks.

Cut any planned experiment that cannot distinguish between at least two competing accounts.

## Data Funnel Transparency and Ecological Coverage

Whenever an experiment filters, cleans, deduplicates, or subsets data, publish a complete **data funnel**:

| Filtering step | Rule applied | Removed count | Retained count (`n`) | Share of raw target population (`%`) |
|---|---|---|---|---|

Enforce the **Anti-Defensive-Bonsai Rule**:

- Never prune a frequent real-world phenomenon down to a tiny sterile tail (for example, `0.01%`–`0.1%` of the raw corpus) solely to eliminate an edge-case reviewer objection.
- Whenever cumulative filtering causes severe ecological coverage loss, trigger a hard stop and hand the `purity vs. ecological coverage` tradeoff to the human author.
- Prefer **orthogonal control arms + stratified reporting** over deleting realistic samples that contain confounders.

## Claim-Test Mapping

Build one row for every decision-relevant claim:

| Claim | Provenance/status | Preferred account prediction | Competing account prediction | Minimum discriminating test | Metric | Allowed conclusion | Failure meaning |
|---|---|---|---|---|---|---|---|

Reject a claim when no observable result could weaken it. Downgrade it to a framing statement when it is not empirically testable in the current study.

Distinguish claim types:

| Claim type | Minimum useful evidence |
|---|---|
| Existence of a phenomenon | Descriptive or minimal controlled diagnostic with a defined comparator |
| Replication or generality | Multiple independent datasets, cohorts, settings, or seeds (ideally including a frozen external cohort) |
| Method utility | Fair benchmark comparison under matched resources and paired controls |
| Component necessity | Stepwise single-variable removal or replacement against a simpler alternative |
| Proposed mechanism | Diagnostic proxy plus an alternative-mechanism test and structural negative control |
| Boundary condition | Stratification, interaction, sensitivity, stress test, or failure case |
| Causal effect | A design supporting intervention or justified causal identification |
| Practical value | Performance plus cost, latency/memory overhead, reliability, and deployment assumptions |

Performance improvement alone normally establishes empirical utility, not why the method works.

## Method Necessity

For each module or design choice, record:

| Field | Question |
|---|---|
| Problem pressure | What specific failure or contradiction requires a response? |
| Input and output | What information enters and what representation or decision leaves? |
| Position | Where does the component act in training and inference? |
| Proposed process | Through what intermediate change should it help? |
| Simpler alternative | Could normalization, reweighting, calibration, or a standard baseline solve it? |
| New risk | Leakage, instability, compute, tuning, bias, or information dependence? |
| Positive prediction | What pattern should appear if the rationale is correct? |
| Failure prediction | What result would show the component is unnecessary or harmful? |
| Verification | Which experiment distinguishes these outcomes? |

Do not treat module count, mathematical notation, or a new acronym as contribution strength.

## Three Pre-Emptive Reviewer-Proof Controls

Build these three controls into the **initial experimental design** rather than waiting for rebuttal:

1. **Confounder-Decoupling Orthogonal Arm:**
   - Decouple shallow or structural confounders (input length, item position, prompt/template format, dataset identity, pre-aggregation shortcuts, random regrouping, zero-intervention ablation) orthogonally rather than deleting hard samples.
   - Use **within-item paired deltas** when comparing behavioral metrics (such as reasoning length, latency, or confidence); never compare unmatched difficulty buckets directly.
   - Ban confounded composite metrics that change two independent variables at the same time.
2. **Structural Negative Control ($\Delta \approx 0$):**
   - Apply the intervention to a model, branch, or condition where the proposed mechanism is theoretically inactive or unconsumed.
   - Measuring $\Delta \approx 0$ rules out pipeline bugs, unintended leakage, and random-seed noise as drivers of the main gain.
3. **Selectivity / Complementarity Control (Zero Harm on Clean Inputs):**
   - For any intervention, mitigation, or routing mechanism that fixes failure/conflict cases, verify **zero degradation (non-inferior preservation)** on clean, valid, or complementary inputs.
   - This directly closes the objection that a method "cheats" by blindly suppressing one input channel or abstaining aggressively.

### Closed-loop diagnostic-to-intervention verification

When a paper starts with a controlled diagnostic (for example, a $2\times 2$ factorial decomposition quantifying a transfer or shortcut pathology), re-measure that **exact diagnostic metric** after applying the intervention. Showing both downstream gain and direct reduction of the diagnosed pathology closes the scientific loop.

## Experiment Specification

Specify every proposed experiment with:

```text
claim to test
independent variable or intervention
dependent variable
controlled conditions
comparison objects
information and compute budgets
evaluation unit and metric
expected result under the preferred account
expected result under the strongest alternative
counterexample or failure case
meaning of positive, null, mixed, and reversed outcomes
conclusion the experiment cannot establish
```

An experiment is weak when all plausible explanations predict the same result.

Do not default to "add more experiments." Add an experiment only when it closes a specific claim–evidence gap or distinguishes competing accounts.

## Fair Comparison, Protocol Separation, and Leakage

Audit every pipeline for:

- train, validation, and test partition unit (strictly disjoint by subject, patient, hospital, site, or independent study; deduplicate repeated visits from the same individual/study);
- temporal, sequence, stimulus, and dataset overlap;
- per-fold isolated estimation of all preprocessing statistics, normalization, clustering, prototypes, thresholds, early stopping, and model selection (never touch test data);
- target-domain labels, metadata, or unlabeled context available at inference;
- strictly paired baselines (same backbone/weights, initialization, frozen layers, optimizer, early stopping, input length/padding, polarity/option balance, compute, and tuning budget);
- repeated runs and seed allocation;
- post-hoc exclusion or selective setting choice.

### Explicit training-time vs. inference-time protocol naming separation

State training-time and inference-time information conditions separately, and **never share one ambiguous method name across distinct information regimes**.

- For example, never combine strict source-only domain generalization (using only source data at training time) and offline/online test-time adaptation (reading unlabeled target inputs at inference time) under one umbrella label.
- Assign explicit, distinct names (such as `Method-Env` vs. `Method-Cal`, or `Method-Src` vs. `Method-TTA`) and state permitted test-time inputs in every table header and caption.

For clinical or subject-based data, default to subject-disjoint evaluation unless the task definition justifies another unit.

## Ablation, Sensitivity, and Robustness

### Stepwise single-variable ablation

Order ablation rows by progressive conceptual granularity so each row changes **exactly one factor**, answering one targeted question:

- Is the component necessary?
- Is the proposed process necessary, or would a simpler substitute (such as random regrouping or zero-intervention scaling) work?
- Does component order or interaction matter?
- Does the component help specifically in the settings predicted by the mechanism?

Hold training budget, tuning effort, data, backbone, and evaluation protocol constant whenever possible.

Interpret outcomes explicitly:

| Outcome | Possible meaning |
|---|---|
| Removal consistently hurts in predicted settings | Supports component utility and conditional necessity |
| Removal hurts everywhere equally | Utility may be real, but the proposed condition is unsupported |
| Simple substitute matches performance | Original component may be unnecessary |
| Full method helps only after extra tuning | Comparison or claimed mechanism requires re-evaluation |
| Removal improves some settings | Trade-off, interaction, or reversal condition exists |

### Sensitivity and robustness

Vary parameters linked to a scientific or operational assumption. Do not sweep values only to fill a figure.

Report stability across seeds, datasets, subjects, cohorts, splits, or acquisition conditions according to the claim scope. When feasible, validate generalizability on a fully frozen independent external cohort. Include failure cases when they define a boundary.

## Mandatory Raw-Sample and Parser Audit

> **Iron rule:** The more astonishing a result looks (for example, an abrupt `+15 pt` jump or a `-40 pt` collapse), the faster you must suspect a bug, data leakage, or prompt/parser artifact.

Never draw conclusions from aggregate score tables alone. After every core experimental run:

1. Inspect **random samples** AND **targeted extreme/error cases** across raw inputs, raw model outputs, and parsed predictions.
2. Verify there is no silent truncation, regex/JSON extraction failure, label inversion, formatting cue leakage, or broken join key.
3. Report parser failure or invalid-output rates explicitly alongside main metrics.

## Statistics and Interpretation

Choose the analysis unit that matches the claim. Do not treat correlated windows or trials from one subject as independent subjects.

Report when applicable:

- number of independent units (`n`);
- central tendency and dispersion;
- confidence intervals or uncertainty estimates (e.g., subject- or cluster-level paired bootstrap 95% CI, explicitly distinguished from training-seed variance);
- statistical test and assumptions (e.g., paired Wilcoxon signed-rank, McNemar, or permutation tests);
- correction for multiple comparisons (e.g., Holm–Bonferroni);
- effect size;
- seed or restart aggregation;
- missing data, parser failure, and exclusion rules.

Use `significant` only for supported statistical significance with its test reported. Do not equate a non-significant result with evidence of no effect without considering statistical power and interval width.

Do not describe an average improvement as improvement for every dataset, subject, or run.

## Reproducibility and Data Governance

### Reproducibility manifest

Check and record:

- dataset versions, acquisition criteria, and split/subject hash verification (e.g., SHA-256 of splits and base checkpoints to prevent cross-fold misloading);
- preprocessing order and per-fold normalization range;
- label mapping, data funnel, and exclusion rules;
- random seeds and deterministic settings;
- model architecture, initialization, loss functions, optimizer, learning rate, schedule, batch size, and epochs;
- search space, tuning budget, and selection criterion;
- hardware, precision, clustering/prototype initialization, and restart count;
- inference procedure, permitted test-time information, and raw per-instance prediction dumps;
- metric implementation, aggregation, software versions, and code availability.

Place noncentral engineering details in Methods, an appendix, or the repository rather than polluting the Abstract or Introduction.

Never report that code ran, a result reproduced, or a plot was generated unless it was actually executed and checked. Code–paper disagreement is a scientific blocker, not a wording issue.

### Data governance, DUA, and privacy guardrail

- **Restricted or DUA-governed data** (such as protected clinical cohorts or datasets subject to Data Use Agreements) must **never** be transmitted to third-party external APIs lacking explicit zero-data-retention (ZDR) and DUA authorization.
- Default to local, on-premise open models whenever working with restricted or sensitive records, and verify compliance before executing any inference script.

## Minimum Evidence Planning

Prioritize experiments by decision value:

1. Clear Gate 0 (verify real-world demand and reject ultra-thin residuals).
2. Fix validity threats: leakage, unfair comparisons, wrong evaluation units, parser bugs, or broken implementation.
3. Run the fail-fast cheap falsification probe to establish or kill the central phenomenon.
4. Test the simplest alternative and confounder-decoupling orthogonal control.
5. Distinguish the preferred mechanism with structural negative and selectivity controls.
6. Test the most consequential boundary, failure region, or external cohort.
7. Add secondary analyses only when each directly authorizes, revises, or removes a specific sentence in the paper.

## Failure Modes

- Skipping Gate 0 and stacking ablations to disguise an ultra-thin historical incremental residual.
- Designing experiments after writing a strong conclusion and using them only for confirmation.
- Pruning realistic data into a sterile defensive bonsai without reporting the data funnel.
- Trusting an astonishing jump without auditing raw inputs, raw outputs, and parser extractions.
- Sharing one ambiguous method name across training-time source-only and inference-time target-adaptive protocols.
- Using dual-variable confounded composite metrics or comparing unmatched difficulty buckets.
- Adding baselines that are weak, outdated, or unfairly tuned.
- Calling a component ablation a mechanism test without an alternative prediction or negative control.
- Reporting only the best seed or favorable datasets, or mixing dataset-, subject-, and sample-level conclusions.
- Sending DUA-protected or private clinical records to unauthorized external APIs.
- Treating an implementation bug as a limitation that prose can solve.
