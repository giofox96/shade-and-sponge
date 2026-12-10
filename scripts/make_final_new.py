"""Final defense (15 Dec 2026): the NEW slides only, in the midterm style (same helpers, fonts, palette).
They will be merged with the kept midterm slides after Giovanni's one-by-one review.
Numbers: Porta, Barcelona palette, trunk class TERCERA, after the needle-tree fix (PR #184):
  databases/barcelona/tool_v0_summary_barcelona_sizeexact_trunkTERCERA.csv (balanced = S4_s0.50_w0.25_r0.25),
  diversity_series.csv, ..._replporta_plan_planes.csv (S1c) and ..._div9.7_..._replporta_plan_planes.csv,
  backtest_works_guide.csv (23/26; added summer shade per tree, median, city 76 vs method 130 m2h).
Slots marked "RHINO" are placeholders for visuals Giovanni will render in Rhino.
Output: slides/final/shade_and_sponge_final_new.pptx. Run from scripts/: python make_final_new.py
"""
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
import make_rm_personal as R
from make_rm_personal import ico, ROOT, INK, MUTED, BG, HEAT, RAIN, TREE, WARN, W, H, M, rgb, tint, text, box, head, source
from make_midterm_pechakucha import page_number, BCN

OUT = ROOT / "slides/final"
GREY = "#A8A293"


