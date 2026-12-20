# PRL 逐节微模板与可选蓝图库（Section Blueprints）

本文件为 PRL 的每一个组成部分提供**多种可选的结构蓝图与原创句式骨架**。写稿时先根据论证任务选定最匹配的变体，再填入你的具体物理内容——**绝不机械套词或生搬硬套样稿句子**。

---

## 1. Title（标题：3 种可选范式）

| 选项 | 范式 | 适用场景 | 结构公式 |
| --- | --- | --- | --- |
| **T1** | 平台 + 冒号定位型 | Type A（通用平台、强普适性） | `[Specific Platform]: [Concise Physical Role for Target Phase]` |
| **T2** | 直接概念命名型 | Type C / D（新相、新耦合、简洁有力） | `[Modifier / Mechanism] [Target Magnetic / Quantum Phase]` |
| **T3** | 完备分类/物理效应直陈型 | Type B / E / F（分类层级、特定体系中的物理效应） | `[Complete / Nonrelativistic / Microscopic] [Physical Phenomenon] in [Target Systems]` |

**避坑**：禁用 `Theoretical Study of...`、`First-Principles Investigation of...`、`A Novel Approach to...`、`Toward...`。

---

## 2. Abstract（摘要：2 种可选结构，严格 110–150 词）

### 选项 A1：四步紧凑型（适合 Type A / D / E）
1. **现状与缺口（1 句）**：点出目标物理现象的对称/微观背景及现有实现方式的限制。
2. **核心机制或构造（1–2 句）**：`Here we show that ...` 直接交代你提出了什么构造方法、判据或保护机制及其对称结果。
3. **模型与材料量化证据（1–2 句）**：说明极小模型验证了什么、DFT/数值计算在哪些代表材料中给出了什么量级的效应（如劈裂值、能垒或输运响应）。
4. **实验可区分性与意义（1 句）**：指出最直接的调控手段或实验探测特征（不写空洞应用口号）。

### 选项 A2：五步分类/多铁型（适合 Type B / C / F）
1. **核心问题（1 句）**：交代需要分类的物理量或需要耦合调控的序参量。
2. **对称框架与完备结果（1–2 句）**：给出群论判据、分类层级/上限或朗道不变量。
3. **极小模型或自由能图像（1 句）**：说明对称适配模型或有效自由能如何捕捉核心物理。
4. **材料筛选与代表实现（1–2 句）**：给出筛选数据库/代表候选（含电子/磁振子或 2D/3D）及关键数值。
5. **输运/开关读出（1 句）**：说明允许/禁止的响应或可逆翻转机制。

> **摘要红线**：不列举章节顺序（禁止 `First we..., then we...`）；不引用参考文献编号；尽量不引入未在摘要内用词解释的生僻缩写。

---

## 3. Introduction（引言：三段式黄金弧线 + 多起笔选择 + 去防御性）

PRL 引言最稳定、最有说服力的结构是 **3 个紧密咬合的段落**（总计 ~350–450 词），切忌拆成 4–5 段零碎短段。

### Paragraph 1：大背景与对称基石（3 种可选起笔）
- **起笔 I1（对称框架直入型 — 推荐用于自旋群/分类/转角类）**：
  - 句 1：指出非相对论自旋劈裂或目标物性可由具体对称群（如自旋群 $[U^s\|h]$，顺手给出简明记号定义）分类。
  - 句 2–3：用 1–2 句把已知相（如共线交错磁/全补偿亚铁磁）与目标相（如共面奇宇称磁体及其核心反幺正对称 $[C_{2\perp}^s \mathcal{T} \| E]$ 的一行推论）一次讲清。
  - 句 4：点出该自旋织构/劈裂对电学、光学、自旋输运或超导的直接物理后果（配核心文献引用）。
- **起笔 I2（共性表观对比型 — 推荐用于 Type D 新范式）**：
  - 句 1：指出具有某共性优势（如零净磁化、无杂散场、太赫兹动力学）的磁体在凝聚态与自旋电子学中的地位。
  - 句 2–3：说明传统对称保护机制如何实现零净磁化与自旋劈裂的共存，同时指出它们共享的对称约束。
