# PRL 克制学术语感与去 AI 腔指南（Style & Anti-AI Guide）

凝聚态物理 *Physical Review Letters*（PRL）的最高级语感是：**克制、直接、物理主语有力、因果链清晰、零空话**。本文件提供 AI 高频套话黑名单、精准替换策略，以及标点、句法、模态词与防御性写作的清洗标准。

---

## 一、AI 高频套话黑名单与精准替换表

写完初稿后，逐条扫描并替换以下典型 AI 痕迹：

| 禁用 / 慎用的 AI 套话 | 病症诊断 | 推荐的 PRL 克制写法 |
| --- | --- | --- |
| `has attracted intense / considerable / tremendous research interest` | 空洞宏大开场白，审稿人一眼跳过 | 直接写物理机制与具体功能价值（如 `combines zero net magnetization with nonrelativistic spin splitting`） |
| `opening promising / exciting new avenues for spintronics` | 万金油结尾，换到任何论文都成立 | 落到具体可测或可调控对象（如 `providing an electrically readable probe via ...` / `enabling stress-reversible Hall transport`） |
| `Crucially,` / `Remarkably,` / `Interestingly,` / `Notably,` / `Importantly,` | 情绪化副词，用语气替代物理论证 | **直接删掉副词**，让物理事实本身说话；需要转折时用 `However,`、`In contrast,`、`By contrast,` |
| `To substantiate / validate our theoretical framework,` | 冗长元话语，以“我们”而非物理对象为主语 | 直接切入物理动作（如 `To isolate the role of interlayer hopping, we ...` / `We next test this selection rule in ...`） |
| `plays a pivotal / crucial / vital / paramount role in` | 职场公关词，缺乏物理含义 | 写出具体物理作用（如 `governs`、`selects`、`enforces`、`forbids`、`lifts`、`reverses`） |
| `A fundamentally different possibility emerges` / `sheds new light on` | 虚张声势、信息量为零 | 直接点明具体物理对象与差异（如 `Coplanar magnets instead host spin textures odd in \mathbf{k}`） |
| `We systematically investigate / comprehensively explore` | 报工作量而非报物理发现 | 直接写核心结论（如 `We show that ...`、`We establish a complete classification of ...`、`We derive ...`） |
| `leverage` / `utilize` / `harness` / `delve into` / `paradigm shift` | 典型 LLM 腔 | 改用朴素精准动词：`use`、`exploit`、`apply`、`analyze`、`route`、`mechanism` |
| `First, ... Second, ... Third, ... Finally, ...`（在引言末段机械罗列） | 审计报告体，割裂物理因果 | 改用自然因果递进（`we propose ... → Using this strategy, ... → We further construct ... → Using DFT, ... → Finally, ...`） |
| `expand / reshape the landscape of ...` | 泛用宏大隐喻（仅在确有清晰领域演进对比时慎用） | 优先用具体物理陈述（如 `Nonrelativistic spin splitting provides a symmetry-based classification of compensated magnetism`） |

---

## 二、去“防御性写作”指南（引言 vs 正文 vs SM 分层）

过度防御的英文（到处塞括号免责）和过度吹嘘的英文一样伤人。正确做法是**分层安放严谨性**：

| 内容类型 | 应该放在哪里 | 示范对比 |
| --- | --- | --- |
| 简并多重态迹、局域基相位约定、非自洽检查边界 | **理论节末句 / End Matter / SM**（绝不塞在引言第一段！） | 引言写明快主结论：`this symmetry yields s_\perp(-\mathbf{k}) = -s_\perp(\mathbf{k})`；理论节补一句：`At degeneracies these statements concern the spin trace of the entire multiplet.` |
| 网格灵敏度、邻带间距、Wannier 相关性 | **正文段中紧贴数值处**（不放段尾当泄气句） | 段中写：`yields (5.77, 3.60) \times 10^{-5}~\text{\AA}^{-1} on a 96^2 mesh (differing by 1.17\% from 48^2)`，段尾落回物理结论。 |
| 特殊转角、正交磁轴例外、非谐项估算 | **理论节末一句点明 + SM 完整展开** | 正文用一句交代边界：`Special angles and orthogonal axes require a direct check of Eq. (1) [SM].` |
| 微观规范自由度、已破缺操作的虚拟对比 | **微观细节归模型节/EM；死对称性反差归摘要/结语** | 堆叠群论节不提前塞“无跃迁时自旋可独立旋转”，已破缺的 $\mathcal{I}$ 不在理论段用 `would instead` 回引对比。 |

