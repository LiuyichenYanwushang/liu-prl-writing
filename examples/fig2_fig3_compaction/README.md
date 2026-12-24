# Fig. 2 / Fig. 3 紧凑化正例（2026-12-24）

这是用户明确认可的“减少空白、更加紧凑”案例。它同时包含 **代码改法** 和 **最终画面的视觉判据**；只抄坐标、不看最终图，会漏掉一半信息。

本目录保存的是该轮被接受代码与最终预览，不是后续工作稿：

- 正文最终 `fig2_ordered.pdf`：`244.997 × 294.997 bp`（旧版 `244.997 × 349.996 bp`）。
- 正文最终 `fig3_bilayers.pdf`：`246.997 × 260.797 bp`（旧版 `243.997 × 296.997 bp`）。
- 这两个 PDF 已复制进正文 `prl_draft/figures/`；本目录的预览图由同一最终文件渲染。

## 先看最终图：用户要的到底是什么

![最终 Fig. 2](fig2_preview.png)

![最终 Fig. 3](fig3_preview.png)

旧版/新版并排：

- [Fig. 2 before/after](fig2_compare.png)
- [Fig. 3 before/after](fig3_compare.png)
- [Fig. 3 放进正文后的样张](fig3_in_manuscript.png)

从画面看，用户要的不是“把所有间隙均匀缩小”，而是：

1. **面板编号不占独立行。** 编号放在每列左侧的固定留白（gutter）里，竖向位置对齐该行面板的上沿；同一行左右编号同 y，同一列所有编号同 x。编号可以与该面板的上部处在同一高度范围，只要在面板左侧、不压数据，就不另起一行。
2. **顶部信息与结构贴成一组。** `(a)/(c)` 与原子种类键在同一行，原子种类键在各自结构正上方居中；结构紧接在这行下面。不能再出现一整条只有编号/图例的空白带，也不能把旧 PDF 的整条标题带原样放回去。
3. **结构、能带框、费米轮廓共用列中心。** 用最终 PDF 的可见内容中心量，不是用 PNG 画布中心或 PDF 页面中心。Fig. 3 三行都是 x=75 / 185 bp；Fig. 2 两列都是 x=65 / 179 bp。
4. **行高按实际内容定。** 底行到底需要 53.5 或 66.7 bp，就按这个高度排；不能沿用为旧内容预留的 96 bp 空槽。色标高度也跟随该行，不跟着旧模板。
5. **标签固定不动、面板向上靠。** Fig. 3 的 (e)/(f) 基线保持 `y=89.5`，把两幅轮廓的坐标 `fs_center` 从 `48.36` 提到 `65.5`。用户明确说过“标签不动，图片整体向上移动”，不能反过来把标签往下挪来凑近。
6. **空白带裁掉，而不是把内容缩小。** 最终页面 bbox 贴着内容；Fig. 3 高度从 297 降到 260.8（约 12.2%），Fig. 2 从 350 降到 295（约 15.7%）。两列中心、能带框尺寸和字号不变（Fig. 3 的顶部结构宽度按居中新统一为 106 bp）。
7. **路径用一根横向虚线表达。** 框外只留路径端点标签；不再在 BZ 内画竖直虚线，也不把 `-X`、`X` 压在轮廓或框线上。

## Fig. 2：从 350 bp 压到 295 bp

### 旧版画面与量测

旧版 `plate_6panel_clean.tex`：

```latex
\path[use as bounding box](0,0) rectangle (245,350);
\node at(61.25,286.0){...};
\node at(172.75,286.0){...};
\node[anchor=south west] at(0,0){... central_2x2.pdf};
\node[anchor=base west] at(2,341){(a)};
\node[anchor=base west] at(114,341){(b)};
\node[anchor=base west] at(2,216){(c)};
\node[anchor=base west] at(114,216){(d)};
\node[anchor=base west] at(2,96){(e)};
\node[anchor=base west] at(114,96){(f)};
```

实测：

- 页面 `244.997 × 349.996 bp`；
- 结构图底到能带框顶约 27 bp，能带刻度下方到等能线框顶约 29 bp；
- 编号各自占一整行，`y=341/216/96`，这三条白白增加高度。

### 修改 1：编号进入左侧留白，顶部结构下移

`fig2_compact.tex`：

