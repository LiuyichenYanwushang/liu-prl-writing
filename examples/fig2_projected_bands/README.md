# Fig. 2(b,c,f,g)｜按算符期望值 ⟨O⟩ 绘制全部能带与等能线

![Fig. 2 投影全着色预览](preview.png)

本例只画上图四个面板。把 [projected_lines.py](projected_lines.py) 放到绘图脚本旁即可复用，不依赖其他 skill 或原工程路径。[fig2_allspin.py](fig2_allspin.py) 是本例的完整绘图入口。物理量由 Rust/Rustb 求解或读取已核验的归档，Python/Matplotlib 只绘图；不随案例分发原始数据。

## 从 ⟨O⟩ 到颜色

1. 正交归一基下，取同一 `(k, n)` 的 `E[k,n]` 和 `O[k,n] = ⟨u_nk|Ô(k)|u_nk⟩`。先核实算符、基底、单位、带序和简并处理。非正交基遵循求解器的度量；本例简并组按子空间迹除以重数着色，不能把任意简并基的单态值当作唯一结果。仅有 `|O|` 时不能还原符号。
2. **主图全着色**。自旋、轨道角动量、层极化等有符号量采用蓝负、浅灰零、红正。非负投影权重（例如 `⟨P_A⟩`）用从零起的顺序色表。一个面板所有带共用同一映射；作幅值对比的面板也共用同一范围，但每个面板各自紧贴一根竖色条。复用正文物理量符号，勿添方法上标。
3. 每条线段取本带两个端点投影的平均值，先平均、再对显示颜色限幅。按带序绘制，不按 `|O|` 打乱线段。只合并同一连续分支中相接且显示颜色相同的相邻段，保留所有顶点和变色位置。用圆端帽和圆连接，避免大量短段的彩色圆点和白缝。灰色应来自接近零的映射值，不是人为压灰其他带。
4. 轨迹重合时，后画的颜色会遮挡先画的颜色。先保留全图，再按需用 `--split` 同尺度分开奇数、偶数带号（从 1 计数）。这只是检查遮挡，**不是**物理奇偶性、上/下自旋或对称扇区。不要移动能量或等能线来制造劈裂。若要判断奇宇称，应另按实际 `k` 和 `−k` 逐态核实。

## 换成自己的算符

先设置各轴的物理范围和标签。`d` 是真实累计路径长度，`node_d` 是同一坐标下的节点位置。`E` 和 `O` 维度均为 `(Nk, Nb)`；遇重复节点或路径不连续时分块调用，不跨接、不丢点。二维等能线的 `obs` 必须来自当前能带在该等能线顶点上的投影，不得取其他带或单带纹理底图。

```python
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
from projected_lines import SIGNED, signed_norm, bands, segments

# limit 由数据或明确的显示约定给出；不同算符请同步更换色条符号。
norm, cmap, symbol = signed_norm(limit), SIGNED, r'$s_z$'
# 非负投影权重改用如下映射，不标正负：
# norm, cmap, symbol = Normalize(0, limit, clip=True), plt.get_cmap('viridis'), r'$\langle P_A\rangle$'

ax.set_xticks(node_d, node_labels)
for x in node_d[1:-1]:
    ax.axvline(x, color='#969ba8', lw=.45, zorder=1)
for d, E, O in path_blocks:
    bands(ax, d, E, O, norm, cmap=cmap)  # 全部带，0.78 pt

# 等能线：ax_bz 设等比例并加入 bz_patch；每个 contour 是一条独立折线。
for band_id, xy, obs in contours:
    pairs = np.stack((xy[:-1], xy[1:]), axis=1)
    segments(ax_bz, pairs, obs[:-1], obs[1:], norm, cmap=cmap, clip=bz_patch)  # 1.08 pt

for panel in (ax, ax_bz):  # 此片段假设两张图共用物理尺度
    cb = panel.figure.colorbar(ScalarMappable(norm=norm, cmap=cmap), ax=panel,
                              orientation='vertical', pad=.04)
    cb.ax.set_title(symbol)
    if norm.vmin == -norm.vmax:
        cb.set_ticks([norm.vmin, 0, norm.vmax], labels=['−', '0', '+'])
    cb.solids.set_rasterized(False)
    cb.solids.set_edgecolor('face')
```

## 复跑 Fig. 2

从含 `prl_draft/Fig2_handoff` 的项目根目录运行。入口核验 [8 份输入的 SHA-256](fig2-inputs.sha256)，只写新建的输出目录。其他体系用通用函数，不要改哈希清单来跳过版本检查。

```bash
set -eu
example="$HOME/.dsh/skills/liu-prl-writing/examples/fig2_projected_bands"
run=$(mktemp -d '/mnt/e/vasp计算结果/altermagnetic/twist_odd_parity/prl_skill_XXXXXXXX')
export MPLBACKEND=Agg MPLCONFIGDIR="$run/mpl" OPENBLAS_NUM_THREADS=1
python3 -B "$example/projected_lines.py"
python3 -B "$example/fig2_allspin.py" "$PWD/prl_draft/Fig2_handoff" "$run/plots" --split
printf '图件目录：%s/plots\n' "$run"
```

`all-spin.pdf` / `all-spin.png` 为全着色版。可选 `--split` 另出 `separated.pdf` / `separated.png`，两组段数之和应与全图相同，不把诊断图自动放进正文或 SM。

| 面板 | 数据与路径 | 原始线段数 | 本例显示上限（关于零对称） |
|---|---|---:|---:|
| (b) | 40 带，M′–Γ–M–X–Γ | 164000 | 0.5 |
| (c) | 第 9–16 带，μ/t = −1 | 10764 | 0.45 |
| (f) | 56 带，Γ–K₁–K₂–Γ | 250768 | 0.25，超出后颜色饱和 |
| (g) | 第 21–28 带，μ/t = −1 | 10112 | 0.05 |

此处 `s_z = ⟨S_z⟩/ℏ`。表中数值仅用于复现四个面板，不是其他材料的默认上限。能带内节点与刻度同源，(b) 三条、(f) 两条浅灰实线，端点沿用边框。等能线中的黑色虚线表示本例实际路径，不是能带辅助线。

交付前核查：不加题头；面板编号在左上角，计入纵轴标题和刻度宽度；二维面板不纵向拉长。按实际栏宽检查字号、间距与色条，打开 PNG 和矢量 PDF 的渲染图，确认没有缺带、断线、越界或彩色圆点。用 `pdfimages -list` 检查曲线未被栅格化。
