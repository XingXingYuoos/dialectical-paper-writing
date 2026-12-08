<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-banner-light.svg">
    <img src="assets/hero-banner-light.svg" alt="辩证式论文写作 v2.0——找到科研论证断裂的位置" width="100%">
  </picture>
</p>

<p align="center"><strong>面向真实需求筛查、预注册实验防偏、顶会克制写作、同行评审与 Rebuttal 的 Agent Skill。</strong></p>

<p align="center"><em>别再让 AI 把薄弱的科研逻辑写得更漂亮。先让它找出论证到底断在哪里。</em></p>

<div align="center">

[English](README.md) &nbsp;/&nbsp; **简体中文**

</div>

<p align="center">
  <a href="https://github.com/XingXingYuoos/dialectical-paper-writing/actions/workflows/tests.yml"><img alt="测试" src="https://img.shields.io/github/actions/workflow/status/XingXingYuoos/dialectical-paper-writing/tests.yml?style=flat&label=Tests&labelColor=1D1D1F&color=0071E3"></a>
  <a href="LICENSE"><img alt="MIT 许可证" src="https://img.shields.io/badge/License-MIT-3A3A3C?style=flat&labelColor=1D1D1F"></a>
  <img alt="版本 2.0" src="https://img.shields.io/badge/Version-2.0-0071E3?style=flat&labelColor=1D1D1F">
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent-Skill-3A3A3C?style=flat&labelColor=1D1D1F">
  <img alt="中英文文档" src="https://img.shields.io/badge/Docs-EN%20%7C%20ZH-3A3A3C?style=flat&labelColor=1D1D1F">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg">
    <img src="assets/divider-light.svg" width="100%" alt="">
  </picture>
</p>

普通 AI 写作工具会问：“怎样让这段话更有说服力？”这个 Skill 会先追问两个更前置的问题：**这个问题在真实世界里真的有价值吗？现有证据真的支持这个主张吗？** 它先执行真实需求一票否决，再分离 `Significance` 与 `Soundness`，严防古德哈特坍塌，先重建科学骨架再动笔改文字。

## v2.0 核心升级

| v2.0 升级模块 | 对 Agent 可观察行为的直接改变 |
|---|---|
| **Gate 0：真实需求前置否决门** | 拒追纯靠文献缝隙抠出的极薄“历史增量残差”；一旦问题底座空心，立刻叫停方法学修补（`PIVOT / KILL`），严禁用技术复杂度掩盖缺乏实际价值。 |
| **AI 能力边界与反古德哈特护栏** | 明确 AI 是强 **Soundness 排雷器**、而非可靠 Significance/品味指南针；独立输出 `Significance` 与 `Soundness`；强制审计“防御性盆景”生态覆盖代价并守住人类主权。 |
| **顶会手术刀级写作品味** | 用具体物理/行为机制取代发虚抽象名词，清除中英文 AI 起手式模板，严守摘要字数红线（ACL/NeurIPS/ICLR `<= 180` 词；Nature `<= 150` 词）、RQ 驱动结果与三支柱相关工作。 |
| **预注册实验防偏协议** | 强制先锁 `HARD GO / PIVOT / HARD KILL` 裁决矩阵、低成本速败门禁、完整数据漏斗、三类防审稿人反杀对照、原始样本/解析器抽检、训练/推理分名与 DUA 隐私红线。 |
| **表驱动 Rebuttal 指南与校验器** | 新增编号对齐（`W1/Q1`）、零辩解 Rebuttal 手册，校验器向下兼容 v1 并新增 `--strict-v2`、`--route experiment` 与 `--route rebuttal`。 |

## 安装：30 秒快速开始

兼容 Codex、Claude Code、Antigravity 及所有支持 `SKILL.md` 的 Agent 环境。

1. 克隆仓库：

   ```bash
   git clone https://github.com/XingXingYuoos/dialectical-paper-writing.git
   cd dialectical-paper-writing
   ```

2. 将 `skills/dialectical-paper-writing` 复制到你的 Agent 技能目录（如 `~/.codex/skills/`、`~/.claude/skills/` 或 `~/.agents/skills/`）：

   **PowerShell**

   ```powershell
   Copy-Item -Recurse -Force `
     .\skills\dialectical-paper-writing `
     "$HOME\.codex\skills\dialectical-paper-writing"
   ```

   **macOS 或 Linux**

   ```bash
   cp -R skills/dialectical-paper-writing ~/.codex/skills/dialectical-paper-writing
   ```