```latex
\path[use as bounding box](0,0) rectangle (245,295);
\node[anchor=south west] at(0,0){\includegraphics{central_2x2.pdf}};
\node at(65,245){\includegraphics[height=96bp]{fig2a_structure_3d_v2.pdf}};
\node at(179,245){\includegraphics[height=96bp]{fig2e_structure_3d_v2.pdf}};
\foreach \y/\l/\r in {286/a/b,188/c/d,82/e/f}{
  \node[anchor=base west]at(2,\y){(\l)};
  \node[anchor=base west]at(114,\y){(\r)};}
```

效果：

- 旧编号行 `341/216/96` → 每行面板左侧 `286/188/82`；不再有“只有 (a),(b)""只有 (c),(d)"的空白行。
- 顶部两块结构从 `y=286` 下移到 `245`，正好利用 `central_2x2.pdf` 能带框上方原本空着的区域；结构与带框之间保持约 6 bp，而不是旧的 27 bp。
- 两列结构中心由 `61.25/172.75` 改为 `65/179`，与新的能带框中心一致。
- 页面高度 `350 → 295 bp`（少 55 bp）。

注意：`central_2x2.pdf` 虽然高 230 bp，但能带框只占到 `y=191`，上方是空区。紧凑化的关键是**量出实际内容占位**，再让上排结构进入这段空区；不是把两张独立页面简单上下堆叠。

### 修改 2：重绘中央四块，固定列中心与色标

`fig2_redraw_central.py` 的关键差异：

```python
# 旧：band y=130, 六角 BZ 中心 y=50, 色标 x0+84 / x=221
# 新：band y=111, 六角 BZ 中心 y=48
ax = box(fig, x0, 111, 80, 80)

draw_band(fig, models[0], 25, .5, 4.6, [-4, -2, 0, 2, 4], show_cbar=False)
draw_band(fig, models[1], 139, .25, 3.6, [-3, -1.5, 0, 1.5, 3],
          show_ylabel=False)

draw_contour(fig, models[0], 25, .45, y0=8, show_cbar=False)

# 六角 BZ 保持正六边形几何，尺寸 160/sqrt(3)=92.38 bp，
# 不是强行压成方形面板的 80 bp。
fsize = 160 / 3**0.5
draw_contour(fig, models[1], 179 - fsize / 2, .05, size=fsize,
             y0=48 - fsize / 2, show_cbar=False)

# 两行各一根色标，统一贴右边。
colorbar(fig, 228, 111, .25)
colorbar(fig, 228, 8, .05)
```

效果：

- 能带框与方形 BZ 的中心固定在 `65/179`，两列等距；六角 BZ 中心为 `179`，尺寸 `92.38 × 92.38 bp`。
- 只保留右列色标，且都贴在 x=228 的同一竖线上；`(c)/(e)` 不再有色标挡住 `X`、`M` 标签。
- 左列色标删除后，等能线框可向左/向右充分利用列宽；方形 BZ 仍为 80×80 bp，六角 BZ 保持真实六角几何。
- 中央图仍是 `245 × 230 bp`，从原始 `Fig2_handoff` 数据重绘；没有从旧 PDF 裁面板。

### Fig. 2 最终实测

| 项目 | 数值 |
|---|---:|
| 页面 | `244.997 × 294.997 bp` |
| 左/右编号 x | `2 / 114 bp` |
| 编号 y（三行） | `286 / 188 / 82 bp` |
| 两列结构/轴框/BZ 中心 | `65 / 179 bp` |
| 能带框 | `80 × 80 bp`，两个 |
| 方形 / 六角 BZ | `80 × 80` / `92.38 × 92.38 bp` |
| 色标 | 两行各一根，x=228，竖直 |
| 相对旧版高度 | `350 → 295 bp`（−15.7%） |

## Fig. 3：从 297 bp 压到 260.8 bp，并恢复三行居中

### 旧版画面的真实问题

旧图（`243.997 × 296.997 bp`）上可以从最终 PDF 量到：

- 顶行 `(a)`/`(c)` 和元素键的 bbox 顶部在 `y=-1.72`，已经被页面上边裁掉了一部分；
- 左结构图中心 `x=61.0`，右结构图中心 `x=183.0`，而两幅能带框中心是 `x=73/183`：左结构整体偏左 12 bp；
- 底行给 96 bp 的槽位，但两幅 Fe 轮廓实际只有 `53.52` 和 `66.68 bp` 高；轮廓中心在 `y=48.36`，色标却长 76.3 bp；
- 底行 `(e)/(f)` 的编号基线为 `y=89.5`，与旧轮廓顶相距很远，这就是“编号下面一大块空白”的来源。

### 修改 1：先按实际轮廓重排底行，而不是按旧槽位

`fig3_plot_fig3.rs`：

