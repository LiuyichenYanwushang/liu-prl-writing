# 计算细节披露规则：PRL 主文与 SM 的边界

## 一、PRL 主文（正文、End Matter、主文图注）

**不出现任何计算细节。**

包括但不限于：

- k-mesh、k 点数、KPOINTS；
- 是否加 U、U 的具体数值；
- DFT 的泛函、赝势、平面波截断、展宽、SOC、范德瓦尔斯修正等设置；
- 能带路径的文字描述；
- 任何网格/截断/步长/频率的收敛性描述；
- Wannier90、Wannier 拟合、投影、解纠缠、冻结窗、Wannier spread 等过程细节。

正文只保留：物理对象、模型与公式、对称性论证、结果、定量数值、材料/实验对应关系。需要说明计算设置之处，一律移入 SM。

## 二、SM 中 DFT 部分只允许写四项

1. `E_cut = ... eV`；
2. k-mesh；
3. `PAW-PBE` 赝势；
4. 在明确指定的原子上 `U = {float} eV`。

除此之外，任何 DFT 内容都不写：不写泛函细节、不写展宽、不写 SOC 设置、不写范德瓦尔斯修正、不写收敛判据、不写能带路径、不写后处理流程、不写“为可复现性补充”的设置列表。

## 三、SM 中 Wannier90 部分只允许写一句

只写：

> The tight-binding model was obtained using Wannier90.

并引用 Wannier90 的原始论文/项目文章（如 Marzari–Vanderbilt、Souza–Marzari–Vanderbilt、Pizzi et al.；以稿件 bib 中已有的 Wannier90 引用为准）。

**不写**：投影轨道、解纠缠、冻结窗口、Wannier spread、拟合方案、拟合误差、k 网格、收敛过程、迭代参数、软件运行细节等。任何额外内容一概不写；不得以“方便复现”为由突破此限制。

## 四、一句话判断

> 主文只谈物理；SM 的 DFT 只留四项参数；Wannier90 只留“软件 + 引用”。

违反本规则时，应视为方法与版面边界错误，而不是可选的风格问题。