3. 新建会话并直接触发：

   ```text
   使用 $dialectical-paper-writing 先运行 Gate 0 审查（真实需求 vs. 极薄残差），
   分别评估 Significance 与 Soundness，并找出这篇论文在研究问题、机制、实验、
   结果与结论之间的逻辑断点，确认后再决定是否重写。
   ```

## 使用前 → 使用后

下面是一个**用于说明推理跃迁的示例蓝图**，不代表已经完成相关实证实验。

### 不使用这个 Skill

```text
问题：现有方法的泛化能力有限。
缺口：很少有研究考察生理特征谱。
因此：我们提出一个用于跨数据集迁移的新模型。
```

这段话看似通顺，却既未交代真实需求，也未说明具体观察、竞争解释，更未定义能够区分它们的判别性检验。

### 使用 Dialectical Paper Writing

```text
Gate 0 与具体观察
临床部署在未见队列上频繁失效；即使在同一数据集内，不同生理特征谱之间的
迁移表现也存在系统差异。

竞争解释
A. 迁移失败主要由数据集身份造成。
B. 迁移失败主要由生理变化覆盖不足造成。

可检验预测与前置对照
若解释 B 具有增量解释力，则在控制划分一致的条件下，特征谱相似度在数据集
身份之外仍可预测迁移差异，且在结构性阴性对照上保持 Delta ~ 0。

有边界的结论
仅当 B 在不牺牲生态覆盖率的前提下于 A 之外提供新增证据时，才可主张特征谱
机制；否则仅报告经验效用，不宣称机制成立。
```

它不只是润色措辞，而是**先审问题真伪，再重建论文背后的科学论证**。完整案例见[输入 → 诊断 → 输出示例](examples/01_problem_diagnosis/README.md)。

## 让它处理你的论文

| 你的任务 | 让 Skill 执行 |
|---|---|
| Gate 0 价值筛查 | 检验真实需求 vs. 极薄历史增量残差，及时叫停“用复杂度掩盖空心命题”。 |
| 研究动机薄弱 | 恢复具体对象、主流预期与真实研究张力。 |
| 实验防偏设计 | 锁定 `HARD GO / PIVOT / HARD KILL` 矩阵、数据漏斗与三类防反杀对照。 |
| 顶会手术刀改写 | 重建摘要（`<= 180` / `150` 词）、三支柱相关工作与 RQ 驱动结果章节。 |
| 收敛式同行评审 | 分离 `Significance` 与 `Soundness`，审计过滤条件是否导致防御性盆景化。 |
| 实盘 Rebuttal | 生成编号对齐（`W1/Q1`）、表驱动、零情绪辩解回复及精确正文修订定位。 |
| 中文 ↔ 英文 | 用具体物理/行为动词译出克制英文，清零 AI 腔并逐项回查命题与 LaTeX。 |

可直接复制的 v2.0 提示词见 [examples/prompts.md](examples/prompts.md)。

## AI 科研分析范式与反古德哈特护栏

元科研实证（如 Si et al., ICLR 2025 及 *Ideation-Execution Gap* 后续研究，以及 Sun et al., *Nature Machine Intelligence* 2026 关于批判义务阈值的研究）揭示了清晰的能力不对称：**AI 是极强的 Soundness 排雷器，却不是可靠的 Significance / 科研品味指南针。**

| 护栏机制 | 防范的典型退化 | 强制执行的 Agent 行为 |
|---|---|---|
| **Gate 0 与反残差否决** | 靠文献缝隙硬抠极薄“历史增量残差” | 要求同时通过真实需求与一句话社区核心问题检验；底座过薄直接亮 `PIVOT / KILL`。 |
| **禁止技术复杂度掩盖** | 用堆公式、加模块、补消融给空心命题镀金 | Gate 0 未过时立即停止方法学修补，先在问题层提供重锚或止损选项。 |
| **Significance 与 Soundness 分离** | 把局部严谨误当成重大科学意义 | 每轮诊断与审稿均独立汇报 `Significance` 与 `Soundness` 两项判断。 |
| **反“防御性盆景”规则** | 为堵边缘挑刺把真实问题筛成 `0.01%` 特例 | 每条过滤规则必须审计生态覆盖率代价；优先用正交对照与边界声明替代删样本。 |
| **批判膨胀刹车与人类主权** | 多轮 AI 自审陷入古德哈特坍塌、压平科学张力 | 一旦严谨修补威胁生态覆盖或核心立意，立刻停止自动窄化，把权衡交给人类作者拍板。 |