```rust
let fs_center = 48.36_f64;                 // old
let fs_label_y = fs_center + 0.5 * 80.28 + 1.0;

let fs_center = 65.5_f64;                  // new
let fs_label_y = 89.5_f64;

// old: draw_vertical_cbar(&mut tex, bx3 + 2.0, 10.2, 76.3);
draw_vertical_cbar(&mut tex, bx3 + 2.0, 37.5, 56.0);
```

效果：

- 标签基线 **保持 89.5 bp 不动**，轮廓中心上移 `17.14 bp`；
- 色标从 `y=10.2, h=76.3` 改为 `y=37.5, h=56`，与轮廓实际行高一致；
- 与面板的“上移”是相对关系，不是把整页裁小后让标签和数据一起漂移。

同时：

```rust
// 旧：右列轮廓放在 bx2 - 1.35
// 新：右列轮廓放在 bx2 + 0.65
// 目的：右列可见六角 BZ 轮廓中心落在 x=185，与能带框一致（见下方量测）
```

因透明边距存在，`fs_mnpse3.pdf` 的图像画布中心与可见六角 BZ 中心并不相同；对齐时以**可见 BZ 轮廓中心** `x=185` 为准，不以 PNG 画布中心为准。这是本案例里最容易漏掉的一条。

### 修改 2：页面 bbox 按真实内容裁，去掉上下空带

```rust
// old:
\path[use as bounding box](0,7.8) rectangle (244,208.8 + 96);
// new:
\path[use as bounding box](-2,33) rectangle (245,197.8 + 96);
```

结果：

- 页面 `246.997 × 260.797 bp`；高从 `296.997` 降到 `260.797`（−36.2 bp，约 −12.2%）；
- 左右各留出框外的 `-X`/`X` 空间，所以宽度从 244 增到 247；
- 底部不再保留旧槽位的空带；轮廓下缘直接靠近页面底。

### 修改 3：拆旧顶条，恢复被裁掉的顶行与居中

旧版将 `fig3_topstrip_20261222.pdf` 的整条 `244 × 113 bp` 顶条作为一个图像节点。它本身已经包含标签、元素键和两块结构，因此无法单独移动或居中，还出现标签顶部越界。

新做法分两步：

1. 从源 PDF 中无损取出 2 个结构图像和 6 个元素图标（保留 alpha mask）；不能把整张旧图直接裁下来；
2. 认识到源 PDF 的页面变换含有 `1 0 0 -1`，原始图像是上下颠倒的，必须 `FLIP_TOP_BOTTOM` 恢复方向，再逐个排版。

取出命令的要点：

```python
import pymupdf as f
from PIL import Image

src = f.open("fig3_topstrip_20261222.pdf")
p = src[0]
mask_for = {i[0]: i[1] for i in p.get_images()}
for j, t in enumerate(p.get_image_info(xrefs=True)):
    x = t["xref"]
    f.Pixmap(f.Pixmap(src, x), f.Pixmap(src, mask_for[x])).save(f"atom{j}.png")
# 源页存在 1 0 0 -1 的上下翻转，恢复：
Image.open(f"atom{j}.png").transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(f"atom{j}.png")
```

重排：

```latex
// 两结构等宽 106 bp；TikZ 坐标 73/183，因 bbox 左界为 -2，
// 最终页面可见中心为 75/185，正好对齐能带框中心。
\node at (73,248.5){\includegraphics[width=106bp]{atom0.png}};
\node at (183,248.5){\includegraphics[width=106bp]{atom1.png}};

% 编号与元素键同一行，键整体在结构上方居中。
\node[anchor=base west] at (1.8,285){(a)};
\node[anchor=base west] at (123.8,285){(c)};
\newcommand{\elementkey}[2]
  {\raisebox{.3bp}{\includegraphics[width=6bp]{atom#1.png}}\, #2}
\node[anchor=base] at (73,285)
  {\elementkey{2}{Co}\quad\elementkey{3}{P}\quad\elementkey{4}{S}};
\node[anchor=base] at (183,285)
  {\elementkey{5}{Mn}\quad\elementkey{6}{P}\quad\elementkey{7}{Se}};
```

效果：

- 顶部 `(a)/(c)` 从越界 `y=-1.72` 恢复到页面内 `y=1.22`；
- 两块结构等宽 106 bp，中心从 `61/183` 变为 `75/185`，与能带框、BZ 轮廓严格同列；
- 顶部元素键与编号在同一行，不再单独占一行，也没有“编号下再空一段”的旧空带；
- 源图原始朝向不变（箭头未被翻转）。

