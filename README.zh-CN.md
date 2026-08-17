<p align="center">
  <img src="assets/social-preview.svg" alt="辩证式论文写作——找到科研论证断裂的位置" width="100%">
</p>

# 辩证式论文写作

<p align="center"><strong>用于学术写作、科研推理、实验设计与同行评审的 Codex Skill。</strong></p>

<p align="center"><strong>别再让 AI 把薄弱的科研逻辑写得更漂亮。先让它找出论证到底断在哪里。</strong></p>

<p align="center">
  <a href="https://github.com/lijinyang439-arch/dialectical-paper-writing/actions/workflows/tests.yml"><img alt="测试" src="https://github.com/lijinyang439-arch/dialectical-paper-writing/actions/workflows/tests.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT 许可证" src="https://img.shields.io/badge/license-MIT-16825D.svg"></a>
  <img alt="Codex Skill" src="https://img.shields.io/badge/Codex-Skill-4F6BED.svg">
  <img alt="中英文文档" src="https://img.shields.io/badge/docs-English%20%7C%20中文-7C3AED.svg">
</p>

[English](README.md) · 简体中文

普通 AI 写作工具会问：“怎样让这段话更有说服力？”这个 Skill 会先问：**现有证据真的支持这个主张吗？** 它先定位逻辑断点，再决定如何重写。

## 它能做什么

- **诊断科研逻辑**，检查研究问题、机制、方法、证据与结论是否闭合。
- **把主张转化为区分性实验**，而不是默认再增加一组消融。
- **重建完整论文段落与章节**，而不是逐句替换近义词。
- **执行彼此独立的同行评审循环**，直到叙事收敛或确认缺失证据才是真正阻断项。
- **处理中英文学术写作与翻译**，逐项保留命题、范围、术语、引用与 LaTeX。
- **阻止 AI 生成无依据的主张**，把思想来源与证据状态分开记录。

## 安装：30 秒快速开始

1. 克隆仓库：

   ```bash
   git clone https://github.com/lijinyang439-arch/dialectical-paper-writing.git
   cd dialectical-paper-writing
   ```

2. 把 Skill 复制到 Codex。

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

3. 新建一个 Codex 任务并输入：

   ```text
   使用 $dialectical-paper-writing 先诊断这篇论文的研究问题、机制、实验、
   结果和结论之间有哪些逻辑断点，再决定如何重写。
   ```

## 使用前 → 使用后

下面是一个**用于说明推理变化的示例蓝图**，不代表已经完成了相关实验。

### 不使用这个 Skill

```text
问题：现有方法的泛化能力有限。
缺口：很少有研究考察生理特征谱。
因此：我们提出一个用于跨数据集迁移的新模型。
```

这段话看似合理，却没有说明观察到了什么、哪些解释在竞争，也没有给出能够区分它们的结果。

### 使用 Dialectical Paper Writing

```text
具体观察
即使位于同一数据集，不同生理特征谱之间的迁移性能也存在差异。

竞争解释
A. 迁移失败主要由数据集身份造成。
B. 迁移失败主要由生理变化覆盖不足造成。

可检验预测
如果解释 B 提供了额外信息，那么在数据集身份之外，
特征谱相似度仍应能够预测迁移差异。

区分性证据
在数据划分、信息访问和调参预算一致的条件下比较两种解释。

有边界的结论
只有当 B 在 A 之外提供了新增证据时，才能提出与特征谱有关的机制主张；
否则只能报告经验效用，不能宣称机制已经得到证明。
```

它不是把原段落写得更漂亮，而是**重建段落背后的科研论证**。查看完整的[输入 → 诊断 → 输出示例](examples/01_problem_diagnosis/README.md)。

## 让它处理你的论文

| 你的任务 | 让 Skill 执行 |
|---|---|
| 研究动机薄弱 | 恢复具体观察、主流预期与真实研究张力。 |
| 方法贡献不清楚 | 把每个组件映射到问题压力、机制、替代方案、风险与检验。 |
| 规划实验 | 设计能够公平区分竞争解释的最小实验。 |
| 修改整篇论文 | 对齐引言承诺、方法、结果、讨论与结论边界。 |
| 回复审稿人 | 分类每项问题、修改对应文本，并撰写受证据约束的回复。 |
| 中文 ↔ 英文 | 翻译并回查每个命题、限定词、术语、引用与 LaTeX 命令。 |