## 核心逻辑链

**Gate 0 + 六个研究阶段，两个决策门，一个反古德哈特反馈回路。**

<p align="center"><strong>GATE 0 · 锚定 · 解释 · 区分 · 定界 · 展示 · 收敛</strong></p>

```mermaid
flowchart TB
    subgraph GROUND["01 · GATE 0 与锚定对象"]
        direction LR
        A(["Gate 0：真实需求<br/>+ 具体对象与层级"]) --> B["主流预期<br/>+ 有效范围"] --> C{{"真实张力<br/>或竞争解释"}}
    end

    subgraph DEPTH["02 · 构建解释深度"]
        direction LR
        D["现象<br/>发生了什么"] --> E["机制<br/>为何会发生"] --> F["条件<br/>何时成立、失效或反转"]
    end

    subgraph TEST["03 · 预注册区分性检验"]
        direction LR
        G{"预测分歧<br/>且覆盖完整？"}
        G -->|是| H["速败探测 + 三类对照"] --> I["原始样本抽检<br/>GO · PIVOT · KILL"]
        G -->|否| R["重设检验、修正交对照<br/>或收缩主张为经验效用"]
        R -.-> G
    end

    subgraph BOUND["04 · 为知识划定边界"]
        direction LR
        J["有边界的综合<br/>解决 · 保留 · 否定 · 开放"] --> K(["可证伪条件<br/>+ 生态范围"])
    end

    subgraph DISPLAY["05 · 手术刀级展示式写作"]
        direction LR
        L["展示事实，而非辩解"] --> M["发现 → 证据 → 解释 → 边界"]
    end

    subgraph REVIEW["06 · 分离意义严谨并收敛"]
        direction LR
        N{"独立审稿<br/>Significance vs Soundness"}
        N -->|连续两轮通过| O(["叙事收敛"])
        N -->|Gate 0 未过或外部阻断| P["停止文字内卷<br/>交由人类作者拍板"]
        N -->|主要缺陷| Q["重开断裂环节<br/>（严防盆景化）"]
        Q -. 修订后 .-> N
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

### 防止浅层或空心写作的六道门

| 关口 | 通过标准 | 失败信号 |
|---|---|---|
| **Gate 0（价值）** | 真实需求与社区核心问题清晰明确，非极薄残差。 | 用技术复杂度或繁复消融掩盖薄弱立意（`PIVOT / KILL`）。 |
| **锚定** | 具体对象、分析层级、生态覆盖、主流预期与真实张力均明确。 | 论文只有主题或模块，没有可研究的真实矛盾。 |
| **解释** | 现象、机制和条件构成可检验过程。 | 模块名或“更好的特征”正在冒充可观测机制。 |
| **区分** | 竞争解释在预注册对照与完整生态下产生分化预测并形成区分性证据。 | 证据仅停留在平均分变化，或过滤把数据修成盆景。 |
| **定界** | 有边界的综合写明解决、保留、否定、开放和可证伪条件。 | 结论越出测试范围，或混用训练与推理协议。 |
| **收敛** | 独立审稿分离意义与严谨、恢复同一主线且无批判膨胀。 | 新一轮修改只是在缺失证据外围轮换近义词或堆免责词。 |

### 深度内核：三层剥洋葱

**现象 → 机制 → 条件**是整套控制系统内部的解释内核。

| 层次 | 必须揭示什么 | 何时失效 |
|---|---|---|
| **现象** | 相对比较对象或默认预期出现的可测量模式 | 论文只点出宽泛主题，缺少受控诊断观察。 |
| **机制** | 经替代假说与阴性对照检验的中间过程 | 方法组件被直接当作自身解释。 |
| **条件** | 该过程在何处增强、减弱、消失或反转 | 只笼统罗列局限，却不改变任何可观测预测。 |

## 科研诚信：两个账本必须分开

每个关键命题沿两条独立轴线记录，杜绝思想归属与真值状态混为一谈。

### 思想来源

| 标记 | 来源 | 使用规则 |
|---|---|---|
| `R` | 参考论文或外部材料 | 吸收研究逻辑并标明来源，绝不写成用户贡献。 |
| `U` | 用户草稿、笔记、代码、数据或指令 | 保留作者归属与原始技术含义。 |
| `S` | 参考材料与用户思想的整合结构 | 标为综合结果，不冒充已证实的实验结论。 |
| `A` | AI 新提出的建议 | 明确标记为候选方案、待验证或需要实验。 |

### 证据状态

| 状态 | 含义 | 允许的处理方式 |
|---|---|---|
| `recorded` | 可在给定文本、代码、表格、图表或日志中定位 | 严格按原始口径与数据集范围报告。 |
| `externally verified` | 已通过可靠一手来源或官方来源核验 | 保留核验出处。 |
| `inferred` | 合理但尚未被直接证实的解释 | 使用受证据约束的推断动词（`表明`、`提示`）。 |
| `untested` | 候选机制、条件、方法或预测 | 保持可见的假设或待测状态。 |

## 用同一论点贯穿全文

按章节科研功能与顶会手术刀品味整体重建，绝不做割裂的逐句润色。

| 章节 | 常见弱写法 | 目标结构（v2.0 手术刀品味） |
|---|---|---|
| 标题与摘要 | 宣布新模型，塞满 10+ 指标与防御哈希 | 凝练原则或待测关系；英文 `<= 180` 词（Nature `<= 150` 词）、2–3 组反差数字、锁死口径、清零防御细节。 |
| 引言 | 宏观暖场 + 泛化文献缺口 | 零暖场；前两句给出物理定义并展开首现缩写；建立“诊断 → 干预 → 回测”闭环。 |
| 相关工作 | 按作者年代流水账罗列 | 按假设/机制/信息条件归为三支柱脉络，每支柱末句一刀点明与本文结构性差异。 |
| 方法 | 按代码顺序堆公式 | 先讲物理直觉再给实现；公式短小干净并紧跟边界直觉句；训练与推理协议分名。 |
| 结果 | 笼统小标题 + 复述表格 | RQ 驱动小标题；发现 → 直接证据 → 有界解释 → 边界；回测开篇诊断病灶是否缩小。 |
| 讨论与结论 | 复读收益 + 空泛警示 | 回到开篇谜题、保留幸存替代解释、如实交代具体运行边界，仅总结已验证范围。 |

## 预注册实验与防审稿人反杀对照

在投入大算力前先锁定**假说—实验—裁决矩阵**（`HARD GO / PIVOT / HARD KILL`），并将关键对照前置进初稿主实验而非拖到 Rebuttal：

| 防偏护栏 | 可执行要求 |
|---|---|
| **低成本速败门禁** | 先跑最低成本去混杂探测（CPU / 单卡短时），敢在数小时内淘汰站不住或效应极薄的假说。 |
| **数据漏斗全程透明** | 每步过滤均报告剔除量、保留样本量 `n` 与占原始全库比例 `%`（反盆景核查）。 |
| **三类防反杀对照** | ① 正交混杂解耦臂（同一样本配对差值，禁用双变量混杂指标）；② 结构性阴性对照（机理不生效处应 `Delta ~ 0`）；③ 选择性安全对照（正常/互补样本零误伤）。 |
| **原始样本与解析抽检** | 结果越惊艳越要先怀疑 bug 或泄漏；每轮核心实验必抽检随机与极端原始输入、输出及解析结果。 |
| **协议分名与 DUA 隐私红线** | 纯源域训练与无标签目标自适应严禁共用模糊名称；受 DUA 约束临床/隐私数据严禁发往非零数据保留外部 API。 |

## 多轮审稿如何真正收敛

深度修改采用彼此独立的“草稿—审稿—修订”循环，分别裁定 **`Significance`** 与 **`Soundness`**，分级标注问题（`FATAL`、`MAJOR`、`MINOR`、`EXPRESSION`、`EXTERNAL-EVIDENCE`），并保持**叙事**、**投稿**、**翻译**三项判断独立。连续两轮通过、Gate 0 触发重锚或继续改写只会制造批判膨胀时立刻停手。针对实盘审稿回复，`rebuttal-playbook.md` 提供编号对齐（`W1/Q1`）、表驱动、零情绪辩解的完整工作流。

## 展示研究，而不是为结论辩护

最终文本遵循展示式顺序，用具体物理或行为动作取代发虚的抽象名词：

```text
核心发现 -> 直接证据 -> 有边界的解释 -> 必要适用范围
```

终检清理会删去暖场废话、中英文 AI 模板起手式、宣传形容词、摘要中的工程防御细节和多层弱化词，同时锁死数据集口径、动词边界（数学推导才用 `证明`，有统计检验才用 `显著`）与具体适用范围。

## 中英文学术写作

中英文转换以源语言为语义基准（除非作者明确批准目标语言新表述），严格保留命题、否定、比较、因果强度、分析层级、训练/推理信息条件、术语、数值、引用、符号与 LaTeX 命令，执行六项发稿前红线终检并对照原文做独立回查。

## Skill 能做什么

| 路由 | 典型任务 | 主要交付物 |
|---|---|---|
| `diagnose` | 执行 Gate 0 并检验研究问题是否成立 | Significance vs. Soundness 诊断与断链定位 |
| `idea-fusion` | 融合参考论文与用户笔记 | 保留来源（`R/U/S/A`）的综合结构与前提冲突分析 |
| `method-design` | 设计或审计方法架构 | 组件动机、简化替代方案、风险与协议边界 |
| `experiment-design` | 预注册证伪实验与防反杀对照 | `HARD GO / PIVOT / HARD KILL` 矩阵、数据漏斗与三类对照 |
| `section-rewrite` | 重建摘要、引言、相关工作、方法或结果 | 基于章节蓝图的顶会克制风格完整替换稿 |
| `full-paper` | 重建整篇论文并经多轮独立审稿收敛 | 可审计写作包与展示式收敛稿件 |
| `review-only` | 模拟顶会资深领域主席审稿 | 分离 Significance 与 Soundness 的定位式审稿报告 |
| `review-response` | 分流审稿意见并起草 Rebuttal | 编号（`W1/Q1`）台账与表驱动零辩解回复稿 |
| `translate` | 翻译或复核中英文科研文本 | 具体克制的目标文本与双语忠实性审计 |
| `code-latex` | 审计实验代码、原始解析、图表或 LaTeX | 经核验的实现、DUA/防泄漏审计或文件级修订 |

## 可审计长任务产物与开源生态

短任务在内部维护映射；长任务可建立 `research_writing_output/`，同时兼容 v1 基础校验与 v2 严格校验：

```bash
python skills/dialectical-paper-writing/scripts/validate_work_product.py \
  research_writing_output --route full --min-review-rounds 2 --strict-v2
