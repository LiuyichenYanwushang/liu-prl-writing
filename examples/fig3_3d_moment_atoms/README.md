# Case: Fig. 3(a,c) — 3D ball-and-stick with integrated 3D magnetic moments

这是一个完整的、已获得作者确认的原子+键+磁矩渲染案例。它同时保留了：

- `bilayers_reference.py`：真正的原子/键/磁矩 3D 渲染器和 Fig. 3 顶部结构带生成代码；
- `lattice.py`：原子球、键、正交相机与 `shade()` 光照函数的依赖；
- `plot_fig3.rs`：把顶部结构带与新版 (b),(d) 能带拼成最终图的 TikZ 生成器；
- `preview.png`：最终 Fig. 3 的预览（下层纯蓝、上层红色、Co 绿色、P 紫灰色）。

## 关键绘图规则

### 1. 原子、键与磁矩在同一深度缓冲中

`bilayers_reference.py::render_with_arrows()`（约第 311 行）基于 `lattice.py` 的正交投影和解析深度缓冲，先画原子/键，再画磁矩。磁矩不是 Matplotlib 2D overlay；它的每个圆柱/圆锥表面都参与 z-buffer 深度测试，因此会被前面的原子遮挡，也会遮挡后面的原子。

下层的原子仍保留较浅的显示（`.74*rgb + .26`），但下层磁矩使用 `dim=False`，保持纯蓝饱和色，以增强下层磁矩的可读性。

### 2. 磁矩穿过原子中心，杆体严格以原子中心为中点

设箭头总长为 \(L\)，圆锥长度为 \(L_{\rm cone}=0.30L\)，则圆柱杆体长度为

\[
L_{\rm shaft}=L-L_{\rm cone}=0.70L.
\]

沿单位磁矩方向 \(\hat m\)：

```python
back  = pos - 0.5 * shaft_len * d
front = pos + 0.5 * shaft_len * d
tip   = front + head_len * d
```

即圆柱杆体从 `pos - 0.35 L d` 到 `pos + 0.35 L d`，原子中心正好**平分**剩余圆柱；圆锥从 `front` 接到 `tip`。不能写成从 `pos` 出发的半箭头。

当前长度：

- CoPS₃: `L = 4.0 Å`
- MnPSe₃: `L = 4.2 Å`

杆体必须明显长出原子球，尾部不能在原子球内完全被遮住。当前半径：

```python
shaft_r = 0.140 Å  # upper; lower uses 1.15x = 0.161 Å
head_r  = 0.360 Å  # upper; lower uses 1.15x = 0.414 Å
```

圆锥用 32 段递减半径的圆柱表面逼近，仍进入同一个深度缓冲。

### 3. 当前约定的颜色

| 对象 | 颜色 |
|---|---|
| Co 原子 | `#1B9E4F`（绿色） |
| P 原子 | `#7D647E`（参考图的紫灰色） |
| Lower 磁矩箭头 | `#0000FF`（纯蓝色） |
| Upper 磁矩箭头 | `#D81526`（红色） |
| MnPSe₃ 的 Mn | `#9554D2` |
| MnPSe₃ 的 Se | `#47BA83` |

下层箭头宽度额外乘 `1.15`，以抵消下层被上层原子遮挡的影响；上下层的杆体仍严格以各自原子中心为中点。

### 4. 版面约束（与 SKILL 规则 7/8/13 对齐）

当前 Fig. 3 已按最终版式去除所有 `Bands`、材料名/转角等题头；不再保留横向 `Lower/Upper` 箭头图例；原子种类键保留并放在 (a)、(c) 编号正右侧；(b)、(d) 编号与各自面板的 s_z 标签同行，位于面板左侧，不另起空行，也不覆盖能带图内部。两个能带面板均为 90 x 90 bp（1:1）；(d) 有一根竖直色标，(b) 不放色标。所有正文级标注统一到 10 bp；图幅高度 201 bp，右边界、面板间距和 (b)/(d) 所在行按内容收紧；页面 bbox 也裁到内容边界。

### 5. 顶部结构带与最终图的流水线

1. `bilayers_reference.py` 的 `structure()` 使用当前结构/磁矩源，调用 `render_with_arrows()`；`mainplate()` 生成 244×213 pt 的完整 plate。
2. 对 `fig3_top_3d.pdf` 取顶部 244×113 pt：
   ```bash
   pdfcrop --bbox "0 100 244 213" fig3_top_3d.pdf fig3_top_3d_crop.pdf
   pdftocairo -pdf fig3_top_3d_crop.pdf fig3_topstrip.pdf
   ```
   `pdftocairo` 步骤用于去掉旧能带图层留下的隐藏文字，确保顶行只有 (a),(c) 结构图。
3. `plot_fig3.rs` 读取当前 band CSV，并用：
   ```tex
   \node[anchor=south west,outer sep=0pt] at (0,113)
       {\includegraphics[width=244bp]{orig.pdf}};
   ```
   把顶行嵌入；同时画出 (b),(d) 能带。
4. 当前 (b),(d) 纵轴范围为 `-0.3` 到 `0.05 eV`，刻度为 `-0.3,-0.2,-0.1,0`。

当前实际生成命令（工作目录为 `fig3_materials/`）：

```bash
rustc --edition 2024 -O plot_fig3.rs -o plot_fig3
./plot_fig3 data source/fig3_topstrip_20261222.pdf fig3_materials_v13.pdf
```

## 为什么这个案例值得保留

- 磁矩有真实的 3D 体积，不是平面箭头贴图；
- 磁矩与原子/键共享深度缓冲，前后遮挡关系正确；
- 圆柱杆体几何上严格以原子中心为中点，且尾部有足够长度可见；
- 下层磁矩用纯蓝并加宽 15%，上层用红色，避免被上层结构压住；
- 结构与磁矩来自同一套晶格/磁矩数据，不重新跑 DFT。


排版过程与失败复盘：见 `../../references/figure_layout_lessons.md`。