def rhino(s, x, y, w, h, what, kind="RHINO"):
    """Dashed placeholder for a visual still to make (kind: RHINO render, or MAP / VISUAL from the tool or by hand)."""
    b = box(s, x, y, w, h, tint(GREY, 0.12), line=GREY, name="RHINO placeholder")
    b.line.dash_style = 4
    text(s, x + 0.3, y, w - 0.6, h, [[(kind + "  ", {"bold": True, "color": MUTED}), (what, {"color": MUTED})]], 14, MUTED,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def bars(s, x, y, w, h, cats, vals, colors, axis_min=80, axis_max=110):
    """Native horizontal bar chart (editable in PowerPoint), one colour per bar, value labels in %."""
    cd = CategoryChartData()
    cd.categories = cats
    cd.add_series("summer shade, % of today", vals)
    ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.has_legend = False
    ch.font.name, ch.font.size, ch.font.color.rgb = R.FONT, Pt(15), rgb(INK)
    va, ca = ch.value_axis, ch.category_axis
    va.minimum_scale, va.maximum_scale = axis_min, axis_max
    va.has_major_gridlines, va.visible = False, False
    ca.reverse_order = True
    ca.format.line.fill.background()
    pl = ch.plots[0]
    pl.gap_width = 45
    pl.has_data_labels = True
    pl.data_labels.number_format, pl.data_labels.number_format_is_linked = '0"%"', False
    pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    pl.data_labels.font.bold, pl.data_labels.font.size = True, Pt(16)
    for pt, c in zip(pl.series[0].points, colors):
        pt.format.fill.solid()
        pt.format.fill.fore_color.rgb = rgb(c)
    return ch


def pic_h(s, name, x, y, h, w_max=None):
    """Picture from slides/final/fig (make_final_maps.py), sized by height, capped at w_max, centred in w_max."""
    from PIL import Image
    iw, ih = Image.open(ROOT / f"slides/final/fig/{name}.png").size
    w = h * iw / ih
    if w_max and w > w_max:
        w, h = w_max, w_max * ih / iw
    return R.picture(s, ROOT / f"slides/final/fig/{name}.png", x + ((w_max or w) - w) / 2, y, w, crop_top=0)


def n_question(s, sq=True):
    """sq=False: the talk version, research question and hypotheses only (Giovanni 8 Dec: the sub-questions stay in the thesis)."""
    head(s, "Research question", "Two references: the city's practice first, then today")
    rh, hy = (1.55, 4.75) if sq else (2.1, 4.0)
    box(s, M, 1.55, W - 2 * M, rh, tint(TREE, 0.10))
    text(s, M + 0.4, 1.55, W - 2 * M - 0.8, rh,
         [[("When a street project in Barcelona must replace trees, ", {"bold": True}),
           ("can a trait-based method, inside the city's tree rules, choose the new species and positions so that "
            "summer cooling and rain interception improve, or at least do not get worse, compared with the city's practice and with today?", {})]],
         18 if sq else 21, INK, anchor=MSO_ANCHOR.MIDDLE)
    for k, (tag, t, c) in enumerate((("H1", "No worse than the city's practice on heat or runoff, better on summer shade, and no more winter shade than today", HEAT),
                                     ("H2", "The heat-best and the runoff-best layouts use different species", RAIN))):
        x = M + k * 6.2
        box(s, x, hy, 5.9, 1.4 if sq else 1.9, tint(c, 0.12))
        text(s, x + 0.3, hy, 5.4, 1.4 if sq else 1.9, [[(tag + "  ", {"bold": True, "color": c, "size": 30}), (t, {})]], 17 if sq else 19, INK,
             anchor=MSO_ANCHOR.MIDDLE)
    if not sq:
        text(s, M, 6.35, W - 2 * M, 0.4, "Boundary: extreme storms on saturated soil are outside what street trees can change.", 14, MUTED)
        return
    sq = [("SQ1", "Heat: felt temperature, 12–17 h on a hot day", HEAT), ("SQ2", "Runoff: 2-year, 60-min storm, total and at flood spots", RAIN),
          ("SQ3", "Trade-off: do heat and runoff want different species?", WARN), ("SQ4", "How much of the canopy gap can new trees close?", TREE)]
    for k, (tag, t, c) in enumerate(sq):
        x = M + k * 3.1
        box(s, x, 3.3, 2.95, 1.25, tint(c, 0.08))
        text(s, x + 0.2, 3.3, 2.6, 1.25, [[(tag, {"bold": True, "color": c, "size": 18})], t], 14, INK, anchor=MSO_ANCHOR.MIDDLE)
    text(s, M, 6.35, W - 2 * M, 0.4, "Boundary: extreme storms on saturated soil are outside what street trees can change.", 14, MUTED)


def n_heat(s):
    head(s, "Heat module", "Shade where and when people walk: summer shade a benefit, winter shade a cost")
    R.picture(s, ROOT / "slides/fig_v7/flow_02_heat.png", M + 0.1, 1.4, W - 2 * M - 0.2, crop_top=0.17, crop_bottom=0.2)
    text(s, M, 6.3, W - 2 * M, 0.5, [[("Winter: ", {"bold": True}), ("evergreen crowns that shade in summer also shade in winter, "
         "so the same sun check on a January day counts that shade as a cost.", {})]], 15, INK)
    source(s, "ICGC, LiDAR 2021; Ladybug Tools; Infrared City; Bröde et al. 2012 (UTCI).")


def n_runoff(s):
    head(s, "Runoff module", "Rain on a 1 m grid: what the crowns hold, what the ground takes, where the rest flows")
    R.picture(s, ROOT / "slides/fig_v7/flow_03_runoff.png", M + 0.1, 1.4, W - 2 * M - 0.2, crop_top=0.17, crop_bottom=0.2)
    source(s, "Anys & Weiler 2024 (interception); USDA SCS curve number; Barcelona, PDISBA design storms; ICGC, LiDAR 2021.")


def n_scenarios(s):
    head(s, "Scenarios", "Same streets, same tree positions, different choice of species")
    rows = [("S0", "Today", "the trees as they stand", "LiDAR 2021", INK),
            ("S1a", "City, announced", "the 2026 replacement mix the city announced", "press, 2026", RAIN),
            ("S1b", "City, practice", "what the city really planted where it removed a tree, 2018–2026", "tree inventory", RAIN),
            ("S1c", "City, plan", "the species the city has planned for each Porta tree", "Parcs i Jardins", RAIN),
            ("Method", "This thesis", "species chosen by the optimiser, inside the same rules", "HiGHS", TREE)]
    for k, (tag, name, what, src, c) in enumerate(rows):
        y = 1.55 + k * 0.8
        box(s, M, y, W - 2 * M, 0.68, tint(c, 0.10 if k % 2 == 0 else 0.05))
        text(s, M + 0.25, y, 1.5, 0.68, tag, 18, c, True, anchor=MSO_ANCHOR.MIDDLE)
        text(s, M + 1.9, y, 2.6, 0.68, name, 16, INK, True, anchor=MSO_ANCHOR.MIDDLE)
        text(s, M + 4.6, y, 5.6, 0.68, what, 15, INK, anchor=MSO_ANCHOR.MIDDLE)
        text(s, M + 10.3, y, 1.9, 0.68, src, 13, MUTED, anchor=MSO_ANCHOR.MIDDLE)
    source(s, BCN + " Open Data BCN, arbrat viari 2018–2026; Huangfu & Hall 2018 (HiGHS).")


def dumbbell(s, x, y, w, ic, label, city, method, city_lab, lo=90, hi=112, c=HEAT, ref=100, side=False):
    """One metric as two dots on a % of today track: city (blue) and method (green), dashed tick = today (100).
    side=True: names beside their numbers and the track closer to the title, to save height (Giovanni 1 Dec, co-benefits)."""
    from pptx.enum.shapes import MSO_SHAPE
    ico(s, ic, c, x, y, 0.38)
    text(s, x + 0.5, y - 0.05, w - 0.5, 0.45, label, 15, c, True)
    ty = y + (0.95 if side else 1.05)
    px = lambda v: x + 0.15 + (w - 0.3) * (v - lo) / (hi - lo)
    box(s, x + 0.15, ty - 0.02, w - 0.3, 0.04, "#DCD8CE", radius=0)
    if ref is not None:                                    # no "today" tick for a plain share (survival)
        t = s.shapes.add_connector(1, Inches(px(ref)), Inches(ty - 0.3), Inches(px(ref)), Inches(ty + 0.3))
        t.line.color.rgb, t.line.dash_style, t.line.width = rgb(MUTED), 4, Pt(1)
    if city != method:
        a, b = sorted((px(city), px(method)))
        box(s, a, ty - 0.05, b - a, 0.1, tint(TREE, 0.35), radius=0)
    cc = {"Announced mix": GREY, "City plan": WARN}.get(city_lab, RAIN)   # scenario colour code, as the pills (Giovanni 9 Dec)
    for v, col, lab, up in ((city, cc, city_lab, True), (method, TREE, "Method", False)):
        d = 0.28 if col == TREE else 0.22
        o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(px(v) - d / 2), Inches(ty - d / 2), Inches(d), Inches(d))
        o.fill.solid(); o.fill.fore_color.rgb = rgb(col); o.line.fill.background()
        if city == method and col == TREE:
            continue
        if side:                                           # city: number above, name on its left; method: below, name on its right
            yy, nh = (ty - 0.55, 0.38) if up else (ty + 0.16, 0.45)
            text(s, px(v) - 0.4, yy, 0.8, nh, f"{v:.0f}", 15 if up else 20, col, True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
            lx = px(v) - 1.85 if up else px(v) + 0.35
            text(s, lx, yy, 1.5, nh, lab, 11, MUTED, align=PP_ALIGN.RIGHT if up else PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
            continue
        yy = ty - 0.72 if up else ty + 0.22
        text(s, px(v) - 0.8, yy, 1.6, 0.5, [[(f"{v:.0f}", {"bold": True, "size": 20 if col == TREE else 15, "color": col})],
             [(lab if city != method else "both", {"size": 10, "color": MUTED})]] if not up else
             [[(lab if city != method else "both", {"size": 10, "color": MUTED})], [(f"{v:.0f}", {"bold": True, "size": 15, "color": col})]],
             12, INK, align=PP_ALIGN.CENTER)


def results_panel(s, rows, city_lab):
    x = M + 8.1
    for k, (ic, lab, cv, mv, c) in enumerate(rows):            # compact: names beside their numbers (Giovanni 8 Dec)
        dumbbell(s, x, 1.5 + k * 1.6, W - M - x, ic, lab, cv, mv, city_lab, c=c, side=True)
    y = 1.5 + len(rows) * 1.6
    ico(s, "droplets", RAIN, x, y, 0.38)
    text(s, x + 0.5, y - 0.05, W - M - x - 0.5, 0.8, [[("Runoff", {"bold": True, "color": RAIN})], f"method = {city_lab.lower()}"], 15, INK)
    text(s, x, 6.2, W - M - x, 0.35, "% of today's shade;  ┆ = today", 11, MUTED)


def n_porta(s):
    head(s, "Result: Porta", "Replacing the 832 planes")
    pic_h(s, "porta_result_species", M, 1.45, 4.9, 7.3)
    results_panel(s, [("sun", "Summer shade", 97.6, 103.2, HEAT), ("snowflake", "Winter shade", 106.4, 98.4, RAIN)], "City practice")
    source(s, "ICGC, LiDAR 2021; Open Data BCN, arbrat viari; " + BCN)


def n_cityplan(s):
    head(s, "The city's own plan", "513 Porta planes the city plans to change, at the same diversity")
    pic_h(s, "porta_cityplan_species", M, 1.45, 4.9, 7.3)
    results_panel(s, [("sun", "Summer shade", 98.2, 101.4, HEAT), ("snowflake", "Winter shade", 104.4, 98.1, RAIN)], "City plan")
    source(s, "Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona, plan for Porta (2026); ICGC, LiDAR 2021; Pla director de l'arbrat 2017–2037.")


def n_backtest(s):
    head(s, "Back-test: what the city really did", "26 groups of trees the city replaced, 2018–2026: its species vs the method's, same positions")
    bx = W - M - 5.9                                                # map left, numbers right (Giovanni 9 Dec)
    box(s, bx, 1.55, 5.9, 2.1, tint(TREE, 0.10))
    text(s, bx + 0.4, 1.55, 5.2, 2.1, [[("23 of 26", {"bold": True, "color": TREE, "size": 44})], "groups where the method gives more summer shade"],
         16, INK, anchor=MSO_ANCHOR.MIDDLE)
    box(s, bx, 3.85, 5.9, 2.1, tint(HEAT, 0.10))
    text(s, bx + 0.4, 3.85, 5.2, 2.1, [[("1.7 ×", {"bold": True, "color": HEAT, "size": 44})], "the summer shade per tree (median), method vs city"],
         16, INK, anchor=MSO_ANCHOR.MIDDLE)
    R.picture(s, ROOT / "slides/fig_backtest/overview.png", M, 1.4, 5.3, crop_top=0)
    text(s, M, 6.15, W - 2 * M, 0.4, "Runoff at flood spots: never worse than the city's choice (26 of 26).", 15, MUTED)
    source(s, "Open Data BCN, arbrat viari 2018–2026 (quarterly inventory); ICGC, LiDAR 2021.")


def n_diversity(s):
    head(s, "Diversity costs almost nothing", "Asking for more species in Porta, summer shade as a share of today's")
    bars(s, M, 1.5, 7.0, 4.4, ["no floor (7.1)", "≥ 7.5 species", "≥ 9.4 (city's announced mix)", "≥ 15.6 (city's practice)", "≥ 20"],
         [103.2, 103.2, 103.0, 102.2, 101.1], [TREE, TREE, TREE, TREE, TREE], axis_min=90, axis_max=106)
    text(s, 8.1, 1.7, W - M - 8.1, 4.2,
         [[("−0.2 pts ", {"bold": True, "color": TREE, "size": 30}), ("to match the city's announced diversity", {})],
          [("Top species: 45% → 21% ", {"bold": True}), ("of the replacements, at the city's practice diversity", {})],
          [("At 20 effective species ", {"bold": True}), ("the method still beats the city's practice (101% vs 98%).", {})]], 16, INK)
    source(s, "Nicol et al. 2026 (effective number of species); " + BCN)


def arrow(s, x1, y1, x2, y2, label=None, color=MUTED, lx=None, ly=None):
    """Straight connector with an arrowhead (editable), optional small label."""
    from pptx.oxml.ns import qn
    c = s.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb, c.line.width = rgb(color), Pt(1.75)
    ln = c.line._get_or_add_ln()
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)
    if label:
        w = (abs(x2 - x1) or 2.0) + (0.6 if lx is not None else 0)
        text(s, lx if lx is not None else min(x1, x2), ly if ly is not None else min(y1, y2) - 0.42, w, 0.4, label, 12, MUTED,
             align=PP_ALIGN.CENTER)


def curve(s, x1, y1, x2, y2, label=None, lx=None, ly=None, orient="h", line="#CFC9BC", head=MUTED):
    """Arrow in the methodology-flowchart style: light S-curve (cubic Bezier, as polyline) and a dark triangle head."""
    from pptx.enum.shapes import MSO_SHAPE
    import math
    hl = 0.13                                                   # head length, inches
    if orient == "h":
        sg = 1 if x2 >= x1 else -1
        ex, ey = x2 - sg * hl, y2
        c1, c2 = (x1 + (ex - x1) / 2, y1), (x1 + (ex - x1) / 2, ey)
        rot = 90 if sg > 0 else 270
    else:
        sg = 1 if y2 >= y1 else -1
        ex, ey = x2, y2 - sg * hl
        c1, c2 = (x1, y1 + (ey - y1) / 2), (ex, y1 + (ey - y1) / 2)
        rot = 180 if sg > 0 else 0
    pts = []
    for k in range(41):
        t = k / 40
        bx = (1 - t) ** 3 * x1 + 3 * (1 - t) ** 2 * t * c1[0] + 3 * (1 - t) * t ** 2 * c2[0] + t ** 3 * ex
        by = (1 - t) ** 3 * y1 + 3 * (1 - t) ** 2 * t * c1[1] + 3 * (1 - t) * t ** 2 * c2[1] + t ** 3 * ey
        pts.append((Inches(bx), Inches(by)))
    fb = s.shapes.build_freeform(pts[0][0], pts[0][1], scale=1.0)
    fb.add_line_segments(pts[1:], close=False)
    f = fb.convert_to_shape()
    f.fill.background()
    f.line.color.rgb, f.line.width = rgb(line), Pt(1.5)
    w, h = 0.16, hl
    tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(x2 - (w / 2 if orient == "v" else (h / 2 if sg > 0 else -h / 2)) - (0 if orient == "v" else w / 2 - h / 2)),
                             Inches(0), Inches(w), Inches(h))
    # place the head centred on the end point, pointing along the end tangent
    cx = x2 - (sg * hl / 2 if orient == "h" else 0)
    cy = y2 - (sg * hl / 2 if orient == "v" else 0)
    tri.left, tri.top = Inches(cx - w / 2), Inches(cy - h / 2)
    tri.rotation = rot
    tri.fill.solid(); tri.fill.fore_color.rgb = rgb(head); tri.line.fill.background()
    if label:
        ww = (abs(x2 - x1) or 2.0) + (0.6 if lx is not None else 0)
        text(s, lx if lx is not None else min(x1, x2), ly if ly is not None else min(y1, y2) - 0.42, ww, 0.4, label, 12, MUTED,
             align=PP_ALIGN.CENTER)