可直接复制的任务模板见 [examples/prompts.md](examples/prompts.md)。

## 它与普通学术写作提示词有什么不同

| 普通学术写作提示词 | Dialectical Paper Writing |
|---|---|
| 优化流畅度与确定语气 | 检查论证是否配得上当前主张强度 |
| 把段落作为工作单位 | 把主张—证据关系作为工作单位 |
| 建议增加更多实验 | 选择能够区分竞争解释的最小实验 |
| 把性能提升包装成贡献 | 区分经验效用与机制证据 |
| 增加通用局限性 | 预测候选解释会在何处减弱、失效或反转 |
| 生成一版润色稿 | 对新版本进行独立评审，直至收敛或发现外部阻断项 |

## 它解决什么问题

许多论文局部通顺，整体却没有闭合。引言提出一种缺口，方法处理另一个问题，实验只报告平均性能，结论却宣称证明了尚未检验的机制。句子写得更漂亮，并不能修复这种结构。

这个 Skill 把工作单位从“句子”转向**主张与证据的关系**。它追问哪个具体观察使研究成为必要、哪种严肃的竞争解释也可能产生该观察、哪个结果能够区分不同解释，以及现有证据允许得出怎样的结论。这些答案共同构成论文主轴；语言、章节顺序、实验和审稿回复都必须服从它。

## 核心逻辑链

**六个研究阶段，两个决策门，一个反馈回路。**

<p align="center"><strong>锚定 · 解释 · 区分 · 定界 · 展示 · 收敛</strong></p>

