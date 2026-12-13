"""Thesis cover art ("Notte", Giovanni 13 Dec): Porta from above on a dark ground, full A4 page. Street-tree crowns at
their LiDAR size, the planes replaced by the method's balanced layout and coloured by species (web app palette), over
the water-convergence paths of the app's water layer. Bands of the ground colour at top and bottom carry the text, which
the layout sets (thesis/layout/build_layout.py). Writes thesis/fig/cover_trees.png. Run from the repo root."""
import json
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import Circle, Polygon
from PIL import Image
from pyproj import Transformer

D = "web/public/data/porta-barcelona/"
T, M = json.load(open(D + "trees.json")), json.load(open(D + "meta.json"))
pal, g = M["palette"], M["grid"]
col = {p["species"]: p["color"] for p in pal}
INK, BLDG, WATER = "#2A2622", "#36312C", "#8FB3D9"
to_m = Transformer.from_crs(4326, 25831, always_xy=True).transform   # site grid CRS (EPSG:25831)
W, H = 595.28, 841.89                                                 # A4 in pt, full bleed
TOP, BOT = 0.30, 0.17                                                 # text bands (fraction of page height)
# band opacity, soft-edge length (fraction of page height, 0 = sharp edge), output: optional args for variants
ALPHA, EDGE = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.88, 0.02)
OUT = sys.argv[3] if len(sys.argv) > 3 else "thesis/fig/cover_trees.png"

fig = plt.figure(figsize=(W / 72, H / 72), dpi=300)
a = fig.add_axes([0, 0, 1, 1])
a.set_facecolor(INK)
polys = []
for f in json.load(open(D + "buildings.geojson"))["features"]:
    geo = f["geometry"]
    for poly in (geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]):
        if poly and poly[0]:
            polys.append(Polygon(np.c_[to_m(*zip(*poly[0]))]))
a.add_collection(PatchCollection(polys, facecolors=BLDG, edgecolors="none"))
# water layer: cream -> ink-blue ramp of log10 upstream area (shade_sponge/web_export.py); keep only the converging paths
w = np.array(Image.open(D + "water.png").convert("RGBA")).astype(float)
t = np.clip((242 - w[..., 0]) / (242 - 40), 0, 1)
rgba = np.zeros(w.shape, np.uint8)
rgba[..., :3] = [int(WATER[i:i + 2], 16) for i in (1, 3, 5)]
rgba[..., 3] = (np.clip((t - 0.45) / 0.35, 0, 1) ** 0.8 * 255 * (w[..., 3] > 0)).astype(np.uint8)
x0, y1 = g["x0"], g["y1"]
a.imshow(rgba, extent=(x0, x0 + g["W"] * g["res"], y1 - g["H"] * g["res"], y1), interpolation="bilinear", zorder=0.5)
k, p = T["kept"], T["positions"]
kx, ky = to_m(k["lon"], k["lat"])
px, py = to_m(p["lon"], p["lat"])
lay = T["layouts"]["S4_s0.50_w0.25_r0.25"]
circ = [Circle((x, y), d / 2) for x, y, d in zip(kx, ky, k["crown_diam_m"])]
cols = [col.get(s, "#9DBB8F") for s in k["species"]]
circ += [Circle((x, y), pal[i]["crown_diam_m"] / 2) for x, y, i in zip(px, py, lay)]
cols += [pal[i]["color"] for i in lay]
a.add_collection(PatchCollection(circ, facecolors=cols, edgecolors="none", alpha=0.95))
cx, cy = (min(px) + max(px)) / 2 + 40, (min(py) + max(py)) / 2 - 40
span = 760  # m across the page
a.set_xlim(cx - span / 2, cx + span / 2), a.set_ylim(cy - span / 2 * H / W, cy + span / 2 * H / W)
a.set_aspect("equal"), a.set_axis_off()
# text bands: the ground colour at 88% over the map, soft 6 mm edge
for y0, y1_, up in ((1 - TOP, 1, True), (0, BOT, False)):
    if EDGE > 0:
        ramp = np.linspace(0, 1, 256)[:, None] if up else np.linspace(1, 0, 256)[:, None]
        ax = fig.add_axes([0, (y0 - EDGE) if up else y1_, 1, EDGE]); ax.set_axis_off()
        ax.imshow(np.dstack([np.full((256, 1, 3), [42 / 255, 38 / 255, 34 / 255]), ramp * ALPHA]), aspect="auto",
                  extent=(0, 1, 0, 1), origin="lower")
    fig.add_artist(plt.Rectangle((0, y0), 1, y1_ - y0, transform=fig.transFigure, color=INK, alpha=ALPHA, lw=0))
fig.savefig(OUT, facecolor=INK)
