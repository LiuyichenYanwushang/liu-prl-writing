"""Draw real, band-resolved expectation values already supplied by the solver.

The caller owns the axes, limits, units and choice of a common colour scale.
Call bands() once per continuous path block and segments() once per band/contour.
"""
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap, Normalize


# Fig. 2: an odd number of levels makes zero exactly neutral.
SIGNED = LinearSegmentedColormap.from_list('projected', [
    (0, '#092fb8'), (.22, '#1455ea'), (.42, '#68a0fa'), (.5, '#bfc6d1'),
    (.58, '#fc8b94'), (.78, '#eb1738'), (1, '#c60025')], N=257)


def signed_norm(limit):
    if not np.isfinite(limit) or limit <= 0:
        raise ValueError('Use a positive finite display limit, even for an all-zero panel')
    return Normalize(-limit, limit, clip=True)


def segments(ax, xy, o0, o1, norm, *, cmap=SIGNED, width=1.08, clip=None):
    """Colour N segments (N,2,2) from same-band endpoint values (N,)."""
    xy, o0, o1 = map(np.asarray, (xy, o0, o1))
    if xy.ndim != 3 or xy.shape[1:] != (2, 2) or o0.shape != (len(xy),) or o1.shape != o0.shape:
        raise ValueError('Expected (N,2,2) segments and two length-N endpoint arrays')
    if not len(xy) or not all(np.isrealobj(x) and np.isfinite(x).all() for x in (xy, o0, o1)):
        raise ValueError('Empty, complex or non-finite data: check the observable and path breaks')
    if not norm.scaled() or not np.isfinite([norm.vmin, norm.vmax]).all() or norm.vmin >= norm.vmax:
        raise ValueError('Set the normalization once for the whole panel before plotting')

    # Average before clipping. Merge only touching neighbours of identical display colour.
    rgba = cmap(norm((o0 + o1) * .5))
    cut = (rgba[1:] != rgba[:-1]).any(1) | (xy[1:, 0] != xy[:-1, 1]).any(1)
    start = np.r_[0, np.flatnonzero(cut) + 1]
    paths = [np.vstack((xy[i, 0], xy[i:j, 1])) for i, j in zip(start, np.r_[start[1:], len(xy)])]
    assert sum(len(p) - 1 for p in paths) == len(xy)
    lines = LineCollection(paths, colors=rgba[start], linewidths=width, capstyle='round',
                           joinstyle='round', zorder=3, rasterized=False)
    ax.add_collection(lines, autolim=False)
    if clip is not None:
        lines.set_clip_path(clip)
    return len(xy)


def bands(ax, distance, energy, observable, norm, *, cmap=SIGNED, width=.78):
    """Plot all columns, in input order. energy and observable have shape (Nk, Nb)."""
    x, e, o = map(np.asarray, (distance, energy, observable))
    if e.ndim != 2 or not e.shape[1] or e.shape != o.shape or x.shape != (len(e),):
        raise ValueError('Need distance (Nk,) and matching energy/observable (Nk,Nb)')
    if len(x) < 2 or not np.all(np.diff(x) > 0):
        raise ValueError('Split at repeated nodes or discontinuities; do not bridge them')
    count = 0
    for y, values in zip(e.T, o.T):
        xy = np.column_stack((x, y))
        count += segments(ax, np.stack((xy[:-1], xy[1:]), axis=1), values[:-1], values[1:],
                          norm, cmap=cmap, width=width)
    assert count == (len(x) - 1) * e.shape[1]
    return count


if __name__ == '__main__':
    from matplotlib.figure import Figure
    ax = Figure().subplots()
    scale = signed_norm(1.)
    # Same energies, opposite signs: preserve both curves, and merge their flat runs.
    assert bands(ax, [0, 1, 2], [[0, 0]] * 3, [[-2, 2]] * 3, scale) == 4
    assert len(ax.collections) == 2
    for line, value in zip(ax.collections, (-1., 1.)):
        assert len(line.get_paths()) == 1
        assert np.allclose(line.get_colors()[0], SIGNED(scale(value)))
    # A gap must remain a gap, even when both pieces receive the same neutral colour.
    assert segments(ax, [[[0, 0], [1, 0]], [[2, 0], [3, 0]]], [-1, 0], [1, 0], scale) == 2
    assert len(ax.collections[-1].get_paths()) == 2
    assert np.allclose(ax.collections[-1].get_colors(), SIGNED(.5))
    print('PASS: all bands, signed saturation, neutral midpoint, separate paths')
