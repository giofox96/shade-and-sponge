"""Thesis fig 6.2 in the project palette (Giovanni 16 Dec: figures in the thesis style).
Passeig d'Andreu Nin, today's trees, mean UTCI 12-17 h on 15 July: Infrared City (El Prat TMYx 2011-2025 EPW),
Honeybee Tier 2 with opaque crowns (same EPW, run 2 Nov on the OMEN), and their difference.
Inputs: databases/barcelona/infrared_utci_andreu_nin_epw2011.csv, hb_utci_andreu_nin.csv (README there),
exchange/to_gh/street_andreu-nin_buildings_20261031.geojson (local coordinates, origin 430800, 4586800).
Output: thesis/fig/ch6_infrared_vs_honeybee.png. Run from the repo root: python scripts/make_ch6_utci_fig.py
"""
from pathlib import Path

import geopandas as gpd
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

INK, MUTED, BG, BLD = "#2A2622", "#665E4F", "#F2F0EA", "#E2DED5"
HEAT, RAIN = "#663825", "#283F66"
for f in Path("/mnt/project-files/thesis_layout/Document Fonts").glob("IBMPlexSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED})
DB = Path("databases/barcelona")
ir = pd.read_csv(DB / "infrared_utci_andreu_nin_epw2011.csv")
hb = pd.read_csv(DB / "hb_utci_andreu_nin.csv")
assert (ir.point_id.values == hb.point_id.values).all()
d = ir.utci_infrared.values - hb.utci_hb_S0_opaque.values
bld = gpd.read_file("exchange/to_gh/street_andreu-nin_buildings_20261031.geojson")
heat = LinearSegmentedColormap.from_list("heat", ["#F6E7C8", "#C9A15A", "#9E5A35", HEAT, "#2A1A12"])
div = LinearSegmentedColormap.from_list("div", [RAIN, "#9FB0CC", BG, "#C9A08E", HEAT])

fig, ax = plt.subplots(1, 3, figsize=(9.6, 5.6), facecolor=BG, sharex=True, sharey=True)
panels = [(ir.utci_infrared, heat, (27, 33), f"Infrared City\nmean {ir.utci_infrared.mean():.2f} °C"),
          (hb.utci_hb_S0_opaque, heat, (27, 33), f"Honeybee, opaque crowns\nmean {hb.utci_hb_S0_opaque.mean():.2f} °C"),
          (d, div, (-3, 3), f"Infrared minus Honeybee\nmean {np.nanmean(d):.2f} °C".replace("-", "−"))]
for a, (v, cm, lim, title) in zip(ax, panels):
    a.set_facecolor(BG)
    bld.plot(ax=a, color=BLD, linewidth=0, aspect=None)
    sc = a.scatter(ir.x, ir.y, c=v, cmap=cm, vmin=lim[0], vmax=lim[1], s=5, marker="s", linewidths=0)
    a.set_title(title, fontsize=10.5, color=INK)
    a.set_xlim(ir.x.min() - 40, ir.x.max() + 40); a.set_ylim(ir.y.min() - 10, ir.y.max() + 10)
    a.set_aspect("equal")
    for s in a.spines.values():
        s.set_visible(False)
    a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel("")
    cb = fig.colorbar(sc, ax=a, orientation="horizontal", fraction=0.035, pad=0.06, aspect=22)
    cb.outline.set_visible(False)
    cb.ax.tick_params(length=0, labelsize=8.5, colors=MUTED)
    cb.set_label("UTCI (°C)" if lim[0] > 0 else "difference in UTCI (°C)", fontsize=9, color=INK)
x0, y0 = ir.x.max() - 30, ir.y.min() + 5  # 50 m scale bar, bottom right of each panel (open ground)
for a in ax:
    a.plot([x0, x0 + 50], [y0, y0], color=INK, lw=1.8, solid_capstyle="butt")
    a.text(x0 + 25, y0 + 8, "50 m", ha="center", va="bottom", fontsize=8.5)
fig.savefig("thesis/fig/ch6_infrared_vs_honeybee.png", dpi=250, bbox_inches="tight", facecolor=BG)
print("mean IR %.2f HB %.2f diff %.2f" % (ir.utci_infrared.mean(), hb.utci_hb_S0_opaque.mean(), np.nanmean(d)))
