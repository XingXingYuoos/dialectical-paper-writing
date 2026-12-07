# Scientific Taste, Gate 0, and Anti-Goodhart Guardrails

## Contents

1. [Gate 0: real-demand-first and anti-residual value gate](#gate-0-real-demand-first-and-anti-residual-value-gate)
2. [AI scientific analysis boundaries](#ai-scientific-analysis-boundaries)
3. [Significance versus soundness](#significance-versus-soundness)
4. [Anti-defensive-bonsai and critique-inflation brake](#anti-defensive-bonsai-and-critique-inflation-brake)
5. [Human sovereignty stop rule](#human-sovereignty-stop-rule)
6. [Problem-framing DNA and top-venue writing taste](#problem-framing-dna-and-top-venue-writing-taste)
7. [Pre-commitment value checklist](#pre-commitment-value-checklist)

## Gate 0: Real-Demand-First and Anti-Residual Value Gate

Run Gate 0 before designing ablations, refining equations, or polishing prose. Dialectical rigor cannot rescue a problem that has no real reason to exist.

Every research question must pass two independent checks:

| Gate 0 check | Question to answer | Fail signal |
|---|---|---|
| **Real-world demand** | Does the problem enter from a genuine clinical, scientific, deployment, or high-frequency system pain point? | The problem exists only inside the gap between two prior papers' assumptions or benchmark variants. |
| **Community core question** | Can a reviewer outside the narrow sub-niche grasp in one sentence which default assumption or unit of analysis this work challenges, and why it matters to the main community (e.g., ACL, NeurIPS, ICML, ICLR, Nature Portfolio)? | Only specialists tracking one micro-benchmark can explain why the delta matters. |

### Reject ultra-thin historical incremental residuals

An **ultra-thin historical incremental residual** is a sliver carved exclusively out of minor gaps left by prior papers: it neither relieves a real-world pain point nor establishes a persuasive core question in the target academic community.

Warning signs of a residual problem:

- stripping away two or three prior papers leaves no independently recognizable real-world failure;
- the motivation depends entirely on "prior work A did X and prior work B did Y, but few studies combined X and Y under setting Z";
- the idea sounds clever on paper yet collapses in real execution or produces negligible effect under realistic conditions (the *Ideation-Execution Gap*).

### The No Complexity-Masking Iron Law

> **Methodological rigor exists to test real problems, not to gild hollow ones.**

Continuing to patch methodological details, stack mathematical formalisms, add elaborate ablations, or bolt on defensive controls onto a thin residual premise is **masking lack of real value with technical complexity**.

When Gate 0 detects a thin residual premise:

1. **STOP** methodological patching, equation expansion, and prose polishing immediately.
2. Flag the work as **`PIVOT / KILL`**.
3. Report why the premise fails the real-demand or community-core test.
4. Propose concrete problem-level re-anchoring options (or honest termination) for the human author to decide.

## AI Scientific Analysis Boundaries

Treat AI assistance according to its verified asymmetric capability profile rather than treating AI as an all-purpose scientific oracle.

Empirical meta-science highlights two structural asymmetries:

- **Ideation vs. execution asymmetry:** Controlled evaluations of LLM research ideation (e.g., Si et al., ICLR 2025, *Can LLMs Generate Novel Research Ideas?*, and follow-up studies of the *Ideation-Execution Gap*) show that LLM-generated ideas can appear novel on paper while suffering substantial feasibility, grounding, and execution drop-offs when tested in practice.
- **Critique obligation and inflation:** Research on AI-assisted scientific evaluation (e.g., Sun et al., *Nature Machine Intelligence*, 2026) documents how critique obligation thresholds drive evaluators to produce faults even when defect severity is low, inflating marginal objections across iterative rounds.

Operational consequence:

| Role | AI reliability | Correct division of labor |
|---|---|---|
| **Soundness Checker** | **High** | Audit data leakage, confounder coupling, unfair baselines, metric mismatches, parser bugs, statistical units, and claim–evidence overreach. |
| **Significance / Taste Compass** | **Unreliable** | Human researcher retains authority over real-world problem value, ecological relevance, research taste, and whether a phenomenon is worth solving. |

Never let an AI soundness critique silently rewrite a study's significance without explicit human judgment.

## Significance Versus Soundness

Separate two orthogonal dimensions in every diagnosis, experiment plan, and peer-review cycle:

| Dimension | What it measures | What cannot substitute for it |
|---|---|---|
| **Significance** | Real-world demand, ecological prevalence, conceptual tension, community importance, and whether solving the problem changes how the field thinks or builds systems. | Tight equations, extra ablations, cleaner notation, or ten defensive appendices. |
| **Soundness** | Internal validity, leakage freedom, confounder control, fair comparisons, statistical rigor, parser accuracy, and honest scope bounds. | Exciting motivation, large benchmark lists, or fluent storytelling. |

Decision matrix:

- **High Significance + Low Soundness:** Fix validity, add discriminating controls, or narrow claims to what evidence supports. Do not destroy ecological relevance while repairing soundness.
- **Low Significance + High Soundness (polished residual):** Trigger Gate 0 (`PIVOT / KILL`). Do not add more complexity to disguise a hollow premise.
- **High Significance + High Soundness:** Advance to display-first drafting and convergence review.
- **Low Significance + Low Soundness:** Stop and re-anchor at the problem level before running more experiments.

## Anti-Defensive-Bonsai and Critique-Inflation Brake

### The Anti-Defensive-Bonsai Rule

A **defensive bonsai** happens when an author or AI repeatedly adds exclusion filters, restrictive assumptions, or artificial sub-conditions to block every hypothetical reviewer objection, until a frequent real-world phenomenon is pruned down into a sterile `0.01%` edge case.

Enforce three rules whenever a rigor fix narrows scope or filters data:

1. **Mandatory ecological coverage audit:** Every new filter or exclusion rule must report how many cases it removes and what percentage of the raw target population remains.
2. **Orthogonal controls over sample deletion:** When facing confounders (length, position, format, dataset identity, prior bias, difficulty), decouple them via orthogonal control arms and honest scope statements rather than deleting realistic cases.
3. **Coverage collapse alarm:** If cumulative filtering compresses the evaluated subset into a tiny, unrepresentative tail (for example, below `0.1%`–`1%` of the real-world target distribution without domain justification), halt automatic narrowing immediately.

### Critique-Inflation Brake (Preventing Goodhart Collapse)

Multi-round AI self-review is vulnerable to **Goodhart collapse**: optimizing for a simulated reviewer score produces thicker caveats, narrower claims, and defensive complexity while flattening the paper's scientific tension and practical relevance.

Apply this brake across review cycles:

- Classify every critique as either **Significance-affecting** or **Soundness-local**.
- Reject cosmetic objections whose marginal cost is ecological narrowing, unnecessary complexity, or defensive clutter.
- Never allow a prose or review round to narrow the underlying real-world problem merely to eliminate an edge-case counterexample; instead, state the tested boundary cleanly or design an orthogonal control.

## Human Sovereignty Stop Rule

Pause automatic narrowing, patching, or polishing and hand the decision directly to the human author whenever:

1. Gate 0 flags the core premise as an ultra-thin historical incremental residual (`PIVOT / KILL`);
2. A proposed soundness patch reduces ecological coverage or alters the core scientific question;
3. Resolving a reviewer objection requires choosing between higher artificial purity and real-world representativeness;
4. Remaining defects require new experiments, protocol changes, or a strategic venue pivot rather than prose edits.

Present the exact tradeoff in plain terms:

```text
Tradeoff: [soundness gain] vs. [ecological coverage / significance cost]
Option A: preserve real-world scope + add orthogonal control + state exact boundary
Option B: narrow scope to [subset] (retains X% of raw population)
Option C: pivot / re-anchor problem at [higher-value level]
Decision needed from author: [A / B / C]
```

## Problem-Framing DNA and Top-Venue Writing Taste

### Problem-framing principles

Strong top-venue papers rarely win by stacking extra neural blocks or combining two trendy losses. Prefer these four framing patterns:

1. **Challenge a default unit or granularity assumption:** Identify a premise the field treats as fixed (such as equating one dataset with one domain, or assuming shared stimuli test generalization to unseen items) and test it directly.
2. **Mechanism-anchored, phenomenon-first entry:** Ground the tension in primary domain evidence, then quantify a reproducible phenomenon with a minimal controlled diagnostic before proposing any fix.
3. **One crisp design principle + lightweight orthogonal realization:** Distill the response into a memorable principle (`<Imperative Principle>: <Concrete Object & Task>`) and prefer minimal, orthogonal, low-overhead interventions that empower multiple backbones without rebuilding the entire stack.
4. **Closed-loop diagnostic-to-intervention arc:** Diagnose a measurable pathology first; after intervening, re-measure the exact same pathology to verify that the intervention actually reduced the mechanism it targeted.

### Landmark writing spirit ("Surgical Restraint / Display, Don't Defend")

Model prose restraint on landmark empirical papers rather than generic LLM academic templates:

| Landmark exemplar | Core craft principle | Operational takeaway |
|---|---|---|
| **He et al. (CVPR 2016)** | Zero throat-clearing | Open directly with the physical or optimization difficulty ("Deeper neural networks are more difficult to train."), not macro-background padding. |
| **Zhang et al. (ICLR 2017)** | Thought-experiment clarity | Let one concrete, unmistakable experimental design hit harder than a wall of tables and parenthetical numbers. |
| **Ilyas et al. (NeurIPS 2019)** | Sharp conceptual reframing | Redefine the contested object cleanly in one compact abstract without bloated caveats. |
| **Recht et al. (ICML 2019) / McCoy et al. (ACL 2019)** | Calm contrast, bounded attribution | Pair crisp failure contrasts with restrained causal verbs (`suggesting that...`), zero hype. |
| **Geirhos et al. (ICLR 2019 / NMI 2020) / DeGrave et al. (NMI 2021)** | Concrete failure scenes over abstract nouns | Describe what the system physically exploits and where it fails ("appear accurate, but fail when tested in new hospitals"), never hide behind hollow nominalizations. |

Core stylistic rules enforced across [section-playbook.md](section-playbook.md) and [translation-and-language.md](translation-and-language.md):

- **Display facts; never defend against phantom reviewers** in the Abstract or Introduction. Move seeds, hashes, leakage-audit mechanics, and engineering guards to Methods / Experimental Setup.
- **Concrete physical/behavioral mechanisms beat abstract nouns.** Say what the model actually reads, memorizes, shifts, or breaks.
- **Zero promotional adjectives and zero AI-template transitions** in both English and Chinese.

## Pre-Commitment Value Checklist

Before committing compute or starting a full rewrite, confirm:

1. **Gate 0 passed:** Real-world demand and community-core question are both stated in plain language; the premise is not an ultra-thin historical incremental residual.
2. **No complexity-masking:** Every proposed equation, module, and ablation serves the core question rather than compensating for weak motivation.
3. **Ecological coverage intact:** Data filtering retains meaningful real-world prevalence; no defensive bonsai pruning has occurred silently.
4. **Significance and Soundness separated:** Both verdicts are recorded independently.
5. **Human sovereignty respected:** Any tradeoff affecting scope, real-world coverage, or problem framing has explicit author approval.
