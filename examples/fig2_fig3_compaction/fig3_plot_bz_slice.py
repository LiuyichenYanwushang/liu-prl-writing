#!/usr/bin/env python3
"""Plot a spin-coloured constant-energy contour of the CoPS3 81.8° Wannier HR.

The grid was produced by the Rustb binary `fs_grid`; this script only extracts
and draws contours.  Coordinates are the crystal reciprocal axes (b1,b2); for
the 81.8° cell they are orthogonal, so the first BZ is the physical rectangle.
"""
import argparse
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
from matplotlib.path import Path as MplPath
from matplotlib.colors import Normalize, LinearSegmentedColormap

from projected_lines import SIGNED, signed_norm, segments

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['STIXGeneral'],
    'mathtext.fontset': 'stix',
    'font.size': 10,
})

# Fig. 3 colour scale (same stops as fig3_materials/plot_fig3.rs).
FIG3 = LinearSegmentedColormap.from_list('fig3', [
    (0.0, '#001f8c'), (1.0 / 6.0, '#1b4ddd'), (1.0 / 3.0, '#6ea1ff'),
    (0.5, '#c6cad2'), (2.0 / 3.0, '#ff8289'), (5.0 / 6.0, '#e50f2e'),
    (1.0, '#aa001a'),
])


def read_meta(path: Path):
    meta = {}
    for line in path.read_text().splitlines():
        if '=' in line:
            k, v = line.split('=', 1)
            meta[k.strip()] = v.strip()
    return meta


def bilinear_spin(s2, x, y, n):
    """s2[ik1, ik2] on the k1,k2 grid in [-0.5,0.5]."""
    fx = (np.asarray(x) + 0.5) * (n - 1)
    fy = (np.asarray(y) + 0.5) * (n - 1)
    ix = np.floor(fx).astype(int)
    iy = np.floor(fy).astype(int)
    ix = np.clip(ix, 0, n - 1)
    iy = np.clip(iy, 0, n - 1)
    i1 = np.minimum(ix + 1, n - 1)
    j1 = np.minimum(iy + 1, n - 1)
    tx = fx - ix
    ty = fy - iy
    return (s2[ix, iy] * (1 - tx) * (1 - ty)
            + s2[i1, iy] * tx * (1 - ty)
            + s2[ix, j1] * (1 - tx) * ty
            + s2[i1, j1] * tx * ty)


