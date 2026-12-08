"""Thesis cover art: Porta's street trees from above, crowns at their LiDAR size, the planes replaced by the method's
balanced layout and coloured by species (web app palette). Writes thesis/fig/cover_trees.png. Run from the repo root."""
import json
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import Circle, Polygon
import math

D = "web/public/data/porta-barcelona/"
T, M = json.load(open(D + "trees.json")), json.load(open(D + "meta.json"))
col = {p["species"]: p["color"] for p in M["palette"]}
pal = M["palette"]
LON0, LAT0 = 2.18, 41.44  # local metres (equirectangular, fine over 1 km)
tr = lambda lon, lat: ([(x - LON0) * 111320 * math.cos(math.radians(LAT0)) for x in lon], [(y - LAT0) * 110540 for y in lat])
W, H = 595.28, 380  # pt: full page width, the band below the title
fig = plt.figure(figsize=(W / 72, H / 72), dpi=300)
a = fig.add_axes([0, 0, 1, 1])
a.set_facecolor("#F2F0EA")
polys = []
for f in json.load(open(D + "buildings.geojson"))["features"]:
    g = f["geometry"]
    for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
        if not poly or not poly[0]:
            continue
        x, y = tr(*zip(*poly[0]))
        polys.append(Polygon(list(zip(x, y))))
a.add_collection(PatchCollection(polys, facecolors="#E4E0D6", edgecolors="none"))
k, p = T["kept"], T["positions"]
kx, ky = tr(k["lon"], k["lat"])
px, py = tr(p["lon"], p["lat"])
lay = T["layouts"]["S4_s0.50_w0.25_r0.25"]
circ = [Circle((x, y), d / 2) for x, y, d in zip(kx, ky, k["crown_diam_m"])]
cols = [col.get(s, "#9DBB8F") for s in k["species"]]
circ += [Circle((x, y), pal[i]["crown_diam_m"] / 2) for x, y, i in zip(px, py, lay)]
cols += [pal[i]["color"] for i in lay]
a.add_collection(PatchCollection(circ, facecolors=cols, edgecolors="none", alpha=0.85))
cx, cy = (min(px) + max(px)) / 2, (min(py) + max(py)) / 2
w = 900  # m across the page
a.set_xlim(cx - w / 2, cx + w / 2), a.set_ylim(cy - w / 2 * H / W, cy + w / 2 * H / W)
a.set_aspect("equal"), a.set_axis_off()
fig.savefig("thesis/fig/cover_trees.png", facecolor="#F2F0EA")
