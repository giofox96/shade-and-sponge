"""Thesis fig 6.4 (routing vs RESCCUE) in the project palette (Giovanni 16 Dec). The RESCCUE depth rasters it was drawn
from (scripts/compare_resccue_runoff.py) are raw data on the OMEN, so the existing figure is recoloured pixel by pixel:
each flat matplotlib colour, and its anti-aliased blends with white, maps to the same blend of a palette colour.
No data value changes. Run from the repo root: python scripts/recolour_resccue_fig.py"""
import subprocess
from PIL import Image
import numpy as np

SRC = "thesis/fig/ch6_routing_vs_resccue.png"
MAP = {(140, 191, 242): "#8FA3C2", (242, 140, 89): "#C9A15A", (89, 51, 140): "#663825",   # wet only, routing only, both
       (216, 216, 216): "#E2DED5",                                                          # roofs
       (31, 119, 180): "#283F66", (255, 127, 14): "#8C6A24", (44, 160, 44): "#3F663E", (214, 39, 40): "#663825"}  # T10/T100
orig = subprocess.run(["git", "show", "HEAD:" + SRC], capture_output=True, check=True).stdout  # always from the committed original
im = np.asarray(Image.open(__import__("io").BytesIO(orig)).convert("RGB")).astype(float)
W = np.full(3, 255.0)
best, out = np.full(im.shape[:2], 1e9), im.copy()
for s, t in MAP.items():
    S = np.array(s, float); T = np.array([int(t[i:i + 2], 16) for i in (1, 3, 5)], float)
    d = S - W
    k = np.clip(((im - W) @ d) / (d @ d), 0, 1)                    # position on the white-to-colour line
    res = np.linalg.norm(im - (W + k[..., None] * d), axis=2)
    ok = (res < (14 if s[0] in (140, 242, 89, 216) else 45)) & (k > 0.08) & (res < best)
    out[ok] = (W + k[..., None] * (T - W))[ok]
    best[ok] = res[ok]
Image.fromarray(out.round().astype(np.uint8)).save(SRC)
print("recoloured", SRC)
