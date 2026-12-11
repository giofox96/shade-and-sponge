"""Key maps for the Florence transfer slide (Giovanni, 30 Nov): where Florence sits against Barcelona, and where
Firenze Nova sits in Florence. Outputs slides/final/fig/keymap_bcn_fi.png and keymap_firenze_nova.png.
Inputs (clipped copies in databases/context/): Natural Earth 1:10m land and 1:50m countries (public domain);
Comune di Firenze boundary from openpolis/geojson-italy (ISTAT boundaries); databases/florence/area_lidar_firenze_nova.geojson.
Run from the repo root: python scripts/make_keymaps.py"""
from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

INK, MUTED, HEAT, LAND = "#2A2622", "#665E4F", "#663825", "#E2DED5"
for f in Path("/mnt/project-files/thesis_layout/Document Fonts").glob("IBMPlexSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": 11, "text.color": INK})
C, OUT = Path("databases/context"), Path("slides/final/fig")


def frame(a):
    a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("white")
    for sp in a.spines.values():                      # no frame (Giovanni 1 Dec, as the Porta locator)
        sp.set_visible(False)


# 1. Barcelona and Florence (EPSG:3035, Europe equal-area)
land = gpd.read_file(C / "ne10m_land_wmed.geojson").to_crs(3035)
ctry = gpd.read_file(C / "ne50m_countries_wmed.geojson").to_crs(3035)
pts = gpd.GeoDataFrame({"n": ["Barcelona", "Florence"]}, geometry=gpd.points_from_xy([2.17, 11.25], [41.39, 43.77]),
                       crs=4326).to_crs(3035)
fig, a = plt.subplots(figsize=(3.2, 2.4))
land.plot(ax=a, color=LAND, linewidth=0)
ctry.boundary.plot(ax=a, color="white", linewidth=0.5)
(xb, yb), (xf, yf) = [(p.x, p.y) for p in pts.geometry]
a.plot([xb, xf], [yb, yf], color=MUTED, linewidth=0.8, linestyle=(0, (3, 2)))
a.scatter([xb], [yb], s=40, color=INK, zorder=3)
a.scatter([xf], [yf], s=40, color=HEAT, zorder=3)
a.annotate("Barcelona", (xb, yb), xytext=(4, -7), textcoords="offset points", ha="left", va="top", fontsize=14)
a.annotate("Florence", (xf, yf), xytext=(-7, 4), textcoords="offset points", ha="right", va="bottom", fontsize=14,
           color=HEAT, fontweight="bold")
