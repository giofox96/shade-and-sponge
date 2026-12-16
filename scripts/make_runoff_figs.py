"""Two runoff explainers drawn flat, in the style of the street-rules figure (make_rules_fig.py; Giovanni 14 Dec):
thesis/fig/ch5_hill.png (why position matters: a tree upstream of a flood hotspot vs one downstream) and
thesis/fig/ch5_bucket.png (the canopy as a bucket, worked example). Celtis australis drawn at its median LiDAR crown
(web/public/data/porta-barcelona/meta.json): Ø 8.1 m, LAI 3.5. Storm: PDISBA 2-year, 1 h, 31.9 mm. Interception
s x LAI with s = 1.75 mm (scripts/calibrate_interception.py). Run from the repo root: python scripts/make_runoff_figs.py"""
import glob, json, math, pathlib, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import Circle, Ellipse, Rectangle, FancyBboxPatch, Polygon, Wedge
from matplotlib.colors import to_rgb

ROOT = pathlib.Path(__file__).resolve().parents[1]
for f in glob.glob(str(ROOT / "thesis_layout/Document Fonts/IBMPlexSans-*.ttf")) + glob.glob("/root/.fonts/IBMPlexSans-*.ttf"):
    font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = ["IBM Plex Sans", "DejaVu Sans"]
BG, INK, MUTED, GROUND = "#F2F0EA", "#2A2622", "#665E4F", "#B9B3A6"
GREEN, BLUE, CARD_G, CARD_W = "#3F663E", "#283F66", "#E0E2D9", "#E4DED6"
OCHRE = "#8C6A24"
WATER = "#7F8EA6"                                   # BLUE #283F66 at ~60% on the background, like the rust rule
OUT = ROOT / "thesis/fig"


def mix(c, k):
    """Colour c at strength k over the background."""
    return tuple((1 - k) * b + k * f for f, b in zip(to_rgb(c), to_rgb(BG)))


P = {p["species"]: p for p in json.load(open(ROOT / "web/public/data/porta-barcelona/meta.json"))["palette"]}["Celtis australis"]
D, H, CB, LAI = P["crown_diam_m"], P["height_m"], P["crown_base_m"], P["lai"]
STORM, S = 31.9, 1.75                               # mm in 1 h (PDISBA T = 2 yr); mm per unit LAI


def tree(a, x, y, k=1.0):
    a.add_patch(Rectangle((x - 0.12 * k, y), 0.24 * k, CB * k, color=MUTED, lw=0, zorder=3))
    a.add_patch(Ellipse((x, y + (H + CB) / 2 * k), D * k, (H - CB) * k, color=P["color"], alpha=0.85, lw=0, zorder=3))


def rain(a, x0, x1, y0, y1, n, seed, floor=None, crowns=()):
    r = np.random.default_rng(seed)
    for x, y in zip(r.uniform(x0, x1, n), r.uniform(y0, y1, n)):
        if floor is not None and y < floor(x) + 1.2:
            continue
        if any(abs(x - cx) < hw and y < top for cx, hw, top in crowns):   # under a crown: drawn by the crown
            continue
        a.plot([x, x - 0.12], [y, y - 0.55], color=MUTED, lw=0.8, alpha=0.55, zorder=2)


def card(a, x, y, w, h, fill, head, headc, sub):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.35", color=fill, lw=0))
    a.text(x + 0.45, y + h - 0.45, head, fontsize=17, weight="bold", color=headc, va="top")
    a.text(x + 0.45, y + 0.4, sub, fontsize=10.5, color=MUTED, va="bottom")


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, facecolor=BG, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


# 1. Why position matters: the street slopes down to a flood hotspot (a low point); one tree above it, one below it.
fig, a = plt.subplots(figsize=(14, 6), facecolor=BG)
xs = np.linspace(0, 40, 400)
z = 7 - 0.2 * xs - 2.2 * np.exp(-((xs - 24) / 2.4) ** 2)          # schematic street profile, not to scale
a.add_patch(Polygon(np.c_[np.r_[xs, 40, 0], np.r_[z, -1.5, -1.5]], color=GROUND, lw=0, zorder=1))
lvl = z[(xs > 24) & (xs < 30)].max() - 0.05                       # up to the downstream lip
xp = np.linspace(20, 27.5, 2000); zp = 7 - 0.2 * xp - 2.2 * np.exp(-((xp - 24) / 2.4) ** 2)
a.fill_between(xp, zp, lvl, where=zp < lvl, interpolate=True, color=WATER, lw=0, zorder=0.5)  # behind the ground: no corners
for x in (5.5, 34):
    tree(a, x, float(np.interp(x, xs, z)), 0.8)
top = lambda x: float(np.interp(x, xs, z)) + H * 0.8
rain(a, 0.5, 39.5, 0, 12.5, 300, 1, lambda x: float(np.interp(x, xs, z)),
     [(x, D * 0.8 / 2, top(x)) for x in (5.5, 34)])
for x0, x1 in ((8.5, 13), (14.5, 19.5)):                            # surface flow towards the hotspot
    y0, y1 = (float(np.interp(v, xs, z)) + 0.45 for v in (x0, x1))
    a.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=16), zorder=4)
x0, x1 = 36, 39.5
a.annotate("", (x1, float(np.interp(x1, xs, z)) + 0.45), (x0, float(np.interp(x0, xs, z)) + 0.45),
           arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.4, mutation_scale=14), zorder=4)