### 修改 4：路径线、端点标签与竖直参考线

两条轮廓的 `fig3` 分支只保留一根横向路径虚线：

```python
# CoPS3 (plot_bz_slice.py)
ax.plot([xmin, xmax], [0, 0], color='black', lw=0.65,
        ls=(0, (3, 2.4)), alpha=0.85, zorder=4)

# MnPSe3 (plot_mnpse3_fs.py)
ax.plot([Kp[0], K[0]], [0, 0], color='black', lw=0.65,
        ls=(0, (3, 2.4)), alpha=0.85, zorder=4)
```

同时：

- 删除 (f) 中的竖直虚线（旧代码还画了 `[0,0]` 方向、竖直的参考线）；
- 删除 `(e)` 内部 `-X/X` 文字，改由 LaTeX 放在左右框外；
- 在 `plot_bz_slice.py` 的标签分支加 `elif not args.fig3`，阻止旧坐标轴分支重新把标签塞回图内。

```latex
% Fig.3 外层：(e) 的 -X/X 放到能带/BZ 框外
\node[anchor=east] at (bx0 - 2, fs_center){$-X$};
\node[anchor=west] at (bx1 + 2, fs_center){$X$};
```

效果：

- 轮廓与路径线不再被竖直虚线穿过；
- `-X/X` 不再与 BZ 边或数据重叠；
- (f) 的 `K/K'` 在 BZ 两侧，横向虚线表示 `K–Γ–K'` 路径；
- 轮廓内部没有残留旧标签的隐藏文字。

### Fig. 3 最终实测

| 项目 | 数值 |
|---|---:|
| 页面 | `246.997 × 260.797 bp` |
| 两列中心（结构/能带/BZ） | `75 / 185 bp` |
| 结构图宽 | `106 bp`，等宽 |
| 能带框 | `90 × 90 bp`，中心 `75/185` |
| 左/右轮廓 | `92.7 × 53.52` / `92.71 × 66.64 bp` |
| 轮廓可见 BZ 中心 | `75 / 185 bp` |
| 编号 x | `4 / 126 bp` |
| 编号各行 y（页面坐标） | `1.22 / 79.22 / 196.71 bp` |
| 标签基线（设计坐标） | `(a)/(c) 285; (b)/(d) 207; (e)/(f) 89.5` |
| 高度变化 | `296.997 → 260.797 bp`（−12.2%） |

另外此版 `(e)` 的源数据是未投影的 81.8° CoPS₃ 轮廓（97×97 网格，活动带 1329–1334，60 条轮廓，最大 `|s_z|=0.259879`，`vmax=0.26`）；`(f)` 为 21.79° MnPSe₃（97×97，活动带 594/595，28 条轮廓，最大 `|s_z|=0.100500`，`vmax=0.11`）。生成命令保存在本目录的脚本中；不要把图注/正文写成数据处理过程的说明（相关禁写规则见技能第 30 条）。

## 可复用的检查顺序

1. 先量旧版页面、标签 bbox、每行内容 bbox，再决定要消掉的是哪一段空白。
2. 判断标签能否进入左侧 gutter；能，就不占整行。
3. 判断上排内容能否进入下方子图页面的空白区；能，就下移，而不是把整页高度继续加。
4. 把每行按实际高度重排；标签可能固定，面板必须向上贴。
5. 用**可见内容中心**（不是 PNG 画布中心）核对三行；有透明边距时必须在最终 PDF 中核对。
6. 拆开被压扁的源条；如果是独立原始图像，取图像并恢复其源变换，不能拿整张旧图裁剪冒充重绘。
7. 路径线先看最终图：保留一条横向虚线；端点标签到框外；删除竖直参考线。
8. 最后再看页面 bbox 和正文 caption；把所有旧空带裁掉，重新编译并检查正文 7 页。

## 文件对应

- `fig2_compact.tex`、`fig2_redraw_central.py`：被接受的 Fig. 2 版式与中央四块重绘代码。
- `fig3_plot_fig3.rs`：被接受的 Fig. 3 六面板拼版代码。
- `fig3_plot_bz_slice.py`、`fig3_plot_mnpse3_fs.py`：含 `--fig3` 分支的两幅轮廓重绘代码。
- `fig3_extract_topstrip.py`：提取顶条原始图像、保留 mask 并恢复上下翻转。
- `*_preview.png`、`*_compare.png`、`fig3_in_manuscript.png`：最终图和前后对照；判断是否真的更紧凑时，必须看这些图，而不是只看坐标。