- **起笔 I3（序参量与调控需求型 — 推荐用于 Type C 多铁/耦合）**：
  - 句 1：点出目标磁相的对称根源（如非磁性配体环境打破平移/反演对称）。
  - 句 2–3：指出当前在寻找高对称/可控材料以及实现确定性态翻转上面临的核心物理障碍。

> **Para 1 纪律（严格遵守）**：
> - **去防御性**：不要在引言中塞入防御性括号（如 `(for degeneracies, the multiplet spin trace)`）；保持引言利落直白（引标准文献 + 一行推导），把简并/边界限定放到理论节或 SM。
> - **通用背景一次讲清**：把通用领域背景和共享记号留在 Para 1，让第二节理论部分专注本文特定平台；单次使用的判据则留在调用处，不提前塞入引言。
> - **避免同义反复与重标点**：若首句已写 `Nonrelativistic spin splitting`，引言中**不要重复** `Without spin--orbit coupling (SOC)`（留待后文首次发挥功能处定义 SOC）；禁用分号（`;`）与破折号（`---`）串联长句。

### Paragraph 2：收束到具体平台 + 平静的开放问题（2 种可选收尾）
- **结构**：前 2–3 句聚焦到你的具体研究平台（如转角二维磁体、配体旋转钙钛矿、光驱动磁体、高阶波分类），客观概括已有进展及其适用边界；最后一句收束到尚未解决的科学问题。
- **收尾 P2-A（克制开放陈述 — 最推荐）**：
  > `So far, however, these efforts have remained confined to [existing regime], and whether [target platform / mechanism] can realize [target physics] remains an open question.`
- **收尾 P2-B（具体缺失环节陈述）**：
  > `Yet a complete symmetry classification of [target quantity] and a general route to [target realization / control] are still lacking.`
- **禁止**：禁用反问句（`Can twisted bilayers realize ...?`）、禁用戏剧化夸张转折（`Surprisingly, every single rule reverses!`）、禁用提前剧透本文结论。

### Paragraph 3：`In this Letter, ...`（4 种可选叙事弧）
- **弧线 L0（方法驱动 5 步弧 — 最推荐用于新设计方法/通用平台型，Type A / E）**：
  1. **提新方法 + 物理前提（引 Fig. 1）**：开门见山提出你的通用方法及其物理前提（如强层内磁各向异性使磁矩随晶格刚性旋转），**避免** `we establish the symmetry, microscopic, and transport criteria` 这类抽象空洞起笔。
  2. **用该方法做完备分类**：借助该方法（如堆叠/转角自旋群理论）穷举所有对称允许的自旋点群与自旋劈裂类型。
  3. **构造对应极小模型 & 点明微观本质差异**：构造对应的紧束缚模型，并明确指出与前人平台最关键的微观区别。
  4. **用 DFT 验证该方法本身的有效性**：明确写清第一性原理计算是在真实材料上**验证所提方法本身的有效性**（而不只是给材料贴波型标签）。
  5. **输运响应与可调性**：分析对应输运/电学响应以及外参（如层间距、转角）的连续调控。
  > 参考骨架：`In this Letter, we propose [general method] based on [concrete physical premise], as illustrated in Fig. 1. Using [stacking/symmetry theory], we classify all symmetry-allowed [SPGs and spin splittings] across [platform]. We then construct the corresponding minimal tight-binding models, identifying [key microscopic distinction from prior platforms]. First-principles calculations on [representative candidates] validate the effectiveness of this approach and yield [quantitative scale]. We further evaluate the resulting [transport responses] and demonstrate continuous tunability via [interlayer spacing / twist angle].`
- **弧线 L1（机制优先因果弧 — 适合单机制突破型，Type A / E）**：
  `In this Letter, we show that [concrete physical action / premise] produces [intermediate physical state] with [key symmetry consequence]. Using [theoretical method], we identify [selection rules / classification / criterion]. We further construct [minimal model] to verify [key control test], and demonstrate in [candidate materials] via first-principles calculations that [quantitative result]. Finally, we show that [observable / transport / switching readout].`
- **弧线 L2（分类-模型-材料-输运闭环弧 — 适合 Type B / F）**：
  `In this Letter, we establish a complete symmetry classification of [target observable] in [system class], proving that [key bound / rule]. Guided by this framework, we construct minimal symmetry-adapted models covering [all allowed types] and distinguish them from [naive alternatives]. Screening [databases / material families] yields [number / representative electronic and/or magnonic candidates] with [quantitative highlights]. We also identify [transport / experimental criterion] that separates [distinct symmetry classes].`
