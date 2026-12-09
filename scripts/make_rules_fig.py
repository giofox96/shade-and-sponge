"""Street-tree rules, three sidewalk types (Giovanni 9 Dec, after Plec 2024 Figura 50 "Tipus de carrer i arbrat viari"):
side section (car, tree, person, facade) and plan of two crowns at the spacing, one scale for all three panels.
Distances from Parcs i Jardins, Plec d'espais verds (rev. 2024), §5.3.6, Fig. 50: trunk to kerb 0.9 / 1 / 1.1 m, clear
sidewalk 1.6-2.6 / 2.6-5 / min 4.9 m, sidewalk 2.5-3.5 / 3.5-6 / > 6 m, spacing 7 / 9 / 13 m. The figure prints "< 6 m"
for the wide street; the text and the 2011 guide classes give > 6 m. Species from our palette (median LiDAR crowns,
web/public/data/porta-barcelona/meta.json), one per size class. Output slides/final/fig/rules_streets.png.
Run from the repo root: python scripts/make_rules_fig.py"""
import glob, json, pathlib, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, Ellipse, Rectangle, FancyBboxPatch

ROOT = pathlib.Path(__file__).resolve().parents[1]
for f in glob.glob(str(ROOT / "thesis_layout/Document Fonts/IBMPlexSans-*.ttf")):
    font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = ["IBM Plex Sans", "DejaVu Sans"]
BG, INK, MUTED, GROUND = "#F2F0EA", "#2A2622", "#665E4F", "#B9B3A6"
OUT = ROOT / "slides/final/fig"
P = {p["species"]: p for p in json.load(open(ROOT / "web/public/data/porta-barcelona/meta.json"))["palette"]}
PLAN, LEFT = 0.5, -10.5                                               # plan at half scale; panel left edge, m
# (title, species, sidewalk drawn m, kerb-trunk m, clear label, width label, spacing m)
TYPES = [("Narrow sidewalk", "Pyrus calleryana", 3.0, 0.9, "1.6–2.6 m", "2.5–3.5 m", 7, "small tree"),
         ("Medium sidewalk", "Melia azedarach", 4.5, 1.0, "2.6–5 m", "3.5–6 m", 9, "medium tree"),
         ("Wide sidewalk", "Celtis australis", 6.5, 1.1, "min 4.9 m", "> 6 m", 13, "large tree")]


