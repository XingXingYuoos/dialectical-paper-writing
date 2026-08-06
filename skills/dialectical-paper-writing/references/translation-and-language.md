# Translation and Display-First Academic Language

## Contents

1. [Source-of-truth rule](#source-of-truth-rule)
2. [Translation passes](#translation-passes)
3. [Semantic fidelity](#semantic-fidelity)
4. [Natural academic English](#natural-academic-english)
5. [Generated-language control](#generated-language-control)
6. [Defensive-language cleanup](#defensive-language-cleanup)
7. [Evidence-strength vocabulary](#evidence-strength-vocabulary)
8. [LaTeX and terminology](#latex-and-terminology)
9. [Output and completion](#output-and-completion)

## Source-of-Truth Rule

Treat the supplied source language as the semantic source of truth unless the user explicitly states that the target language contains newer author-approved content.

Before translation, identify:

- section function;
- propositions and evidence sources;
- negation, comparison, condition, contrast, and progression;
- unit and analysis level;
- causal or associational strength;
- average, majority, local, or universal scope;
- method principle, implementation, observation, and interpretation;
- training-time and inference-time information;
- terminology, symbols, citations, and LaTeX tokens.

Do not translate a scientifically unstable claim into polished English before resolving or marking the underlying problem.

## Translation Passes

Run these passes in order:

1. **Scientific decomposition:** extract propositions, dependencies, evidence, allowed strength, and boundaries.
2. **Natural draft:** write by paragraph function and English information order rather than source syntax.
3. **Independent fidelity review:** compare the draft against the source afresh.
4. **Language and template review:** fix grammar, ambiguity, literal syntax, noun stacks, empty transitions, and repeated templates.
5. **Defensive-language cleanup:** move findings and evidence forward; remove empty defense and hedge stacks; state concrete boundaries.
6. **Technical integrity:** verify terms, numbers, formulas, commands, labels, citations, tense, and number.
7. **Dialectical back-check:** verify that alternatives, conditions, uncertainty, levels, and claim strength remain.

Return to the natural-draft pass when a later check finds meaning drift.

Do not revise correct English merely because another wording is possible.

## Semantic Fidelity

Check for:

- omitted propositions;
- added conclusions, mechanisms, advantages, or experiments;
- changed emphasis or logical dependency;
- enlarged or narrowed scope;
- lost qualifiers such as `may`, `usually`, `most`, `on average`, or `under the current setting`;
- association translated as causation;
- `indicate` or `suggest` strengthened to `prove`, `establish`, or `guarantee`;
- incorrect negation, condition, comparison, transition, or progression;
- confusion among dataset, subject, group, sample, and model levels;
- confusion among design principle, implementation, empirical observation, and theoretical explanation;
- changed training or inference assumptions.

Every target-language proposition must have a source counterpart or an explicitly approved reason for addition.

## Natural Academic English

Write accurate, compact, field-appropriate prose. Reorder or split source sentences when necessary, but preserve their dependency structure.

Prefer:

- explicit subjects and antecedents;
- one principal judgment per sentence;
- direct verbs;
- concrete comparison objects;
- controlled sentence length;
- consistent technical terms;
- numerical evidence instead of evaluative adjectives.

Avoid:

- word-for-word source order;
- unclear `this`, `it`, or `they` references;
- long chains of subordinate clauses;
- unnatural noun stacking;
- decorative transitions;
- literary, promotional, or conversational language;
- stylistic synonym substitution for technical terms.

For AAAI-style writing, prioritize information density, technical precision, and restrained claims. Do not make sentences complex merely to sound formal.

## Generated-Language Control

Review, rather than automatically ban, phrases such as:

- `It is worth noting that`
- `It should be emphasized that`
- `Remarkably`, `Notably`, or `Importantly`
- `These findings underscore`
- `This highlights the importance of`
- `plays a crucial/pivotal/vital role`
- `shed light on`, `pave the way for`, or `unlock the potential of`
- `a promising direction`
- `a robust and powerful solution`
- `Through extensive experiments, we demonstrate that`
- `Building upon this observation`
- `Motivated by the above findings`
- `By doing so, our method enables`
- repeated `thereby improving` or `which further enhances` constructions.

Delete or replace them when they only create tone, inflate contribution, or connect sentences without adding a relation.

Use `However`, `Moreover`, `Furthermore`, `Specifically`, and similar connectors only when the logic requires them.

Do not add `novel`, `first`, `state-of-the-art`, `substantial`, `remarkable`, `superior`, `robust`, `generalizable`, or `effective` without a source claim and corresponding evidence.

## Defensive-Language Cleanup

Write to display the scientific object, not to defend the author.

Prefer:

```text
core finding -> direct evidence -> bounded interpretation -> necessary boundary
```

Scan for:

- self-defense against an unspecified objection;
- repeated limitations or disclaimers;
- stacked hedges such as `may potentially suggest`;
- vague caution such as `should be interpreted with caution`;
- `cannot rule out other explanations` without a named alternative;
- apologetic openings such as `Although the results are promising`;
- `It should be noted` or `We do not claim` when the boundary can be stated directly.

Classify each candidate:

| Class | Action |
|---|---|
| Required qualifier | Retain one precise qualifier |
| Concrete scope | State the tested dataset, cohort, protocol, population, stage, or information condition directly |
| Empty defense or repetition | Delete |
| Real high-risk caution | State the causal, leakage, extrapolation, or clinical-safety risk and consequence specifically |

Do not add caution merely to sound rigorous. Preserve true uncertainty through correct claim strength, evidence status, and concrete scope.

If a claim is too strong, narrow it directly instead of appending a disclaimer. Never strengthen a claim while removing defensive language.

## Evidence-Strength Vocabulary

| Relation | Suitable wording |
|---|---|
| Direct measured result | `shows`, `reveals`, `improves`, `reduces`, or the exact comparison |
| Supported non-unique interpretation | `supports`, `indicates`, `suggests`, `is consistent with` |
| Untested explanation | `may reflect`, `may arise from`, `could be associated with` |
| Observational relation | `is associated with`, `correlates with` |
| Valid causal design | Causal wording naming the intervention and outcome |

Do not weaken a direct observation with `may`. Do not strengthen an interpretation with `demonstrates` when alternatives remain.

Use `significant` only for supported statistical significance.

## LaTeX and Terminology

Preserve exactly:

- citation keys and commands;
- labels and references;
- equations, variables, operators, and environment boundaries;
- method, model, and dataset names;
- abbreviations and user-approved terminology;
- numbers and units.

Protect LaTeX spans before translating prose. Compare protected-token inventories afterward. Do not translate citation keys, labels, variable symbols, or command names.

Maintain a terminology ledger for long work:

| Source term | Approved target term | Definition/context | User override | Locations checked |
|---|---|---|---|---|

Do not vary a technical term for stylistic variety.

## Output and Completion

Default to final target-language text only. Provide a bilingual table, issue list, or audit only when requested.

Do not finish until:

- every source proposition has a target counterpart;
- no unsupported target proposition remains;
- causality, scope, condition, comparison, negation, and analysis level match;
- terminology and LaTeX are intact;
- target prose is natural, restrained, and non-template-like;
- empty defense, repeated disclaimers, and hedge stacks are absent;
- each retained qualifier or boundary changes scientific meaning;
- the final cleaned text has been checked against the source again.