def n_stakeholders(s):
    head(s, "Who decides, who uses it, who benefits", "A consultancy proposes, the city's technicians orient the species: the tool serves both")
    def actor(x, y, w, h, ic, t, sub, c, fs=11):
        box(s, x, y, w, h, tint(c, 0.10))
        ico(s, ic, c, x + 0.18, y + 0.2, 0.4)
        text(s, x + 0.7, y + 0.08, w - 0.8, 0.4, t, 14, c, True)
        text(s, x + 0.7, y + 0.45, w - 0.8, h - 0.5, sub, fs, INK)
    c1, w1, c2, w2, c3, w3 = M, 3.1, M + 3.85, 3.0, M + 8.25, W - 2 * M - 8.25
    actor(c1, 1.5, w1, 0.95, "landmark", "Ajuntament", "pays, approves the project", RAIN)
    actor(c1, 2.6, w1, 0.95, "map-pin", "District", "promotes the works", RAIN)
    actor(c1, 3.7, w1, 0.95, "building-2", "BIMSA", "runs the investment, commissions the design", RAIN)
    actor(c1, 5.25, w1, 0.95, "plug", "Utilities", "water, sewer, power, gas, telecom", MUTED)
    actor(c2, 1.5, w2, 1.2, "ruler", "Project team", "a consultancy: architect, agronomist, biologist", WARN)
    actor(c2, 3.55, w2, 1.2, "sliders-horizontal", "The tool", "species + position per tree; shade, winter sun, runoff", WARN)
    actor(c2, 5.25, w2, 0.95, "users", "Neighbours", "comment in the public exhibition; get the shade", HEAT)
    box(s, c3, 1.5, w3, 4.7, tint(TREE, 0.10))
    ico(s, "sprout", TREE, c3 + 0.2, 1.65, 0.5)
    text(s, c3 + 0.85, 1.58, w3 - 1.0, 0.4, "Parcs i Jardins", 18, TREE, True)
    text(s, c3 + 0.85, 1.95, w3 - 1.0, 0.35, "Institut Municipal", 12, MUTED)
    text(s, c3 + 0.25, 2.45, w3 - 0.5, 1.2, ["reviews every project with trees", "orients the species choice", "maintains the street trees"], 13, INK)
    text(s, c3 + 0.25, 3.75, w3 - 0.5, 1.2, [[("93", {"bold": True, "color": TREE, "size": 44}), ("  green technicians", {"bold": True, "color": TREE})]],
         13, INK, anchor=MSO_ANCHOR.MIDDLE)                   # one number only (Giovanni 9 Dec)
    box(s, c3, 5.3, w3, 0.9, tint(TREE, 0.22))
    text(s, c3 + 0.25, 5.3, w3 - 0.5, 0.9, "The agronomists are here. The tool does not replace them.", 14, INK, True,
         anchor=MSO_ANCHOR.MIDDLE)
    curve(s, c1 + w1, 4.17, c2, 2.35, "commissions", lx=c1 + w1 - 0.75, ly=3.15)
    curve(s, c2, 1.8, c1 + w1, 1.8, "project", lx=c1 + w1 - 0.3, ly=1.38)
    curve(s, c1 + w1, 5.72, c2, 4.4, "service plans", lx=c1 + w1 - 0.85, ly=4.95)
    curve(s, c2 + 1.0, 2.7, c2 + 1.0, 3.55, None, orient="v")
    curve(s, c2 + 2.2, 3.55, c2 + 2.2, 2.7, None, orient="v")
    text(s, c2 - 0.2, 2.9, 1.15, 0.4, "site + rules", 12, MUTED, align=PP_ALIGN.RIGHT)
    text(s, c2 + 2.3, 2.9, 1.3, 0.4, "layout + report", 12, MUTED)
    curve(s, c3, 1.85, c2 + w2, 1.85, "species, 15% cap", lx=c2 + w2 - 0.15, ly=1.43)
    curve(s, c2 + w2, 2.45, c3, 2.45, "project to check", lx=c2 + w2 - 0.15, ly=2.5)
    curve(s, c2 + w2, 4.15, c3, 4.15, "same numbers", lx=c2 + w2 - 0.15, ly=4.2)
    curve(s, c2 + w2 / 2, 4.75, c2 + w2 / 2, 5.25, None, orient="v")
    source(s, "Ajuntament de Barcelona, BOPB (2025); BIMSA, Pressupost 2018; Parcs i Jardins, institut page and staff list (30 Nov 2022), pers. comm. (7 Dec 2026).")


def n_contribution(s):
    """One card per finding: icon, one big number, a short reading (Giovanni 8 Dec: fewer words, more visual)."""
    head(s, "What the results say", "Summer shade of the new trees, method vs the city; same spots, same works, same cost")
    cards = [("map-pin", "Porta", "103% vs 98%", "vs city practice, and less winter shade", TREE),
             ("landmark", "City's plan", "101% vs 98%", "at the same diversity", TREE),
             ("refresh-ccw", "Back-test", "23 of 26", "real replacements won, 1.7× shade per tree", HEAT),
             ("map", "Other cities", "6/6 - 10/10", "Mataró streets, Florence sites", RAIN),
             ("droplets", "Runoff", "=", "never worse than the city's choice", MUTED)]
    cw = (W - 2 * M - 4 * 0.2) / 5
    for k, (ic, t, big, small, c) in enumerate(cards):
        x = M + k * (cw + 0.2)
        box(s, x, 1.6, cw, 4.5, tint(c, 0.10))
        ico(s, ic, c, x + (cw - 0.8) / 2, 1.95, 0.8)
        text(s, x + 0.15, 2.95, cw - 0.3, 0.5, t, 18, c, True, align=PP_ALIGN.CENTER)
        text(s, x + 0.02, 3.55, cw - 0.04, 0.9, big, 22, c, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 0.2, 4.6, cw - 0.4, 1.3, small, 15, INK, align=PP_ALIGN.CENTER)
    source(s, "ICGC, LiDAR 2021; Open Data BCN, arbrat viari 2018–2026; Parcs i Jardins de Barcelona, Institut Municipal (2026); Ajuntament de Mataró; Comune di Firenze.")


def n_context_maps(s):
    head(s, "Context: replacing trees one at a time", "Barcelona, three numbers on the map")
    for k, (big, small, name, c) in enumerate((("10,976", "street trees replaced, 2018–2026, one dot each", "context_replaced_porta", WARN),
                                              ("15%", "max per species; planes are 29% of street trees, above 15% in 46 of 73 barris (outlined)",
                                               "context_planes_porta", TREE),
                                              ("20%", "Porta's canopy today; city target 30%", "context_canopy", HEAT))):
        x = M + k * 4.13
        pic_h(s, name, x, 1.4, 3.9, 3.93)
        text(s, x, 5.4, 3.93, 1.1, [[(big, {"bold": True, "color": c, "size": 30})], small], 13, INK)
    source(s, "Open Data BCN, arbrat viari 2018–2026; Ajuntament de Barcelona, Pla director de l'arbrat 2017–2037; ICGC, LiDAR 2021.")


def n_crowns(s):
    head(s, "Same trunk, different crowns", "The 30 species at the plane's trunk size; dashed: the median plane crown (Ø 8.7 m)")
    pic_h(s, "species30_vsplane", M, 1.6, 4.6, W - 2 * M)
    source(s, "ICGC, LiDAR 2021; Open Data BCN, arbrat viari.")


def n_barri(s):
    head(s, "Why Porta", "First among Barcelona's neighbourhoods where flood hazard, heat and plane trees are all high")
    pic_h(s, "barri_screening", M, 1.5, 3.8, W - 2 * M)
    text(s, M, 5.4, W - 2 * M, 0.8, [[("The rule came first: ", {"bold": True}),
         ("a neighbourhood qualifies only if all three are above the city's 60th percentile; Porta ranks first.", {})]], 16, INK)
    source(s, "Barcelona Resilience Atlas (flood hazard); Landsat 8/9 (surface heat); Open Data BCN, arbrat viari.")


def n_porta_site(s):
    head(s, "Porta in numbers", "Nou Barris: 84 ha, 2,825 street trees, 832 planes (29%)")
    pic_h(s, "porta_canopy", M, 1.45, 4.9, 7.6)
    text(s, 8.45, 1.45, W - M - 8.45, 0.9, [[("20%", {"bold": True, "color": HEAT, "size": 30}), ("  canopy today, target 30%", {})]], 15, INK)
    pie(s, 8.4, 2.4, 2.4, 2.4, [46, 3, 6, 45], [TREE, RAIN, WARN, "#9DB596"])
    for k, (c, lab) in enumerate(((TREE, "street trees 46%"), (RAIN, "parks 3%"), (WARN, "squares, courtyards 6%"),
                                  ("#9DB596", "private or unmapped 45%"))):
        y = 2.55 + k * 0.55
        box(s, 10.95, y + 0.07, 0.2, 0.2, c, radius=0)                # square, text aligned to its right
        text(s, 11.25, y - 0.05, W - M - 11.25 + 0.3, 0.55, lab, 13, INK)
    text(s, 8.45, 5.0, W - M - 8.45, 1.3, [[("Street trees alone cannot reach 30%: ", {"bold": True}),
         ("the choice of species is what is left.", {})]], 15, INK)
    source(s, "ICGC, LiDAR 2021; Open Data BCN, arbrat viari and parks; Ajuntament de Barcelona, Pla director de l'arbrat 2017–2037.")


def n_species30(s):
    head(s, "The 30 species", "The palette after the screening: crowns from above, one scale, at the planes' trunk size (LiDAR)")
    pic_h(s, "species30_top", M, 1.6, 4.6, W - 2 * M)
    source(s, "Open Data BCN, arbrat viari; Ajuntament de Barcelona, Pla director de l'arbrat 2017–2037.")


def n_spots(s):
    head(s, "Where new trees go", "267 candidate spots in Porta")
    pic_h(s, "porta_spots_class", M, 1.45, 4.9, 9.2)
    x = M + 9.5
    text(s, x, 1.45, W - M - x, 4.9, [[("153", {"bold": True, "color": TREE, "size": 28}), ("  free", {})],
         [("103", {"bold": True, "color": WARN, "size": 28}), ("  conditional", {})], [("11", {"bold": True, "color": HEAT, "size": 28}), ("  blocked", {})],
         "", [("Conditional: a field check on underground services.", {"size": 13, "color": MUTED})]], 16, INK)
    source(s, BCN + " Open Data BCN, street furniture; OpenStreetMap.")


