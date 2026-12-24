# liu-prl-writing

A Chinese-language agent skill for deeply planning, drafting, revising, and referee-proofing condensed-matter physics *Physical Review Letters* (PRL) manuscripts in English—including End Matter, Supplemental Material (SM), Cover Letters, and Referee Replies.

> 独立作者工作流，提炼自刘一辰及合作者的公开 PRL 写作规律与多轮改稿实践，并非 APS 官方模板或背书。

## 核心特点

- **强制先推理、后写句**：写英文前先建立“六步物理因果链”与“符号首次出现登记表”，用机制与证据驱动行文，拒绝用连接词掩盖跳步。
- **6 大 PRL 架构模板 + 逐节微模板**：覆盖几何/堆叠平台、完备群论分类、朗道多铁耦合、概念新范式、微观判据+电学读出、Floquet/磁振子拓展 6 大范式，以及从 Abstract 到审稿回复的多种可选起笔与结构蓝图。
- **真实改稿经验沉淀**：收录从多轮真实修订中脱敏提炼的 30 条改稿法则（Before → After → Why）与去 AI 腔替换词典。
- **7 维审稿人压力测试**：交付前系统核查物理前提、符号体系、分类计数、模型-材料边界、数值收敛、宣称强度与 REVTeX 版面。
- **可复用绘图案例**：[Fig. 2 算符投影能带与等能线全着色](examples/fig2_projected_bands/README.md)、[Fig. 3 三维原子/键/磁矩渲染](examples/fig3_3d_moment_atoms/README.md) 和 [Fig. 2/3 紧凑化正例](examples/fig2_fig3_compaction/README.md)，均含源码与预览。
- **图件排版反面案例**：[Fig. 4 四面板排版反复返工](references/fig4_layout_negative_case.md)，记录页面留白、紧裁剪、倍率位置、行距和纵横比的完整检查清单。
- **计算细节披露边界**：[SM 的 DFT/Wannier90 最小披露](references/computational_details_rule.md)，主文零计算细节，SM 仅保留 E_cut、k-mesh、PAW-PBE、指定原子 U；Wannier90 仅软件+引用。
- **行间公式反面案例**：[Eq. (5) 过度展示行间公式](references/equation_display_negative_case.md)，Eq. (4) 可单栏行间，Eq. (5) 应 inline。
- **每次绘图强制自我反思**：[图件生成自检协议](references/figure_selfcheck_protocol.md)，14 项逐条核对、必须拒绝手工裁剪旧 PDF，并强制 PASS/FAIL 交付摘要。

## 目录结构

```text
liu-prl-writing/
├── SKILL.md                          # 核心工作流：6 阶段深度思考协议、模式选择与写作铁律
├── README.md                         # 本说明文件
├── EVIDENCE.md                       # 公开样稿（2024–2026）论证结构证据表与原创改写练习
├── references.bib                    # 公开已发表样稿 BibTeX
├── templates/
│   ├── archetypes.md                 # 6 大 PRL 论文架构模板与选型决策树
│   ├── section_blueprints.md         # 逐节微模板（Abstract/Intro/Symmetry/Model/Materials/EM/SM/Cover Letter/Reply）
│   ├── revtex_prl_skeleton.tex       # 即用型 REVTeX 4.2 PRL 正文 + End Matter 骨架
│   └── revtex_sm_skeleton.tex        # 即用型 Supplemental Material 骨架
├── references/
│   ├── revision_lessons.md           # 29 条真实改稿法则（脱敏 Before → After → Why）
│   ├── figure_layout_lessons.md      # Fig. 2/3 图件源、尺度、方向与空白失败复盘
│   ├── fig4_layout_negative_case.md  # Fig. 4 2×2 构图反复返工的反面案例与强制复查清单
│   ├── equation_display_negative_case.md # Eq. (5) 应 inline 的行间公式反面案例
│   ├── computational_details_rule.md # 主文零计算细节与 SM 最小披露边界
│   ├── figure_selfcheck_protocol.md  # 每次绘图强制逐条自我反思与 14 项核对
│   ├── deep_thinking_checklist.md    # 7 维审稿人压力测试与交付前核查表
│   └── style_and_anti_ai.md          # PRL 克制语感指南与 AI 腔黑名单替换表
└── examples/
    ├── fig2_projected_bands/         # ⟨O⟩ 全着色、节点竖线与重叠分组（Python 源码 + 预览）
    ├── fig3_3d_moment_atoms/         # 3D 球棍+磁矩箭头案例（Python/Rust 源码 + 预览）
    └── fig2_fig3_compaction/         # 2026-12-24 已验收的紧凑化代码、量测与 before/after 图
```

## 安装到 DSH / 本地智能体

```sh
mkdir -p ~/.dsh/skills
git clone https://github.com/LiuyichenYanwushang/liu-prl-writing.git ~/.dsh/skills/liu-prl-writing
```

若已有同名技能，先比较版本差异，不直接覆盖本地修改。

## 示例请求

1. **整篇架构与模板选型**：
   > 用 `liu-prl-writing` 帮我规划一篇凝聚态 PRL：先根据我的研究笔记选定最合适的架构模板，列出六步物理因果链、4 张图的分工、End Matter 与 SM 的切分方案，以及符号登记表，先不要写正文。
2. **按指定模板精修引言**：
   > 用 `liu-prl-writing` 按三段式 PRL 引言蓝图润色我的 Introduction。要求机制优先、去掉 AI 腔和多余破折号、保留所有公式和限定条件，并说明每一处改动的物理理由。
3. **审稿人压力测试（只诊断不改稿）**：
   > 用 `liu-prl-writing` 的 7 维核查表审阅以下理论段和材料段：列出缺少定义的符号、跳步推理、宣称过强之处，以及审稿人最可能追问的 3 个尖锐问题，不要修改原文。
4. **初始化 REVTeX 与 SM 骨架**：
   > 用 `liu-prl-writing` 基于 `Type B` 分类论文模板，为我生成一套 REVTeX 4.2 正文（含 End Matter）和 SM 骨架，预设好自旋群宏和交叉引用结构。

## 公开版边界说明

公开版不分发论文 PDF、未公开稿件原文、未发表数据或私人 git 修订日志；所有经验均已抽象为可复用的通用写作原则与原创示例。写作规则可独立使用，本地 PDF 编译需要 TeX Live / MiKTeX 环境。
