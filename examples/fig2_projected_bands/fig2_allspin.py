"""PRL Fig. 2(b,c,f,g): all projected curves and internal high-symmetry guides.

python3 -B fig2_allspin.py /path/to/Fig2_handoff /new/output/dir [--split]
"""
import argparse
import hashlib
from pathlib import Path

import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt, patheffects as pe
from matplotlib.patches import Polygon
from matplotlib.ticker import FuncFormatter
from matplotlib.transforms import Affine2D
import numpy as np

from projected_lines import SIGNED, bands, segments, signed_norm

INK = '#171B20'


def load_inputs(root):
    manifest = Path(__file__).with_name('fig2-inputs.sha256')
    for row in manifest.read_text().splitlines():
        digest, name = row.split()
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Unexpected Fig. 2 input: {name}')

    def load(name, cols=None):
        a = np.loadtxt(root / 'data' / f'{name}.csv', delimiter=',', skiprows=1, usecols=cols)
        assert np.isfinite(a).all()
        return a

    for k, sl, nk, nb, first, nseg, labels in [
        ('b', 'c', 4101, 40, 9, 10764, [r'M^{\prime}', r'\Gamma', 'M', 'X', r'\Gamma']),
        ('f', 'g', 4479, 56, 21, 10112, [r'\Gamma', 'K_1', 'K_2', r'\Gamma']),
    ]:
        # k_index, distance, qx, qy, band (1-based), E/t, sz
        a = load(k + '_bands').reshape(nk, nb, 7)
        nodes = load(k + '_nodes', (1, 2, 3, 4))
        assert np.all(a[:, :, 0] == np.arange(nk)[:, None])
        assert np.all(a[:, :, 4] == np.arange(1, nb + 1))
        assert np.all(a[:, :, :4] == a[:, :1, :4]) and len(nodes) == len(labels)
        assert np.allclose(a[nodes[:, 0].astype(int), 0, :4], nodes, rtol=0, atol=1e-12)
        # E/t, band, x0, y0, sz0, x1, y1, sz1; these are contours, not texture grids.
        lines = load(sl + '_slice')
        assert len(lines) == nseg and np.all(lines[:, 0] == -1)
        assert set(lines[:, 1]) == set(range(first, first + 8))
        tr = Affine2D().rotate_deg(-45 if k == 'b' else 0)
        xy = np.stack((tr.transform(lines[:, 2:4]), tr.transform(lines[:, 5:7])), axis=1)
        yield a, nodes, labels, lines, xy, tr.transform(load(sl + '_boundary')), tr.transform(nodes[:, 2:4])