def n_species30b(s):
    head(s, "The 30 species", "Side view, one scale, at the planes' trunk size, with a 1.7 m person; left: today's plane")
    pic_h(s, "species30_elevplane", M, 1.4, 5.5, W - 2 * M)       # with the plane on the left (Giovanni 8 Dec)
    source(s, "ICGC, LiDAR 2021 (median height, crown width and crown base per species); Open Data BCN, arbrat viari.")


def n_obstacles(s):
    head(s, "What stands in the way", "103 conditional spots: a project can move what blocks them")
    pic_h(s, "porta_spots_obstacle", M - 1.3, 1.45, 4.9, 9.2)         # left, to free a column for the rules
    x = M + 7.6
    # distance rules (Giovanni 1 Dec): porta_spot_exclusions.py, porta_spot_exclusions_city.py, utilities_conditional.py
    text(s, x, 1.45, W - M - x, 0.35, "Minimum distance from a new tree", 14, INK, True)
    rules = [("Traffic light, sign", "3 m", ""), ("Street lamp", "1.5 / 2.3 / 3.3 m", "†"), ("Crossing", "3 m", "*"),
             ("Driveway", "3 m", "*"), ("Bus stop", "8 m", "*"), ("Bollard, bench, fountain", "1 m", "*"),
             ("Next tree", "7 / 9 / 13 m", ""), ("Pipes, cables", "1 × 1 m pit clear", "*")]
    for k, (o, d, f) in enumerate(rules):
        y = 1.9 + k * 0.42
        text(s, x, y, 2.4, 0.4, o, 13, INK)
        text(s, x + 2.4, y, W - M - x - 2.4, 0.4, [[(d, {"bold": True}), (f" {f}" if f else "", {"color": MUTED})]], 13, INK)
    text(s, x, 1.95 + len(rules) * 0.42, W - M - x, 1.3,
         ["Small / medium / large tree. Plec 2024 unless marked.", "† half the Plec, as the city plants today.",
          "* our assumption (driveway: the Plec asks 1 m)."], 11, MUTED)
    source(s, BCN + " Open Data BCN, street furniture; OpenStreetMap.")


def n_water(s):
    head(s, "Where the water goes", "Flow paths from the terrain and the city's flood hotspots in Porta")
    pic_h(s, "porta_water", M, 1.45, 4.9, W - 2 * M)
    source(s, "ICGC, LiDAR 2021 (terrain); Barcelona Resilience Atlas (flood hotspots).")


def n_practice(s):
    head(s, "City practice, not a rule", "In 26 real replacements, 1 in 5 new trees is larger than its sidewalk allows (36 of 171)")
    pic_h(s, "city_practice_rule", M, 1.45, 4.9, 8.4)
    items = [("landmark", "City practice", "the species the city planted, 2018–2026", RAIN),
             ("scale", "Same rules for both", "sidewalk size, 15% cap", WARN),
             ("sliders-horizontal", "What each rule costs", "switch a rule off, re-optimise", TREE)]
    x = M + 8.7
    for k, (ic, b, t, c) in enumerate(items):
        y = 1.45 + k * 1.68
        box(s, x, y, W - M - x, 1.5, tint(c, 0.10))
        ico(s, ic, c, x + 0.25, y + 0.2, 0.45)
        text(s, x + 0.85, y + 0.1, W - M - x - 1.0, 1.3, [[(b, {"bold": True, "color": c, "size": 17})], t], 14, INK)
    source(s, "Open Data BCN, arbrat viari 2018–2026; Parcs i Jardins, Plec d'espais verds (rev. 2024).")


def pie(s, x, y, w, h, vals, colors):
    """Native pie (editable), no legend, no labels."""
    cd = CategoryChartData()
    cd.categories = [str(k) for k in range(len(vals))]
    cd.add_series("share", vals)
    ch = s.shapes.add_chart(XL_CHART_TYPE.PIE, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.has_legend, ch.has_title = False, False
    for pt, c in zip(ch.plots[0].series[0].points, colors):
        pt.format.fill.solid()
        pt.format.fill.fore_color.rgb = rgb(c)
        pt.format.line.color.rgb = rgb(BG)
    return ch


def n_effective(s):
    """Effective number of species = exp(Shannon); worked examples computed by hand (10 equal -> 10.0; 90% + 9 x 1.1% -> 1.7)."""
    head(s, "How we count diversity", "Effective species: how many equally common species the mix is worth")
    pic_h(s, "porta_diversity_species", M, 1.45, 4.9, 7.2)
    shades = [tint(TREE, 0.15 + 0.085 * k) for k in range(10)]
    for k, (vals, cols, eff, lab, c) in enumerate((([1] * 10, shades, "10", "10 species, equal", TREE),
                                                   ([90] + [10 / 9] * 9, [GREY] + shades[1:], "1.7", "10 species, one at 90%", MUTED))):
        y = 1.45 + k * 2.45
        pie(s, 8.0, y, 2.2, 2.2, vals, cols)
        text(s, 10.3, y, W - M - 10.3, 2.2, [[(eff, {"bold": True, "color": c, "size": 36})], lab], 14, INK, anchor=MSO_ANCHOR.MIDDLE)
    text(s, M, 6.45, W - 2 * M, 0.4, [[("The city: ", {"bold": True}), ("9.4 in its announced mix, 15.6 in what it really planted.", {})]], 15, INK)
    source(s, "Nicol et al. 2026 (SylvCiT); Jost 2006 (effective number of species).")


def old_tag(s, label):
    """Small grey tag on the kept midterm slides, for the one-by-one review; delete once decided."""
    b = box(s, W - 2.3, 0.1, 2.0, 0.32, "#A8A293", radius=0.3, name="REVIEW tag")
    text(s, W - 2.3, 0.1, 2.0, 0.32, label, 11, BG, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    return b


def n_mataro(s):
    """Transfer test with Mataró's own LiDAR crowns (PR #194: ICGC flight 20 Jul 2021, crowns for 87% of 6,657 trees)."""
    head(s, "Transfer: Mataró", "Six plane streets, every plane replaced: new trees' summer shade, % of today's planes")
    R.picture(s, ROOT / "slides/midterm/fig/mataro_streets.png", M, 1.4, 5.9, crop_top=0)
    text(s, 7.5, 1.6, 5.3, 1.6, [[("127% vs 106%", {"bold": True, "color": TREE, "size": 40})],
                                 "median over the six streets; the method wins 6 of 6, by 17–35 points"], 16, INK)
    text(s, 7.5, 3.35, 5.3, 0.8, [[("Runoff: ", {"bold": True}), ("never worse (6 of 6)", {})]], 15, INK)
    text(s, 7.5, 4.1, 5.3, 2.0, [[("Mataró's own recent plantings: ", {"bold": True, "color": MUTED}), ("90%. ", {}),
                                  ("Today's crowns from Mataró's LiDAR (87% of trees).", {})]], 14, MUTED)
    source(s, "Ajuntament de Mataró, arbrat (2026); Overture Maps (ODbL); ICGC, LiDAR 2021.")


def n_florence(s):
    """Florence transfer test (PR #199): Firenze Nova, 10 sites of 200 m, 133 planes; pooled layouts, today's crowns from the
    Comune di Firenze LiDAR 2023. Headline = method with the 9.4 diversity floor (without it 97.5%, but 94% Gleditsia)."""
    head(s, "Transfer: Florence", "Firenze Nova, 10 sites, 133 planes replaced: new trees' summer shade, % of today's planes")
    from pptx.enum.shapes import MSO_SHAPE
    mh = 5.55; mw = mh * 1650 / 1760                                    # map as large as the slide allows (Giovanni 1 Dec)
    pic_h(s, "florence_sites_map_roads", M, 1.3, mh)                    # with Overture streets and a 200 m bar (make_keymaps.py)
    R.picture(s, ROOT / "slides/final/fig/keymap_bcn_fi.png", M + mw - 1.6, 1.36, 1.54, crop_top=0)   # key maps over empty
    R.picture(s, ROOT / "slides/final/fig/keymap_firenze_nova.png", M + 0.06, 1.3 + mh - 1.06, 1.2, crop_top=0)   # corners
    x = M + 6.1
    text(s, x, 1.45, W - M - x, 1.3, [[("92% vs 74%", {"bold": True, "color": TREE, "size": 44})],
                                      "summer shade of the new trees, method (≥ 9.4 species) vs city practice; wins 10 of 10 sites"], 15, INK)
    text(s, x, 3.0, W - M - x, 0.4, "Method, species per tree", 14, MUTED, True)
    for k, (sp, n, c) in enumerate((("Gleditsia triacanthos", 37, TREE), ("Tilia x europaea", 26, RAIN), ("Melia azedarach", 16, HEAT),
                                    ("Tipuana tipu", 11, WARN), ("Grevillea robusta", 8, "#9DB596"), ("other species", 35, GREY))):
        y = 3.45 + k * 0.4
        o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.05), Inches(y + 0.1), Inches(0.2), Inches(0.2))
        o.fill.solid(); o.fill.fore_color.rgb = rgb(c); o.line.fill.background()
        text(s, x + 0.4, y, W - M - x - 0.4, 0.4, [[(sp, {"italic": sp != "other species"}), (f"  {n}", {"color": MUTED})]], 15, INK)
    text(s, x, 5.95, W - M - x, 0.5, "Florence's recent plantings: 63%. Runoff +0.14% for all options.", 12, MUTED)
    source(s, "Comune di Firenze, LiDAR 2023 and Alberi (CC BY 4.0); Life Escapos tree census (CC BY-NC 4.0); Overture Maps (ODbL); "
              "Natural Earth; ISTAT boundaries.")