```mermaid
flowchart TB
    subgraph GROUND["01 · 锚定研究对象"]
        direction LR
        A(["具体对象<br/>+ 分析层级"]) --> B["主流预期<br/>+ 有效范围"] --> C{{"真实张力<br/>或竞争解释"}}
    end

    subgraph DEPTH["02 · 构建解释深度"]
        direction LR
        D["现象<br/>发生了什么"] --> E["机制<br/>为何会发生"] --> F["条件<br/>何时成立、失效或反转"]
    end

    subgraph TEST["03 · 迫使不同解释产生分歧"]
        direction LR
        G{"不同解释会产生不同预测吗？"}
        G -->|会| H["区分性检验"] --> I["正向 · 空结果 · 混合 · 反向"]
        G -->|不会| R["重新设计检验<br/>或把主张降为经验效用"]
        R -.-> G
    end

    subgraph BOUND["04 · 为知识划定边界"]
        direction LR
        J["有边界的综合<br/>解决 · 保留 · 否定 · 开放"] --> K(["可证伪条件<br/>+ 开放问题"])
    end

    subgraph DISPLAY["05 · 让推理清晰可见"]
        direction LR
        L["展示式论文"] --> M["发现 → 证据 → 解释 → 边界"]
    end

    subgraph REVIEW["06 · 压力测试并实现收敛"]
        direction LR
        N{"新一轮独立审稿"}
        N -->|连续两轮通过| O(["叙事收敛"])
        N -->|外部证据阻断| P["停止仅靠文字迭代"]
        N -->|主要叙事缺陷| Q["重新打开断裂环节"]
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

这张图不是单向输送内容的流水线，而是一套论证控制系统。第一个决策门检查严肃的竞争解释能否通过不同预测产生区分性证据；如果不能，就必须重做检验，或把主张收缩为经验效用。第二个决策门把可以通过重写修复的叙事缺陷，与必须依靠实验、实现或作者判断解决的阻断问题分开。

### 防止浅层写作的五道门

| 关口 | 通过标准 | 失败信号 |
|---|---|---|
| 锚定 | 具体对象、分析层级、主流预期和真实张力均已明确。 | 论文只有主题或模块，没有可研究的问题。 |
| 解释 | 现象、机制和条件共同构成可检验过程。 | 模块名称或“更好的特征”正在代替机制。 |
| 区分 | 竞争解释对应不同可观察结果，并获得公平检验。 | 现有证据只能说明性能发生变化。 |
| 定界 | 综合明确说明解决、保留、否定、开放和可证伪的部分。 | 结论成为折中句，或强度超过研究设计。 |
| 收敛 | 独立审稿能够恢复同一主线，剩余阻断项也已正确分类。 | 新一轮修改只是在缺失证据周围轮换近义词。 |

### 深度内核：三层剥洋葱

**现象 → 机制 → 条件**是整套系统内部的解释内核。

| 层次 | 必须揭示什么 | 何时失效 |
|---|---|---|
| **现象** | 相对某个比较对象或预期出现的可测量模式 | 论文只命名宽泛主题，没有具体观察。 |
| **机制** | 能够产生该模式的中间过程 | 方法组件被当作自身的解释。 |
| **条件** | 该过程在何处增强、减弱、消失或反转 | 只罗列局限性，却没有改变任何预测。 |

深度不来自概念层数，而来自每一层都可观察、可质疑，并且对应明确检验。

## 辩证法不是制造对立

这里的辩证法是一种产生证据的研究方法，不是装饰性的“正题—反题—合题”公式。

两种观点可能真正冲突，也可能相互补充、处于不同层级、描述不同阶段、适用于不同条件，或揭示同一目标中的权衡。Skill 会先判断它们的关系，再考虑是否能够形成综合；没有真实矛盾时，不会强行创造矛盾。

因此，有效的综合不是折中表态，而要说明：

1. 主流解释仍然能够说明什么；
2. 新观察或反证改变了什么；
3. 哪种机制能够容纳当前模式；
4. 哪个条件决定不同解释的适用范围；
5. 仍有什么没有解决，以及什么证据能够作出判断。

## 科研诚信：两个账本必须分开

每个会影响研究判断的命题，都沿两条相互独立的轴记录。

### 思想来源

| 标记 | 来源 | 使用规则 |
|---|---|---|
| `R` | 参考论文或用户提供的外部材料 | 学习研究逻辑，不得写成用户自己的贡献。 |
| `U` | 用户草稿、笔记、代码、数据或明确指令 | 保留作者归属和技术含义。 |
| `S` | 在参考材料与用户思想之间形成的整合结构 | 写成综合结果，不得冒充已成立的实验事实。 |
| `A` | AI 新提出的建议 | 标记为待验证、建议方案或需要实验。 |

### 证据状态

| 状态 | 含义 | 允许的处理方式 |
|---|---|---|
| `recorded` | 能在给定文本、代码、表格、图片或日志中直接定位 | 按材料中的真实范围报告。 |
| `externally verified` | 已通过可靠的一手来源或官方来源核验 | 保留核验来源。 |
| `inferred` | 合理但尚未被直接建立的解释 | 使用受证据约束的推断表达。 |
| `untested` | 候选机制、条件、方法或预测 | 明确写成假设、方案或待执行检验。 |

两个账本可以避免常见的归属错误：用户提出的观点可能尚未验证，已发表结果也可能真实却不适用于当前研究。思想从哪里来，与它是否成立，不能互相替代。

## 用同一论点贯穿全文

Skill 按章节承担的科研功能重建论文，而不是把每一节当成彼此独立的文字块。

| 章节 | 常见弱写法 | 目标结构 |
|---|---|---|
| 标题与摘要 | 宣布一个方法和笼统优势 | 说明对象、问题压力、设计回应、主要证据与已测试范围。 |
| 引言 | 从泛化的文献缺口开始 | 先给出预期和具体困惑，最后形成可检验承诺。 |
| 相关工作 | 罗列谁做了什么 | 组织解释、假设、层级与条件之间的对话。 |
| 方法 | 按实现顺序介绍组件 | 解释每项选择面对的压力、作用机制、替代方案、代价和检验。 |
| 实验 | 堆叠数据集、基线和消融 | 让每项实验对应一个核心主张或竞争预测。 |
| 结果 | 复述表格或宣布假设得到支持 | 呈现问题、比较、数值或模式、解释与边界。 |
| 讨论 | 重复性能提升，再附加局限性 | 回到开篇张力，评估替代解释，形成有边界的综合。 |
| 结论 | 把局部结果扩展为一般性判断 | 只总结已经验证的内容及其适用范围。 |

由此形成一条闭合链路：

```text
研究背景
-> 真实问题
-> 研究缺口
-> 可检验假设
-> 方法设计
-> 实验验证
-> 结果解释
-> 结论边界
```

任意箭头断裂时，Skill 会先报告断点，再重写相关章节。

## 方法与实验是论证的检验装置

对于每个主要设计选择，Skill 都要求建立以下映射：

```text
问题压力
-> 设计回应
-> 候选机制
-> 更简单的替代方案
-> 代价或新增风险
-> 正向预测
-> 失效或反转预测
-> 区分性实验
```

增加模块不会自动增强贡献。性能提升只能说明方法在相应评估设置下具有经验效用，不能单独证明性能为何提升。

一项实验只有在具备解释契约时才进入方案：

| 字段 | 必须回答的问题 |
|---|---|
| 主张 | 该实验准备检验哪个陈述？ |
| 变量 | 改变什么，控制什么？ |
| 比较对象 | 哪个基线或竞争解释会得到公平检验？ |
| 指标 | 该测量能否支持计划中的结论？ |
| 正向结果 | 它支持什么，又仍然不能建立什么？ |
| 空结果、混合结果或反向结果 | 哪项假设或机制需要调整？ |
| 失效区域 | 方法应在何处停止受益，甚至产生损害？ |

默认选择是**最小但具有区分力的实验**，而不是“再多做一些实验”。

### 证据控制属于核心主张的一部分

只有信息条件和比较条件有效，实验才能回答原本的问题。因此，Skill 会主动检查：

- 数据划分、预处理、归一化和模型选择路径是否造成泄漏；
- 训练、验证、适应、测试与推理阶段分别能够使用哪些信息；
- 基线在数据、标签、算力、调参预算和辅助资源上是否得到公平条件；
- 随机种子、重启次数、超参数搜索、停止规则、结果汇总和统计方法能否支持复现。

语言再有说服力，也无法挽救无效的数据划分或不公平的基线。实现与论文不一致时，这种冲突会被视为科研层面的阻断问题。

## 多轮审稿如何真正收敛

深度修改采用彼此独立的“草稿—审稿—修订”循环。每一轮先阅读当前稿件，再查看上一轮结论；审稿时，把论文主张的最强版本与最可信的反对意见放在一起检验。

问题分为：

- `FATAL`：核心主张无效、与实现冲突、存在泄漏或缺乏必要证据；
- `MAJOR`：论证、证据、公平性、复现性或边界中会影响决策的缺陷；
- `MINOR`：局部报告或清晰度问题；
- `EXPRESSION`：含义成立，但被语言或组织方式遮蔽；
- `EXTERNAL-EVIDENCE`：缺失实验、实现、来源、政策信息或作者决策，单靠改写无法解决。

三个判断彼此独立：

- **叙事判断：**审稿人能否恢复研究困惑、机制、条件、证据和有边界的结论？
- **投稿判断：**已核验的实验、实现、复现信息、伦理与投稿要求是否支持提交？
- **翻译判断：**目标语言是否完整保留已经确定的科研含义，并符合自然写作习惯？

当连续两轮独立审稿都不存在未解决的致命或主要叙事问题，或剩余问题已经需要外部输入时，文字迭代停止。说服力更强的表述不会提高实证准备程度。

## 展示研究，而不是为结论辩护

在章节功能允许时，最终文本采用展示式顺序：

```text
核心发现 -> 直接证据 -> 有边界的解释 -> 必要适用范围
```

最终清理会删除没有科学命题的自我辩护、重复免责声明、空洞元话语、泛化警告和多层弱化词；如果某个限定词会改变概率、因果性、普遍性、证据状态或安全含义，则保留一次准确表达。

目标既不是制造强硬语气，也不是表演谨慎，而是让信息清晰可见：读者无需从修辞填充物中挖掘结果、依据和边界。

## 中英文学术写作

中英文转换属于研究证据链的一部分，而不是最后附加的语言工序。除非用户明确批准目标语言包含更新内容，源语言始终是语义依据。

翻译流程必须保留：

- 每个命题及其技术依赖；
- 否定、比较、转折、条件、例外和递进；
- 因果强度，以及观察、机制和解释之间的区别；
- 数据集、受试者、群体和模型层面的不同结论；
- 平均趋势与普遍结果的差别；
- 训练、验证、测试、适应和推理阶段的信息条件；
- 术语、数值、引用、符号、标签、公式与 LaTeX 命令。

英文校订会消除中式语序、宣传性表达、空连接词、名词堆叠和模板化生成痕迹。最后一次忠实性检查把清理后的英文重新与中文原文比较，而不是只对照首版译文。

## Skill 能做什么

| 路由 | 典型任务 | 主要交付物 |
|---|---|---|
| `diagnose` | 判断研究问题和动机是否真实成立 | 论证诊断与断链定位 |
| `idea-fusion` | 融合参考论文和用户已有思想 | 保留来源的综合结构与同质化风险 |
| `method-design` | 设计或审计方法架构 | 模块必要性、替代方案、风险与预测 |
| `experiment-design` | 设计主实验、对照、消融、稳健性或泛化检验 | 主张—实验矩阵与最小证据方案 |
| `section-rewrite` | 重写摘要、引言、方法、结果或讨论 | 基于章节蓝图的完整替换稿 |
| `full-paper` | 重建整篇论文并反复审稿 | 可审计写作包与收敛后的叙事 |
| `review-only` | 模拟严格且公平的同行评审 | 指向具体位置并标注严重程度的报告 |
| `review-response` | 分析审稿意见并准备回复 | 行动台账、修订文本和受证据约束的回复 |
| `translate` | 翻译或复核中英文科研文本 | 自然的目标文本与忠实性控制 |
| `code-latex` | 检查科研代码、绘图、复现流程或 LaTeX | 经核验的实现或完整文件级修改 |

### 适合使用

- 论文语言通顺，但动机、实验和结论彼此错位。
- 需要借鉴参考论文，又必须控制原创性和思想归属。
- 机制主张缺少竞争解释或具有区分力的实验。
- 用户需要可直接替换的完整段落或章节，而不是近义词修改。
- 需要通过多轮独立审稿暴露结构问题并实现收敛。
- 中文研究内容需要转化为准确、克制、自然且不发生语义漂移的学术英文。

### 不能替代

- 缺失数据、尚未运行的实验、不可见的实现细节或必须由作者作出的决定；
- 需要相应资质的统计、临床、法律或伦理审查；
- 尚未从官方来源核验的当前投稿规则；
- 研究本身没有建立的新颖性、因果性、安全性或泛化证据。

## 可审计的长任务产物

短任务在内部维护必要映射。整篇论文、多轮审稿或双语项目可以创建 `research_writing_output/`，其中包括：

- `source_ledger.md`
- `dialectical_argument_map.md`
- `claim_evidence_matrix.md`
- `section_blueprints.md`
- `rewrite_matrix.md`
- `review_cycles/`
- `translation/term_ledger.md`
- `translation/fidelity_audit.md`
- `final_audit.md`

使用以下命令校验完整工作包：

```bash
python skills/dialectical-paper-writing/scripts/validate_work_product.py \
  research_writing_output --route full --min-review-rounds 2
```

双语任务需要增加 `--translation`。

## 仓库结构

```text
.
├── README.md
├── README.zh-CN.md
├── CONTRIBUTING.md
├── LICENSE
├── .github/workflows/tests.yml
├── assets/
│   ├── social-preview.svg
│   └── social-preview.png
├── examples/
│   ├── README.md
│   ├── prompts.md
│   └── 01_problem_diagnosis/
│       ├── input.md
│       ├── analysis.md
│       └── output.md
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

主 `SKILL.md` 保存控制流程，细节协议只在相应任务路由触发时加载。这样既避免无关内容占据上下文，也不会把复杂科研工作压缩成空泛建议。

## 验证

```bash
python -m unittest discover -s tests -v
```

测试会检查必要 Skill 文件、frontmatter、界面元数据、本地 Markdown 链接、参考文档结构、双语 README 契约和长任务产物校验器。GitHub Actions 会在推送和拉取请求中执行相同检查。

## 参与贡献

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。有效贡献应当改变可观察的助手行为，保持思想来源与证据边界，并避免复制已经由其他文件负责的规则。

## 许可证

本项目采用 [MIT License](LICENSE)。
