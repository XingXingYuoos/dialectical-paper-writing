# Translation and Display-First Academic Language

## Contents

1. [Source-of-truth rule](#source-of-truth-rule)
2. [Translation passes](#translation-passes)
3. [Semantic fidelity](#semantic-fidelity)
4. [Concrete physics over hollow abstract nouns](#concrete-physics-over-hollow-abstract-nouns)
5. [Natural academic English and rhythm](#natural-academic-english-and-rhythm)
6. [Generated-language control (English and Chinese)](#generated-language-control-english-and-chinese)
7. [Defensive-language cleanup](#defensive-language-cleanup)
8. [Evidence-strength vocabulary and verb discipline](#evidence-strength-vocabulary-and-verb-discipline)
9. [LaTeX and terminology](#latex-and-terminology)
10. [Pre-release six-point red-line audit](#pre-release-six-point-red-line-audit)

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
2. **Natural draft:** write by paragraph function and target-language information order rather than source syntax.
3. **Independent fidelity review:** compare the draft against the source afresh.
4. **Concrete-prose and template review:** replace hollow abstract nouns with concrete physical/behavioral mechanisms; remove literal syntax, noun stacks, empty transitions, and AI opener chains.
5. **Defensive-language cleanup:** move findings and evidence forward; evict engineering defenses from abstracts/introductions; remove empty disclaimers and hedge stacks; state concrete boundaries.
6. **Technical integrity:** verify terms, numbers, scope locks, formulas, commands, labels, citations, tense, and number.
7. **Dialectical back-check:** verify that alternatives, conditions, uncertainty, levels, and claim strength remain.

Return to the natural-draft pass when a later check finds meaning drift. Do not revise already clear, accurate prose merely because another wording is possible.

## Semantic Fidelity

Check for:

- omitted propositions;
- added conclusions, mechanisms, advantages, or experiments;
- changed emphasis or logical dependency;
- enlarged or narrowed scope (including dataset scope drift between adjacent sentences);
- lost qualifiers such as `may`, `usually`, `most`, `on average`, or `under the current setting`;
- association translated as causation;
- `indicate` or `suggest` strengthened to `prove`, `establish`, or `guarantee`;
- incorrect negation, condition, comparison, transition, or progression;
- confusion among dataset, subject, group, sample, and model levels;
- confusion among design principle, implementation, empirical observation, and theoretical explanation;
- changed training or inference assumptions.

Every target-language proposition must have a source counterpart or an explicitly approved reason for addition.

## Concrete Physics Over Hollow Abstract Nouns

Even after removing exclamation marks and marketing words, drafts can still read like pseudo-academic AI prose when they hide actions behind vague nominalizations. Always state **what the data, protocol, or model physically does and how it fails**.

| Hollow abstract phrasing (rewrite) | Concrete physical / behavioral phrasing (prefer) |
|---|---|
| "introduces a structural confounding factor into the evaluation protocol" | "splits participants across train and test sets while reusing the same stimuli" |
| "apparent high scores lose positive predictive power under transfer" | "models that score highest on repeated items drop and invert rankings on unseen items" |
| "we conduct a systematic audit to verify this hypothesis" | *(delete throat-clearing; go straight to the concrete test and result)* |
| "learns more robust and discriminative representations" | "reduces within-subject spectral mismatch across recording sites" |
| `引入了一重结构性混淆` / `表观高分不再具备正向预测力` | `隔离了受试者却反复复用同一批刺激；换成未见样本后，高分与真实泛化脱钩` |

## Natural Academic English and Rhythm

Write accurate, compact, field-appropriate prose. Reorder or split source sentences when necessary while preserving logical dependencies.

Prefer:

- explicit subjects and antecedents;
- one principal judgment per sentence (every sentence advances the argument once—never repeat the prior sentence or telegraph the next one);
- direct concrete verbs and explicit comparison objects;
- alternating sentence rhythm: crisp short sentences (`12–20` English words / `15–30` Chinese characters) for core claims and verdicts, medium sentences for controlled experimental setups;
- consistent technical terms and numerical evidence instead of evaluative adjectives.

Avoid:

- runaway sentences (`> 45` English words or `> 70` Chinese characters), nested parentheticals, or double-dash detours;
- word-for-word source order and unclear `this`, `it`, or `they` antecedents;
- unnatural noun stacking and decorative transitions;
- stylistic synonym substitution for technical terms.

For top-venue writing (ACL, EMNLP, NeurIPS, ICML, ICLR, AAAI, Nature Portfolio), prioritize information density, physical clarity, technical precision, and surgical restraint.

## Generated-Language Control (English and Chinese)

Audit and cut AI-template phrasing that adds tone without adding scientific propositions.

### English AI-template & throat-clearing watchlist

- Sentence-starter chains: `Existing methods...` -> `This...` -> `To address this issue...` -> `Results demonstrate that...` -> `Taken together, these findings...`
- Filler metadiscourse: `It is worth noting that`, `It should be emphasized that`, `Building upon this observation`, `Motivated by the above findings`, `Through extensive experiments, we demonstrate that`, `By doing so, our method enables`, repeated `thereby improving` / `which further enhances` tails.
- Promotional or theatrical tone: `groundbreaking`, `remarkable`, `dramatic`, `superior`, `seamlessly`, `Notably`, `Importantly`, `underscore`, `highlight the importance of`, `plays a crucial/pivotal/vital role`, `shed light on`, `pave the way for`, `unlock the potential of`, `a promising direction`, `a robust and powerful solution`, and exclamation marks.

### Chinese AI-template & bureaucratic-prose watchlist

- Mechanical sentence-starter chains: `现有的……` → `这一……` → `为检验这一问题……` → `结果表明……` → `以……为例……` → `然而……` → `这一反差表明……` → `综上所述……`.
- Empty metadiscourse and bureaucratic/translation phrasing: `为了系统检验上述假设，我们开展了如下实验`, `展开系统审计`, `表观高分`, `正向预测力`, `根本性的`, `惊人的`, `强有力的`, `系统性的`, `无科学意义的`, `三大 / 五大` press-release enumerations.

Use logical connectors (`However`, `Moreover`, `Specifically`, `然而`) only when the logical relation genuinely requires them. Never add `novel`, `first`, `state-of-the-art`, `substantial`, `robust`, or `generalizable` without a source claim and supporting evidence.

## Defensive-Language Cleanup

Write to display the scientific object, not to defend the author.

Prefer:

```text
core finding -> direct evidence -> bounded interpretation -> necessary boundary
```

Scan for and remove:

- engineering defense details placed in the Abstract or Introduction (random seed counts, SHA-256 locks, leakage-audit mechanics—move them to Methods/Setup);
- self-defense against unspecified objections and repeated disclaimers;
- stacked hedges (`may potentially suggest`);
- vague caution (`should be interpreted with caution`, `cannot rule out other explanations` without naming the alternative);
- apologetic openings (`Although the results are promising`) and empty negations (`We do not claim`) when the tested scope can be stated directly.

Classify each candidate:

| Class | Action |
|---|---|
| Required qualifier | Retain one precise qualifier |
| Concrete scope | State the tested dataset, cohort, protocol, population, stage, or information condition directly |
| Empty defense or repetition | Delete |
| Real high-risk caution | State the causal, leakage, extrapolation, or clinical-safety risk and consequence specifically |

If a claim is too strong, narrow it directly instead of appending a disclaimer. Never strengthen a claim while removing defensive language.

## Evidence-Strength Vocabulary and Verb Discipline

| Relation | Suitable wording |
|---|---|
| Mathematical derivation | `proves`, `establishes analytically` (never use `prove` for empirical diagnostics) |
| Direct measured result | `shows`, `reveals`, `improves`, `reduces`, or exact numerical comparison |
| Supported non-unique interpretation | `supports`, `indicates`, `suggests`, `is consistent with` |
| Untested explanation | `may reflect`, `may arise from`, `could be associated with` |
| Observational relation | `is associated with`, `correlates with` |
| Valid causal design | Causal wording naming the intervention and outcome |
| Statistically tested difference | `significantly` / `显著` **only** with an accompanying statistical test and threshold |

Do not weaken a direct observation with `may`. Do not strengthen an interpretation with `proves` or `demonstrates` when alternatives remain.

## LaTeX and Terminology

Preserve exactly:

- citation keys and commands (`\cite{}`, `\ref{}`, `\eqref{}`);
- labels, environments, equations, variables, and operators;
- method, model, and dataset names (including split protocol names for training-time vs. inference-time variants);
- abbreviations (expanded on first use in main text and captions) and user-approved terminology;
- numbers, sample sizes, uncertainty intervals, and units.

Protect LaTeX spans before translating prose. Compare protected-token inventories afterward. Maintain a terminology ledger (`term_ledger.md`) for long work and never vary a technical term for stylistic variety.

## Pre-Release Six-Point Red-Line Audit

Default to final target-language text only; provide a bilingual table, issue list, or audit only when requested. Before finishing, run these six red-line checks (rewrite if any fail):

1. **AI-opener check:** List the opening words of every consecutive sentence. Eliminate mechanical chains (`Existing... / This... / To test... / Results show... / Taken together...` or `现有的 / 这一 / 为检验 / 结果表明 / 综上所述`).
2. **Concrete-mechanism check:** Flag any hollow abstract noun phrase that hides what the system actually does; rewrite in concrete physical/behavioral terms.
3. **Zero-repetition check:** Confirm no two sentences say the same thing in different words.
4. **Word-budget and number-restraint check:** Confirm Abstract stays within venue caps (`<= 180` words for ACL/NeurIPS/ICLR; `<= 150` words for Nature Portfolio) and keeps only 2–3 decisive contrast numbers without model laundry lists or undefined bespoke acronyms.
5. **Scope and verb-lock check:** Confirm every number is locked to its exact dataset/protocol, every abbreviation is expanded on first use, and `prove` / `significantly` are used strictly within bounds.
6. **Defensive-detail eviction and fidelity check:** Confirm engineering defense details are out of the Abstract/Introduction, empty disclaimers are gone, and for translations the final cleaned text matches the source language afresh.