def n_cobenefits(s):
    """Co-benefits of the Porta layouts (cobenefits_porta.csv, PR #198, post-fix crowns): reported, not optimised.
    City practice = S1b_obs_0 (one draw: the co-benefits are computed on that draw only). Method = balanced S4_s0.50_w0.25_r0.25.
    Carbon: Jucker et al. 2017 allometry from height x crown, x0.5. Pollen: Cariñanos et al. 2014 load; lower bound = unscored
    species count 0, upper bound = top of each scale.
    Survival (Giovanni 30 Nov, from the 17 Nov back-test deck): age-standardised share of each species' city plantings
    2018-2026 still standing in the 2026 Q3 inventory (backtest_survival_species.csv, species with >= 30 plantings),
    averaged over the 366 back-test positions, current layouts (backtest_works_guide_capsmall_positions.csv, post-fix):
    city 83.7%, method (balanced) 86.7%, 97% of method positions covered."""
    head(s, "Co-benefits: reported, not optimised", "Porta, the 832 planes replaced; today = 100, new trees grown to the planes' trunk size")
    w = 7.6
    dumbbell(s, M, 1.5, w, "trees", "Carbon stored", 45.2, 56.0, "City practice", lo=0, hi=110, c=TREE, side=True)
    dumbbell(s, M, 3.35, w, "heart", "Pollen load (unscored species at the top of the scale)", 43.4, 31.9, "City practice", lo=0, hi=110, c=HEAT, side=True)
    dumbbell(s, M, 5.2, w, "sprout", "Expected survival, % still standing (back-test, 26 groups)", 84, 87, "City practice", lo=0, hi=110,
             c=WARN, ref=None, side=True)
    x = M + w + 0.5
    for k, (big, small, c) in enumerate((("+11 pts", "carbon kept by the method over city practice", TREE),
                                         ("< ½", "today's pollen load with any replacement (8–43%): the planes are highly allergenic", HEAT),
                                         ("87% vs 84%", "survival of the species chosen, from the city's own records: the method does not pick fragile trees", WARN))):
        y = 1.5 + k * 1.85
        box(s, x, y, W - M - x, 1.35, tint(c, 0.10))
        text(s, x + 0.25, y, W - M - x - 0.4, 1.35, [[(big, {"bold": True, "color": c, "size": 26})], small], 13, INK,
             anchor=MSO_ANCHOR.MIDDLE)
    source(s, "Jucker et al. 2017 (carbon from height and crown); Cariñanos et al. 2014 (pollen); ICGC, LiDAR 2021; "
              "Open Data BCN, arbrat viari 2018–2026 (survival).")


def n_city(s):
    """Whole city (PR #212, city_lp.py --all): every plane in 67 barris replaced, one city-wide 15% cap, city palette.
    Balanced layout S4_s0.50_w0.25_r0.25 (user, 28 Nov): citylp_city_balanced.csv (citylp_balanced.py); map make_citywide_all.py --balanced.
    Costs: 39,133 trees, 185-1,070 EUR each (cost_per_layout.csv, PR #239); gain (16,927,244 - 15,321,828) m2h / 6 / 39,133 = 6.8 m2 per tree."""
    from pptx.enum.shapes import MSO_SHAPE
    head(s, "The whole city", "Every plane in 70 barris replaced, one city-wide 15% cap, balanced layout")
    pic_h(s, "city_all_map", M, 1.3, 4.75, 4.6)
    y = 6.05
    text(s, M, y - 0.05, 4.6, 0.3, "Gain over city practice (points)", 11, MUTED, True)
    for k, c in enumerate(("#D7DBD0", "#B8C4B3", "#9AAC95", "#7D9579", "#5D7E5C", "#3F663E")):
        box(s, M + k * 0.32, y + 0.3, 0.32, 0.18, c, radius=0)
    for v, al in (("0", PP_ALIGN.LEFT), ("19", PP_ALIGN.RIGHT)):     # numbers under the ramp's two ends (Giovanni 8 Dec)
        text(s, M, y + 0.5, 1.92, 0.25, v, 10, MUTED, align=al, anchor=MSO_ANCHOR.TOP)
    for k, (c, lab) in enumerate((("#967837", "below practice"), ("#9E8274", "no planes: trees added"))):
        yy = y + 0.3 + k * 0.28
        o = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(M + 2.2), Inches(yy), Inches(0.18), Inches(0.18))
        o.fill.solid(); o.fill.fore_color.rgb = rgb(c); o.line.fill.background()
        text(s, M + 2.45, yy - 0.04, 2.2, 0.26, lab, 10, MUTED, anchor=MSO_ANCHOR.MIDDLE)
    x = M + 5.2
    text(s, x, 1.35, W - M - x, 0.4, "Summer shade of the whole city, % of today", 15, INK, True)
    # bar colours = the scenario colour code (method TREE, S1a GREY, S1b RAIN), Giovanni 9 Dec
    bars(s, x - 0.1, 1.75, W - M - x + 0.1, 1.75, ["Method", "City announced mix", "City practice"], [90.0, 83.3, 81.7],
         [TREE, GREY, RAIN], axis_min=60, axis_max=108).has_title = False
    for k, (big, small) in enumerate((("65 of 68", "barris where the method beats city practice (1 tie)"),
                                      ("5.2 vs 6.3", "effective species, method vs city practice"))):
        text(s, x + k * 3.6, 3.6, 3.4, 1.1, [[(big, {"bold": True, "color": TREE, "size": 30})], small], 13, INK)
    # budget box removed (Giovanni 9 Dec): the budget slide (n_impact) already carries 10 M€, 8,500 replacements, +6 ha
    text(s, x, 4.9, W - M - x, 0.5, "Winter shade 105% of today (city practice 96%). Sants, Vilapicina: city-wide plan only, no barri comparison (grey). No planes in la Clota, Ciutat Meridiana, Torre Baró: 843 trees added in free spots (not in the totals).", 11, MUTED)
    source(s, "Open Data BCN, arbrat viari and barri outlines; ICGC, LiDAR 2021; Pla director de l'arbrat 2017–2037.")


def n_cost(s):
    head(s, "Cost of each action", "Direct cost per tree; the method changes the species, not the number of works")
    rows = [("circle-check", "Keep", 44, 44, "~44 €", TREE), ("circle-plus", "Add", 260, 260, "~260 €", TREE),
            ("refresh-ccw", "Replace", 185, 1070, "185–1,070 €", HEAT), ("move", "Move a young tree", 700, 3060, "700–3,060 €", WARN)]
    x0, x1, vmax = M + 3.4, W - M - 1.9, 3200
    px = lambda v: x0 + (x1 - x0) * v / vmax
    for k, (ic, lab, lo, hi, txt, c) in enumerate(rows):
        y = 1.6 + k * 0.85
        ico(s, ic, c, M, y + 0.05, 0.42)
        text(s, M + 0.6, y, 2.7, 0.55, lab, 17, c, True, anchor=MSO_ANCHOR.MIDDLE)
        box(s, x0, y + 0.24, x1 - x0, 0.06, "#DCD8CE", radius=0)
        box(s, px(lo) - 0.06, y + 0.12, max(px(hi) - px(lo), 0) + 0.12, 0.3, c, radius=0.5)
        text(s, px(hi) + 0.15, y, 1.9, 0.55, txt, 15, INK, True, anchor=MSO_ANCHOR.MIDDLE)
    y = 1.6 + 4 * 0.85
    ico(s, "circle-x", MUTED, M, y + 0.05, 0.42)
    text(s, M + 0.6, y, W - 2 * M - 0.6, 0.55, [[("Move a mature plane: ", {"bold": True, "color": MUTED}), ("no published price", {})]], 15, INK,
         anchor=MSO_ANCHOR.MIDDLE)
    text(s, M, 5.85, W - 2 * M, 0.7, [[("Same trees replaced as the city: same works, same cost. ", {"bold": True}),
         ("Not yet priced: four years of watering, moving a lamp.", {"color": MUTED})]], 15, INK)
    source(s, "Parcs i Jardins de Barcelona, pers. comm. (7 Dec 2026); CYPE, Generador de precios; Diputació de Barcelona, Catàleg 2024–2027; Ajuntament d'Arenys de Mar.")


def n_impact(s):
    head(s, "What a budget buys", "Real projects, and what the same money does with the method")
    text(s, M, 1.5, 5.6, 0.45, "Street projects the city approved (incl. VAT)", 16, INK, True)
    for k, (name, v) in enumerate((("Santapau", 1.10), ("Desfar", 0.56), ("Santapau + Emili Roca + Desfar", 2.3))):
        y = 2.05 + k * 0.75
        text(s, M, y, 3.0, 0.55, name, 14, INK, anchor=MSO_ANCHOR.MIDDLE)
        box(s, M + 3.0, y + 0.12, 2.4 * v / 2.3, 0.32, RAIN, radius=0)
        text(s, M + 3.1 + 2.4 * v / 2.3, y, 1.2, 0.55, f"{v:.2g} M€", 14, RAIN, True, anchor=MSO_ANCHOR.MIDDLE)
    x = 7.0
    for k, (big, small, c) in enumerate((("≈ 1,950 m²", "more shaded ground on summer afternoons in Porta, if the 513 planes the city plans to change followed the method: same cost, same diversity", TREE),
                                         ("≈ 8,500", "replacements with 10 M€ at ~1,170 € each (tree + wider pit)", HEAT),
                                         ("≈ 6 ha", "more shaded ground for the same 10 M€, at the whole city's gain per tree (6.7 m²)", TREE))):
        y = 1.5 + k * 1.55
        box(s, x, y, W - M - x, 1.4, tint(c, 0.10))
        text(s, x + 0.25, y, W - M - x - 0.4, 1.4, [[(big, {"bold": True, "color": c, "size": 24})], [(small, {"size": 12})]], 12, INK,
             anchor=MSO_ANCHOR.MIDDLE)
    text(s, M, 4.6, 5.9, 1.3, [[("Extra cost per m² of shade gained: ", {"bold": True}), ("≈ 0. ", {"bold": True, "color": TREE}),
         ("The gain comes from the choice of species; shade, not yet felt temperature.", {})]], 15, INK)
    source(s, "Butlletí Oficial de la Província de Barcelona (project approvals, 2025); BIMSA; CYPE; Diputació de Barcelona; Open Data BCN, arbrat viari.")


