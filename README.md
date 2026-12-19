# liu-prl-writing

A Chinese-language DSH skill for writing condensed-matter Letters in English. Independent author workflow, not an APS template or endorsement.

从物理条件到可检验的预言：写理论段、检查推理跳步、组织分类表。参见 [技能](SKILL.md)、[写作证据与练习](EVIDENCE.md) 和 [BibTeX](references.bib)。

## 安装到 DSH

```sh
mkdir -p ~/.dsh/skills
git clone https://github.com/LiuyichenYanwushang/liu-prl-writing.git ~/.dsh/skills/liu-prl-writing
```

若已有同名技能，先比较版本，不覆盖本地修改。示例请求：

> 用 liu-prl-writing 审阅以下理论段。列出缺少定义的符号、缺少依据的推断和能验证结论的对照，不修改原文。

> 用 liu-prl-writing 将已确认的推导改写为英文 Letter 正文。保留限定条件、公式和引文，最后用表格汇总。先给我看改写稿。

公开版不分发论文 PDF、未公开稿件或私人修订记录。写作规则可独立使用，编译需要本地 TeX 环境。
