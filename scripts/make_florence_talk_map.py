"""Florence transfer map in the Mataró style, for the talk (Giovanni 8 Dec): one colour for the replaced planes (no species
legend), each 200 m test site outlined, and a label box per site "F<n>, method % vs city practice %" with a leader line.
Starts from slides/final/fig/florence_sites_map.png (species dots, F labels), which has no source script: the F labels are
erased and every species dot is recoloured to one green, then roads go underneath as in make_keymaps.py.
Georeference (make_keymaps.py): 0.79 m per pixel, top-left 678855.9, 4852975.5 (EPSG:32632). Sites = the 200 m squares of
florence_transfer_test.py (multiples of 200 m in EPSG:7791, within 1 m of EPSG:32632 here); CELL below.
Numbers: databases/florence/transfer_test.csv, summer_pct_method_div (method, diversity floor 9.4) vs summer_pct_S1b.
Output: slides/final/fig/florence_sites_map_talk.png. Run from the repo root: python scripts/make_florence_talk_map.py"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "slides/final/fig"
X0, Y0, RES = 678855.9, 4852975.5, 0.79
BG = np.array([242, 240, 234], float)
TREE = np.array([63, 102, 62], float)
SPECIES = ["#3F663E", "#283F66", "#663825", "#8C6A24", "#9DB596", "#A8A293"]   # colours of florence_sites_map.png
TILE = 200.0
ROAD_W = {"motorway": 2.2, "trunk": 2.2, "primary": 2.0, "secondary": 1.7, "tertiary": 1.4, "residential": 1.0,
          "unclassified": 1.0, "living_street": 0.9, "pedestrian": 0.8}   # as make_keymaps.py
ROAD = "#D2CCBF"
CELL = {"F1": (679200, 4852400), "F2": (679400, 4852200), "F3": (679400, 4851800), "F4": (679600, 4852000),
        "F5": (679400, 4851600), "F6": (679400, 4852000), "F7": (679200, 4852800), "F8": (679200, 4852200),
        "F9": (679600, 4851600), "F10": (679600, 4851800)}   # lower-left corners: the dot count per 200 m cell equals each site's n
BOX = {"F7": (679010, 4852880), "F1": (679010, 4852560), "F8": (679010, 4852300), "F6": (679010, 4852060),
       "F3": (679010, 4851840), "F5": (679010, 4851650), "F2": (679860, 4852330), "F4": (680010, 4852130),
       "F10": (680010, 4851900), "F9": (680010, 4851660)}    # label box centres in the margins, off the trees


def hexrgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def clean(im):
    """Erase the F labels and the scale bar (dark neutral) and recolour every species dot to one green, keeping its anti-aliasing."""
    a = im.astype(float)
    lum, chroma = a.mean(2), a.max(2) - a.min(2)
    text = (chroma < 22) & (lum < 150)
    zone = ndi.binary_dilation(text, iterations=4)
    a[zone & (chroma < 26) & (lum < 236)] = BG
    best_t, best_r = np.zeros(lum.shape), np.full(lum.shape, 1e9)
    for c in map(hexrgb, SPECIES):
        d = c - BG
        t = ((a - BG) @ d) / (d @ d)
        r = np.linalg.norm(a - BG - t[..., None] * d, axis=2)
        better = r < best_r
        best_t[better], best_r[better] = t[better], r[better]
    core = (best_r < 10) & (best_t > 0.85)
    lab, n = ndi.label(core)
    size = ndi.sum(core, lab, range(1, n + 1))
    core = np.isin(lab, np.flatnonzero(size >= 40) + 1)             # dots, not the small grey background trees or buildings
    ring = ndi.binary_dilation(core, iterations=3) & (best_r < 25) & (best_t > 0.05)
    t = np.clip(best_t[ring], 0, 1)[:, None]
    a[ring] = BG * (1 - t) + TREE * t
    return a.clip(0, 255).astype(np.uint8)


def main():
    import geopandas as gpd
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from matplotlib import font_manager
    for f in Path("/mnt/project-files/thesis_layout/Document Fonts").glob("IBMPlexSans-*.ttf"):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams["font.family"] = ["IBM Plex Sans", "DejaVu Sans"]
    im = clean(np.array(Image.open(FIG / "florence_sites_map.png").convert("RGB")))
    rgba = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    rgba[np.abs(im.astype(int) - BG.astype(int)).sum(2) < 6, 3] = 0
    h, w = im.shape[:2]
    ext = (X0, X0 + w * RES, Y0 - h * RES, Y0)
    fig = plt.figure(figsize=(w / 200, h / 200), dpi=200, facecolor="#F2F0EA")
    a = fig.add_axes([0, 0, 1, 1]); a.set_axis_off(); a.set_facecolor("#F2F0EA")
    r = gpd.read_parquet(ROOT / "databases/florence/raw/overture_roads_20261118.parquet").to_crs(32632)
    for c, lw in ROAD_W.items():
        r[r["class"] == c].plot(ax=a, color=ROAD, linewidth=lw, capstyle="round")
    a.imshow(rgba, extent=ext, zorder=3, interpolation="nearest")
    d = pd.read_csv(ROOT / "databases/florence/transfer_test.csv")
    for _, s in d.iterrows():
        sx, sy = CELL[s.site]
        a.add_patch(Rectangle((sx, sy), TILE, TILE, fill=False, ec="#3F663E", lw=1.1, ls=(0, (4, 2)), zorder=4))
        bx, by = BOX[s.site]
        left = bx < sx
        anchor = (sx if left else sx + TILE, min(max(by, sy + 25), sy + TILE - 25))
        a.annotate(f"{s.site}\n{s.summer_pct_method_div:.0f}% vs {s.summer_pct_S1b:.0f}%", anchor, xytext=(bx, by), textcoords="data",
                   fontsize=17, ha="center", va="center", color="#2A2622", weight="semibold", zorder=5,
                   arrowprops=dict(arrowstyle="-", color="#3F663E", lw=1.0, shrinkA=0, shrinkB=0),
                   bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#3F663E", lw=1.0))
    sx, sy = 679900, 4852900                                      # 200 m scale bar, top right (the old one sat under F9)
    a.plot([sx, sx + 200], [sy, sy], color="#2A2622", linewidth=3, solid_capstyle="butt", zorder=4)
    for xx in (sx, sx + 200):
        a.plot([xx, xx], [sy - 6, sy + 6], color="#2A2622", linewidth=1.5, zorder=4)
    a.text(sx + 100, sy + 14, "200 m", ha="center", va="bottom", fontsize=14, color="#2A2622", zorder=4)
    a.set_xlim(ext[0], ext[1]); a.set_ylim(ext[2], ext[3])
    fig.savefig(FIG / "florence_sites_map_talk.png", dpi=200, facecolor="#F2F0EA")
    plt.close(fig)
    print("wrote slides/final/fig/florence_sites_map_talk.png")


if __name__ == "__main__":
    main()