def person(a, x, y0):
    """Standing pedestrian, front view, 1.7 m, drawn like a road-sign pictogram in the car's style (Giovanni 9 Dec)."""
    rr = lambda x0, y, w, h, r: a.add_patch(FancyBboxPatch((x0, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                                           color=INK, lw=0, zorder=3))
    a.add_patch(Circle((x, y0 + 1.57), 0.13, color=INK, lw=0, zorder=3))                # head
    rr(x - 0.2, y0 + 0.82, 0.4, 0.6, 0.08)                                              # torso
    for dx in (-0.29, 0.19):
        rr(x + dx, y0 + 0.78, 0.1, 0.6, 0.05)                                           # arms
    for dx in (-0.18, 0.02):
        rr(x + dx, y0, 0.16, 0.9, 0.06)                                                 # legs


def dim(a, x0, x1, y, lab, fs=10):
    a.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", color=MUTED, lw=0.7, shrinkA=0, shrinkB=0))
    a.text((x0 + x1) / 2, y - 0.35, lab, ha="center", va="top", fontsize=fs, color=INK)


fig, ax = plt.subplots(1, 3, figsize=(16, 5.4), facecolor=BG, gridspec_kw=dict(wspace=0.04))
for a, (title, sp, sw, kt, clear, width, spacing, size) in zip(ax, TYPES):
    p = P[sp]
    h, cb, d, c = p["height_m"], p["crown_base_m"], p["crown_diam_m"], p["color"]
    road = -3.2
    a.add_patch(Rectangle((road, -0.25), -road, 0.25, color=GROUND, lw=0))           # carriageway
    a.add_patch(Rectangle((0, -0.25), sw, 0.4, color=GROUND, lw=0))                  # sidewalk, 15 cm kerb
    a.plot([sw, sw], [0.15, 12.5], color=MUTED, lw=2.2, solid_capstyle="butt")       # facade
    # car, front view, 1.8 x 1.45 m
    a.add_patch(FancyBboxPatch((road + 0.5, 0.25), 1.8, 0.75, boxstyle="round,pad=0,rounding_size=0.2", color=INK, lw=0))
    a.add_patch(FancyBboxPatch((road + 0.8, 0.95), 1.2, 0.5, boxstyle="round,pad=0,rounding_size=0.15", color=INK, lw=0))
    a.add_patch(Rectangle((road + 0.95, 1.02), 0.9, 0.32, color=BG, lw=0))
    for wx in (road + 0.6, road + 1.95):
        a.add_patch(Rectangle((wx, 0.0), 0.25, 0.3, color=INK, lw=0))
    # tree: trunk and crown, median Barcelona LiDAR size
    a.add_patch(Rectangle((kt - 0.12, 0.15), 0.24, cb, color=MUTED, lw=0))
    cr = a.add_patch(Ellipse((kt, 0.15 + (h + cb) / 2), d, h - cb, color=c, alpha=0.85, lw=0))
    cr.set_clip_path(Rectangle((-50, -5), 50 + sw, 40, transform=a.transData))     # the facade stops the crown
    px = min(sw - 0.6, kt + max(d / 2, 1.5) + 0.4)
    person(a, px, 0.15)
    # plan at half scale: two crowns at the spacing, to the left of the road
    k = PLAN
    pxc = road - 2.5 - k * d / 2
    y1 = 1.0 + k * d / 2
    for yy in (y1, y1 + k * spacing):
        a.add_patch(Circle((pxc, yy), k * d / 2, color=c, alpha=0.85, lw=0))
        a.add_patch(Circle((pxc, yy), 0.12, color=MUTED, lw=0))
    xs = pxc + k * d / 2 + 0.5
    a.annotate("", (xs, y1), (xs, y1 + k * spacing), arrowprops=dict(arrowstyle="<->", color=MUTED, lw=0.7, shrinkA=0, shrinkB=0))
    a.text(pxc, y1 - k * d / 2 - 0.4, "plan, half scale", ha="center", va="top", fontsize=9, color=MUTED)
    a.text(xs + 0.3, y1 + k * spacing / 2, f"{spacing} m", va="center", fontsize=13, weight="bold", color=INK)
    # dimensions under the sidewalk
    dim(a, 0, kt, -0.6, f"{kt:g} m to the kerb")
    a.texts[-1].set_ha("left"); a.texts[-1].set_x(0)
    dim(a, kt, sw, -1.9, f"clear {clear}")
    a.texts[-1].set_ha("right"); a.texts[-1].set_x(sw)
    dim(a, 0, sw, -3.2, f"sidewalk {width}", 11)
    a.texts[-1].set_ha("right"); a.texts[-1].set_x(sw)
    a.text(LEFT, 17.5, title, fontsize=17, weight="bold", color=INK, va="top")
    a.text(LEFT, 16.0, f"{size}, every {spacing} m", fontsize=13, color=INK, va="top")
    lab = a.text(kt, 0.15 + h + 0.4, sp, ha="center", fontsize=10, style="italic", color=MUTED)
    a.set_xlim(LEFT, 7.2)
    a.set_ylim(-4.6, 18)
    a.set_aspect("equal")
    a.set_axis_off()
    fig.canvas.draw()                                                  # keep the name clear of the facade (Giovanni 9 Dec)
    bb = lab.get_window_extent().transformed(a.transData.inverted())
    if bb.x1 > sw - 0.3:
        lab.set_ha("right"); lab.set_x(sw - 0.3)
fig.savefig(OUT / "rules_streets.png", dpi=250, bbox_inches="tight", facecolor=BG)
print("wrote", OUT / "rules_streets.png")