- **弧线 L3（耦合-开关闭环弧 — 适合 Type C / D）**：
  `In this Letter, we propose [mechanism / phase] driven by [symmetry / filling / coupling condition]. By formulating [Landau theory / unified model], we derive the [invariant / quantization criterion] governing [target response]. We formulate [general realization recipes / database screening] and identify [2D/3D material candidates]. In [representative material], we demonstrate [deterministic switching / distinctive optical or Hall response] accessible to [experimental probe].`

> **Para 3 红线**：**严禁 `First, ... Second, ... Third, ... Finally, ...` 流水账清单体**；严禁在此堆砌未定义的缩写或技术行话；保持每句有清晰物理因果。

---

## 3.5 小标题定名蓝图（Section Heading Rules）

PRL 正文行内斜体小标题 `\textit{...---}` 必须同时满足四条硬标准：
1. **长度与格式**：严格 **1–6 个词的物理名词短语**，句首大写（Sentence case），最多含一个 `and`，禁用新闻体冒号和完整句子。
2. **锚定逻辑角色 + 核心关键词**：标题必须显式体现“这一节在全文中的逻辑作用 + 论文核心关键词”，而不能只写局部机制名词。
   - 坏例：`Interlayer hybridization`（只描述了局部耦合，看不出这一节是整篇的极小模型）
   - 好例：`Twisted odd-parity model` 或 `Minimal symmetry-adapted models`（一眼看出逻辑角色与主题词）
3. **宏观可读性测试**：把全篇 4–5 个小标题单独抽出来连读，读者应能完整复原“对称设计 → 微观模型 → 材料验证 → 输运调控”的整条逻辑链。
4. **标准参考序列**：
   - `Symmetry classification of [platform]` → `Minimal [keyword] model` → `First-principles validation` → `Transport responses and tunability` → `Discussion`

---

## 4. 核心理论段微模板（按论证任务 4 选 1）

### 选项 S1：几何/堆叠对称演化模板（Type A / E）
1. **首句立前提**：先陈述决定磁构型的能量尺度或几何前提（如强面内各向异性使层内磁矩随晶格刚性旋转）。
2. **拆分必要条件**：明确写出目标相需要哪几条独立条件（例如：条件 1 磁补偿，条件 2 破缺特定对称，条件 3 保留特定联合对称）。
3. **逐操作追踪**：每施加一个几何操作（翻转、转角 $\theta$、滑移），立即写清“哪个旧对称消失、哪个新联合对称存活、其自旋伴随操作为何取该几何角度”。自旋操作统一用上标 $s$（$[U^s\|h], C_{2\pm}^s$），实空间操作无上标（$C_{2z}, C_{3z}$）。
4. **导出选择定则 → 亮出反直觉禁戒定理 → 计数 → 引表**：由存活对称性导出对可观测量 $\mathbf{s}(\mathbf{k})$ 或 $\Delta E(\mathbf{k})$ 的约束；若有反直觉 no-go 定理，**用一句话物理直觉（如稳态自旋力矩平衡）直接在正文讲清**，不要埋进 SM；再报合法群类数目并首次引用紧凑 `Table I`（优先 `Monolayer G | Bilayer | SPG | s_\perp(k) | Wave` 高密度列）。

### 选项 S2：完备群论分类模板（Type B）
1. **四要素开篇**：在同一或相邻两句内锁定——(1) 体系类型（如 collinear magnets without SOC），(2) 展开点（如 around the $\Gamma$ point of highest symmetry），(3) 对称操作群，(4) 待分类物理量及其变换律 $\Delta E(\mathcal{O}\mathbf{k}) = \chi^\Delta(\mathcal{O})\Delta E(\mathbf{k})$。
2. **区分表示层级**：显式区分磁序参量表示 $\Gamma_N$ 与可观测量表示 $\Gamma_\Delta$（以及外场/结构驱动表示 $\Gamma_A$），写出乘积包含关系与外场反转推论。
3. **全集、排除与上限**：声明搜索全集（如全部 32 点群或 122 磁点群）、逐条给出排除依据、证明阶数上限（如 $\ell \le 9$）。
4. **判别性案例 → 速查表**：先用 1–2 个具体点群演示“两步查表法”，再引出 End Matter 完整速查表。

