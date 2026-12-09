"""Thesis versions of three deck infographics (Giovanni 9 Dec: bring the final-deck images into the thesis, fact-checked):
gap (review counts of Chapter 4, softened wording), bucket (numbers recomputed from today's palette, Celtis australis)
and hill (Giovanni's illustration, without the October position-test numbers, which the thesis does not report).
Writes thesis/fig/ch4_gap.png, ch5_bucket.png, ch5_hill.png. Run from scripts/ (needs cairosvg, Node Playwright)."""
import base64
import json
import math
import shutil
import tempfile
from pathlib import Path

from PIL import Image

import make_rm_personal_figs as F
from make_rm_personal_figs import svg, page, arrows, tint, render, ROOT, INK, MUTED, BG, HEAT, RAIN, TREE, WARN

MID = ROOT / "slides/midterm/fig"
OUT = ROOT / "thesis/fig"
S, STORM = 1.75, 31.9  # mm per unit LAI (thesis ch. 5, Anys & Weiler 2024); PDISBA T2-60 depth, mm (ch. 5)


def gap():
    h = 640
    b = arrows(["M400 230V318", "M1200 230V318", "M800 486V540"], h)
    for x, c, ics, k, t, s, r in [
            (40, RAIN, (("flame", "#D9622B"), "droplets"), "Heat + runoff models", "Both services", "✕ no choice of species",
             "Mannucci et al. 2025; Wu et al. 2024"),
            (840, WARN, ("sliders-horizontal", "tree-deciduous"), "Placement and species tools", "Optimisers, rankings, recommenders",
             "✕ one service, or no species per position", "Shaamala et al. 2025; Peng et al. 2026; Dong et al. 2026; Nicol et al. 2026")]:
        b += (f'<div class="n" style="left:{x}px;top:20px;width:720px;height:210px;background:{tint(c, .12)}">'
              f'<div class="row">{"".join(svg(*i, 40) if isinstance(i, tuple) else svg(i, c, 40) for i in ics)}<div class="k" style="color:{c}">{k}</div></div>'
              f'<div class="t">{t}</div><div class="t" style="color:{HEAT}">{s}</div><div class="r">{r}</div></div>')
    b += (f'<div class="n" style="left:120px;top:322px;width:1360px;height:164px;background:#FBFAF6;border:3px dashed {HEAT};'
          f'align-items:center;text-align:center"><div class="k" style="color:{HEAT}">Gap in the tools reviewed</div>'
          f'<div class="t">None of them picks the species tree by tree, on heat and runoff, inside a city\'s rules</div>'
          f'<div class="row" style="font-size:21px;color:{MUTED}">Tools and studies that place or assess urban trees:'
          f'<span class="chip"><b>18</b></span>→<span class="chip"><b>7</b>heat + runoff</span>→'
          f'<span class="chip"><b>1</b>picks species</span>→'
          f'<span class="chip" style="border:2px dashed {HEAT}"><b style="color:{HEAT}">0</b>per tree, inside city rules</span></div></div>')
    b += (f'<div class="n" style="left:220px;top:544px;width:1160px;height:76px;background:#283F2A;color:{BG};border-radius:999px;'
          f'align-items:center"><div class="row">{svg("circle-check", BG, 32)}<div class="t">This method: species and position per tree, '
          f'inside the city\'s rules</div></div></div>')
    return page(b, h), h


def bucket():
    p = {x["species"]: x for x in json.load(open(ROOT / "web/public/data/porta-barcelona/meta.json"))["palette"]}["Celtis australis"]
    area = math.pi * (p["crown_diam_m"] / 2) ** 2
    fall, held = area * STORM, area * S * p["lai"]
    r = lambda v: f"{round(v, -1):,.0f}"  # noqa: E731
    h = 560
    tree = base64.b64encode((MID / "bucket_tree.jpg").read_bytes()).decode()   # Giovanni's illustration, 24 Nov
    b = f'<img src="data:image/jpeg;base64,{tree}" style="position:absolute;left:230px;top:0;height:{h}px">'
    stats = [(RAIN, "cloud-rain", f"≈ {r(fall)} L", f"fall on a crown of Ø {p['crown_diam_m']:.1f} m ({STORM} mm in 1 h, 2-year storm)"),
             (TREE, "tree-deciduous", f"≈ {r(held)} L", f"stay on the leaves: {S} mm × leaf area index {p['lai']:.1f} ≈ {S * p['lai']:.0f} mm"),
             (MUTED, "droplets", f"≈ {r(fall - held)} L", "reach the ground")]
    for k, (c, i, big, small) in enumerate(stats):
        y = 40 + k * 150
        b += (f'<div class="n" style="left:880px;top:{y}px;width:690px;height:130px;background:{tint(c, .12)}">'
              f'<div class="row">{svg(i, c, 40)}<div class="t" style="color:{c};font-size:38px">{big}</div></div>'
              f'<div class="s" style="font-size:22px">{small}</div></div>')
    b += (f'<div class="n" style="left:880px;top:490px;width:690px;height:56px;background:{INK};color:{BG};border-radius:999px;align-items:center">'
          f'<div class="t" style="font-size:25px">1 mm of rain on 1 m² = 1 litre</div></div>')
    print(f"Celtis: crown {p['crown_diam_m']} m, area {area:.1f} m², LAI {p['lai']}, fall {fall:.0f} L, held {held:.0f} L")
    return page(b, h), h


def hill():
    h = 600
    img = base64.b64encode((MID / "hill_slope.jpg").read_bytes()).decode()
    b = f'<img src="data:image/jpeg;base64,{img}" style="position:absolute;left:0;top:10px;width:1040px">'
    b += (f'<div class="n" style="left:420px;top:20px;width:400px;height:105px;background:{tint(TREE, .14)}">'
          f'<div class="t" style="color:{TREE};font-size:27px">Upstream of the flood spot</div>'
          f'<div class="s" style="font-size:21px">the rain it holds never reaches the hotspot</div></div>')
    b += (f'<div class="n" style="left:760px;top:250px;width:270px;height:105px;background:{tint(RAIN, .14)}">'
          f'<div class="t" style="color:{RAIN};font-size:27px">Flood hotspot</div><div class="s" style="font-size:20px">collects the water from upslope</div></div>')
    return page(b, h), h


if __name__ == "__main__":
    F.FIG = Path(tempfile.mkdtemp(dir=ROOT))
    for name, fn in (("ch4_gap", gap), ("ch5_bucket", bucket), ("ch5_hill", hill)):
        render(name, fn())
        shutil.copy(F.FIG / f"{name}.png", OUT / f"{name}.png")
    im = Image.open(OUT / "ch5_hill.png")
    im.crop((0, 0, 2 * 1060, im.height)).save(OUT / "ch5_hill.png")       # the deck's number cards sat right of x = 1060
    shutil.rmtree(F.FIG)
