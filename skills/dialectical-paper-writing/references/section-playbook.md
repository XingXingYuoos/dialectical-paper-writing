# Section Writing Playbook

## Contents

1. [Paper-wide alignment](#paper-wide-alignment)
2. [Title](#title)
3. [Abstract](#abstract)
4. [Introduction](#introduction)
5. [Related Work](#related-work)
6. [Methods](#methods)
7. [Results](#results)
8. [Discussion and Limitations](#discussion-and-limitations)
9. [Conclusion](#conclusion)
10. [Figures, tables, captions, and rebuttals](#figures-tables-captions-and-rebuttals)
11. [Editing and compression](#editing-and-compression)

## Paper-Wide Alignment

Keep one controlling argument across the manuscript:

```text
real-world demand (Gate 0) -> concrete problem -> research puzzle
-> diagnostic evidence -> hypothesis or design response
-> method -> experiment -> closed-loop result -> interpretation -> boundary
```

Check the following before local editing:

- Does the problem pass Gate 0 (real-world demand + community core question, not a thin residual)?
- Does the Introduction ask the question that Methods addresses?
- Does each Results subsection test a promise from the Introduction?
- Does Discussion interpret those results rather than introduce a different paper?
- Does the Conclusion stay within the verified evidence?
- Do title and abstract describe the same unit, protocol, and contribution?
- Are all abbreviations expanded on first use for cross-subarea reviewers?

Give each paragraph one primary rhetorical job. Combine jobs only when their dependency is clear.

## Title

Make the title identify the research object, core principle, or tested relation without promotional evaluation. Avoid claiming mechanism, generality, or superiority unless the study establishes it.

Strong top-venue patterns:

- `<Imperative Design Principle>: <Concrete Object & Setting>` (e.g., framing a crisp reusable principle paired with the exact task and regime);
- `<Direct Question or Tested Relation>` (naming the exact phenomenon or assumption under test).

Prefer concrete nouns and tested relations. Never use `novel`, `robust`, `generalizable`, `effective`, or `state-of-the-art` as substitutes for content.

## Abstract

Use a compact, display-first sequence:

```text
concrete setting and default assumption
-> sharp failure or unresolved tension (concrete mechanism, not vague nouns)
-> minimal design or diagnostic response
-> decisive evaluation protocol
-> 2-3 self-explanatory contrast numbers (scope-locked)
-> evidence-bounded implication
```

### Strict top-venue abstract discipline ("Surgical Restraint")

1. **Hard word budgets:**
   - ACL / EMNLP / NeurIPS / ICML / ICLR / AAAI: **`<= 180` words**.
   - Nature Portfolio / Science-style journals: **`<= 150` words** (concise Chinese summary: ~180–260 characters).
2. **Restraint on numbers and names:**
   - Keep only **2–3 decisive, self-explanatory contrast numbers** (or thought-experiment clarity where the experimental design itself carries the shock).
   - Never list a laundry roster of model names or pack 10+ minor sub-metrics and nested parentheticals into the abstract.
   - Never drop undefined bespoke metric acronyms; either move them to the main text or state their physical meaning in one plain phrase.
3. **Zero defensive engineering details:**
   - Evict random seed counts, SHA-256 checksums, leakage-audit patches, and rebuttal defenses to **Methods / Experimental Setup**. Display the finding; do not argue defensively in the abstract.
4. **Scope-locked precision:**
   - When sentence A introduces multiple datasets and sentence B reports a single-dataset number, explicitly lock the dataset/protocol scope in sentence B and state whether the remaining datasets reproduce the pattern.
   - Preserve critical operational scope (e.g., unseen participants, unseen domains, retrospective cohorts, source-only vs. test-time adaptation).
5. **No padding:** Remove literature surveys, untested mechanisms, promotional adjectives, and grand closing clichés.

## Introduction

### Begin with zero throat-clearing and a concrete puzzle

Open directly on the concrete physical, clinical, or computational tension—skip macro-background warm-ups ("In recent years, deep learning has achieved remarkable success..."). Within the first two sentences, give cross-subarea reviewers a clear physical definition of the task and expand every specialized acronym on first use.

Build necessity through an expectation and a controlled observation that strains it:

```text
default expectation (and why it makes sense)
-> concrete diagnostic observation or failure pattern
-> why the standard explanation is incomplete yet partly valid
-> core research question
-> proposed mechanism and strongest competing alternative
-> boundary conditions
-> design principle / response and testable promises
```

Do not rely on this weak residual pattern:

```text
X is important. Prior work studies X. Few studies consider Z. We study Z.
```

A literature gap is meaningful only when it reflects real-world demand and leaves a concrete phenomenon unexplained or a necessary capability unmet.

### Closed-loop diagnostic-to-intervention arc

Whenever the work introduces a method or mitigation, prefer a closed-loop progression:

1. Ground the tension in primary domain evidence and quantify the failure via a minimal controlled diagnostic experiment.
2. Derive a crisp, orthogonal, low-overhead principle targeting that diagnosed failure.
3. Promise (and deliver in Results) a re-measurement showing that the intervention reduces the exact diagnosed pathology alongside downstream gains.

### Make contributions testable

State contributions as claims the paper actually verifies:

- a reproducible phenomenon quantified under a defined protocol;
- a mechanism or design principle with discriminating diagnostic evidence;
- a lightweight, orthogonal method response tested against simpler alternatives;
- a condition, failure region, or scope boundary;
- empirical results under a fair, leakage-free protocol.

Do not count architecture submodules as separate contributions merely to inflate the list.

## Related Work

Organize into a **3-pillar thematic taxonomy** grouped by core assumptions, mechanisms, or information access—never a chronological author-by-author inventory. Keep each thematic pillar tight (typically ~100–130 words when page-bounded) and close **each pillar with one scalpel sentence** stating its structural difference from the current study.

For each literature family, answer:

| Question | Required content |
|---|---|
| What does it explain? | Strongest fair account |
| What does it assume? | Data, information, label, unit, or structural premise |
| What remains unresolved? | Specific pattern or real-world pressure, not a generic omission |
| How does it relate to alternatives? | Conflict, complement, level, condition, trade-off |
| Scalpel closing sentence | One crisp sentence isolating the structural difference from the current paper |

Avoid universal claims such as "all prior methods assume" unless the reviewed evidence establishes them.

## Methods

Explain **why** before **how**. For each major design choice, use:

```text
problem pressure
-> design choice
-> physical or computational process by which it should help
-> simpler or plausible alternative
-> trade-off or new risk
-> concise formulation and implementation
-> experiment that tests the rationale
```

### Physical-intuition-first concise equations

- Use equations to define quantities and operations cleanly—never pad with redundant theorems or heavy tensor notation merely to look formal.
- **Boundary-intuition rule:** Immediately after each core equation, include one plain sentence stating its physical meaning at natural boundary cases (for example, what the formulation reduces to when a scalar parameter equals `0` versus `1`).

### Explicit protocol boundaries

- Define inputs, outputs, pipeline position, training-time information, inference-time information, and failure assumptions explicitly.
- **Never conflate distinct operational regimes under one umbrella name.** If two variants require different test-time information (such as source-only regrouping versus unlabeled target calibration), give them distinct names throughout text, figures, and tables.
- Keep names and symbols 100% consistent with code. Report code–prose disagreement as a scientific blocker.

## Results

### RQ-driven structure and display-first paragraphs

Use direct **research questions (RQs)** or concrete empirical findings as Results subsection headings (e.g., *Does Profile-Guided Regrouping Improve Explicit Domain Generalization?* or *Does the Intervention Reduce the Diagnosed Confound?*) rather than generic labels (*Main Results*, *More Analysis*).

Follow this display-first paragraph order:

```text
core finding -> direct evidence -> bounded interpretation -> necessary applicability boundary
```

Lead with the finding or comparison. Report exact values, sample size (`n`), uncertainty (`95% CI` or multi-seed `SD`), and evaluation unit. Do not write only "H1 is supported" or mechanically narrate every table cell.

Distinguish:

- average improvement from improvement in every setting or subject;
- statistical significance from practical magnitude;
- dataset-level patterns from subject- or item-level patterns;
- model behavior from a causal, biological, or theoretical mechanism;
- empirical utility from mechanistic proof.

Report closed-loop re-measurement of the diagnosed pathology alongside downstream metrics, and present null, mixed, or reversed outcomes candidly whenever they affect the main synthesis.

### Ablation and sensitivity

State which claim each ablation tests. Present stepwise single-variable rows, name what remains controlled, include structural negative and selectivity controls where relevant, and explain how each outcome changes interpretation.

## Discussion and Limitations

Return directly to the opening puzzle:

1. state what the results resolve;
2. explain the supported process without exceeding the evidence;
3. compare the strongest surviving alternative;
4. state where the relation strengthens, weakens, fails, or reverses;
5. centralize genuine limitations as concrete operational facts (untested cohorts, streaming/latency limits, retrospective scope, unmodeled confounders);
6. identify the smallest evidence needed to resolve what remains.

Do not repeat Results in abstract language. Avoid generic filler ("findings should be interpreted with caution"). State scope directly: tested datasets, cohort, protocol, population, task, stage, and information condition.

## Conclusion

Summarize only verified findings and exact scope. Do not introduce a new mechanism, experiment, limitation, or deployment claim.

Prefer:

```text
Under [tested setting], [method or study] established [supported result].
The evidence supports [bounded interpretation] when [condition].
```

Never claim that a local empirical improvement "paves the way" for broad clinical or real-world deployment.

## Figures, Tables, Captions, and Rebuttals

### Self-contained captions

Make every figure and table caption independently interpretable without rereading the body text:

- identify variables, backbone/baseline, integration path, comparison direction, unit, sample size (`n`), uncertainty metric, and protocol regime;
- expand every non-obvious abbreviation and define symbol constraints;
- distinguish plotted observations from interpretation;
- never claim more than the visual actually tests.

### Restraint in tables and diagrams

- **Tables:** Prefer clean `booktabs` three-line tables (zero vertical rules), italic group headers when separating model families, explicit paired deltas, and `estimate ± 95% CI` or multi-seed variance in main or appendix tables. Use crisp `✓` / `✗` matrices for stepwise factor ablations.
- **Conceptual / architecture diagrams:** Keep diagrams scannable in ~10 seconds—use `<= 4` core semantic colors, generous whitespace, horizontal equations only (no rotated/vertical math), and explicit branch fork labels whenever paths are mutually exclusive (e.g., Path A vs. Path B).
- For dedicated publication-grade chart styling, diagram layout, and LaTeX table craftsmanship, pair with the optional companion skill [XingXingYuoos/academic-visual-craft](https://github.com/XingXingYuoos/academic-visual-craft).

### Reviewer responses and rebuttals

For live peer-review rebuttals, follow the complete numbered, table-driven protocol in [rebuttal-playbook.md](rebuttal-playbook.md).

## Editing and Compression

When shortening text:

1. delete repetition across adjacent sentences;
2. delete empty AI transitions, throat-clearing, and metadiscourse;
3. replace hollow abstract nouns with concrete physical/behavioral mechanisms;
4. move defensive engineering details from Abstract/Introduction to Methods;
5. preserve causal qualifiers, scope locks, comparison objects, and necessary conditions.

When rewriting a paragraph:

- identify its function, central claim, evidence source, and dependency on surrounding text;
- fix logic and information order before sentence style;
- preserve facts, numbers, citations, LaTeX, and technical meaning, not the original syntax;
- return a complete replacement paragraph that can be inserted directly.

Do not increase complexity to sound academic. Prefer accurate, restrained, concrete, and compact prose.