### 选项 S3：朗道理论与不变量耦合模板（Type C）
1. **母群与序参量表示**：并列写出母相空间群下各序参量的不可约表示（标注波矢 $\mathbf{q}, \mathbf{q}'$ 与自旋/空间变换性）。
2. **不变量条件与约简**：写出耦合自由能的群论不变量条件 $\Gamma_1 \subset \Gamma_A \otimes \Gamma_B \otimes \dots$，**先解释为何某一部分（如自旋部分）自动包含恒等表示而可约去，紧接着用一句解释剩余空间条件筛选出了哪条物理通道**。
3. **亚群诱导与次级耦合**：讨论降对称后的亚群诱导（subduction）及次级序参量，说明 SOC 是否破坏该保护。

### 选项 S4：概念对比与保护机制模板（Type D）
1. **共享表观引入**：先说明新旧相在哪些观测量上完全一致（因此无法仅靠它们区分）。
2. **保护机制对照**：指出旧相对称保护的根源，再引入新相的严格保护公式（如占据数整数差 + 带隙保护）。
3. **单变量统一模型**：写一个极小哈密顿量，用单一可调参数在旧相与新相之间连续/离散切换，证明差异的纯粹性。

---

## 5. Minimal Model（极小模型段：3 项必含要素）

1. **最小自由度与对称来源**：写明基底（子晶格 $\boldsymbol{\tau}$、层指标、自旋 $\boldsymbol{\sigma}$）与每一耦合项的对称允许来源；若涉及结构畸变，交代合理的微观标度律（如键长标度）。
2. **显式解析公式**：尽量给出解析劈裂公式或主导阶有效项（如 $\Delta E_\nu(\mathbf{k}) = 4\nu J d_z(\mathbf{k})/\mathcal{N}(\mathbf{k})$），让读者无需跑数值代码就能看清哪个项控制零点、节点数与符号。
3. **至少 1–2 项物理对照检验（Control Tests）**：
   - **关耦合对照**：关掉层间跃迁/交换或结构畸变后，目标效应是否严格归零？
   - **反转对照**：反转手性、配体角、转角符号或序参量后，劈裂/自旋织构是否严格反号？
   - **构造对照**：与朴素唯象正则化（或最大对称群模型）相比，你的对称适配模型消除了哪些人为假象？

---

## 6. Material Realization & Screening（材料段：3 种组织方式）

- **方式 M1（数据库高通量筛选 + 跨类代表 — Type B / C）**：交代数据库名称（如 MAGNDATA、C2DB）与精确筛选条件 → 报出筛选总数并把明细表锚定在判断句旁（`Table S2`） → 精选 2–3 种代表材料（如 2D vs 3D，或电子金属 vs 磁振子绝缘体）逐一剖析结构、磁群、DFT 劈裂数值与 SOC 稳健性。
- **方式 M2（普适构造配方 + 每条配一例 — Type D）**：用编号列出 2–3 条可迁移的材料构造策略（如 Janus、交错势、元素替代），每条配方后紧跟对应代表材料的 DFT 能带、DOS/IDOS 与声子/Hubbard-$U$ 稳定性。
- **方式 M3（多晶格代表展示平台普适性 — Type A / E）**：覆盖 2–3 种不同母晶格对称性的范德华单层，展示同一几何操作如何稳定产出不同波型（如 $d/g/i$ 或 $p/f$）的劈裂与织构，并给出层间距/转角/能量稳定性边界。

> **材料段铁律**：
> 1. 每给出一个代表材料，至少交代四项信息：(1) 结构与磁构型（含晶格/磁群），(2) 计算方法与关键参数（泛函、$U$ 值、是否含 SOC），(3) 定量特征指标与能窗，(4) 已知限制（放在段中紧邻数值处，**不在段尾用防御性句子泄气收尾**）。
> 2. **图件–SM 分工**：正文能带图保持清爽（短轴标 $E - E_F$、紧凑竖向 colorbar 仅标 `+`/`-` 与 $s_z$）；把精确算符定义、投影区域、数值峰值、能量零点算法与网格收敛基准全部放入 SM。

---

## 7. Transport / Response & Conclusion（输运响应与结语）

