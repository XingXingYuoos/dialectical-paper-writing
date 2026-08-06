# Dialectical Paper Writing

**Reconstruct the argument before polishing the prose.**

[简体中文](README.zh-CN.md) · English

> A strong paper does not win by sounding certain. It lets the reader see a concrete problem, compare serious explanations, inspect the evidence, and understand exactly where the conclusion holds.

`dialectical-paper-writing` is an open-source Codex Skill for research design, manuscript construction, deep revision, bilingual academic writing, and iterative peer review. It treats writing as the visible form of research reasoning: the paper must connect its question, mechanism, method, experiments, results, and conclusion through one evidence-bounded chain.

It is not a polishing prompt, a contribution generator, or a machine for adding experiments. When the scientific logic is weak, it diagnoses the break before changing the language.

## Why this Skill exists

Many manuscripts are locally fluent and globally disconnected. The Introduction names one gap, the method solves another problem, the experiments report aggregate performance, and the conclusion claims a mechanism that was never tested. More polished sentences cannot repair that structure.

This Skill changes the unit of work from the sentence to the **claim–evidence relationship**. It asks:

- What concrete observation makes the research necessary?
- Which dominant expectation does that observation strain?
- What serious alternative could explain the same pattern?
- Through what process should the proposed account operate?
- When should that process strengthen, disappear, or reverse?
- Which result would distinguish the accounts rather than merely show a gain?
- What is the strongest conclusion the available evidence permits?

The answers become the paper's spine. Language, section order, experiments, and reviewer responses must follow it.

## The core logic chain

**Six movements. Two decision gates. One feedback loop.**

<p align="center"><strong>GROUND · EXPLAIN · DISCRIMINATE · BOUND · DISPLAY · CONVERGE</strong></p>

```mermaid
flowchart TB
    subgraph GROUND["01 · GROUND THE OBJECT"]
        direction LR
        A(["Concrete object<br/>+ analysis level"]) --> B["Dominant expectation<br/>+ valid range"] --> C{{"Real tension<br/>or competing account"}}
    end

    subgraph DEPTH["02 · BUILD EXPLANATORY DEPTH"]
        direction LR
        D["Phenomenon<br/>what occurs"] --> E["Mechanism<br/>how it could occur"] --> F["Conditions<br/>when it holds, fails, or reverses"]
    end

    subgraph TEST["03 · FORCE THE ACCOUNTS TO DIVERGE"]
        direction LR
        G{"Different predictions?"}
        G -->|yes| H["Discriminating test"] --> I["Positive · null · mixed · reversed"]
        G -->|no| R["Redesign the test<br/>or narrow the claim to utility"]
        R -.-> G
    end

    subgraph BOUND["04 · BOUND THE KNOWLEDGE"]
        direction LR
        J["Bounded synthesis<br/>resolved · preserved · rejected · open"] --> K(["Falsifier<br/>+ open question"])
    end

    subgraph DISPLAY["05 · MAKE THE REASONING VISIBLE"]
        direction LR
        L["Display-first manuscript"] --> M["Finding → evidence → interpretation → boundary"]
    end

    subgraph REVIEW["06 · PRESSURE-TEST AND CONVERGE"]
        direction LR
        N{"Fresh reviewer pass"}
        N -->|two clean passes| O(["Narrative convergence"])
        N -->|external evidence blocker| P["Stop prose-only iteration"]
        N -->|major narrative defect| Q["Reopen the broken link"]
        Q -. after revision .-> N
    end

    GROUND ==> DEPTH ==> TEST ==> BOUND ==> DISPLAY ==> REVIEW

    classDef ground fill:#EAF2FF,stroke:#4F6BED,stroke-width:1.5px,color:#172554;
    classDef depth fill:#F2EAFE,stroke:#7C3AED,stroke-width:1.5px,color:#3B0764;
    classDef evidence fill:#E8F7F0,stroke:#16825D,stroke-width:1.5px,color:#064E3B;
    classDef synthesis fill:#FFF4D6,stroke:#B7791F,stroke-width:1.5px,color:#713F12;
    classDef writing fill:#FDECEF,stroke:#C2415D,stroke-width:1.5px,color:#831843;
    classDef review fill:#EEF2F6,stroke:#52606D,stroke-width:1.5px,color:#1F2937;
    classDef success fill:#DCFCE7,stroke:#15803D,stroke-width:2px,color:#14532D;
    classDef blocker fill:#FEE2E2,stroke:#B91C1C,stroke-width:1.5px,color:#7F1D1D;

    class A,B,C ground;
    class D,E,F depth;
    class G,H,I,R evidence;
    class J,K synthesis;
    class L,M writing;
    class N,Q review;
    class O success;
    class P blocker;

    style GROUND fill:#F8FAFF,stroke:#B9CCFF,stroke-width:1px
    style DEPTH fill:#FCFAFF,stroke:#D8C3FF,stroke-width:1px
    style TEST fill:#F6FCF9,stroke:#A7E2C8,stroke-width:1px
    style BOUND fill:#FFFCF3,stroke:#F1D58A,stroke-width:1px
    style DISPLAY fill:#FFF8FA,stroke:#F2B8C6,stroke-width:1px
    style REVIEW fill:#F8FAFC,stroke:#CBD5E1,stroke-width:1px
```

