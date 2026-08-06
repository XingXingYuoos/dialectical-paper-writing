# Evidence, Methods, and Experiments

## Contents

1. [Claim-test mapping](#claim-test-mapping)
2. [Method necessity](#method-necessity)
3. [Experiment specification](#experiment-specification)
4. [Fair comparison and leakage](#fair-comparison-and-leakage)
5. [Ablation, sensitivity, and robustness](#ablation-sensitivity-and-robustness)
6. [Statistics and interpretation](#statistics-and-interpretation)
7. [Reproducibility](#reproducibility)
8. [Minimum evidence planning](#minimum-evidence-planning)
9. [Failure modes](#failure-modes)

## Claim-Test Mapping

Build one row for every decision-relevant claim:

| Claim | Provenance/status | Preferred account prediction | Competing account prediction | Minimum discriminating test | Metric | Allowed conclusion | Failure meaning |
|---|---|---|---|---|---|---|---|

Reject a claim when no observable result could weaken it. Downgrade it to a framing statement when it is not empirically testable in the current study.

Distinguish claim types:

| Claim type | Minimum useful evidence |
|---|---|
| Existence of a phenomenon | Descriptive analysis with a defined comparator |
| Replication or generality | Multiple independent datasets, cohorts, settings, or seeds |
| Method utility | Fair benchmark comparison under matched resources |
| Component necessity | Removal or replacement against a simpler alternative |
| Proposed mechanism | Diagnostic proxy plus an alternative-mechanism test |
| Boundary condition | Stratification, interaction, sensitivity, stress test, or failure case |
| Causal effect | A design supporting intervention or justified causal identification |
| Practical value | Performance plus cost, reliability, and deployment assumptions |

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

Do not default to “add more experiments.” Add an experiment only when it closes a specific claim-evidence gap or distinguishes competing accounts.

## Fair Comparison and Leakage

Audit:

- train, validation, and test partition unit;
- subject, patient, sequence, site, dataset, and temporal overlap;
- preprocessing statistics and when they are estimated;
- target-domain labels, metadata, or unlabeled context available at inference;
- hyperparameter tuning and model-selection access;
- backbone, parameter count, compute, augmentation, pretraining, and data budget;
- early stopping and checkpoint selection;
- repeated runs and seed allocation;
- post-hoc exclusion or selective setting choice.

State training-time and inference-time assumptions separately. A method that uses target context at inference is not directly comparable with strict source-only domain generalization unless that information difference is explicit.

For medical or subject-based data, default to subject-disjoint evaluation unless the task definition justifies another unit.

## Ablation, Sensitivity, and Robustness

### Ablation

Each ablation must answer one question:

- Is the component necessary?
- Is the proposed process necessary, or would a simpler substitute work?
- Does component order or interaction matter?
- Does the component help the settings predicted by the mechanism?

Hold training budget, tuning effort, data, backbone, and evaluation protocol constant when possible.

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

Report stability across seeds, datasets, subjects, cohorts, splits, or acquisition conditions according to the claim scope. Include failure cases when they define a boundary.

## Statistics and Interpretation

Choose the analysis unit that matches the claim. Do not treat many correlated windows from one subject as independent subjects.

Report when applicable:

- number of independent units;
- central tendency and dispersion;
- confidence intervals or uncertainty estimates;
- test and assumptions;
- correction for multiple comparisons;
- effect size;
- seed or restart aggregation;
- missing data and exclusion rules.

Use `significant` only for statistical significance. Do not equate a non-significant result with evidence of no effect without considering power and interval width.

Do not describe an average improvement as improvement for every dataset, subject, or run.

## Reproducibility

Check and report:

- dataset versions and acquisition criteria;
- split construction and identifiers;
- preprocessing order and normalization range;
- label mapping and exclusion rules;
- random seeds and deterministic settings;
- model architecture and initialization;
- loss functions and weighting;
- optimizer, learning rate, schedule, batch size, and epochs;
- search space, tuning budget, and selection criterion;
- hardware and precision when relevant;
- clustering or prototype initialization and restart count;
- inference procedure and permitted test-time information;
- metric implementation and aggregation;
- software versions and code availability.

Place noncentral details in an appendix or repository rather than omit settings that affect reproduction.

Never report that code ran, a result reproduced, or a plot was generated unless it was actually executed and checked.

## Minimum Evidence Planning

Prioritize experiments by decision value:

1. Fix validity threats: leakage, unfair comparisons, incorrect units, or broken implementation.
2. Establish the central phenomenon.
3. Test the simplest alternative to the proposed method.
4. Distinguish the preferred mechanism from the strongest competitor.
5. Test the most consequential boundary or failure region.
6. Add generalization, complexity, or secondary analyses only when they support a stated claim.

For every proposed addition, state which sentence in the paper it would authorize, revise, or remove.

## Failure Modes

- Designing experiments after writing a strong conclusion and using them only for confirmation.
- Adding baselines that are weak, outdated, or unfairly tuned.
- Calling a component ablation a mechanism test without an alternative prediction.
- Reporting only the best seed or favorable datasets.
- Mixing dataset-level, subject-level, and sample-level conclusions.
- Ignoring inference-time information unavailable to baselines.
- Using extra experiments to compensate for an unclear research question.
- Treating an implementation bug as a limitation that prose can solve.
