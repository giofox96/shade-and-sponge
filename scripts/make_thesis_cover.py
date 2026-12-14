"""Thesis cover art ("Notte", Giovanni 13 Dec): Porta from above on a dark ground, full A4 page. Street-tree crowns at
their LiDAR size, the planes replaced by the method's balanced layout and coloured by species (web app palette), over
the water-convergence paths of the app's water layer. Blurred bands of the ground colour at top and bottom carry the text, which
the layout sets (thesis/layout/build_layout.py). Writes thesis/fig/cover_trees.png. Run from the repo root."""
import json
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import Circle, Polygon
from PIL import Image, ImageFilter
from pyproj import Transformer

D = "web/public/data/porta-barcelona/"
T, M = json.load(open(D + "trees.json")), json.load(open(D + "meta.json"))
pal, g = M["palette"], M["grid"]
col = {p["species"]: p["color"] for p in pal}
INK, BLDG, WATER = "#2A2622", "#36312C", "#8FB3D9"
to_m = Transformer.from_crs(4326, 25831, always_xy=True).transform   # site grid CRS (EPSG:25831)
W, H = 595.28, 841.89                                                 # A4 in pt, full bleed
TOP, BOT = 0.30, 0.17                                                 # text bands (fraction of page height)
# band opacity, blur radius under the bands (pt), output: optional args for variants
ALPHA, BLUR = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.88, 4.0)
OUT = sys.argv[3] if len(sys.argv) > 3 else "thesis/fig/cover_trees.png"
TREE_A = float(sys.argv[6]) if len(sys.argv) > 6 else 0.75   # crown opacity (Giovanni 14 Dec: 75%, overlaps show)
# hand-drawn crown symbols, one shape per species (cut from Giovanni's sheet, 14 Dec); "-" = flat circles
SYM = sys.argv[4] if len(sys.argv) > 4 else "thesis/layout/cover_symbols"
SYM = None if SYM == "-" else SYM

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
spp = list(k["species"]) + [pal[i]["species"] for i in lay]
dia = list(k["crown_diam_m"]) + [pal[i]["crown_diam_m"] for i in lay]
if not SYM:
    a.add_collection(PatchCollection(circ, facecolors=cols, edgecolors="none", alpha=0.95))
cx, cy = (min(px) + max(px)) / 2 + 40, (min(py) + max(py)) / 2 - 40
span = float(sys.argv[5]) if len(sys.argv) > 5 else 760  # m across the page
a.set_xlim(cx - span / 2, cx + span / 2), a.set_ylim(cy - span / 2 * H / W, cy + span / 2 * H / W)
a.set_aspect("equal"), a.set_axis_off()
# text bands (Giovanni 14 Dec): sharp edge, the map blurred under them (frosted glass), then the ground colour at ALPHA
fig.patch.set_facecolor(INK)
fig.canvas.draw()
img = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())
plt.close(fig)
if SYM:   # each crown drawn with its species' symbol, tinted with the species colour, white veins kept light
    import glob
    syms = []
    for f in sorted(glob.glob(SYM + "/sym_*.png")):   # -> channels: white-vein weight, texture, alpha
        q = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) / 255
        m, lum = q[..., 3] > 0.5, q[..., :3].mean(2)
        body = np.median(lum[m])
        syms.append(np.dstack([np.clip((lum - body) / (0.97 - body), 0, 1) * m, (lum - body) * m, q[..., 3]]))
    names = sorted(set(spp))
    pick = {n: syms[(i * 7) % len(syms)] for i, n in enumerate(names)}
    base = np.asarray(img).astype(np.float32) / 255
    (x0_, x1_), (y0_, y1_) = a.get_xlim(), a.get_ylim()
    sx = base.shape[1] / (x1_ - x0_)
    light = np.array([0xF2, 0xF0, 0xEA]) / 255
    for x, y, d, c, n in sorted(zip(TX := list(kx) + list(px), list(ky) + list(py), dia, cols, spp), key=lambda t: -t[2]):
        sz = max(int(round(d * sx)), 3)
        sm = np.asarray(Image.fromarray((pick[n] * 255).clip(0, 255).astype(np.uint8)).resize((sz, sz), Image.LANCZOS)).astype(np.float32) / 255
        rgb = np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) / 255
        tex = np.clip(rgb * (1 + 0.6 * sm[..., 1:2]), 0, 1)
        tint = tex * (1 - sm[..., :1] * 0.55) + light * sm[..., :1] * 0.55
        al = sm[..., 2:3] * TREE_A
        cx_, cy_ = int((x - x0_) * sx), int((y1_ - y) * sx)
        r0, c0 = cy_ - sz // 2, cx_ - sz // 2
        rs, cs = max(r0, 0), max(c0, 0)
        re, ce = min(r0 + sz, base.shape[0]), min(c0 + sz, base.shape[1])
        if re <= rs or ce <= cs:
            continue
        t, al = tint[rs - r0:re - r0, cs - c0:ce - c0], al[rs - r0:re - r0, cs - c0:ce - c0]
        base[rs:re, cs:ce] = base[rs:re, cs:ce] * (1 - al) + t * al
    img = Image.fromarray((base * 255).astype(np.uint8))
h = img.height
for y0, y1_ in ((0, round(h * TOP)), (h - round(h * BOT), h)):          # pixel rows, top band then bottom band
    band = img.crop((0, y0, img.width, y1_)).filter(ImageFilter.GaussianBlur(BLUR * 300 / 72))
    ink = Image.new("RGB", band.size, INK)
    img.paste(Image.blend(band, ink, ALPHA), (0, y0))
img.save(OUT, dpi=(300, 300))