def draw(models, out, groups=1):
    w, h = 294 * groups + 11, 246
    fig = plt.figure(figsize=(w / 72, h / 72))

    def box(x, y, dx, dy):
        return fig.add_axes([x / w, y / h, dx / w, dy / h])

    for row, (a, nodes, labels, sl, xy, bz, route) in enumerate(models):
        y = (138, 17)[row]
        for col in range(2):
            letter = 'bcfg'[2 * row + col]
            limit = (.5, .45, .25, .05)[2 * row + col]  # these four panels only
            norm = signed_norm(limit)
            indices = range(1, a.shape[1] + 1) if col == 0 else sorted(set(sl[:, 1].astype(int)))
            count = 0
            for j in range(groups):
                ids = [i for i in indices if (i - 1) % groups == j]
                x = 38 + 147 * (groups * col + j)
                label = rf'$({letter}_{{{j+1}}})$' if groups == 2 else f'({letter})'
                fig.text((x - (31 if col == 0 else 23)) / w, (y + 95) / h, label,
                         ha='left', va='baseline', fontsize=10.5)
                ax = box(x, y, 90, 90)
                bar = box(x + (103 if col == 1 and row == 0 else 96), y + 1, 4, 88)
                cb = fig.colorbar(mpl.cm.ScalarMappable(norm=norm, cmap=SIGNED), cax=bar,
                                  ticks=[-limit, 0, limit])
                cb.solids.set_rasterized(False)
                cb.solids.set_edgecolor('face')
                cb.outline.set_linewidth(.45)
                bar.set_yticklabels(['−', '0', '+'])
                bar.tick_params(length=0, pad=1.5)
                bar.text(.5, 1.04, r'$s_z$', ha='center', va='bottom', transform=bar.transAxes)
                if col == 0:
                    d = a[:, 0, 1]
                    ylim = (4.6, 3.6)[row]
                    ax.set(xlim=(0, d[-1]), ylim=(-ylim, ylim))
                    ax.set_xticks(nodes[:, 1], [f'${v}$' for v in labels])
                    ax.set_yticks([-4, -2, 0, 2, 4] if row == 0 else [-3, -1.5, 0, 1.5, 3])
                    ax.yaxis.set_major_formatter(FuncFormatter(lambda n, _: f'{n:g}'.replace('-', '−')))
                    ax.set_ylabel(r'$E/t$', labelpad=1)
                    ax.tick_params(top=True, right=True, pad=2)
                    # The two endpoints coincide with the spines, not extra guides.
                    for distance in nodes[1:-1, 1]:
                        ax.axvline(distance, color='#969ba8', lw=.45, zorder=1)
                    view = a[:, np.asarray(ids) - 1, :]
                    count += bands(ax, d, view[:, :, 5], view[:, :, 6], norm)
                    for sp in ax.spines.values():
                        sp.set_zorder(6)
                else:
                    s = abs(bz).max()
                    ax.set(xlim=(-s, s), ylim=(-s, s), aspect='equal')
                    ax.axis('off')
                    border = Polygon(bz, closed=True, fill=False, edgecolor=INK, lw=.72,
                                     zorder=5, joinstyle='miter', clip_on=False)
                    ax.add_patch(border)
                    for i in ids:
                        sel = sl[:, 1] == i
                        count += segments(ax, xy[sel], sl[sel, 4], sl[sel, 7], norm, clip=border)
                    ax.plot(*route.T, color=INK, lw=.48, ls=(0, (2.8, 2.3)), zorder=7, clip_on=False,
                            path_effects=[pe.withStroke(linewidth=.85, foreground='white')])
                    spots = ([(-8, -2), (15, -.5), (-4, 7), (6, 0)] if row == 0
                             else [(0, -5.7), (5, 4.5), (-8, -3)])
                    for name, pt, off in zip(labels, route, spots):
                        ax.plot(*pt, 'o', ms=2, color=INK, clip_on=False, zorder=8)
                        ax.annotate(f'${name}$', pt, xytext=off, textcoords='offset points',
                                    annotation_clip=False, ha='center', va='center', zorder=9,
                                    path_effects=[pe.withStroke(linewidth=1.15, foreground='white')])
            assert count == ((len(a) - 1) * a.shape[1] if col == 0 else len(sl))
            print(f'{letter}: groups={groups}, bands={len(indices)}, segments={count}, limit={limit}')
    tag = 'separated' if groups == 2 else 'all-spin'
    fig.savefig(out / f'{tag}.pdf')
    fig.savefig(out / f'{tag}.png', dpi=210 if groups == 2 else 280)
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('handoff', type=Path)
    parser.add_argument('out', type=Path, help='New directory outside the input archive')
    parser.add_argument('--split', action='store_true', help='Also separate odd/even band indices')
    args = parser.parse_args()
    if args.handoff.resolve() in args.out.resolve().parents:
        parser.error('Do not write into Fig2_handoff')
    models = list(load_inputs(args.handoff))
    args.out.mkdir(parents=True, exist_ok=False)
    plt.rcParams.update({'font.family': 'Times New Roman', 'mathtext.fontset': 'stix', 'font.size': 10,
                         'axes.linewidth': .70, 'axes.edgecolor': INK, 'axes.labelcolor': INK,
                         'text.color': INK, 'xtick.color': INK, 'ytick.color': INK,
                         'xtick.direction': 'in', 'ytick.direction': 'in',
                         'xtick.major.size': 2.5, 'ytick.major.size': 2.5,
                         'xtick.major.width': .60, 'ytick.major.width': .60,
                         'pdf.fonttype': 42, 'path.simplify': False, 'axes.unicode_minus': True})
    draw(models, args.out)
    if args.split:
        draw(models, args.out, groups=2)