def clip_polygon(poly, normal, bound):
    """Sutherland-Hodgman clip of a convex polygon by k.normal <= bound."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        fp = np.dot(p, normal) - bound
        fq = np.dot(q, normal) - bound
        pin = fp <= 0
        qin = fq <= 0
        if pin:
            out.append(p)
        if pin != qin:
            t = fp / (fp - fq)
            out.append(p + t * (q - p))
    return out


def wigner_seitz_bz(b1, b2):
    """First BZ from the reciprocal lattice; adequate for this orthogonal cell."""
    gs = []
    for n1 in range(-2, 3):
        for n2 in range(-2, 3):
            if n1 == 0 and n2 == 0:
                continue
            gs.append(n1 * b1 + n2 * b2)
    gs.sort(key=lambda g: np.dot(g, g))
    radius = 3.0 * max(np.linalg.norm(b1), np.linalg.norm(b2))
    poly = [np.array([-radius, -radius]), np.array([radius, -radius]),
            np.array([radius, radius]), np.array([-radius, radius])]
    for g in gs:
        poly = clip_polygon(poly, g, 0.5 * np.dot(g, g))
        if not poly:
            raise RuntimeError('empty Wigner-Seitz cell')
    return np.array(poly)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mu', type=float, help='constant energy in eV on the raw Wannier scale')
    ap.add_argument('--grid', type=Path, default=Path('grid97'))
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--vmax', type=float, default=None)
    ap.add_argument('--label', default='', help='optional panel label, e.g. "(c)"')
    ap.add_argument('--coord', choices=['bz', 'path'], default='bz',
                    help='bz: M/Mprime/X reference labels; path: -X-Gamma-X band-panel labels')
    ap.add_argument('--ef', type=float, default=0.0,
                    help='Fermi-level energy on the raw Wannier scale; used for the reported E-E_F coordinate')
    ap.add_argument('--fig3', action='store_true',
                    help='narrow Fig. 3 panel: Times font, no colour bar, tight padding')
    args = ap.parse_args()
    if args.fig3:
        plt.rcParams.update({
            'font.family': 'serif',
            'font.serif': ['Times New Roman'],
            'mathtext.fontset': 'stix',
            'font.size': 10,
        })
        labelsize = 10
        pad = 0.01
    else:
        labelsize = 11
        pad = 0.1

    meta = read_meta(args.grid / 'grid_meta.txt')
    n = int(meta['mesh'])
    nb = int(meta['nsta'])
    e = np.fromfile(args.grid / 'energies.bin', dtype='<f8').reshape(n, n, nb)
    s = np.fromfile(args.grid / 'spin.bin', dtype='<f8').reshape(n, n, nb)
    if e.size != n * n * nb or s.size != n * n * nb:
        raise RuntimeError('grid size mismatch')
    if not np.isfinite(e).all() or not np.isfinite(s).all():
        raise RuntimeError('non-finite grid data')

    b1 = np.array([float(meta['recip_row_0'].split()[0]), float(meta['recip_row_0'].split()[1])])
    b2 = np.array([float(meta['recip_row_1'].split()[0]), float(meta['recip_row_1'].split()[1])])
    # Crystal frame: first/second reciprocal axes point right/up.  For the
    # nearly orthogonal 81.8° cell the BZ is a physical rectangle.
    if abs(np.dot(b1, b2)) > 5e-4 * np.linalg.norm(b1) * np.linalg.norm(b2):
        raise RuntimeError('81.8 cell is not orthogonal enough for this plotting frame')
    W1, W2 = np.linalg.norm(b1), np.linalg.norm(b2)
    B = np.array([[W1, 0.0], [0.0, W2]])
    b1p, b2p = B[0], B[1]
    bz = wigner_seitz_bz(b1p, b2p)
    # BZ corners for this rectangular cell; also guards the clipping.
    xmin, ymin = bz.min(axis=0)
    xmax, ymax = bz.max(axis=0)

    k1 = np.linspace(-0.5, 0.5, n)
    k2 = np.linspace(-0.5, 0.5, n)
    # For a rectangular reciprocal lattice the WS cell has corners
    # (+-b1 +- b2)/2; the M points are the corners, X is b1/2.
    M = np.array([0.5 * W1, 0.5 * W2])
    Mp = -M
    X = np.array([0.5 * W1, 0.0])
    G = np.array([0.0, 0.0])
    bz_path = MplPath(bz)

    tmp_fig, tmp_ax = plt.subplots()
    pieces = []          # (xy_segments, s0, s1)
    active = []
    ncurves = nverts = 0
    smax = 0.0
    for ib in range(nb):
        if not (e[:, :, ib].min() < args.mu < e[:, :, ib].max()):
            continue
        tmp_ax.clear()
        cs = tmp_ax.contour(k1, k2, e[:, :, ib].T, levels=[args.mu])
        any_band = False
        for q in cs.allsegs[0]:
            if len(q) < 2:
                continue
            q = np.array(q, copy=True)
            sp = bilinear_spin(s[:, :, ib], q[:, 0], q[:, 1], n)
            xy = q @ B
            inside = bz_path.contains_points(xy)
            if not inside.any():
                continue
            # Split into contiguous inside runs; joining across dropped
            # outside points would draw straight chords through the BZ.
            runs = []
            start = None
            for i, flag in enumerate(inside):
                if flag and start is None:
                    start = i
                elif not flag and start is not None:
                    if i - start >= 2:
                        runs.append((start, i))
                    start = None
            if start is not None and len(inside) - start >= 2:
                runs.append((start, len(inside)))
            for a, b in runs:
                xy_run = xy[a:b]
                sp_run = sp[a:b]
                pairs = np.stack([xy_run[:-1], xy_run[1:]], axis=1)
                pieces.append((pairs, sp_run[:-1], sp_run[1:]))
                ncurves += 1
                nverts += len(xy_run)
                smax = max(smax, float(np.max(np.abs(sp_run))))
                any_band = True
        if any_band:
            active.append(ib + 1)
    tmp_ax.clear()
    plt.close(tmp_fig)
    if not pieces:
        raise SystemExit(f'no contours for mu={args.mu} eV in the first BZ')

    vmax = args.vmax if args.vmax is not None else max(0.01, math.ceil(smax * 100 - 1e-12) / 100.0)
    if vmax <= 0 or not np.isfinite(vmax):
        raise SystemExit('bad vmax')
    norm = signed_norm(vmax)
    if args.ef:
        print(f'energy reference: E_F={args.ef:.8f} eV; mu-E_F={args.mu - args.ef:.8f} eV')

    if args.fig3:
        fig = plt.figure(figsize=(1.2875, 1.2875 * W2 / W1))
        ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    else:
        fig, ax = plt.subplots(figsize=(4.85, 2.95))
    # BZ outline and clip patch
    patch = Polygon(bz, closed=True, fill=False, edgecolor='black', lw=0.9, zorder=2)
    ax.add_patch(patch)
    if args.coord == 'bz':
        # Reference-panel high-symmetry guides M'--Gamma--M and Gamma--X.
        ax.plot([Mp[0], M[0]], [Mp[1], M[1]], color='black', lw=0.65, ls=(0, (3.0, 2.4)),
                alpha=0.70, zorder=1)
        ax.plot([G[0], X[0]], [G[1], X[1]], color='black', lw=0.65, ls=(0, (3.0, 2.4)),
                alpha=0.70, zorder=1)
    elif args.fig3:
        ax.plot([xmin, xmax], [0, 0], color='black', lw=0.65, ls=(0, (3, 2.4)), alpha=0.85, zorder=4)
    else:
        # Fig. 3(b) coordinates: the path -X--Gamma--X is the horizontal line
        # through Gamma; the vertical guide at Gamma matches the band panel.
        ax.plot([-0.5 * W1, 0.5 * W1], [0.0, 0.0], color='black', lw=0.65,
                ls=(0, (3.0, 2.4)), alpha=0.70, zorder=1)
        ax.plot([0.0, 0.0], [-0.5 * W2, 0.5 * W2], color='black', lw=0.65,
                ls=(0, (3.0, 2.4)), alpha=0.70, zorder=1)
    for pairs, s0, s1 in pieces:
        segments(ax, pairs, s0, s1, norm, cmap=(FIG3 if args.fig3 else SIGNED),
                 width=(0.9 if args.fig3 else 1.20), clip=patch)
    # labels
    if args.coord == 'bz':
        ax.text(M[0] + 0.03 * W1, M[1] + 0.045 * W2, r'$M$', fontsize=labelsize, ha='left', va='bottom')
        ax.text(Mp[0] - 0.03 * W1, Mp[1] - 0.045 * W2, r"$M'$", fontsize=labelsize, ha='right', va='top')
        ax.text(X[0] + 0.035 * W1, X[1], r'$X$', fontsize=labelsize, ha='left', va='center')
    elif not args.fig3:
        ax.text(-0.5 * W1 - 0.035 * W1, 0.0, r'$-X$', fontsize=labelsize, ha='right', va='center')
        ax.text(0.5 * W1 + 0.035 * W1, 0.0, r'$X$', fontsize=labelsize, ha='left', va='center')
    ax.text(G[0], G[1], r'$\Gamma$', fontsize=labelsize, ha='center', va='center',
            bbox=dict(facecolor='white', edgecolor='none', pad=0.7, alpha=0.80), zorder=5)
    if args.fig3:
        ax.set_xlim(xmin - 0.015 * W1, xmax + 0.015 * W1)
        ax.set_ylim(ymin - 0.015 * W2, ymax + 0.015 * W2)
    else:
        ax.set_xlim(xmin - 0.055 * W1, xmax + 0.065 * W1)
        ax.set_ylim(ymin - 0.07 * W2, ymax + 0.07 * W2)
    ax.set_aspect('equal')
    ax.set_axis_off()
    if args.label:
        ax.text(0.005, 0.995, args.label, transform=ax.transAxes, fontsize=labelsize,
                ha='left', va='top')

    if not args.fig3:
        sm = matplotlib.cm.ScalarMappable(norm=norm, cmap=SIGNED)
        sm.set_array([])
        cbar = fig.colorbar(sm, ax=ax, fraction=0.040, pad=0.035, aspect=18)
        cbar.set_ticks([-vmax, 0.0, vmax])
        cbar.set_ticklabels(['$-$', '$0$', '$+$'])
        cbar.ax.set_title(r'$s_z$', fontsize=10, pad=3)
        cbar.solids.set_rasterized(False)
        cbar.solids.set_edgecolor('face')
    if args.fig3:
        fig.savefig(args.out, dpi=300)
    else:
        fig.savefig(args.out, dpi=300, bbox_inches='tight', pad_inches=pad)
    pdf = args.out.with_suffix('.pdf')
    if args.fig3:
        fig.savefig(pdf)
    else:
        fig.savefig(pdf, bbox_inches='tight', pad_inches=pad)
    plt.close(fig)

    print(f'mu={args.mu} eV  nk={n} nband={nb}  active_bands={len(active)}')
    print('active_bands:', active)
    print(f'curves={ncurves} vertices={nverts}  max|s_z|={smax:.6f}  vmax={vmax:.6f}')
    if args.vmax is not None and args.vmax < smax:
        print('note: colour scale is clipped (saturation)')
    print(f'wrote {args.out} and {pdf}')


if __name__ == '__main__':
    main()
