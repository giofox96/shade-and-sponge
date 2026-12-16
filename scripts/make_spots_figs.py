"""Thesis spot maps with an explanatory legend and a scale bar (Giovanni 16 Dec: "mettici la legenda").
  thesis/fig/ch7_spots_map.png        - Porta: free / conditional / blocked candidate spots, each class with its rule
  thesis/fig/ch7_spots_obstacles.png  - Porta: conditional spots by what is in the way, with the clearance the tool applies
Same data and palette as scripts/make_final_maps.py section 4 (web/public/data/porta/trees.json).
Run from the repo root: python scripts/make_spots_figs.py
"""
import json
from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager
from pyproj import Transformer

INK, MUTED, BG = "#2A2622", "#665E4F", "#F2F0EA"
HEAT, RAIN, TREE, WARN, GREY = "#663825", "#283F66", "#3F663E", "#8C6A24", "#A8A293"
for f in Path("/mnt/project-files/thesis_layout/Document Fonts").glob("IBMPlexSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": 10, "text.color": INK})
D = "web/public/data/porta/"
gr = json.load(open(D + "meta.json"))["grid"]
ext = [gr["x0"], gr["x0"] + gr["W"], gr["y1"] - gr["H"], gr["y1"]]
tr = Transformer.from_crs(4326, 25831, always_xy=True)
bld = gpd.read_file(D + "buildings.geojson").to_crs(25831)
T = json.load(open(D + "trees.json"))
sp = pd.DataFrame(T["spots"])
sp["x"], sp["y"] = tr.transform(sp.lon.values, sp.lat.values)
kx, ky = tr.transform(T["kept"]["lon"], T["kept"]["lat"])
px, py = tr.transform(T["positions"]["lon"], T["positions"]["lat"])
n = sp.spot_class.value_counts()
CLASSES = [("free", TREE, f"free spot ({n['free']}): nothing within clearance"),
           ("conditional", WARN, f"conditional spot ({n['conditional']}): a sign, lamp, crossing, bollard or bus stop\n"
                                 "within clearance, which a street project can move"),
           ("blocked", HEAT, f"blocked spot ({n['blocked']}): a traffic light or a driveway within clearance")]
# clearances as in Chapter 5 (Plec 2024 §5.3.6 for signs and lamps; the rest ASSUMPTION, stated there)
OBST = [("sign_support", RAIN, "traffic sign, within 3 m"), ("lamp", WARN, "street lamp, within 1.5 to 3.25 m by tree size"),
        ("crossing", HEAT, "pedestrian crossing, within 3 m"), ("bollard", MUTED, "bollard, within 1 m"),
        ("bus_stop", GREY, "bus stop, within 8 m")]

for kind, out in (("class", "ch7_spots_map.png"), ("obstacle", "ch7_spots_obstacles.png")):
    fig, a = plt.subplots(figsize=(8.9, 5.6), facecolor=BG)
    bld.plot(ax=a, color="#E2DED5", linewidth=0)
    a.scatter(kx, ky, s=2, color=GREY, linewidths=0, label="street trees today")
    a.scatter(px, py, s=3, marker="x", color=INK, linewidths=0.4, label="the 832 planes")
    if kind == "class":
        for cl, col, lab in CLASSES:
            q = sp[sp.spot_class == cl]
            a.scatter(q.x, q.y, s=40, color=col, edgecolor=BG, linewidths=0.6, zorder=5, label=lab)
        ncol = 1
    else:
        q = sp[sp.spot_class == "conditional"]
        for key, col, lab in OBST:
            r = q[q.reasons.fillna("").str.contains(key)]
            a.scatter(r.x, r.y, s=40, color=col, edgecolor=BG, linewidths=0.6, zorder=5, label=f"{lab} ({len(r)})")
        ncol = 2
    sx, sy = ext[1] - 260, ext[2] + 40                                   # 200 m scale bar, bottom right (open ground)
    a.plot([sx, sx + 200], [sy, sy], color=INK, lw=2, solid_capstyle="butt", zorder=6)
    a.text(sx + 100, sy + 14, "200 m", ha="center", va="bottom", fontsize=9, zorder=6)
    a.legend(loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=ncol, frameon=False, fontsize=9.5, markerscale=1.4,
             alignment="left")
    a.set_xlim(ext[0], ext[1]); a.set_ylim(ext[2], ext[3]); a.set_aspect("equal"); a.set_axis_off()
    fig.savefig(Path("thesis/fig") / out, dpi=250, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    print("wrote", out)