The diagram is a control system, not a one-way content conveyor. The first decision gate asks whether serious accounts can produce discriminating evidence by predicting different observations. If they cannot, the test must change or the claim must be narrowed to empirical utility. The second gate separates a repairable narrative defect from an evidence or implementation blocker.

### Five gates against shallow writing

| Gate | Passage criterion | Failure signal |
|---|---|---|
| Grounding | The concrete object, analysis level, dominant expectation, and real tension are explicit. | The paper has a topic or module, but no researchable problem. |
| Explanation | Phenomenon, mechanism, and conditions form a testable process. | A component name or “better features” is standing in for a mechanism. |
| Discrimination | Competing accounts imply different observable outcomes and receive a fair test. | The evidence shows only that performance changed. |
| Boundary | The synthesis names what is resolved, preserved, rejected, open, and falsifiable. | The conclusion becomes a compromise sentence or exceeds the design. |
| Convergence | Fresh reviews recover the same spine; remaining blockers are classified correctly. | More rewriting merely rotates synonyms around missing evidence. |

### The depth kernel: a three-layer onion

The sequence **phenomenon → mechanism → conditions** is the explanatory kernel inside the larger system.

| Layer | It must reveal | It fails when |
|---|---|---|
| **Phenomenon** | A measurable pattern relative to a comparator or expectation | The paper names a broad topic but no specific observation. |
| **Mechanism** | An intermediate process that could produce the pattern | A method component is presented as its own explanation. |
| **Conditions** | Where the process strengthens, weakens, disappears, or reverses | Limitations are listed without changing a prediction. |

Depth does not come from adding conceptual layers. It comes from making each layer observable, contestable, and connected to a test.

## Dialectics without theatrical opposition

Here, dialectics is an evidence-producing method—not a decorative thesis–antithesis–synthesis formula.

Two accounts may genuinely conflict, but they may also be complementary, operate at different levels, describe different stages, hold under different conditions, or expose a trade-off. The Skill classifies that relationship before attempting a synthesis. If no contradiction exists, it does not invent one.

A valid synthesis is therefore not a compromise sentence. It states:

1. what the dominant account still explains;
2. what the tension or counterevidence changes;
3. which mechanism can accommodate the observed pattern;
4. which condition determines the applicable account;
5. what remains unresolved and what evidence would decide it.

## Scientific integrity: two ledgers, not one

Every consequential proposition is tracked along two independent axes.

### Provenance

| Label | Origin | Rule |
|---|---|---|
| `R` | Reference paper or supplied external material | Learn its logic; do not present it as the user's contribution. |
| `U` | User draft, notes, code, data, or explicit instruction | Preserve authorship and technical meaning. |
| `S` | Structure synthesized from reference and user material | Present it as synthesis, not as an established result. |
| `A` | New AI proposal | Mark it as proposed, unverified, or requiring a test. |

### Evidence status

| Status | Meaning | Allowed treatment |
|---|---|---|
| `recorded` | Directly locatable in supplied text, code, table, figure, or log | Report within the recorded scope. |
| `externally verified` | Checked against a reliable primary or official source | Preserve the verification source. |
| `inferred` | A reasonable interpretation not directly established | Use bounded interpretive language. |
| `untested` | A candidate mechanism, condition, method, or prediction | Keep it visibly hypothetical or planned. |

These ledgers prevent a common authorship error: a user idea can be untested, while a published result can be real yet inapplicable to the user's setting. Source and truth status are never interchangeable.

## One argument, carried through the whole paper

The Skill rebuilds sections by their scientific function rather than editing them as isolated blocks.

| Section | Weak default | Target move |
|---|---|---|
| Title and Abstract | Announce a method and broad benefit | Name the object, problem pressure, response, principal evidence, and tested scope. |
| Introduction | Start from a generic literature gap | Begin with an expectation and a concrete puzzle; end with testable promises. |
| Related Work | List who did what | Stage a dialogue among explanations, assumptions, levels, and conditions. |
| Methods | Describe components in implementation order | Explain the pressure behind each choice, its mechanism, alternatives, cost, and test. |
| Experiments | Accumulate datasets, baselines, and ablations | Assign every experiment to a claim or competing prediction. |
| Results | Paraphrase tables or declare hypotheses supported | Show the question, comparison, numbers or pattern, interpretation, and boundary. |
| Discussion | Repeat gains and append limitations | Return to the opening tension, evaluate alternatives, and form the bounded synthesis. |
| Conclusion | Expand local findings into a general claim | State only what was verified and where it applies. |

