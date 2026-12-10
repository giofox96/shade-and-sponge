"""Standing pedestrian, front view, 1.7 m, drawn like a road-sign pictogram (Giovanni 9 Dec). Used by the street-rules
figure and the species elevations, so the person is the same everywhere."""
from matplotlib.patches import Circle, FancyBboxPatch


def person(a, x, y0, color="#2A2622", zorder=3):
    rr = lambda x0, y, w, h, r: a.add_patch(FancyBboxPatch((x0, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                                           color=color, lw=0, zorder=zorder))
    a.add_patch(Circle((x, y0 + 1.57), 0.13, color=color, lw=0, zorder=zorder))        # head
    rr(x - 0.2, y0 + 0.82, 0.4, 0.6, 0.08)                                              # torso
    for dx in (-0.29, 0.19):
        rr(x + dx, y0 + 0.78, 0.1, 0.6, 0.05)                                           # arms
    for dx in (-0.18, 0.02):
        rr(x + dx, y0, 0.16, 0.9, 0.06)                                                 # legs
