"""Slide figure (Giovanni 9 Dec): top row = UTCI maps (today, S1b, S1c, method), bottom row = method minus each of the first
three, two vertical colour bars on the left (Giovanni 9 Dec); the bottom-right cell is left empty for the slide's native text.
Called by plot_infrared_porta.py. cell4() = the empty cell's box in figure fractions (x0, y0, x1, y1 from the bottom), read by
make_final_new.py to place the text."""
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm

FIGSIZE = (18.5, 8.4)                                       # wide: fills the slide, maps spaced (Giovanni 9 Dec)
GS = dict(left=0.005, right=0.995, top=0.91, bottom=0.01, hspace=0.26, wspace=0.1, width_ratios=[0.3, 1, 1, 1, 1])


def cell4():
    """Empty bottom-right cell in figure fractions (x0, y0, x1, y1)."""
    fig = plt.figure(figsize=FIGSIZE)
    ext = fig.add_gridspec(2, 5, **GS)[1, 4].get_position(fig).extents
    plt.close(fig)
    return ext


def draw(top, bottom, porta, cmaps, out, bg, ink):
    """top/bottom: lists of (grid, extent, title); bottom has 3 items. cmaps: (heat cmap, lo, hi, diverging cmap, dlim)."""
    heat, lo, hi, div, dl = cmaps
    fig = plt.figure(figsize=FIGSIZE, facecolor=bg)
    gs = fig.add_gridspec(2, 5, **GS)
    for r, (row, kw) in enumerate(((top, dict(cmap=heat, vmin=lo, vmax=hi)), (bottom, dict(cmap=div, norm=TwoSlopeNorm(0, -dl, dl))))):
        for c, (g, ext, title) in enumerate(row):
            a = fig.add_subplot(gs[r, c + 1])
            im = a.imshow(g, origin="lower", extent=ext, interpolation="nearest", **kw)
            porta.boundary.plot(ax=a, color=ink, lw=0.7)
            a.set_title(title, fontsize=17, color=ink, loc="left")
            a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("#C9C4B8")   # grey = buildings
            [sp.set_visible(False) for sp in a.spines.values()]
        ca = fig.add_subplot(gs[r, 0])
        p = ca.get_position()
        ca.set_position([p.x0 + 0.62 * p.width, p.y0 + 0.08 * p.height, 0.16 * p.width, 0.8 * p.height])
        cb = fig.colorbar(im, cax=ca)
        ca.yaxis.set_ticks_position("left"); ca.yaxis.set_label_position("left")
        if r:
            cb.set_ticks([-dl, -dl / 2, 0, dl / 2, dl])
        cb.ax.tick_params(labelsize=14, colors=ink)
        cb.outline.set_linewidth(0.4)
        cb.set_label("UTCI (°C)" if r == 0 else "method minus (°C), blue = cooler", color=ink, fontsize=14)
    fig.savefig(out, dpi=200, facecolor=bg)
    return cell4()
