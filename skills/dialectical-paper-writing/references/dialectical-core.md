# Dialectical Research Core

## Contents

1. [Gate 0: real-demand-first value check](#gate-0-real-demand-first-value-check)
2. [Operational definition](#operational-definition)
3. [Provenance and evidence status](#provenance-and-evidence-status)
4. [Argument construction](#argument-construction)
5. [Reference-paper fusion](#reference-paper-fusion)
6. [Phenomenon, mechanism, and conditions](#phenomenon-mechanism-and-conditions)
7. [Discriminating evidence and synthesis](#discriminating-evidence-and-synthesis)
8. [Failure modes](#failure-modes)
9. [Completion test](#completion-test)

## Gate 0: Real-Demand-First Value Check

Before applying dialectical refinement to a paper, verify that the core problem deserves methodological rigor. See [scientific-taste-and-anti-goodhart.md](scientific-taste-and-anti-goodhart.md) for the full Gate 0, AI capability boundary, and Anti-Defensive-Bonsai rules.

Check two prerequisites first:

1. **Real-world demand:** The problem enters from a genuine clinical, scientific, deployment, or high-frequency system pain point—not only from a gap between two prior papers.
2. **Community core question:** A reviewer outside the narrow sub-niche can state in one sentence which default assumption or unit of analysis is challenged and why it matters to the broader academic community.

**Reject ultra-thin historical incremental residuals** (narrow crevices carved solely between prior papers that solve no real-world pain point and form no persuasive community question). Apply the **No Complexity-Masking Iron Law**: if a premise fails Gate 0, STOP polishing methodology, stacking equations, or adding ablations; flag **`PIVOT / KILL`** and propose problem-level re-anchoring options to the human author instead of disguising thin value with technical complexity.

## Operational Definition

Treat dialectics as a disciplined comparison of explanations under evidence. Use this sequence:

```text
Gate 0: real-world demand & community core question (anti-residual veto)
-> concrete object, analysis level, and ecological prevalence
-> dominant expectation and its valid domain
-> observation, counterevidence, trade-off, or competing explanation
-> process that could generate the different patterns
-> conditions under which each account applies
-> evidence that distinguishes the accounts
-> bounded synthesis
-> remaining uncertainty and falsifier
```

Do not reduce this to a rhetorical “thesis-antithesis-synthesis” template. A synthesis must state what remains valid, what is rejected, which condition changes the outcome, and what evidence supports that boundary.

Use one of these relationship labels when comparing accounts:

- `conflict`: both make incompatible predictions for the same object and condition;
- `complement`: each explains a different part of the same process;
- `different level`: the accounts concern different units, such as subject and dataset;
- `different condition`: each applies under a different observable state;
- `temporal transition`: each describes a different stage;
- `trade-off`: improvement on one objective produces a cost on another;
- `unresolved`: current evidence cannot distinguish them.

Do not call two accounts contradictory merely because they use different terminology.

## Provenance and Evidence Status

Track provenance separately from truth status.

### Provenance

| Label | Source | Allowed use |
|---|---|---|
| `R` | Reference paper or supplied external material | Transfer logic or verified facts with attribution; never call it the user's idea |
| `U` | User's draft, notes, code, data, or explicit instruction | Preserve authorship and technical meaning |
| `S` | Structure synthesized from `R` and `U` | Present as a synthesis, not an established result or automatic user contribution |
| `A` | New AI proposal | Mark as unverified, proposed, or to be tested |

### Epistemic status

| Status | Meaning | Writing rule |
|---|---|---|
| `recorded` | Directly locatable in supplied material | Report with its actual scope |
| `externally verified` | Checked against a reliable primary or official source | Cite or record the verification source |
| `inferred` | Reasonable interpretation not directly established | Use evidence-bounded interpretation language |
| `untested` | Candidate mechanism, condition, method, or prediction | Label as hypothesis, proposal, or planned test |

A user idea may be untested. A reference result may be recorded but inapplicable to the user's setting. Never let provenance substitute for evidence status.

## Argument Construction

Create the following map internally for short tasks or as `dialectical_argument_map.md` for long tasks:

| Field | Required content |
|---|---|
| Gate 0 verdict | Real-world demand, community core question, anti-residual check (`PASS` / `PIVOT` / `KILL`) |
| Object and scope | Unit, population, ecological prevalence, dataset, task, stage, and information setting |
| Dominant expectation | Strongest fair version and where it works |
| Tension | Observation or alternative the expectation does not explain well |
| Relationship | Conflict, complement, level, condition, transition, trade-off, or unresolved |
| Preferred mechanism | Stepwise process and observable intermediate state |
| Competing mechanism | Strongest viable alternative, not a straw man |
| Conditions | Support, dominance, reliability, and reversal conditions |
| Discriminating evidence | Result patterns that differ between accounts |
| Falsifier | Observation that would materially weaken the preferred account |
| Bounded synthesis | What the evidence resolves and what remains open |

Start from the concrete object. Do not begin with “few studies have examined X” unless the missing study corresponds to a real unresolved observation or capability.

Ask:

1. What normally should happen?
2. What actually happens, for which unit, and under which setting?
3. Why is the difference scientifically consequential?
4. Which explanations could produce it?
5. What result would look different under those explanations?
6. What can the current study establish?

## Reference-Paper Fusion

For each reference, extract:

- problem and unit of analysis;
- central assumption;
- proposed mechanism;
- method role;
- evidence and controls;
- boundary conditions;
- limitations and untested claims.

Compare the reference and user study at the same level. Then classify each element:

| Decision | Meaning |
|---|---|
| Transfer | The research logic or control principle applies with justified adaptation |
| Reject | The premise, information access, data structure, or objective is incompatible |
| Revalidate | The idea is plausible but requires evidence in the user's setting |
| Preserve user path | The user's problem requires a different mechanism or design |

When `R` and `U` conflict:

1. state the conflicting propositions;
2. identify the premise required by each;
3. compare data, information, and evaluation conditions;
4. identify a discriminating observation or experiment;
5. form `S` only after the comparison;
6. keep any new `A` proposal visibly untested.

Do not create originality by renaming reference components, stacking modules, or copying a contribution structure whose problem does not match the user's study.

## Phenomenon, Mechanism, and Conditions

### Phenomenon

Specify:

- unit;
- measurable pattern;
- comparator or expected pattern;
- scope and frequency;
- direct evidence location.

A useful phenomenon creates a question. “Performance decreases across domains” is too broad unless the decrease has a pattern that challenges an existing assumption.

### Mechanism

Write a process:

```text
input or pressure -> intermediate change -> system response -> observed outcome
```

Name an observable proxy, competing mechanism, and falsifying result. Avoid labels such as “better representation” unless the intermediate process is specified and tested.

Use causal verbs only when the design supports causal inference. Otherwise use `is associated with`, `is consistent with`, `supports`, or `suggests` according to the evidence.

### Conditions

Define conditions that alter the mechanism:

| Type | Question |
|---|---|
| Support | What resource, signal, overlap, or sample size must exist? |
| Dominance | When should this mechanism matter more than alternatives? |
| Reliability | When can the mechanism be estimated or activated correctly? |
| Reversal | When could the same intervention fail or hurt? |

Turn a boundary into a prediction when evidence permits:

```text
If [observable condition] decreases or changes, [mechanism] should weaken because [process], so [outcome] should approach or cross [comparator].
```

Do not fabricate a threshold. Label conditions as predicted, exploratory, or proposed for future testing.

## Discriminating Evidence and Synthesis

An experiment is discriminating only when competing accounts predict different observable patterns. If every account predicts “performance improves,” the experiment establishes utility but not mechanism.

For each central claim, specify:

| Account | Expected result | Result that weakens it |
|---|---|---|
| Preferred account | | |
| Strongest competing account | | |

Form the synthesis only after reviewing positive, null, mixed, and reversed outcomes. Use this structure:

```text
Evidence supports [account or relation] under [tested conditions].
[Alternative] remains viable for [unresolved pattern or setting].
The relationship weakens, disappears, or reverses when [condition].
The study therefore establishes [bounded conclusion], not [stronger unsupported conclusion].
```

## Failure Modes

- Pursuing an ultra-thin historical incremental residual carved solely between prior papers.
- Masking lack of real value by stacking methodological patches, equations, or defensive ablations.
- Pruning a real-world phenomenon into a sterile defensive bonsai (tiny ecological coverage) to block edge-case objections.
- Manufacturing a contradiction to make the story dramatic.
- Hiding what the dominant account explains correctly.
- Replacing a mechanism with a method-component name.
- Treating a limitation list as condition analysis.
- Selecting conditions after seeing results but writing them as predictions.
- Testing only the favorable side of a trade-off.
- Treating a performance gain as proof of the proposed mechanism.
- Hiding negative or null evidence relevant to the central claim.
- Producing a synthesis without counterevidence or a falsifier.
- Losing `R/U/S/A` provenance during rewriting or translation.

## Completion Test

Do not consider the argument ready until a reader can recover:

0. why the problem passes Gate 0 (real-world demand + community core question, not a thin residual);
1. the concrete object, analysis level, and ecological prevalence;
2. the dominant expectation;
3. the real tension or strongest alternative;
4. the proposed mechanism;
5. the conditions under which each account applies;
6. evidence that distinguishes the accounts;
7. the bounded synthesis;
8. what remains unverified and what would falsify the preferred explanation.
