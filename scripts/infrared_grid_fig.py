"""Slide figure (Giovanni 9 Dec): top row = UTCI maps (today, S1b, S1c, method), bottom row = method minus each of the first
three, two vertical colour bars on the right; the bottom-right cell is left empty for the slide's native text.
Called by plot_infrared_porta.py. CELL4 = the empty cell's box in figure fractions (x0, y0, x1, y1 from the bottom), read by
make_final_new.py to place the text."""
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm

FIGSIZE = (16.0, 8.4)
GS = dict(left=0.005, right=0.94, top=0.91, bottom=0.01, hspace=0.26, wspace=0.05, width_ratios=[1, 1, 1, 1, 0.07])


def draw(top, bottom, porta, cmaps, out, bg, ink):
    """top/bottom: lists of (grid, extent, title); bottom has 3 items. cmaps: (heat cmap, lo, hi, diverging cmap, dlim)."""
    heat, lo, hi, div, dl = cmaps
    fig = plt.figure(figsize=FIGSIZE, facecolor=bg)
    gs = fig.add_gridspec(2, 5, **GS)
    for r, (row, kw) in enumerate(((top, dict(cmap=heat, vmin=lo, vmax=hi)), (bottom, dict(cmap=div, norm=TwoSlopeNorm(0, -dl, dl))))):
        for c, (g, ext, title) in enumerate(row):
            a = fig.add_subplot(gs[r, c])
            im = a.imshow(g, origin="lower", extent=ext, interpolation="nearest", **kw)
            porta.boundary.plot(ax=a, color=ink, lw=0.7)
            a.set_title(title, fontsize=17, color=ink, loc="left")
            a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("#C9C4B8")   # grey = buildings
            [sp.set_visible(False) for sp in a.spines.values()]
        ca = fig.add_subplot(gs[r, 4])
        p = ca.get_position()
        ca.set_position([p.x0 + 0.2 * p.width, p.y0 + 0.08 * p.height, 0.35 * p.width, 0.8 * p.height])
        cb = fig.colorbar(im, cax=ca)
        if r:
            cb.set_ticks([-dl, -dl / 2, 0, dl / 2, dl])
        cb.ax.tick_params(labelsize=14, colors=ink)
        cb.outline.set_linewidth(0.4)
        cb.set_label("UTCI (°C)" if r == 0 else "method minus (°C), blue = cooler", color=ink, fontsize=14)
    fig.savefig(out, dpi=200, facecolor=bg)
    return fig.add_subplot(gs[1, 3]).get_position().extents   # empty cell (not drawn: the figure is already saved)