a.text(0.5, 19.4, "Upstream of the hotspot", fontsize=16, weight="bold", color=GREEN, va="top")
a.text(0.5, 18.2, "the rain it holds would have\nflowed into the hotspot: it counts", fontsize=12, color=INK, va="top")
a.text(19.5, 6.2, "Flood hotspot", fontsize=16, weight="bold", color=BLUE, va="top")
a.text(19.5, 5.0, "collects the water from upslope", fontsize=12, color=INK, va="top")
a.text(29.5, 19.4, "Downstream", fontsize=16, weight="bold", color=MUTED, va="top")
a.text(29.5, 18.2, "the same tree holds the same rain,\nbut it would never reach the hotspot", fontsize=12, color=INK, va="top")
a.set_xlim(0, 40); a.set_ylim(-1.5, 19.6); a.set_aspect("equal"); a.set_axis_off()
save(fig, "ch5_hill.png")

# 2. The canopy as a bucket: rain on the crown, what the leaves hold, what reaches the ground.
area = math.pi * D ** 2 / 4
fall, held = STORM * area, S * LAI * area
fig, a = plt.subplots(figsize=(14, 5.2), facecolor=BG)
a.add_patch(Rectangle((-7, -0.25), 14, 0.4, color=GROUND, lw=0))                  # sidewalk
a.add_patch(Rectangle((-0.75, -1.5), 1.5, 1.65, color=MUTED, alpha=0.35, lw=0))    # open soil of a 1.5 m tree pit (Plec 2024)
tree(a, 0, 0.15)
rain(a, -5, 5, 0.6, 13.5, 170, 2)
x, w = 9, 15
card(a, x, 9.8, w, 2.7, CARD_W, f"≈ {round(fall, -1):,.0f} L", BLUE, f"fall on a crown of Ø {D:.1f} m ({STORM} mm in 1 h, 2-year storm)")
card(a, x, 6.6, w, 2.7, CARD_G, f"≈ {round(held, -1):,.0f} L", GREEN, f"stay on the leaves: {S} mm × leaf area index {LAI:.1f} ≈ {S * LAI:.0f} mm")
card(a, x, 3.4, w, 2.7, CARD_W, f"≈ {round(fall - held, -1):,.0f} L", MUTED, "reach the ground")
a.add_patch(FancyBboxPatch((x, 0.9), w, 1.7, boxstyle="round,pad=0,rounding_size=0.9", color=INK, lw=0))
a.text(x + w / 2, 1.75, "1 mm of rain on 1 m² = 1 litre", fontsize=12.5, weight="bold", color=BG, ha="center", va="center")
a.set_xlim(-7, x + w + 0.2); a.set_ylim(-1.8, 13.2); a.set_aspect("equal"); a.set_axis_off()
save(fig, "ch5_bucket.png")
print(round(fall), round(held))

# 3. The 15 weight sets on the simplex (summer shade, winter sun, runoff), steps of 0.25; balanced set highlighted.
fig, a = plt.subplots(figsize=(8, 7.2), facecolor=BG)
V = {"s": (0.5, math.sqrt(3) / 2), "w": (0.0, 0.0), "r": (1.0, 0.0)}           # corners
a.add_patch(Polygon([V["s"], V["w"], V["r"]], closed=True, fc="#F2F0EA", ec=MUTED, lw=1.6))
for i in range(5):
    for j in range(5 - i):
        s, w = i / 4, j / 4
        r = 1 - s - w
        x = s * V["s"][0] + w * V["w"][0] + r * V["r"][0]
        y = s * V["s"][1]
        bal = (s, w) == (0.5, 0.25)
        # dot, and around it a ring of three sectors holding the weights (Giovanni 16 Dec): summer shade on top,
        # winter sun lower left, runoff lower right; each sector is tinted by its weight
        r0, r1 = (0.034, 0.088) if bal else (0.028, 0.078)
        for wt, c, th in ((s, OCHRE, 90), (w, MUTED, 210), (r, BLUE, 330)):
            a.add_patch(Wedge((x, y), r1, th - 60, th + 60, width=r1 - r0, fc=mix(c, 0.12 + 0.55 * wt),
                              ec=INK if bal else BG, lw=1.6 if bal else 1.2, zorder=3))
            tx, ty = x + 0.5 * (r0 + r1) * math.cos(math.radians(th)), y + 0.5 * (r0 + r1) * math.sin(math.radians(th))
            a.text(tx, ty, f"{wt:g}", ha="center", va="center", fontsize=8 if bal else 7.2, zorder=4,
                   color=BG if wt == 1 else INK, weight="bold" if bal else "normal")
        a.add_patch(Circle((x, y), r0, fc=BG, ec="none", zorder=3.5))                # hides the triangle edge
        a.add_patch(Circle((x, y), r0 - 0.006, fc=BLUE if bal else WATER, ec="none", zorder=4))
a.text(0.5, 0.97, "summer shade", ha="center", va="bottom", fontsize=15, color=MUTED)
a.text(-0.02, -0.1, "winter sun", ha="left", va="top", fontsize=15, color=MUTED)
a.text(1.02, -0.1, "runoff", ha="right", va="top", fontsize=15, color=MUTED)
a.set_xlim(-0.1, 1.1); a.set_ylim(-0.16, 1.04); a.set_aspect("equal"); a.set_axis_off()
save(fig, "ch5_weight_triangle.png")
