#!/usr/bin/env python3
"""Plot the s_z-coloured constant-energy contour of the MnPSe3 21.79° HR.

The Rustb grid covers the bounding square of the hexagonal first BZ in
fractional reciprocal coordinates, [-2/3,2/3]^2.  The plot is rotated so that
K=(1/3,1/3) is at left and K'=(-1/3,-1/3) is at right; the dashed guide is
K-Gamma-K', matching the band-panel path.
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
from matplotlib.colors import LinearSegmentedColormap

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
        if '=' not in line:
            continue
        if line.startswith('k1_min=') and ' k1_max=' in line:
            # Older fs_grid releases packed the four range keys on one line.
            for item in line.split():
                if '=' in item:
                    k, v = item.split('=', 1)
                    meta[k.strip()] = v.strip()
        else:
            k, v = line.split('=', 1)
            meta[k.strip()] = v.strip()
    return meta


def bilinear_spin(s2, x, y, kmin, kmax, n):
    fx = (np.asarray(x) - kmin) / (kmax - kmin) * (n - 1)
    fy = (np.asarray(y) - kmin) / (kmax - kmin) * (n - 1)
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
    gs = []
    for n1 in range(-3, 4):
        for n2 in range(-3, 4):
            if n1 == 0 and n2 == 0:
                continue
            gs.append(n1 * b1 + n2 * b2)
    gs.sort(key=lambda g: np.dot(g, g))
    radius = 4.0 * max(np.linalg.norm(b1), np.linalg.norm(b2))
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
    ap.add_argument('--tri', action='store_true', help='use nearest-neighbour triangles on the hexagonal grid')
    ap.add_argument('--ef', type=float, default=0.0,
                    help='Fermi-level energy on the raw Wannier scale for the E-E_F label')
    ap.add_argument('--label', default='', help='optional panel label, e.g. "(d)"')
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
    n, nb = int(meta['mesh']), int(meta['nsta'])
    kmin = float(meta['k1_min'])
    kmax = float(meta['k1_max'])
    e = np.fromfile(args.grid / 'energies.bin', dtype='<f8').reshape(n, n, nb)
    s = np.fromfile(args.grid / 'spin.bin', dtype='<f8').reshape(n, n, nb)
    b1 = np.array([float(x) for x in meta['recip_row_0'].split()[:2]])
    b2 = np.array([float(x) for x in meta['recip_row_1'].split()[:2]])
    B = np.vstack([b1, b2])
    # Crystal frame rotated so K=(b1+b2)/3 points left and K'=-K points right.
    # Natural K is at 60 degrees; +120 degrees puts K at 180 degrees.
    th = np.deg2rad(120.0)
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    Bp = B @ R.T
    bz = wigner_seitz_bz(Bp[0], Bp[1])
    bz_path = MplPath(bz)
    k1 = np.linspace(kmin, kmax, n)
    k2 = np.linspace(kmin, kmax, n)

    K = np.array([1.0 / 3.0, 1.0 / 3.0]) @ Bp
    Kp = -K
    G = np.array([0.0, 0.0])
    xmin, ymin = bz.min(axis=0)
    xmax, ymax = bz.max(axis=0)

    tmp_fig, tmp_ax = plt.subplots()
    if args.tri:
        import matplotlib.tri as mtri
        # Split along b1-b2, not the longer b1+b2 diagonal.
        a = np.arange(n*n).reshape(n,n)[:-1,:-1].ravel()
        triangles = np.vstack([np.c_[a,a+n,a+1], np.c_[a+n,a+n+1,a+1]])
        tri = mtri.Triangulation(np.repeat(k1,n), np.tile(k2,n), triangles)
    pieces = []
    active = []
    ncurves = nverts = 0
    smax = 0.0
    for ib in range(nb):
        if not (e[:, :, ib].min() < args.mu < e[:, :, ib].max()):
            continue
        tmp_ax.clear()
        if args.tri:
            cs = tmp_ax.tricontour(tri, e[:,:,ib].ravel(), levels=[args.mu])
            interp = mtri.LinearTriInterpolator(tri, s[:,:,ib].ravel())
        else:
            cs = tmp_ax.contour(k1, k2, e[:, :, ib].T, levels=[args.mu])
        any_band = False
        for q in cs.allsegs[0]:
            if len(q) < 2:
                continue
            q = np.asarray(q)
            sp = (interp(*q.T) if args.tri else
                  bilinear_spin(s[:, :, ib], q[:, 0], q[:, 1], kmin, kmax, n))
            xy = q @ Bp
            inside = bz_path.contains_points(xy)
            if not inside.any():
                continue
            # Split the polyline into contiguous inside runs.  Dropping outside
            # points and joining the remaining points directly would draw
            # straight chords across the BZ boundary (the vertical artifacts
            # near K and K').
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

    fig, ax = plt.subplots(figsize=(1.35, 1.35) if args.fig3 else (4.6, 3.7))
    patch = Polygon(bz, closed=True, fill=False, edgecolor='black', lw=0.9, zorder=2)
    ax.add_patch(patch)
    ax.plot([Kp[0], K[0]], [0, 0], color='black', lw=0.65, ls=(0, (3, 2.4)), alpha=0.85, zorder=4)
    for pairs, s0, s1 in pieces:
        segments(ax, pairs, s0, s1, norm, cmap=(FIG3 if args.fig3 else SIGNED),
                 width=(0.9 if args.fig3 else 1.20), clip=patch)
    ax.text(K[0] - 0.045 * (xmax - xmin), 0.0, r'$K$', fontsize=labelsize,
            ha='right', va='center')
    ax.text(Kp[0] + 0.045 * (xmax - xmin), 0.0, r"$K'$", fontsize=labelsize,
            ha='left', va='center')
    ax.text(0.0, 0.0, r'$\Gamma$', fontsize=labelsize, ha='center', va='center',
            bbox=dict(facecolor='white', edgecolor='none', pad=0.7, alpha=0.80), zorder=5)
    ax.set_xlim(xmin - 0.06 * (xmax - xmin), xmax + 0.06 * (xmax - xmin))
    ax.set_ylim(ymin - 0.06 * (ymax - ymin), ymax + 0.06 * (ymax - ymin))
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
    fig.savefig(args.out, dpi=300, bbox_inches='tight', pad_inches=pad)
    pdf = args.out.with_suffix('.pdf')
    fig.savefig(pdf, bbox_inches='tight', pad_inches=pad)
    plt.close(fig)

    print(f'mu={args.mu} eV  E-E_F={args.mu - args.ef:.8f} eV  nk={n} nband={nb}')
    print(f'active bands={len(active)}: {active}')
    print('spin range', min(lo.min() for _,lo,hi in pieces for lo in (lo,hi)),
          max(hi.max() for _,lo,hi in pieces for hi in (lo,hi)))
    print(f'curves={ncurves} vertices={nverts}  max|s_z|={smax:.6f}  vmax={vmax:.6f}')
    if args.vmax is not None and args.vmax < smax:
        print('note: colour scale is clipped (saturation)')
    print(f'wrote {args.out} and {pdf}')


if __name__ == '__main__':
    main()