This alignment creates a closed loop:

```text
research background
-> real problem
-> research gap
-> testable hypothesis
-> method design
-> experimental test
-> result interpretation
-> conclusion boundary
```

If any arrow breaks, the Skill reports the break before rewriting the affected section.

## Methods and experiments as tests of the argument

For every major design choice, the Skill asks for:

```text
problem pressure
-> design response
-> proposed mechanism
-> simpler alternative
-> cost or new risk
-> positive prediction
-> failure or reversal prediction
-> discriminating experiment
```

An additional module is not automatically a contribution. A performance improvement establishes empirical utility under the evaluated setting; it does not by itself prove why the improvement occurred.

An experiment enters the plan only with an interpretation contract:

| Field | Question |
|---|---|
| Claim | Which statement is this experiment meant to test? |
| Variables | What changes, and what remains controlled? |
| Comparator | Which baseline or competing account receives a fair test? |
| Metric | Can the measurement support the intended conclusion? |
| Positive result | What would it support—and what would it still not establish? |
| Null, mixed, or reversed result | Which assumption or mechanism would need revision? |
| Failure region | Where should the method stop helping or begin to hurt? |

The default is the **smallest discriminating test**, not “more experiments.”

### Evidence controls are part of the claim

An experiment can answer the intended question only when its information and comparison conditions are valid. The Skill therefore audits:

- data partitioning, preprocessing, normalization, and model-selection paths for leakage;
- information available during training, validation, adaptation, testing, and inference as separate conditions;
- baseline access to data, labels, compute, tuning budgets, and auxiliary resources for fairness;
- random seeds, restart counts, hyperparameter search, stopping rules, aggregation, and statistical procedures for reproducibility.

A polished narrative cannot rescue an invalid split or an unfair baseline. Implementation–paper disagreement is treated as a scientific blocker.

## Review that converges instead of circling

Deep revision uses fresh draft–review–revision cycles. Each review reads the current manuscript before consulting the previous verdict, then checks the strongest version of the claim against the strongest credible objection.

Issues are separated into:

- `FATAL`: the central claim is invalid, contradicted, leaked, or unsupported;
- `MAJOR`: a decision-relevant defect in logic, evidence, fairness, reproducibility, or scope;
- `MINOR`: a local reporting or clarity problem;
- `EXPRESSION`: the meaning is valid but obscured by wording or organization;
- `EXTERNAL-EVIDENCE`: prose cannot solve the missing experiment, implementation, source, policy, or author decision.

Three verdicts remain independent:

- **Narrative verdict:** can a reviewer recover the puzzle, mechanism, conditions, evidence, and bounded conclusion?
- **Submission verdict:** do verified experiments, implementation, reproducibility, ethics, and venue requirements support submission?
- **Translation verdict:** does the target language preserve the approved meaning while reading naturally?

Iteration stops when two fresh reviews find no unresolved fatal or major narrative defect, or when another prose pass would only rearrange sentences around a missing external input. Persuasive wording never upgrades empirical readiness.

## Display the research; do not defend it

Final prose follows a display-first order when the section permits:

```text
core finding -> direct evidence -> bounded interpretation -> necessary applicability boundary
```

The final cleanup removes self-defense, repeated disclaimers, empty metadiscourse, generic warnings, and stacked hedges that contribute no scientific proposition. It keeps one precise qualifier whenever probability, causality, universality, evidence status, or safety would otherwise change.

The goal is neither aggressive certainty nor ritual caution. It is calibrated visibility: readers should see the result, its support, and its limit without excavating them from rhetorical padding.

## Bilingual academic writing

Chinese–English work is part of the same research chain, not an afterthought. The source language remains the semantic authority unless the user explicitly approves a newer target-language claim.

The translation route preserves:

- every proposition and technical dependency;
- negation, comparison, contrast, condition, exception, and progression;
- causal strength and the distinction between observation, mechanism, and interpretation;
- dataset-, subject-, group-, and model-level conclusions;
- average versus universal claims;
- training-, validation-, test-, adaptation-, and inference-time information conditions;
- terminology, numbers, citations, symbols, labels, equations, and LaTeX commands.

The English pass removes literal Chinese syntax, promotional wording, empty connectors, noun stacking, and generated-language templates. A final back-check compares the cleaned English with the Chinese source—not with the first translation draft.

## What the Skill can do