---

## 三、标点、句法与主语纪律

1. **严控分号（`;`）与破折号（`---`）**：
   - 避免用分号和破折号串联多个独立分句（尤其在引言首段）；需要拆分时改用**句号、逗号或简短括号**，保持干净直接的陈述节奏。
   - 仅允许用 LaTeX 标准的 `---` 于 PRL 行内小标题 `\textit{Title.---}`，以及 `--` 于数值区间（`0.77--0.83`）和高对称路径（`$K$--$\Gamma$--$K'$`）与复合词（`spin--orbit coupling`）。
2. **清除重复 `Because` 句首**：
   - 避免相邻段落或连续句子以 `Because ...` 开头。优先**物理主语先行**，用 `so`、`therefore`、`With ...`、`For ...` 展开因果。
   - 坏例子：`Because the axes are orthogonal, reversing the upper Néel vector amounts to ...`
   - 好例子：`For orthogonal axes, reversing only the upper Néel vector amounts to ...`
3. **一句一论断，控制单句长度**：
   - 当一句超过 ~38–40 词且同时承担“记号定义 + 对称性来源 + 两项物理后果 + 简并例外”时，果断拆成两句。
   - 共享同一基准的并列已知类别合成一句，用 `respectively` 区分起源，不机械地“一类写一句”。
4. **禁用疑问句、读者命令与章节预告**：
   - 禁止 `How can we realize ...?`、`Can twisted bilayers host ...?`、`Let us consider ...`、`Notice that ...`、`In the next section, we will discuss ...`。
   - 改用平静开放陈述（`whether ... remains an open question`）和直接物理陈述（`We next evaluate ...`）。

---

## 四、模态词与宣称强度精确阶梯

| 证据层级 | 准确英文动词 / 表达 | 严禁越级替换成 |
| --- | --- | --- |
| 群论/对称性不禁止 | `allows`, `permits`, `is compatible with` | `guarantees`, `produces`, `enforces`, `realizes` |
| 严格对称性/定理强制 | `enforces`, `forbids`, `requires`, `forces ... to vanish` | `strongly suppresses`, `tends to suppress` |
| 模型或 DFT 数值结果 | `we obtain`, `we find`, `yields`, `gives`, `reaches` | `proves experimentally`, `universally demonstrates` |
| 路径/近似一致 | `is consistent with`, `illustrates`, `exhibits` | `proves`, `establishes exact ...` |
| 待实验/动态验证 | `predicts`, `could`, `would require`, `remains to be established` | `demonstrates switching`, `realizes device` |
| 量化程度词 | `finite`, `nonzero`, `distinct`, `monotonically` | 无依据地改成 `huge`, `giant`, `sizable`, `dramatic` |

---

## 五、时态与冠词速查

- **一般现在时（Present tense）**：物理定律、对称性推导、方程结论、图表内容描述（`Fig. 1 shows`, `Eq. (3) gives`, `C_{2z} forces s_\perp = 0`）。
- **一般过去时（Past tense）**：具体已完成的计算操作或前人特定实验（`We performed DFT calculations`, `Altermagnetism was recently observed`）；正文叙述“我们算出某值”时在 PRL 中也常用一般现在时（`we obtain`, `we find`），全篇保持一致即可。
- **美式英文统一**：全篇统一美式拼写（`magnetization`, `polarization`, `center`, `modeling`, `color`, `neighbor`, `behavior`）。
