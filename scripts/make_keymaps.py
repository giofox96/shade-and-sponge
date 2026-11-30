"""Key maps for the Florence transfer slide (Giovanni, 30 Nov): where Florence sits against Barcelona, and where
Firenze Nova sits in Florence. Outputs slides/final/fig/keymap_bcn_fi.png and keymap_firenze_nova.png.
Inputs (clipped copies in databases/context/): Natural Earth 1:10m land and 1:50m countries (public domain);
Comune di Firenze boundary from openpolis/geojson-italy (ISTAT boundaries); databases/florence/area_lidar_firenze_nova.geojson.
Run from the repo root: python scripts/make_keymaps.py"""
from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib import font_manager

INK, MUTED, HEAT, LAND = "#2A2622", "#665E4F", "#663825", "#E2DED5"
for f in Path("/mnt/project-files/thesis_layout/Document Fonts").glob("IBMPlexSans-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": 11, "text.color": INK})
C, OUT = Path("databases/context"), Path("slides/final/fig")


def frame(a):
    a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel(""); a.set_facecolor("white")
    for sp in a.spines.values():
        sp.set_color("#CFC9BC"); sp.set_linewidth(0.8)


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
a.annotate("Florence", (xf, yf), xytext=(6, 4), textcoords="offset points", ha="left", va="bottom", fontsize=14,
           color=HEAT, fontweight="bold")
a.set_xlim(xb - 280e3, xf + 300e3); a.set_ylim(yb - 330e3, yf + 260e3)
a.set_aspect("equal"); frame(a)
fig.savefig(OUT / "keymap_bcn_fi.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

# 2. Firenze Nova in Florence (EPSG:7791, as the Florence LiDAR)
com = gpd.read_file(C / "firenze_comune.geojson").to_crs(7791)
area = gpd.read_file("databases/florence/area_lidar_firenze_nova.geojson").to_crs(7791)
fig, a = plt.subplots(figsize=(3.2, 2.4))
com.plot(ax=a, color=LAND, edgecolor="#CFC9BC", linewidth=0.6)
area.plot(ax=a, color=HEAT)
duomo = gpd.GeoSeries(gpd.points_from_xy([11.2560], [43.7731]), crs=4326).to_crs(7791).iloc[0]
a.scatter([duomo.x], [duomo.y], s=14, color=INK, zorder=3)
a.annotate("centre", (duomo.x, duomo.y), xytext=(5, -3), textcoords="offset points", va="top", fontsize=11, color=MUTED)
c = area.geometry.iloc[0].centroid
a.annotate("Firenze Nova", (c.x, c.y), xytext=(0, 9), textcoords="offset points", ha="center", va="bottom",
           fontsize=14, color=HEAT, fontweight="bold")
x0, y0, x1, y1 = com.total_bounds
a.set_xlim(x0 - 500, x1 + 500); a.set_ylim(y0 - 500, y1 + 500)
a.text(0.03, 0.04, "Florence", transform=a.transAxes, fontsize=12, color=MUTED)
a.set_aspect("equal"); frame(a)
fig.savefig(OUT / "keymap_firenze_nova.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("wrote keymaps")
