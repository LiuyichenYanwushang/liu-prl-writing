"""Redraw Fig. 2(c–f) from Fig2_handoff for compact.tex."""
from pathlib import Path
import sys

import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.ticker import FuncFormatter
import matplotlib.patheffects as pe

HERE = Path(__file__).resolve().parent
sys.path.insert(0, '/mnt/e/vasp计算结果/altermagnetic/twist_odd_parity/fig2_nodes_Ghc44K3M')
from fig2_allspin import INK, load_inputs, bands, segments, signed_norm, SIGNED

ROOT = Path(
    "/mnt/e/vasp计算结果/altermagnetic/twist_odd_parity/"
    "fig2_E1/Fig2_handoff"
)
W, H = 245.0, 230.0

plt.rcParams.update({
    "font.family": "Times New Roman", "mathtext.fontset": "stix", "font.size": 10,
    "axes.linewidth": .70, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": INK, "ytick.color": INK,
    "xtick.direction": "in", "ytick.direction": "in",
    "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "xtick.major.width": .60, "ytick.major.width": .60,
    "pdf.fonttype": 42, "path.simplify": False, "axes.unicode_minus": True,
})


def box(fig, x, y, dx, dy):
    return fig.add_axes([x / W, y / H, dx / W, dy / H])


def colorbar(fig, x, y, limit, height=78):
    bar = box(fig, x, y + 1, 4, height)
    cb = fig.colorbar(mpl.cm.ScalarMappable(norm=signed_norm(limit), cmap=SIGNED),
                      cax=bar, ticks=[-limit, 0, limit])
    cb.solids.set_rasterized(False)
    cb.solids.set_edgecolor("face")
    cb.outline.set_linewidth(.45)
    bar.set_yticklabels(["−", "0", "+"])
    bar.tick_params(length=0, pad=1.5)
    bar.text(.5, 1.04, r"$s_z$", ha="center", va="bottom",
             transform=bar.transAxes)


def draw_band(fig, model, x0, limit, ylim, yticks, show_cbar=True,
              show_ylabel=True):
    a, nodes, labels, sl, xy, bz, route = model
    norm = signed_norm(limit)
    ax = box(fig, x0, 111, 80, 80)
    d = a[:, 0, 1]
    ax.set(xlim=(0, d[-1]), ylim=(-ylim, ylim))
    ax.set_xticks(nodes[:, 1], [f"${v}$" for v in labels])
    ax.set_yticks(yticks)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda n, _: f"{n:g}".replace("-", "−")))
    if show_ylabel:
        ax.set_ylabel(r"$E/t$", labelpad=1)
    ax.tick_params(top=True, right=True, pad=2)
    for distance in nodes[1:-1, 1]:
        ax.axvline(distance, color="#969ba8", lw=.45, zorder=1)
    bands(ax, d, a[:, :, 5], a[:, :, 6], norm)
    for sp in ax.spines.values():
        sp.set_zorder(6)
    if show_cbar:
        colorbar(fig, 228, 111, limit)


def draw_contour(fig, model, x0, limit, size=80, y0=10, show_cbar=True,
                 cbar_x=None, cbar_height=78):
    a, nodes, labels, sl, xy, bz, route = model
    norm = signed_norm(limit)
    ax = box(fig, x0, y0, size, size)
    s = abs(bz).max()
    ax.set(xlim=(-s, s), ylim=(-s, s), aspect="equal")
    ax.axis("off")
    border = Polygon(bz, closed=True, fill=False, edgecolor=INK, lw=.72,
                     zorder=5, joinstyle="miter", clip_on=False)
    ax.add_patch(border)
    for i in sorted(set(sl[:, 1].astype(int))):
        sel = sl[:, 1] == i
        segments(ax, xy[sel], sl[sel, 4], sl[sel, 7], norm, clip=border)
    ax.plot(*route.T, color=INK, lw=.48, ls=(0, (2.8, 2.3)), zorder=7,
            clip_on=False, path_effects=[pe.withStroke(linewidth=.85, foreground="white")])
    spots = ([(-8, -2), (15, -.5), (-4, 7), (6, 0)] if model is models[0]
             else [(0, -5.7), (5, 4.5), (-8, -3)])
    for name, pt, off in zip(labels, route, spots):
        ax.plot(*pt, "o", ms=2, color=INK, clip_on=False, zorder=8)
        ax.annotate(f"${name}$", pt, xytext=off, textcoords="offset points",
                    annotation_clip=False, ha="center", va="center", zorder=9,
                    path_effects=[pe.withStroke(linewidth=1.15, foreground="white")])
    if show_cbar:
        colorbar(fig, cbar_x if cbar_x is not None else x0 + 84, y0, limit,
                 height=cbar_height)


models = list(load_inputs(ROOT))
fig = plt.figure(figsize=(W / 72, H / 72))
draw_band(fig, models[0], 25, .5, 4.6, [-4, -2, 0, 2, 4], show_cbar=False)
draw_band(fig, models[1], 139, .25, 3.6, [-3, -1.5, 0, 1.5, 3], show_ylabel=False)
draw_contour(fig, models[0], 25, .45, y0=8, show_cbar=False)
fsize = 160 / 3**.5
draw_contour(fig, models[1], 179 - fsize / 2, .05, size=fsize,
             y0=48 - fsize / 2, show_cbar=False)
colorbar(fig, 228, 8, .05)
out = HERE / "central_2x2.pdf"
fig.savefig(out)
fig.savefig(HERE / "central_2x2.png", dpi=300)
plt.close(fig)
print(out)
