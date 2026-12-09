"""Tree-pit (escocell) parameters of the Parcs i Jardins Plec 2024 (§5.3.9, p. 116, Figura 58), redrawn to scale.
Writes thesis/fig/ch3_tree_pit.png. Run from the repo root."""
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

GREEN, INK, CREAM = "#3F663E", "#2A2622", "#F2F0EA"
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": 8.5})

PITS = [  # (width, length) in m, label, note
    (1.0, 1.0, "Minimum", "1 × 1 m"),
    (1.5, 1.5, "Optimal", "1.5 × 1.5 m"),
    (0.8, 2.4, "Longest shape", "ratio 3 : 1\n(e.g. 0.8 × 2.4 m)"),
]
fig, ax = plt.subplots(figsize=(6.6, 2.6), dpi=300)
x0, gap, MID = 0.0, 1.0, 0.75  # rectangles share one middle line (y = MID)
for w, l, title, note in PITS:
    ax.add_patch(Rectangle((x0, MID - w / 2), l, w, fc=CREAM, ec=GREEN, lw=1.4))
    ax.add_patch(Circle((x0 + l / 2, MID), 0.12, fc="none", ec=INK, lw=1))  # trunk
    ax.text(x0 + l / 2, 1.85, title, ha="center", fontweight="semibold", color=INK)
    ax.text(x0 + l / 2, -0.2, note, ha="center", va="top", color=INK)
    x0 += l + gap
ax.text(x0 - gap + 0.3, MID, "Open soil at least 1 m²\nsides at least 0.8 m\nabove 4 m²: a planting bed",
        va="center", fontsize=7.5, color=INK)
ax.set_xlim(-0.2, x0 + 1.4), ax.set_ylim(-0.9, 2.1), ax.set_aspect("equal"), ax.axis("off")
fig.tight_layout(), fig.savefig("thesis/fig/ch3_tree_pit.png", facecolor="white"), plt.close(fig)