def n_utci(s):
    """Infrared City UTCI over Porta (PR #217, #219): mean 12-17 h CEST, 15 July, cells within 4 m of the planes.
    databases/barcelona/infrared_utci_porta.csv: S0 28.343, S1b 28.579, balanced 28.459; vs the city plan (S1c) near its 513
    positions -0.24 C (plot_infrared_porta.py). Threshold: Ladybug vs ENVI-met UTCI MBE 0.8-2.3 C (Mannucci et al. 2025)."""
    head(s, "Felt temperature: Porta", "UTCI with Infrared City, mean 12–17 h on 15 July, near the 832 planes")
    fig = ROOT / "slides/final/fig/infrared_utci_porta_grid.png"   # maps on top, method minus each below (Giovanni 9 Dec)
    from PIL import Image
    if not fig.exists():                                            # until the OMEN renders it: the four maps, numbers below
        fig = ROOT / "slides/final/fig/infrared_utci_porta_plan.png"
        iw, ih = Image.open(fig).size
        w = W - 2 * M
        h = w * ih / iw
        R.picture(s, fig, M, 1.25, w, crop_top=0)
        y = 1.25 + h + 0.1
        for k, (big, small) in enumerate((("−0.12 °C", "method vs city practice"),
                                          ("−0.24 °C", "method vs the city's own plan, at its 513 positions"))):
            text(s, M + k * 5.0, y, 5.0 + k * 2.2, 0.55, [[(big, {"bold": True, "color": TREE, "size": 24}), ("  " + small, {})]], 14, INK,
                 anchor=MSO_ANCHOR.MIDDLE)
        text(s, M, y + 0.6, W - 2 * M, 0.4, "Below the 0.8 °C gap between two UTCI models: same direction as shade, size not proven.", 14, MUTED)
        source(s, "Infrared City; Mannucci et al. 2025 (Ladybug vs ENVI-met); ICGC, LiDAR 2021; Open Data BCN, arbrat viari; "
                  "city plan: Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona.")
        return
    iw, ih = Image.open(fig).size
    h = 5.05
    w = min(h * iw / ih, W - 2 * M)
    h = w * ih / iw
    x0, y0 = (W - w) / 2, 1.35
    R.picture(s, fig, x0, y0, w, crop_top=0)
    from infrared_grid_fig import cell4
    cx0, cy0, cx1, cy1 = cell4()                                    # empty bottom-right cell, infrared_grid_fig.draw()
    tx, ty, tw, th = x0 + w * cx0, y0 + h * (1 - cy1) + 0.1, w * (cx1 - cx0), h * (cy1 - cy0) - 0.1
    text(s, tx, ty, tw, th, [[("−0.12 °C", {"bold": True, "color": TREE, "size": 20})], [("method vs city practice", {})], [("", {"size": 5})],
                             [("−0.24 °C", {"bold": True, "color": TREE, "size": 20})], [("method vs the city's own plan, at its 513 positions", {})],
                             [("", {"size": 5})],
                             [("Below the 0.8 °C gap between two UTCI models: same direction as shade, size not proven.", {"color": MUTED, "size": 10})]],
         12, INK, anchor=MSO_ANCHOR.MIDDLE)
    source(s, "Infrared City; Mannucci et al. 2025 (Ladybug vs ENVI-met); ICGC, LiDAR 2021; Open Data BCN, arbrat viari; "
              "city plan: Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona.")


