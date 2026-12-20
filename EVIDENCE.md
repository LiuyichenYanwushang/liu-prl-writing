# 写作规则的公开证据与原创改写练习

以下是对公开已发表 PRL 及对应 Supplemental Material（SM）论证顺序的结构化归纳，并非原文引语。右栏为可复用的新稿自检标准，属于作者工作流约定，并非期刊硬性规定。

## 一、公开样稿论证结构证据表

| 公开来源与定位 | 核心架构范式 | 可复核的论证顺序观察 | 新稿自检要点 |
| --- | --- | --- | --- |
| [Liu, Yu & Liu, PRL 133, 206702 (2024)](https://doi.org/10.1103/PhysRevLett.133.206702)（Editors' Suggestion）<br>正文 *Approach and symmetry analysis* + *Tunability*；SM Sec. I–IX | **Type A**<br>几何/堆叠通用平台 + 解析输运优化 | 1. 先分离目标相所需的独立条件（磁补偿 vs 连接相反自旋子晶格的旋转对称性），再说明哪些由单层提供、哪些由翻转/转角引入。<br>2. 每改变一次几何结构，立刻指出存活与消失的对称操作及物理后果。<br>3. 输运段先用 Kubo 公式算真实数值，再给出直观的双层解析极值公式解释为何存在最优转角。<br>4. 结语以编号明确概括普适性、鲁棒性、可调性三大优势及对应实验探针；SM 用显式矩阵逐一证明滑移鲁棒性与参数拟合。 | 给每一步构造标明它解决了哪条对称条件；绝不把特定堆叠才有的性质归给单层；有数值极值时尽量配一个透明的解析图像。 |
| [Liu et al., PRL 134, 116703 (2025)](https://doi.org/10.1103/PhysRevLett.134.116703)<br>正文 *Filling-enforced fully compensated ferrimagnetism* + *Realization schemes*；SM Sec. I–IV | **Type D**<br>概念新范式对比 + 普适实现配方 | 1. 从共享同一表观（零净磁化）的已知相（cAFM、AM）切入，在 Fig. 1 中用对称保护 vs 填充保护作分类对比。<br>2. 用简单严格的占据数公式 $M=\mu_B(N_\uparrow - N_\downarrow)$ 配合带隙保护说明“填充强制”本质，再构造统一紧束缚模型，通过单一参数切换实现三类相的严格单变量对照。<br>3. 给出 3 条编号普适材料构造配方（Janus、交错势、元素替代），每条配代表材料与积分态密度（IDOS）验证。<br>4. 结语回归实验可区分性（如光学 Kerr/Faraday 与反常霍尔响应）。 | 先讲清楚“哪些观测量无法区分新旧两相”，再亮出“哪一条判据能唯一区分”；对照实验每次只改变一个关键对称或能带条件。 |
| [Liu & Liu, PRL 136, 256709 (2026)](https://doi.org/10.1103/21z4-c9p2)<br>正文 *Landau theory* + *Multiferroicity* + **End Matter**；SM Sec. I–VI | **Type C**<br>朗道三线性耦合 + 多铁开关 + 数据库筛选 + End Matter | 1. 并列给出母群下两类序参量的不可约表示变换，写出三线性不变量条件，先利用自旋部分包含恒等表示进行约简，再紧接一句指出剩余空间条件筛选出的物理通道。<br>2. 紧束缚模型结合物理标度律（如键长标度）展示配体旋转如何定量诱发 $d/g/i$ 波劈裂，并检验序参量反转的对称等价性。<br>3. 在具体材料中写出显式朗道自由能，积掉二次序参量，用有效系数符号解释相选择，并给出双势阱垒高与可逆反常霍尔开关。<br>4. 把完备分类大表放入 **End Matter**，把多极矩分解、对称判据表与多材料 DFT 细节放入 SM。 | 公式前先说明为何能约去某一部分；公式后立刻指出剩余条件选出了什么通道；用 End Matter 承接大表，保持正文叙事连贯。 |
| 完备奇宇称自旋劈裂层级分类范式（2026）<br>正文 *Complete classification* + *Minimal models* + *Material candidates* + **End Matter**；SM 收敛性与微观耦合推导 | **Type B + Type F**<br>完备群论分类（含阶数上限）+ 对称适配极小模型 + 电子/磁振子双实现 | 1. 在引言即明确自旋群记号，在分类段开头同时锁定对象（共线磁体）、展开点（最高对称点 $\Gamma$）与最低阶判据。<br>2. 明确区分序参量表示 $\Gamma_N$ 与劈裂表示 $\Gamma_\Delta$，在乘积定则后紧接写出外场手性反转的直接推论（并在 SM 中验证）。<br>3. 极小模型给出显式解析劈裂公式，并对比“对称适配构造”与“朴素唯象正则化”的差异。<br>4. 材料段说明为何为磁振子另选绝缘体候选，在 SM 中用微扰推导解释为何主导机制远强于相对论替代项，并给出截断/频率收敛性测试；两张完整速查表置入 **End Matter**。 | 分类段四要素（对象、展开点、对称操作、物理量）缺一不可；外场/手性驱动必做反转检验与截断收敛测试；选择绝缘体或金属候选材料时明确交代物理动机。 |

---

## 二、原创改写对照练习（用于训练与校准语感）

### 练习 1：把空洞的对称性断言改为可复现的变换推导
- **初稿（空洞、不可核查）**：
  *The symmetry of the system strongly constrains the response and leads to interesting anisotropic behavior.*
- **改写（可独立复现、边界清晰）**：
  *Let the in-plane electric field be $\mathbf{E} = (E_x, E_y)$. Under mirror reflection across the $xz$ plane, $E_x$ is even whereas $E_y$ is odd. Because the target observable $Q$ is odd under the same reflection, its linear response can depend on $E_y$ but not on $E_x$.*
- **核查要点**：读者能直接验证奇偶性；同时注意“允许 $E_y$”不等于系数非零，非零性仍需模型或计算确认。

### 练习 2：把“流水账清单体”的 `In this Letter` 改为“机制优先叙事弧”
- **初稿（审计报告体、割裂）**：
  *In this Letter, we systematically investigate twisted magnetic bilayers. First, we establish a general symmetry framework. Second, we construct a minimal tight-binding model. Third, we perform first-principles calculations on candidate materials. Finally, we calculate the transport response.*
- **改写（因果连贯、突出物理发现）**：
  *In this Letter, we show that twisting two identical collinear antiferromagnetic monolayers with in-plane moments breaks inversion symmetry while preserving a layer-exchange spin rotation, stabilizing a compensated coplanar state with odd-parity spin textures. Using a symmetry-adapted bilayer model, we identify the interlayer exchange condition required to lift band degeneracy and isolate the resulting spin-momentum locking. First-principles calculations on van der Waals candidates confirm sizable odd-parity splitting near the Fermi level, which produces a switchable current-induced spin polarization detectable by spin-orbit torque measurements.*
- **核查要点**：每一句都说明“具体物理机制产生了什么后果”，而不是报菜名式地罗列工作步骤。

### 练习 3：把“夸大宣称 + 泛引文献”改为“精准证据锚定”
- **初稿（过度拔高、证据脱节）**：
  *Remarkably, our material screening demonstrates that this mechanism is universal and produces a huge spin splitting across all hexagonal magnets, opening promising avenues for spintronics [1–5].*
- **改写（克制、锚定具体证据）**：
  *Screening collinear magnets in the database under the required point-group criterion yields four hexagonal candidates (Table S2 in the Supplemental Material). Taking compound X as a representative insulator, our first-principles calculations find a momentum-dependent splitting of 42 meV along the $\Gamma$–$M$ path without spin--orbit coupling, which remains qualitatively unchanged when weak relativistic corrections are included.*
- **核查要点**：交代筛选范围、把 SM 表号放在具体数字判断旁、区分无 SOC 与含 SOC 结果、删除空洞的 `opening promising avenues`。

### 练习 4：消除重复的 `Because` 句首与冗长从句
- **初稿（单调堆叠）**：
  *Because the intralayer anisotropy is much stronger than the interlayer exchange, the moments remain locked within each layer. Because the two layers are rotated by an angle $\theta$, their Néel vectors form a relative angle $\phi$. Because this configuration is coplanar, the system preserves $[C_{2\perp}^s \mathcal{T} \| E]$.*
- **改写（主语清晰、节奏紧凑）**：
  *Strong intralayer magnetic anisotropy locks the moments within each monolayer, so twisting the upper layer by $\theta$ rotates its Néel vector relative to the lower layer by an angle $\phi$. The resulting coplanar magnetic order preserves the spin-only antiunitary symmetry $[C_{2\perp}^s \mathcal{T} \| E]$.*
- **核查要点**：用清晰的物理因果动作串联，避免机械重复同一连词。

---

## 三、声明与边界

陈述式开头、三段式引言、符号先定义、分类表后置、不为页数删稿、以及 End Matter/SM 分流均为本技能总结的高效编辑约定，不应据此宣称全部 *Physical Review Letters* 文章都必须采用完全相同的格式。
