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
10. [Captions and reviewer responses](#captions-and-reviewer-responses)
11. [Editing and compression](#editing-and-compression)

## Paper-Wide Alignment

Keep one controlling argument across the manuscript:

```text
background -> concrete problem -> research puzzle -> hypothesis or design response
-> method -> experiment -> result -> interpretation -> boundary
```

Check the following before local editing:

- Does the Introduction ask the question that Methods addresses?
- Does each Results subsection test a promise from the Introduction?
- Does Discussion interpret those results rather than introduce a different paper?
- Does the Conclusion stay within the verified evidence?
- Do title and abstract describe the same unit, setting, and contribution?

Give each paragraph one primary rhetorical job. Combine jobs only when their dependency is clear.

## Title

Make the title identify the research object, relation, or design contribution without promotional evaluation. Avoid claiming mechanism, generality, or superiority unless the study establishes it.

Prefer concrete nouns and tested relations. Do not use `novel`, `robust`, `generalizable`, or `state-of-the-art` as substitutes for content.

## Abstract

Use a compact sequence:

```text
problem and setting
-> unresolved observation or limitation
-> design response
-> evaluation protocol
-> principal quantitative or qualitative finding
-> evidence-bounded implication
```

Put the verified result before a generic statement of significance. Preserve critical scope such as unseen datasets, subject-level evaluation, retrospective cohorts, or source-only information.

Remove literature surveys, untested mechanisms, new caveats, and promotional closing sentences from the abstract.

## Introduction

### Begin with a puzzle

Build necessity through an expectation and an observation that strains it:

```text
accepted expectation
-> concrete observation or failure pattern
-> why the standard explanation is incomplete but partly valid
-> research question
-> proposed mechanism and serious alternative
-> boundary conditions
-> design response and testable promises
```

Do not rely on this weak pattern:

```text
X is important. Prior work studies X. Few studies consider Z. We study Z.
```

A literature gap becomes meaningful only when it leaves a real phenomenon unexplained or a necessary capability unmet.

### Make contributions testable

State contributions as claims that the paper later verifies:

- a phenomenon identified under a defined setting;
- a mechanism or design principle with corresponding diagnostic evidence;
- a method response whose necessity is tested against simpler alternatives;
- a condition, failure region, or scope boundary;
- an empirical result under a fair protocol.

Do not count method modules as separate contributions merely to lengthen the list.

## Related Work

Organize by explanations, assumptions, information access, or modeling commitments rather than chronology or author lists.

For each literature family, answer:

| Question | Required content |
|---|---|
| What does it explain? | Strongest fair account |
| What does it assume? | Data, information, label, or structural premise |
| What remains unresolved? | Specific pattern, not a generic omission |
| How does it relate to alternatives? | Conflict, complement, level, condition, trade-off |
| How does the current paper differ? | Problem, mechanism, or test—not renamed terminology |

Use a dialogue sequence:

```text
account A and its valid domain
-> unresolved pattern
-> account B and what it adds
-> relation between A and B
-> discriminating question
-> current paper's position
```

Avoid universal claims such as “all prior methods assume” unless the reviewed evidence supports them.

## Methods

Explain why before how. For each major choice, use:

```text
problem pressure
-> design choice
-> process by which it should help
-> simpler or plausible alternative
-> trade-off or new risk
-> implementation
-> experiment that tests the rationale
```

Define inputs, outputs, position in the pipeline, training-time information, inference-time information, and failure assumptions.

Keep names consistent with mathematics and code. If implementation and prose disagree, report a blocker instead of hiding it with vague wording.

Use equations to define quantities or operations, not to make a standard step appear original.

## Results

### Translate data into a scientific statement

Use this sequence:

```text
question or prediction
-> comparison and direct evidence
-> observed pattern
-> evidence-bounded interpretation
-> relevant counterevidence, condition, or anomaly
```

Lead with the finding or comparison. Report exact values, uncertainty, and evaluation unit when available. Do not write only “H1 is supported” or narrate every table cell.

Distinguish:

- average improvement from improvement in every setting;
- statistical significance from practical magnitude;
- dataset-level patterns from subject-level patterns;
- model behavior from a biological or theoretical mechanism;
- utility from causal or mechanistic proof.

Explain null, mixed, or reversed outcomes when they affect the central claim. Do not treat them as threats to be hidden.

### Ablation and sensitivity

State which claim each ablation tests. Explain what is removed or replaced, what remains controlled, and how different outcomes change the interpretation.

A list of component removals without an explanatory target is not a strong ablation study.

## Discussion and Limitations

Return to the opening puzzle:

1. state what the results resolve;
2. explain the supported process without exceeding the evidence;
3. compare the strongest surviving alternative;
4. state where the relation strengthens, weakens, fails, or reverses;
5. centralize genuine limitations;
6. identify the smallest evidence needed to resolve what remains.

Do not repeat the Results in abstract language. Do not list every imaginable alternative. Analyze alternatives that are scientifically plausible and consequential.

State scope as a fact: tested datasets, cohort, protocol, population, task, stage, and information condition. Avoid generic statements that findings “should be interpreted with caution.”

## Conclusion

Summarize verified findings and exact scope. Do not introduce a new mechanism, experiment, limitation, or application claim.

Prefer:

```text
Under [tested setting], [method or study] established [supported result].
The evidence supports [bounded interpretation] when [condition].
```

Do not claim that a local empirical improvement “paves the way” for broad deployment or theory.

## Captions and Reviewer Responses

### Captions

Make each caption independently interpretable:

- identify variables, comparison, direction, unit, and protocol;
- define abbreviations not obvious from the figure;
- distinguish plotted observation from interpretation;
- avoid claiming more than the figure tests.

### Reviewer responses

Use:

```text
review concern -> decision -> manuscript action -> evidence or rationale
-> exact location -> remaining factual boundary
```

Remove gratitude formulas, emotional defense, and repeated assurances when they add no information. If the reviewer identifies an overclaim, revise the manuscript claim directly.

## Editing and Compression

When shortening text:

1. delete repetition;
2. delete empty transitions and metadiscourse;
3. merge overlapping background;
4. replace vague summaries with one concrete statement;
5. preserve causal qualifiers, scope, comparison objects, and necessary conditions.

When rewriting a paragraph:

- identify its function, central claim, evidence source, and dependency on surrounding text;
- fix logic and information order before sentence style;
- preserve facts and technical meaning, not the original syntax;
- return a complete replacement paragraph that can be inserted directly.

Do not increase complexity to sound academic. Prefer accurate, restrained, natural, and compact prose.