| Route | Typical task | Primary output |
|---|---|---|
| `diagnose` | Test whether a research problem and motivation are real | Argument diagnosis and broken-link map |
| `idea-fusion` | Integrate reference papers with the user's prior ideas | Provenance-controlled synthesis and similarity risks |
| `method-design` | Design or audit a method architecture | Component rationale, alternatives, risks, and predictions |
| `experiment-design` | Build main, control, ablation, robustness, or generalization tests | Claim–test matrix and minimum evidence plan |
| `section-rewrite` | Rebuild an Abstract, Introduction, Methods, Results, or Discussion section | Complete replacement text based on a section blueprint |
| `full-paper` | Reconstruct a manuscript and review it repeatedly | Auditable writing package and converged narrative |
| `review-only` | Simulate a strict, fair peer review | Location-specific report with severity classes |
| `review-response` | Analyze comments and draft responses | Action ledger, revised text, and evidence-bounded reply |
| `translate` | Translate or audit Chinese–English research text | Natural target text plus fidelity controls |
| `code-latex` | Check research code, figures, reproducibility, or LaTeX | Verified implementation or complete file-level revision |

### Good fit

- The manuscript is fluent but its motivation, experiments, and conclusion do not align.
- Reference papers must inform the research without contaminating originality or authorship.
- A mechanism claim needs a serious alternative and a discriminating test.
- The user wants a complete paragraph or section rewrite rather than synonym replacement.
- Multiple reviewer cycles are needed to expose structural defects and converge.
- Chinese research content must become restrained, natural academic English without semantic drift.

### Not a substitute for

- missing data, unrun experiments, inaccessible implementation details, or author decisions;
- domain-specific statistical, clinical, legal, or ethical review where qualified expertise is required;
- current venue rules that have not been checked against official sources;
- evidence for novelty, causality, safety, or generalization that the study did not establish.

## Installation

Copy the Skill directory into a Codex skill-discovery location.

### PowerShell

```powershell
Copy-Item -Recurse -Force `
  .\skills\dialectical-paper-writing `
  "$HOME\.codex\skills\dialectical-paper-writing"
```

### macOS or Linux

```bash
cp -R skills/dialectical-paper-writing ~/.codex/skills/dialectical-paper-writing
```

Start a new Codex task after installation.

## Quick start

Diagnose the paper before rewriting:

```text
Use $dialectical-paper-writing to identify this paper's concrete object, dominant
expectation, real tension, strongest competing explanation, mechanism, conditions,
discriminating evidence, bounded conclusion, and falsifier. Report the broken links
before proposing revisions.
```

Rebuild a full manuscript through review convergence:

```text
Use $dialectical-paper-writing to reconstruct this manuscript around one evidence-bounded
argument. Align the Introduction promises, method rationale, experiments, Results, and
Discussion, then run fresh reviewer passes until narrative convergence or an external
evidence blocker is reached.
```

Translate with a fidelity back-check:

```text
Use $dialectical-paper-writing to translate this Chinese section into natural academic
English. Preserve the proposition set, logic, claim strength, scope, terminology, numbers,
citations, symbols, and LaTeX. Return only the final English after a fresh source back-check.
```

More task patterns are available in [examples/prompts.md](examples/prompts.md).

## Auditable long-form work

Short tasks keep their maps internal. Full-paper, multi-round, or bilingual projects can create `research_writing_output/` with:

- `source_ledger.md`
- `dialectical_argument_map.md`
- `claim_evidence_matrix.md`
- `section_blueprints.md`
- `rewrite_matrix.md`
- `review_cycles/`
- `translation/term_ledger.md`
- `translation/fidelity_audit.md`
- `final_audit.md`

Validate a complete package with:

```bash
python skills/dialectical-paper-writing/scripts/validate_work_product.py \
  research_writing_output --route full --min-review-rounds 2
```

Add `--translation` when bilingual artifacts are required.

## Repository map

```text
.
├── README.md
├── README.zh-CN.md
├── CONTRIBUTING.md
├── LICENSE
├── examples/
│   └── prompts.md
├── skills/
│   └── dialectical-paper-writing/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       │   ├── artifact-templates.md
│       │   ├── dialectical-core.md
│       │   ├── evidence-and-experiments.md
│       │   ├── review-and-convergence.md
│       │   ├── section-playbook.md
│       │   └── translation-and-language.md
│       └── scripts/
│           └── validate_work_product.py
└── tests/
```

The main `SKILL.md` holds the controlling workflow. Detailed protocols load only for the active route, keeping the Skill usable without flattening complex research work into generic advice.

## Validation

```bash
python -m unittest discover -s tests -v
```

The test suite verifies the required Skill files, frontmatter, UI metadata, local Markdown links, reference structure, bilingual README contract, and long-form work-product validator. GitHub Actions runs the same checks on pushes and pull requests.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). A useful contribution must change observable agent behavior, preserve source and evidence boundaries, and avoid duplicating guidance already owned by another file.

## License

Released under the [MIT License](LICENSE).