### 输运/响应段（2 选 1）
- **选项 R1（响应计算 + 直观解析极值）**：先用 Kubo / Boltzmann / 线性响应公式给出真实材料数值，再配一个极简两能带/两层解析表达式解释峰值、角度依赖或开关翻转机理。
- **选项 R2（对称选择定则 + 对比选型）**：用磁点群/自旋点群列出允许与禁止的张量分量（例如比较支持 AHC 的群与立方禁止群），直接转化为实验识别判据。

### 结语段（Conclusion / Discussion，150–220 词，2 选 1）
- **选项 C1（三维度凝练 + 实验探针 — 适合平台/配方型）**：用简洁的 2–3 点概括核心优势（如 Universality、Robustness、Tunability），紧接给出最直接的实验表征手段（ARPES、SARPES、MOKE、ST-FMR、INS 等）。
- **选项 C2（区分判据 + 开放边界 — 适合分类/概念型）**：总结如何用实验观测把本工作预言的新相与易混淆相彻底区分开，客观指出尚未覆盖的高阶情形或向冷原子、磁振子、超导体系的自然延伸，不拔高普适性，也不以道歉式限定收尾。

---

## 8. End Matter & Supplemental Material（分流蓝图）

### End Matter（2 种最佳用途）
1. **短证明模式**：1–2 个自洽的简短解析附录（如微扰推导、必要条件/no-go 证明、自由能积掉步骤），每个 150–300 词，配编号方程 `(A1), (A2)...`。
2. **完备速查表模式**：1–2 张跨双栏的群论分类大表或材料筛选总表，前配一段 80–120 词的“如何读表与符号口径说明”。

### Supplemental Material（标准模块清单 — 严守“如无必要，勿增实体”）
- **Sec. I**：完整群论/矩阵推导与对称操作显式定义（与正文符号 100% 一致，**零私有别名**）。
- **Sec. II**：极小模型全推导、解析能带、形态因子表与对照检验（含反转检验）。
- **Sec. III**：微扰/微观耦合机制推导与替代机制量级排他论证（如驱动体系的 $1/c^2$ 压低估算）。
- **Sec. IV**：数值收敛性测试（$k$ 网格、Floquet 截断 $n_{\max}$、频率 $\Omega$、能量截断、Hubbard-$U$ 扫描）与能量零点/投影区域算法说明。
- **Sec. V**：全部候选材料的 DFT 计算细节、晶格参数、磁基态能量差、声子稳定性与含/不含 SOC 能带对比。

---

## 9. Cover Letter & Reply to Referees（投稿配套微模板）

### Cover Letter（严格 1 页，4 段克制版）
1. **开篇提交信息（2 句）**：稿件标题、作者、目标期刊（*Physical Review Letters*），一句话直陈核心物理发现。
2. **为何满足 PRL 广谱兴趣（Broad Interest，1 段）**：讲清为什么这项工作不只对细分材料方向重要，而是解决了凝聚态磁学/对称性/拓扑/输运中的某个一般性物理问题，或提供了可跨体系迁移的设计原理。
3. **关键新颖性与验证亮点（1 段，3–4 句）**：具体列出理论突破、模型/材料量化验证与明确实验可检验预言（避免空洞形容词）。
4. **声明与推荐/回避审稿人（1 段）**：原创未一稿多投声明，必要时列出 3–5 位客观相关的推荐审稿人及理由。

### Reply to Referees（逐点回复 4 步结构）
对每一条审稿意见（`Comment 1`, `Comment 2`, ...），严格采用：
1. **礼貌而精准地复述/回应核心关切**（不卑不亢，拒绝过度谄媚如 `We are deeply grateful for this brilliant and insightful comment`；用 `We thank the Referee for raising this important point regarding ...`）。
2. **正面物理回答 + 量化/解析新证据**（直接给出新计算数值、新推导公式或收敛测试结果，若不同意审稿人某点，用严格数学/物理依据平静说明）。
3. **精准标注修改位置**（写明页码、栏号、段落与具体小节，如 `In the revised manuscript (Page 3, left column, second paragraph) and Supplemental Material (Sec. III.G, Fig. S7), we have ...`）。
4. **引用修改后的 verbatim 英文片段**（用缩进或标红说明，方便审稿人免翻全文即可核查）。