a.set_xlim(xb - 280e3, xf + 300e3); a.set_ylim(yb - 330e3, yf + 260e3)
a.set_aspect("equal"); frame(a)
fig.savefig(OUT / "keymap_bcn_fi.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

# 1b. Barcelona (Porta) and Mataró with the distance (Giovanni 10 Dec), drawn like the Novoli key map: page background,
#     land in light grey, Mataró in rust, very thin light-grey frame
pm = gpd.GeoDataFrame(geometry=gpd.points_from_xy([2.178, 2.444], [41.437, 41.540]), crs=4326).to_crs(3035)
(xb, yb), (xm, ym) = [(p.x, p.y) for p in pm.geometry]
fig, a = plt.subplots(figsize=(2.6, 2.0), facecolor="#F2F0EA")
land.plot(ax=a, color="#D6D1C6", linewidth=0)
a.plot([xb, xm], [yb, ym], color=MUTED, linewidth=0.8, linestyle=(0, (3, 2)))
a.scatter([xb], [yb], s=30, color=INK, zorder=3)
a.scatter([xm], [ym], s=30, color=HEAT, zorder=3)
a.annotate("Barcelona", (xb, yb), xytext=(-2, -9), textcoords="offset points", ha="right", va="top", fontsize=12)
a.annotate("Mataró", (xm, ym), xytext=(-7, 5), textcoords="offset points", ha="right", va="bottom", fontsize=12,
           color=HEAT, fontweight="bold")
a.annotate("25 km", ((xb + xm) / 2, (yb + ym) / 2), xytext=(8, -5), textcoords="offset points", ha="left", va="top",
           fontsize=10, color=MUTED)
a.set_xlim(xb - 45e3, xm + 30e3); a.set_ylim(yb - 25e3, ym + 22e3)
a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("#F2F0EA")
for sp in a.spines.values():
    sp.set_color("#CFC9BC"); sp.set_linewidth(0.3)
fig.savefig(OUT / "keymap_bcn_mataro.png", dpi=300, bbox_inches="tight", pad_inches=0.01, facecolor="#F2F0EA")
plt.close(fig)

# 2. Novoli in Florence (EPSG:7791, as the Florence LiDAR): same criterion as the Porta locator on the context slide
#    (Giovanni 9 Dec): municipality only, no streets, the area in rust, page background, very thin light-grey frame, no label
com = gpd.read_file(C / "firenze_comune.geojson").to_crs(7791)
area = gpd.read_file("databases/florence/area_lidar_firenze_nova.geojson").to_crs(7791)
fig, a = plt.subplots(figsize=(2.4, 2.4), facecolor="#F2F0EA")
com.plot(ax=a, color="#D6D1C6", edgecolor="white", linewidth=0.4)
area.plot(ax=a, color=HEAT)
x0, y0, x1, y1 = com.total_bounds
a.set_xlim(x0 - 0.06 * (x1 - x0), x1 + 0.06 * (x1 - x0)); a.set_ylim(y0 - 0.06 * (y1 - y0), y1 + 0.06 * (y1 - y0))
a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("#F2F0EA")
for sp in a.spines.values():
    sp.set_color("#CFC9BC"); sp.set_linewidth(0.3)
fig.savefig(OUT / "keymap_firenze_nova.png", dpi=300, bbox_inches="tight", pad_inches=0.01, facecolor="#F2F0EA")
plt.close(fig)


def even_margin(png, pad=14):
    """Crop to the drawn content and add the same thin white margin on all four sides (Giovanni 1 Dec)."""
    im = Image.open(png).convert("RGB")
    box_ = Image.eval(im.convert("L"), lambda v: 255 if v < 250 else 0).getbbox()
    im = im.crop(box_)
    out = Image.new("RGB", (im.width + 2 * pad, im.height + 2 * pad), "white")
    out.paste(im, (pad, pad))
    out.save(png)


for n in ("keymap_bcn_fi",):
    even_margin(OUT / f"{n}.png")
print("wrote keymaps")

# 3. Florence sites map with a street layer (Giovanni 1 Dec). The map PNG (florence_sites_map.png) has no script in the repo, so it
# was georeferenced by cross-correlating its building pixels with Overture buildings (release 2026-11-18): best fit 0.79 m per
# pixel, top-left corner 678856, 4852976 (EPSG:32632). Roads (Overture transportation, ODbL; local extract in
# databases/florence/raw/, gitignored) are drawn first and the map is laid on top with its background made transparent,
# so streets show only in the gaps, under buildings and trees.
import numpy as np                                    # noqa: E402

ROAD_W = {"motorway": 2.2, "trunk": 2.2, "primary": 2.0, "secondary": 1.7, "tertiary": 1.4, "residential": 1.0,
          "unclassified": 1.0, "living_street": 0.9, "pedestrian": 0.8}
ROAD = "#D2CCBF"


def roads_under(png, out, roads, crs, x0, y0, res, bg=(242, 240, 234)):
    im = np.array(Image.open(png).convert("RGBA"))
    im[(np.abs(im[..., :3].astype(int) - bg).sum(2) < 6), 3] = 0
    h, w = im.shape[:2]
    ext = (x0, x0 + w * res, y0 - h * res, y0)
    r = gpd.read_parquet(roads).to_crs(crs)
    r = r[r["class"].isin(ROAD_W)]
    fig = plt.figure(figsize=(w / 200, h / 200), dpi=200, facecolor="#F2F0EA")
    a = fig.add_axes([0, 0, 1, 1]); a.set_axis_off(); a.set_facecolor("#F2F0EA")
    for c, lw in ROAD_W.items():
        r[r["class"] == c].plot(ax=a, color=ROAD, linewidth=lw, capstyle="round")
    a.imshow(im, extent=ext, zorder=3, interpolation="nearest")
    sx, sy = ext[1] - 60 * res - 200, ext[2] + 45 * res       # 200 m scale bar, bottom right (clear of the trees)
    a.plot([sx, sx + 200], [sy, sy], color=INK, linewidth=3, solid_capstyle="butt", zorder=4)
    for xx in (sx, sx + 200):
        a.plot([xx, xx], [sy - 6, sy + 6], color=INK, linewidth=1.5, zorder=4)
    a.text(sx + 100, sy + 14, "200 m", ha="center", va="bottom", fontsize=14, color=INK, zorder=4)
    a.set_xlim(ext[0], ext[1]); a.set_ylim(ext[2], ext[3])
    fig.savefig(out, dpi=200, facecolor="#F2F0EA")
    plt.close(fig)


roads_under(OUT / "florence_sites_map.png", OUT / "florence_sites_map_roads.png",
            "databases/florence/raw/overture_roads_20261118.parquet", 32632, 678855.9, 4852975.5, 0.79)
print("wrote florence_sites_map_roads")


# 4. Av. Rio de Janeiro in Porta (Giovanni 11 Dec): same graphics as the other Porta key maps (Porta in light grey, the area
#    in rust, page background, very thin light-grey frame, no label). Area = the computed Infrared area of back-test group 6128.
if __name__ == "__main__":
    import json
    from shapely.geometry import box
    porta = gpd.read_file("web/public/data/barris.geojson").to_crs(25831).query("name == 'Porta'")
    b = json.load(open("databases/barcelona/infrared_backtest/6128_city.json"))["bounds_25831"]
    fig, a = plt.subplots(figsize=(2.4, 2.4), facecolor="#F2F0EA")
    porta.plot(ax=a, color="#D6D1C6", edgecolor="white", linewidth=0.4)
    gpd.GeoSeries([box(*b)], crs=25831).plot(ax=a, color=HEAT)
    x0, y0, x1, y1 = porta.total_bounds
    a.set_xlim(x0 - 0.06 * (x1 - x0), x1 + 0.06 * (x1 - x0)); a.set_ylim(y0 - 0.06 * (y1 - y0), y1 + 0.06 * (y1 - y0))
    a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("#F2F0EA")
    for sp in a.spines.values():
        sp.set_color("#CFC9BC"); sp.set_linewidth(0.3)
    fig.savefig(OUT / "keymap_porta_rio.png", dpi=300, bbox_inches="tight", pad_inches=0.01, facecolor="#F2F0EA")
    plt.close(fig)
