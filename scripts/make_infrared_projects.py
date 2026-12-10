"""Felt temperature on the two deck projects (Giovanni 1 Dec): Infrared City UTCI, mean 12-17 h CEST on 15 July, from
scripts/infrared_backtest.py (grids in databases/barcelona/infrared_backtest/, 1 m cells, row 0 = south).
One map per project: method minus city practice, same colour scale as the Porta difference map (plot_infrared_porta.py),
buildings on top, the replaced positions as rings. Both maps at the same metres per inch.
ASSUMPTION: the run grid (local metres east/north of the run polygon's south-west corner) is drawn on EPSG:25831 without
rotation; the grid-convergence angle at Barcelona is about half a degree, under one cell over these extents.
Outputs: slides/final/fig/infrared_<group>_diff.png. Run from the repo root: python scripts/make_infrared_projects.py"""
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from infrared_backtest import buildings_of  # noqa: E402

INK, MUTED, BG, BLD = "#2A2622", "#665E4F", "#F2F0EA", "#D6D1C6"
DIV = LinearSegmentedColormap.from_list("div", ["#283F66", "#F2F0EA", "#663825"])    # as plot_infrared_porta.py
for f in Path("/mnt/project-files/thesis_layout/Document Fonts").glob("IBMPlexSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": 11, "text.color": INK})
D = ROOT / "databases/barcelona/infrared_backtest"
OUT = ROOT / "slides/final/fig"
pos = pd.read_csv(ROOT / "databases/barcelona/backtest_works_guide_capsmall_positions.csv")
IN_PER_M = 0.03                                                    # same scale for both maps
SQ_M = 230                                                         # side of the square Rio de Janeiro map, m

for g in (6128, 4506):
    meta = json.load(open(D / f"{g}_city.json"))
    x0, y0, x1, y1 = meta["bounds_25831"]
    w, h = int(round(x1 - x0)), int(round(y1 - y0))
    d = (np.load(D / f"{g}_method_bal.npy") - np.load(D / f"{g}_city.npy"))[:h, :w]
    p = pos[pos.group == g]
    fig = plt.figure(figsize=(w * IN_PER_M, h * IN_PER_M), facecolor=BG)
    a = fig.add_axes([0, 0, 1, 1]); a.set_axis_off(); a.set_facecolor(BG)
    a.imshow(d, origin="lower", extent=(x0, x0 + w, y0, y0 + h), cmap=DIV, norm=TwoSlopeNorm(0, -1.5, 1.5),
             interpolation="nearest")
    b = buildings_of(p.barri.iloc[0]).clip((x0, y0, x0 + w, y0 + h))
    b.plot(ax=a, color=BLD, edgecolor=BG, linewidth=0.4)
    a.scatter(p.x, p.y, s=28, facecolor="none", edgecolor=INK, linewidth=0.9, zorder=4)
    a.set_xlim(x0, x0 + w); a.set_ylim(y0, y0 + h)
    fig.savefig(OUT / f"infrared_{g}_diff.png", dpi=250, facecolor=BG)
    plt.close(fig)
    if g == 6128:                   # square, wider context, computed area outlined (Giovanni 9 Dec): SQ_M metres a side
        cx, cy = x0 + w / 2, y0 + h / 2
        e = (cx - SQ_M / 2, cx + SQ_M / 2, cy - SQ_M / 2, cy + SQ_M / 2)
        fig = plt.figure(figsize=(6, 6), facecolor=BG)
        a = fig.add_axes([0, 0, 1, 1]); a.set_axis_off(); a.set_facecolor(BG)
        a.imshow(d, origin="lower", extent=(x0, x0 + w, y0, y0 + h), cmap=DIV, norm=TwoSlopeNorm(0, -1.5, 1.5),
                 interpolation="nearest")
        buildings_of(p.barri.iloc[0]).clip((e[0], e[2], e[1], e[3])).plot(ax=a, color=BLD, edgecolor=BG, linewidth=0.4)
        a.plot([x0, x0 + w, x0 + w, x0, x0], [y0, y0, y0 + h, y0 + h, y0], color=MUTED, lw=0.8, ls=(0, (4, 2)))
        a.scatter(p.x, p.y, s=22, facecolor="none", edgecolor=INK, linewidth=0.9, zorder=4)
        a.set_xlim(e[0], e[1]); a.set_ylim(e[2], e[3])
        fig.savefig(OUT / f"infrared_{g}_diff_sq.png", dpi=250, facecolor=BG)
        plt.close(fig)

# shared compact legend
fig = plt.figure(figsize=(3.0, 0.55), facecolor=BG)
a = fig.add_axes([0.02, 0.55, 0.96, 0.3])
a.imshow(np.linspace(-1.5, 1.5, 200)[None, :], cmap=DIV, norm=TwoSlopeNorm(0, -1.5, 1.5), aspect="auto")
a.set_axis_off()
for xx, t, ha in ((0, "−1.5 °C", "left"), (100, "0", "center"), (199, "+1.5 °C", "right")):
    fig.text(0.02 + 0.96 * xx / 199, 0.05, t, ha=ha, fontsize=9, color=MUTED)
fig.savefig(OUT / "infrared_diff_legend.png", dpi=250, facecolor=BG)
plt.close(fig)
print("wrote infrared_6128_diff, infrared_4506_diff, infrared_diff_legend")