def n_limits(s):
    head(s, "Limits and assumptions", "What the method takes as given")
    rows = [("tree-deciduous", "New trees at today's size", "each species at its median Barcelona crown (LiDAR); growth not modelled", TREE),
            ("thermometer-sun", "Heat = shade on a hot day", "a fast proxy, checked with Ladybug and Infrared City, not a full simulation per layout", HEAT),
            ("droplets", "One interception rate", "1.75 mm per unit of leaf area; species rates do not change the ranking", RAIN),
            ("cloud-rain", "Runoff barely moves", "differences are below what the model resolves: runoff is a do-no-harm check", RAIN),
            ("map-pin", "Free spots are an upper bound", "no open data on underground services; conditional spots need a field check", WARN),
            ("chart-pie", "15% cap read locally", "the city applies it city-wide, maybe per district later; street trees only", MUTED)]
    for k, (ic, b, t, c) in enumerate(rows):
        x, y = M + (k % 2) * 6.2, 1.6 + (k // 2) * 1.6
        box(s, x, y, 6.0, 1.45, tint(c, 0.10))                       # coloured tiles, as the results slide (Giovanni 9 Dec)
        ico(s, ic, c, x + 0.25, y + 0.45, 0.55)
        text(s, x + 1.05, y, 4.8, 1.45, [[(b, {"bold": True, "color": c, "size": 17})], t], 14, INK, anchor=MSO_ANCHOR.MIDDLE)
    source(s, "Anys & Weiler 2024; ICGC, LiDAR 2021; Ladybug Tools; Infrared City; " + BCN)


def n_vision(s):
    head(s, "Next steps, further out", "From replacing a tree to planning the whole urban forest")
    rows = [("trees", "Every tree", "not only the replaced ones: all street, park and square trees, kept, moved or added", TREE),
            ("ruler", "Tree pits", "pit size and soil volume: how big each tree can grow and how much water reaches its roots", WARN),
            ("shovel", "Soil type", "infiltration by soil class instead of one value for all of Porta", RAIN),
            ("thermometer-sun", "Evapotranspiration", "cooling from the water trees give back to the air, not only from shade", HEAT)]
    for k, (ic, t, d, c) in enumerate(rows):
        x = M + k * 3.1
        box(s, x, 1.6, 2.9, 4.4, tint(c, 0.10))
        ico(s, ic, c, x + 0.3, 1.9, 0.7)
        text(s, x + 0.3, 2.8, 2.55, 3.1, [[(t, {"bold": True, "color": c, "size": 18})], d], 15, INK)   # 18 pt: "Evapotranspiration" on one line
    text(s, M, 6.2, W - 2 * M, 0.5, "Same core, more layers: each one becomes a new input or a new objective for the optimiser.", 16, INK, True)


def n_why_replace(s):
    """Why a tree is replaced (Giovanni 1 Dec: recovered from the 17 Nov methodology deck, make_deck_method_17nov.why_replace).
    Order: Parcs i Jardins 2004 §2.4.2 and Pla de gestió 2005 §3.4.2; shares from replacement_clusters.py (35 inventories)."""
    head(s, "Why a tree is replaced", "The city's own order: street works come last, and most trees are replaced one by one")
    cw = (W - 2 * M - 2 * 0.35) / 3
    x = [M + k * (cw + 0.35) for k in range(3)]
    for k, (hd, c) in enumerate((("The city's order (plane, elm)", INK), ("What the city did, 2018–2026", TREE),
                                 ("So the tool", WARN))):
        box(s, x[k], 1.55, cw, 4.75, tint(c, 0.08))
        text(s, x[k] + 0.3, 1.72, cw - 0.6, 0.5, hd, 16, c, True)
    for k, o in enumerate(["Road-safety problems", "Dead", "Unrecoverable or declining", "To unify a stretch",
                           "Street works"]):
        y, last = 2.35 + k * 0.68, k == 4
        box(s, x[0] + 0.3, y, cw - 0.6, 0.55, tint(HEAT, 0.18) if last else "#FFFFFF", line=HEAT if last else None)
        text(s, x[0] + 0.45, y + 0.1, cw - 0.9, 0.4, [[(f"{k + 1}  ", {"bold": True, "color": HEAT if last else MUTED}),
                                                       (o, {"bold": last})]], 14, INK)
    text(s, x[0] + 0.3, 5.75, cw - 0.6, 0.5, "A project is an occasion to replace a tree that already qualifies.", 13, MUTED)
    for k, (big, small) in enumerate((("47%", "of 11k replacements stand alone"),
                                      ("8%", "in groups of ten or more: 57 groups in 8.5 years"),
                                      ("53%", "of the trees around those groups are kept (median, an upper bound)"))):
        y = 2.35 + k * 1.2
        text(s, x[1] + 0.3, y, cw - 0.6, 0.6, big, 32, TREE, True)
        text(s, x[1] + 0.3, y + 0.6, cw - 0.6, 0.5, small, 14, INK)
    text(s, x[2] + 0.3, 2.35, cw - 0.6, 3.6,
         [[("Takes the trees that must go as an input: ", {"bold": True}), ("it does not choose them.", {})],
          [("Each tree: ", {"bold": True}), ("keep (default), move, replace; plus new trees in free spots.", {})],
          [("“Replace all” ", {"bold": True}), ("is the worst case, not the rule.", {})]], 15, INK)
    source(s, "Parcs i Jardins, Arbrat viari: selecció d'espècies (rev. 2004) §2.4.2; Pla de gestió de l'arbrat viari de Barcelona "
              "(2005) §3.4.2; Open Data BCN, 35 quarterly street-tree inventories 2018–2026.")


def n_piquer_map(s):
    """C. Piquer on the map (Giovanni 1 Dec): group 4506, removed / city / method (balanced), area_map() in make_backtest_deck.py.
    Per tree 28 / 12 / 19 m2h summer shade = 44% and 67% of the removed trees (backtest_works_guide_capsmall.csv)."""
    head(s, "C. Piquer on the map", "The same 11 positions: what was removed, what the city planted, what the method picks")
    R.picture(s, ROOT / "slides/fig_backtest/map_piquer.png", M, 1.4, W - 2 * M, crop_top=0)
    source(s, "Buildings: Ajuntament de Barcelona, Mapa base topogràfic 1:1000. Trees: Open Data BCN, arbrat viari; crowns at equal "
              "trunk size from ICGC, LiDAR 2021. Grey = trees kept.")


def utci_site(s, g, title, sub, n, w_m, h_m, vals, delta, note):
    """One Infrared City slide per project (Giovanni 1 Dec): method minus city map, same colours as the Porta difference map.
    Run on the OMEN, infrared_backtest.py (60 tokens for both); mean UTCI 12-17 h CEST, 15 July, cells within 4 m of the
    positions; maps make_infrared_projects.py."""
    head(s, title, sub)
    sq = ROOT / f"slides/final/fig/infrared_{g}_diff_sq.png"       # square map, wider context (Giovanni 9 Dec)
    if sq.exists():
        w_m = h_m = 230                                              # = SQ_M in make_infrared_projects.py
    tall = h_m >= w_m
    mw, mh = (5.4 * w_m / h_m, 5.4) if tall else (7.4, 7.4 * h_m / w_m)
    R.picture(s, sq if sq.exists() else ROOT / f"slides/final/fig/infrared_{g}_diff.png", M, 1.4, mw, crop_top=0)
    sc = mw / w_m
    lx, ly = (M + mw + 0.4, 5.6) if tall else (M, 1.55 + mh)        # legend: beside a tall map, under a wide one
    R.picture(s, ROOT / "slides/final/fig/infrared_diff_legend.png", lx, ly, 2.6, crop_top=0)
    bar = s.shapes.add_connector(1, Inches(lx + 2.9), Inches(ly + 0.2), Inches(lx + 2.9 + 20 * sc), Inches(ly + 0.2))
    bar.line.color.rgb, bar.line.width = rgb(INK), Pt(2.5)
    text(s, lx + 2.9, ly + 0.25, 1.2, 0.3, "20 m", 11, MUTED)
    text(s, lx + 2.9 + 20 * sc + 0.9, ly + 0.05, 2.2, 0.6, ["○ replaced position"] + (["- - area computed"] if sq.exists() else []), 11, MUTED)
    x = M + mw + 0.6 if tall else M + mw + 0.5
    text(s, x, 1.5, W - M - x, 1.2, [[(delta, {"bold": True, "color": TREE, "size": 44})],
                                     f"felt temperature, method vs city practice, near the {n} positions"], 15, INK)
    for k, (lab, v, c) in enumerate(zip(("Before the works", "City practice", "Method"), vals, (MUTED, RAIN, TREE))):
        text(s, x, 3.0 + k * 0.45, W - M - x, 0.4, [[(f"{lab}  ", {}), (f"{v:.1f} °C", {"bold": True, "color": c})]], 15, INK)
    text(s, x, 4.5, W - M - x, 1.0, note, 13, MUTED)
    source(s, "Infrared City (UTCI, 15 July 12–17 h, mean within 4 m); Mannucci et al. 2025; Mapa base topogràfic 1:1000; "
              "Open Data BCN; ICGC, LiDAR 2021.")


def n_utci_rio(s):
    utci_site(s, 6128, "Felt temperature: Av. Rio de Janeiro", "Infrared City, method minus city practice: blue = cooler with the method",
              22, 76, 176, (27.914, 27.590, 27.145), "−0.45 °C",
              "Below 0.8 °C, the gap between two UTCI models: the direction holds, the size is not proven.")


def n_utci_piquer(s):
    utci_site(s, 4506, "Felt temperature: C. Piquer", "Infrared City, method minus city practice: blue = cooler with the method",
              11, 99, 55, (26.852, 27.189, 27.057), "−0.13 °C",
              "Both new plantings are warmer than the trees removed: young, small crowns. Below 0.8 °C: direction, not size.")

def n_piquer(s):
    """Before/after Street View of a documented works group (Giovanni 1 Dec: public deck). Group 4506, C. Piquer, el Poble-sec,
    11 positions, Robinia -> Pyrus (backtest_works_sources.csv, Betevé 3 Mar 2022). Shares = summer shade of the new trees as %
    of the removed trees' (backtest_works_guide_capsmall.csv, post-fix): city 44.2%, method balanced 67.5%."""
    head(s, "Before and after: C. Piquer, Poble-sec", "A real street project, 2022–2024: Robinia removed, Pyrus planted")
    for k, (f, lab) in enumerate((("before", "Before, Jan 2022"), ("after", "After, Aug 2024"))):
        x = M + k * 6.2
        text(s, x, 1.4, 5.9, 0.35, lab, 14, INK, True)
        R.picture(s, ROOT / f"slides/final/fig/streetview_piquer_{f}.jpg", x, 1.8, 5.9, crop_top=0)
    text(s, M, 5.1, W - 2 * M, 1.3, [[("Before: ", {"bold": True}), ("mature trees with crowns up to the first-floor balconies.", {})],
                                     [("After: ", {"bold": True}), ("one row of young Pyrus calleryana, a small species, as the city's rules "
                                                                    "allow on this sidewalk.", {})],
                                     [("Same 11 positions: ", {"bold": True, "color": TREE}),
                                      ("the city's trees give 44% of the removed trees' summer shade, the method's 67%.", {"color": TREE})]], 15, INK)
    source(s, "Google Street View, Jan 2022 / Aug 2024 © Google; Betevé, 3 Mar 2022 (works); Open Data BCN, arbrat viari; ICGC, LiDAR 2021.")


def n_utci_sure(s):
    """From the 1 Dec review (r_sure), added to the full deck (Giovanni 1 Dec). Diff map = method minus city practice
    (infrared_utci_porta_diff.png, PR #217); the plan comparison is an aggregate number only."""
    head(s, "Felt temperature: how sure are the degrees?", "Where the method is cooler than city practice (blue)")
    R.picture(s, ROOT / "slides/review_1dec/fig/infrared_utci_porta_diff.png", M, 1.3, 4.2, crop_top=0)
    x = M + 4.7
    for k, (big, small, c) in enumerate((("−0.12 °C", "method vs city practice, near the 832 planes", TREE),
                                         ("−0.24 °C", "method vs the city's own plan, near its 513 positions, same diversity", TREE),
                                         ("< 0.8 °C", "every difference is below the gap between two UTCI models (Ladybug vs ENVI-met): "
                                          "same direction as the shade proxy, size not proven", MUTED))):
        text(s, x, 1.4 + k * 1.55, W - M - x, 1.4, [[(big, {"bold": True, "color": c, "size": 30})], small], 15, INK)
    source(s, "Infrared City; Mannucci et al. 2025 (Ladybug vs ENVI-met, UTCI MBE 0.8–2.3 °C); ICGC, LiDAR 2021.")


SLIDES = [
    (n_question, "My question: when a project must replace trees, can a method inside the city's rules choose species and positions so that shade and rain interception improve, or at least do not get worse, against the city's practice and against today? H1: no worse than the city, better in summer, and no more winter shade than today. H2: heat and runoff want different species."),
    (n_heat, "The heat module asks where the sun hits the street each hour, how much of it each crown stops, and counts summer shade as a gain and winter shade as a cost, because evergreen crowns that shade in summer also take the winter sun. I checked it against felt temperature with Ladybug and Infrared City."),
    (n_scenarios, "Every scenario uses the same streets and the same tree positions: only the species change. Today, three versions of the city's choice, the old table, which I cite, and the method."),
    (n_porta, "In Porta, replacing the 832 planes, the city's practice keeps about 98% of today's summer shade; the method gives 103%. In winter the method casts 98% of today's shade against 106%. Runoff stays the same."),
    (n_cityplan, "The city has a per-tree plan for 513 Porta planes. At the same diversity, the method gives 101% of today's summer shade against the plan's 98%, with more winter sun and equal runoff."),
    (n_backtest, "I went back to 26 places where the city really replaced a group of trees. With the same positions, the method gives more shade in 23 of them, 1.7 times the shade per tree, and never more runoff."),
    (n_effective, "To count diversity I use the effective number of species: how many equally common species a mix is worth. Ten species in equal shares are worth ten; ten species with one at ninety percent are worth fewer than two."),
    (n_diversity,"Diversity is cheap: matching the city's announced mix costs a fifth of a point of shade; at the city's practice diversity the top species falls from 45% to 21% of the replacements; and even at twenty effective species the method stays above the city's practice."),
    (n_mataro, "Does it travel? In Mataró, replacing every plane on six streets, the method gives 127% of today's planes' summer shade against 106% for the city's practice (median of the six streets), and wins all six streets by 17 to 35 points. Mataró's own recent plantings would give 90%. Today's crowns come from Mataró's own LiDAR. Florence follows."),
    (n_cost, "Each action has a price: keeping a tree about 44 euros, adding one about 260, replacing one 185 to 1,070, moving a young tree 700 to 3,000. The method replaces the same trees as the city, so the works and the cost are the same."),
    (n_impact, "Real projects cost one to two million euros. If the 513 planes the city plans to change in Porta followed the method, about 1,950 square metres more ground would be shaded on summer afternoons, for the same money. With ten million euros, about 8,500 replacements and, at the whole city's gain per tree, about six hectares more shaded ground on summer afternoons than the city's practice, at no extra cost."),
    (n_stakeholders,"Who does what in a Barcelona street project. The Ajuntament pays and approves, the District promotes, BIMSA runs the investment and commissions the design. The designer uses the tool, with the utilities' service plans. Parcs i Jardins decides the species and checks every project with trees: 93 green technicians, 21 senior and 72 mid-level. So the agronomists are already in the process. The tool does not replace them: it gives them and the designer the same rules and numbers to compare. The neighbours comment during the public exhibition and get the shade."),
    (n_contribution, "What the results say: in Porta, same spots and same works, two thirds of the gain come from the wider palette and a quarter from choosing species; at the city's own diversity the method still gains; it holds in 23 of 26 real replacements, in Mataró and in Florence; runoff does not move, so it stays a do-no-harm check."),
    (n_limits, "These are the limits: new trees at today's size, heat as shade checked with felt temperature, one interception rate, runoff that barely moves, free spots as an upper bound, and the cap on street trees only."),
    (n_context_maps, "Barcelona replaced almost eleven thousand street trees in eight years, one at a time. The plan caps any species at fifteen percent, but says nothing about where. Porta's canopy is twenty percent, the target thirty."),
    (n_crowns, "Same trunk, different crowns: at the plane's trunk size, the thirty species cast very different shade."),
    (n_barri, "Why Porta: I wrote the rule before ranking. Flood hazard, heat and planes all above the city's sixtieth percentile; Porta comes first."),
    (n_porta_site, "Porta: 84 hectares, 2,825 street trees, 832 of them planes. Its canopy is twenty percent; street trees hold less than half of it, so they alone cannot reach thirty: the choice of species is what is left."),
    (n_species30, "These are the thirty species left after the screening."),
    (n_spots, "Of 267 candidate spots in Porta, 153 are free, 103 need a field check on underground services, and 11 are blocked."),
    (n_practice, "The baseline is not a rule but what the city really planted; the same rules apply to both, and switching a rule off shows what it costs."),
    (n_vision, "Further out, the idea grows: from replaced trees to every tree in the city, with tree pits, soil type and evapotranspiration as new layers of the same core."),
    (n_species30b, "The same thirty species from the side, at one scale, next to a person."),
    (n_obstacles, "The conditional spots: signs, lamps, crossings and bollards a project can move, and underground services that need a field check."),
    (n_water, "Where the water goes in Porta: the flow paths from the terrain and the city's flood hotspots."),
    (n_runoff, "The runoff module: the design storm falls on a one-metre grid; crowns hold water, the soil takes some, the rest flows downhill to the flood spots."),
    (n_cobenefits, "The tool also reports co-benefits, without optimising them. Once the new trees are grown, the method stores 56% of today's carbon against 45% for city practice. Pollen falls with any replacement, because the planes are highly allergenic: between 8 and 43% of today, depending on how unscored species count; the ranking between method and practice flips with that choice, so I do not claim it."),
    (n_florence, "And in Florence: in Firenze Nova, ten sites with 133 planes, the method at the city's announced diversity gives 92% of today's planes' summer shade, against 74% for city practice and 63% for Florence's own recent plantings. Without the diversity floor it reaches 97.5%, but almost all one species, so the floor stays. Runoff rises slightly for every option, 0.14% for the method."),
    (n_utci, "Is more shade a cooler street? Infrared City computed felt temperature over all of Porta. Near the planes, today is 28.3 degrees, the city's practice 28.6, the method 28.5: the method is 0.12 degrees cooler than practice, and 0.24 degrees cooler than the city's own plan where the plan changes the trees. These differences are smaller than the gap between two simulation models, so they confirm the direction, not the size."),
    (n_city, "Then the whole city: every plane in 67 barris replaced, with one fifteen percent cap for the city. With the balanced layout, as in Porta, the method keeps 90% of today's summer shade, against 81% for the city's practice and 83% for its announced mix, and wins in 64 of 67 barris. It uses fewer effective species, 5.1 against 6.3, and casts 5% more winter shade than today. Same replacements, same cost, 7 to 42 million euros; every ten million buys about six hectares more summer shade than the city's practice. Watering and the value of the trees cut are not included."),
    (n_piquer, "Before and after on a real street project."),
    (n_utci_sure, "How sure are the degrees?"),
    (n_why_replace, "Why a tree is replaced."),
    (n_piquer_map, "The same street on the map."),
    (n_utci_rio, "Felt temperature on Av. Rio de Janeiro."),
    (n_utci_piquer, "Felt temperature on C. Piquer."),
]


def divider(s, title):
    """Chapter divider: one word on a plain page, so the audience knows where the story is."""
    text(s, M, 2.9, W - 2 * M, 1.2, title, 44, TREE, True, name="Title")


# Narrative order (26 Nov, after Giovanni's review). NEW N1-N22 = SLIDES above; OLD M1-M15 = midterm; OLD B1-B9 = midterm backup.
ORDER = ["OLD M1", "NEW N15", "NEW N33", "NEW N16",                                   # problem: replacements one by one, crowns differ
         "§The gap", "OLD M4",
         "§The question", "NEW N1", "OLD M6", "NEW N12",                    # question, what is fixed/free, who decides
         "§The method", "OLD M7", "NEW N17", "NEW N18",                     # overview, then the study area (30 Nov: moved here)
         "OLD M8", "OLD B4", "NEW N19", "NEW N23",                          # screening, HiGHS, 30 species
         "OLD M9", "NEW N20", "NEW N24",                                    # rules, spots
         "NEW N2", "NEW N26", "NEW N25", "OLD M11", "OLD M12", "OLD B1",    # heat, runoff, flow map, bucket, hill, triangle
         "NEW N3", "NEW N21",                                               # scenarios, city practice
         "§Results", "NEW N4", "NEW N5", "NEW N29", "NEW N32", "NEW N6", "OLD B8", "NEW N35", "NEW N34", "NEW N36", "NEW N31",     # Porta, city plan, UTCI, back-test, Rio de Janeiro
         "NEW N7", "NEW N8", "NEW N27",                                     # diversity explained, its cost, co-benefits
         "NEW N30", "OLD B5", "NEW N9", "NEW N28",                          # whole city, Mataró (why, result), Florence
         "§In practice", "NEW N10", "NEW N11",                              # cost, 10 M€
         "§Conclusions", "NEW N13", "NEW N14", "NEW N22", "OLD M15"]        # results read, limits, further out, next + thanks
# 30 Nov (Giovanni: "a complete argument"): speaker notes come from slides/final/speech_final.md, one section per tag.
# Removed in the review (26 Nov): replaced by a new slide, or the appendix.
DROPPED = {"OLD M2", "OLD M3", "OLD M10", "OLD M13", "OLD M5", "OLD M14", "OLD B2", "OLD B3", "OLD B6", "OLD B7", "OLD B9"}


def build(prs=None, tags=True):
    """Build the deck; with prs, append to it (combined deck, make_combined_1dec.py) and return {tag: slide} without saving."""
    own = prs is None
    if own:
        OUT.mkdir(exist_ok=True)
        prs = Presentation()
        prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    tagmap = {}
    import make_midterm_pechakucha as MT
    import re
    md = (ROOT / "slides/midterm/script.md").read_text(encoding="utf-8")
    says = re.findall(r'^\*\*Say \(\d+ words\):\*\* "(.+)"$', md, re.M)
    old = [(fn, f"OLD M{k + 1}", n) for k, (fn, n) in enumerate(zip(MT.SLIDES, says))]
    old += [(fn, f"OLD B{k + 1}", n) for k, (fn, n) in enumerate(MT.BACKUP)]

    def b1_postneedle(s, fn=MT.BACKUP[0][0]):
        """OLD B1 with the tool screenshots retaken after the needle-tree fix (slides/final/fig/tool/)."""
        keep, MT.FIG = MT.FIG, ROOT / "slides/final/fig/tool"
        try:
            fn(s)
        finally:
            MT.FIG = keep
    old = [(b1_postneedle if t == "OLD B1" else f, t, n) for f, t, n in old]

    def m15_final(s):
        """OLD M15 (Next / thank you) for the defence: Mataró is done with its own LiDAR (PR #194)."""
        MT.s1_photo(s)
        text(s, 0.75, 1.3, 7.4, 1.0, "Next", 54, BG, True, name="Title")
        text(s, 0.75, 2.5, 7.2, 2.6, ["Felt temperature inside the tool, per project", "Utility plans: which spots are really free"], 22, BG)
        text(s, 0.75, 5.1, 7.2, 0.8, "Thank you.", 22, BG, True)
        text(s, 0.75, 6.2, 11.0, 0.4, "Giovanni Volpe - MaCAD, IAAC - Thesis defence", 16, "#CFC9BC", name="Mono")
    old = [(m15_final, t, "Two steps come next: felt temperature inside the tool, so each project can check that more shade means "
            "a cooler street; and the utility plans, to see which spots are really free. Thank you.") if t == "OLD M15" else (f, t, n) for f, t, n in old]
    speech = {}
    for sec in re.split(r"^## ", (ROOT / "slides/final/speech_final.md").read_text(encoding="utf-8"), flags=re.M)[1:]:
        head_, body = sec.split("\n", 1)
        speech[head_.split(" · ")[0].strip()] = " ".join(body.split())
    pool = {f"NEW N{k + 1}": (f, n) for k, (f, n) in enumerate(SLIDES)}
    pool.update({t: (f, n) for f, t, n in old})
    seq = []
    for item in ORDER:
        if item.startswith("§"):
            seq.append((lambda s, t=item[1:]: divider(s, t), speech.get(item, ""), None))
        else:
            f, n = pool.pop(item)
            seq.append((f, speech.get(item, n), item))
    assert set(pool) == DROPPED, set(pool) ^ DROPPED
    for fn, note, tag in seq:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = rgb(BG)
        fn(s)
        if tag:
            tagmap[tag] = s
        if tag and tags:
            old_tag(s, tag.replace("NEW ", "").replace("OLD ", "OLD "))
        for shp in s.shapes:
            if shp.name in ("Mono", "Sources"):
                for p in shp.text_frame.paragraphs:
                    for r in p.runs:
                        r.font.name = R.MONO
        for shp in s.shapes:                                            # the midterm title slide, reused for the defence
            if shp.has_text_frame and "Thesis midterm" in shp.text_frame.text:
                for p in shp.text_frame.paragraphs:
                    for r in p.runs:
                        r.text = r.text.replace("Thesis midterm", "Thesis defence")
        page_number(s)
        s.notes_slide.notes_text_frame.text = note
    if not own:
        return tagmap
    out = OUT / "shade_and_sponge_final_new.pptx"
    prs.save(out)
    print("wrote", out.relative_to(ROOT), f"({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