```

亦支持 `--route experiment`、`--route rebuttal` 与 `--translation`。本仓库 100% 独立可用，并可与以下两个开源配套仓库无缝协同：

| 开源配套仓库 | 在科研工作流中的定位 |
|---|---|
| **[XingXingYuoos/academic-visual-craft](https://github.com/XingXingYuoos/academic-visual-craft)** | 顶刊级统计数据图、低密度架构图（`<= 4` 核心语义色）与 `booktabs` 三线表排版视觉规范。 |
| **[XingXingYuoos/paper-workbench](https://github.com/XingXingYuoos/paper-workbench)** | 结构化 LaTeX 工作区、编译质检脚本与编号（`W1/Q1`）Rebuttal 管理工具流。 |

## 仓库结构

```text
.
├── README.md / README.zh-CN.md / CONTRIBUTING.md / LICENSE
├── .github/workflows/tests.yml
├── assets/
│   ├── social-preview.svg
│   └── social-preview.png
├── examples/
│   ├── README.md / prompts.md
│   └── 01_problem_diagnosis/ (input.md · analysis.md · output.md)
├── skills/dialectical-paper-writing/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── references/
│   │   ├── scientific-taste-and-anti-goodhart.md  # v2.0 Gate 0、AI 边界与品味
│   │   ├── dialectical-core.md
│   │   ├── evidence-and-experiments.md            # v2.0 裁决矩阵与三类对照
│   │   ├── section-playbook.md                    # v2.0 顶会手术刀写作规范
│   │   ├── review-and-convergence.md              # v2.0 意义与严谨分离审稿
│   │   ├── rebuttal-playbook.md                   # v2.0 W1/Q1 表驱动回复
│   │   ├── translation-and-language.md            # v2.0 具体表达与六项红线
│   │   └── artifact-templates.md
│   └── scripts/validate_work_product.py
└── tests/
```

## 验证

```bash
python -m unittest discover -s tests -v
```

测试套件校验必要 Skill 文件、frontmatter、界面元数据、本地 Markdown 链接、参考文档目录、公开仓库脱敏规范、双语 README 结构一致性以及 v1/v2 长任务产物校验器。

## 参与贡献

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。有效贡献应改变可观察的 Agent 行为，守住 Gate 0 与来源/证据边界，并避免复制已由其他参考文件负责的规则。

## 许可证

本项目采用 [MIT License](LICENSE)。
