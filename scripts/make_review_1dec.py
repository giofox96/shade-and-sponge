"""Critical review of the results, 1 Dec 2026 (tutor feedback 24 Nov, W1): questions for Angelos, not a presentation.
Each slide: one result, its critical reading, one question. Same helpers, palette and figures as the final deck.
Numbers: thesis/results_numbers.md, databases/barcelona/cost_per_layout.csv, citylp_city_balanced.csv / citylp_summary.csv (67 barris, balanced layout; summer 88.9 / winter 99.6
is the S4_s0.50_w0.50_r0.00 row summed over citylp/tool_v0_citylp_<slug>.csv),
gain decomposition PR #193 (Porta, m2h: palette 13,859, species 5,269, placement 916), proxy vs Ladybug notes/methodology.md l.74.
Output: slides/review_1dec/review_1dec.pptx. Run from scripts/: python make_review_1dec.py
"""
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches
from make_rm_personal import ico, ROOT, INK, MUTED, BG, HEAT, RAIN, TREE, WARN, W, H, M, rgb, tint, text, box, head, source
from make_midterm_pechakucha import page_number
from make_final_new import pic_h, GREY

OUT = ROOT / "slides/review_1dec"
FIG = OUT / "fig"


def question(s, q, y=5.55, x=M):
    """The question for Angelos: one accent box at the bottom."""
    box(s, x, y, W - M - x, 1.15, tint(WARN, 0.14))
    ico(s, "circle-help", WARN, x + 0.25, y + 0.33, 0.48)
    text(s, x + 0.95, y, W - M - x - 1.15, 1.15, q, 17, INK, True, anchor=MSO_ANCHOR.MIDDLE)


def reading(s, x, y, w, rows):
    """Finding / critical reading rows: (big, small, colour)."""
    for k, (big, small, c) in enumerate(rows):
        text(s, x, y + k * 1.25, w, 1.2, [[(big, {"bold": True, "color": c, "size": 26})], small], 14, INK)


def dot(s, x, y, d, c):
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x - d / 2), Inches(y - d / 2), Inches(d), Inches(d))
    o.fill.solid(); o.fill.fore_color.rgb = rgb(c); o.line.fill.background()


def r_title(s):
    text(s, M, 2.3, W - 2 * M, 1.0, "Critical review of the results", 44, TREE, True, name="Title")
    text(s, M, 3.4, W - 2 * M, 1.2, "Eight questions, one per result. 1 Dec 2026, with Angelos", 22, MUTED)
    text(s, M, 6.2, W - 2 * M, 0.4, "Giovanni Volpe - MaCAD, IAAC - Shade and Sponge", 14, MUTED, name="Mono")


def r_glance(s):
    head(s, "The results, in one picture", "Summer shade of the new trees, % of today: city practice vs method")
    rows = [("Porta, 832 planes", 97.6, 103.2, ""), ("Porta, the city's own plan (513)", 98.2, 101.4, "same diversity"),
            ("Mataró, 6 streets", 106, 127, "median, wins 6 of 6"), ("Florence, 10 sites", 73.6, 91.7, "wins 10 of 10"),
            ("Whole city, 67 barris", 81.4, 89.9, "wins 64 of 67")]
    x0, x1, lo, hi = M + 4.0, W - M - 2.6, 70, 130
    px = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    box(s, px(100) - 0.01, 1.8, 0.02, 4.0, "#CFC9BC", radius=0)
    text(s, px(100) - 0.6, 1.5, 1.2, 0.3, "today = 100", 11, MUTED, align=PP_ALIGN.CENTER)
    for k, (lab, c, m, note) in enumerate(rows):
        y = 1.85 + k * 0.82
        text(s, M, y - 0.25, 3.9, 0.5, lab, 16, INK, anchor=MSO_ANCHOR.MIDDLE)
        box(s, px(c), y - 0.03, px(m) - px(c), 0.06, "#CFC9BC", radius=0)
        dot(s, px(c), y, 0.26, GREY)
        dot(s, px(m), y, 0.3, TREE)
        text(s, px(c) - 1.05, y - 0.25, 0.85, 0.5, f"{c:.0f}%", 13, MUTED, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
        text(s, px(m) + 0.15, y - 0.25, 0.9, 0.5, f"{m:.0f}%", 16, TREE, True, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x1 + 0.75, y - 0.25, 2.2, 0.5, note, 12, MUTED, anchor=MSO_ANCHOR.MIDDLE)
    dot(s, M + 0.15, 6.15, 0.22, GREY); text(s, M + 0.35, 5.98, 2.0, 0.35, "city practice", 13, MUTED)
    dot(s, M + 2.15, 6.15, 0.26, TREE); text(s, M + 2.35, 5.98, 2.0, 0.35, "method", 13, MUTED)
    text(s, M + 4.0, 5.95, W - 2 * M - 4.0, 0.7, [[("Also: ", {"bold": True}), ("23 of 26 real replacements won (back-test); "
         "runoff never worse; felt temperature (UTCI) 0.12 °C cooler than city practice in Porta.", {})]], 14, INK)
    source(s, "Open Data BCN, arbrat viari; ICGC, LiDAR 2021; Ajuntament de Mataró; Comune di Firenze, LiDAR 2023.")


def r_new(s):
    """What is new since the midterm (24 Nov feedback, notes/tutor_feedback_24nov.md), one card per point raised."""
    head(s, "New since 24 November", "What you asked at the midterm, and what was done")
    cards = [("Critical review of the results", "this deck: one result, one question", "circle-check", TREE, "r_glance"),
             ("Why it works", "gain split: palette, species choice, placement", "chart-pie", TREE, "r_why"),
             ("Generalise: all Barcelona", "67 barris, one city-wide 15% cap; +3 barris with trees added", "map", TREE, "NEW N30"),
             ("Generalise: Mataró, Florence", "full tests with each city's own LiDAR: 6 of 6, 10 of 10", "map", TREE, "NEW N9"),
             ("Felt temperature", "Infrared City UTCI: all of Porta, the city's plan, two past projects", "sun", HEAT, "NEW N29"),
             ("Mock data", "synthetic utilities (7 networks) in the public tool; real plans kept private", "layers", RAIN, "NEW N24"),
             ("Cost and feasibility", "cost per action, same cost as the city, 10 M€ ≈ +6 ha of shade", "coins", HEAT, "NEW N10"),
             ("Who decides", "stakeholder map; the city's own per-tree plan tested (513 planes)", "users", TREE, "NEW N12"),
             ("Guided tool", "v0.2: 8 steps, autosave, project file, report, IFC export; v0.1 kept as expert mode", "route", RAIN, "OLD B1"),
             ("Readable numbers", "% of today and m² of shade; 2–3 figures; results on maps", "eye", MUTED, "NEW N4")]
    cw, ch = (W - 2 * M - 0.3) / 2, 0.84
    for k, (t_, sm, ic, c, target) in enumerate(cards):
        x, y = M + (k % 2) * (cw + 0.3), 1.35 + (k // 2) * (ch + 0.1)
        link(box(s, x, y, cw, ch, tint(c, 0.10)), target)
        ico(s, ic, c, x + 0.2, y + 0.2, 0.42)
        link(text(s, x + 0.8, y, cw - 0.95, ch, [[(t_, {"bold": True, "color": c})], [(sm, {"size": 12})]], 15, INK,
                  anchor=MSO_ANCHOR.MIDDLE), target)
    text(s, M, 6.15, W - 2 * M, 0.45, [[("Still open: ", {"bold": True, "color": WARN}),
         ("localised sketches (3–6 Dec), demo video (~10 Dec), Parcs i Jardins' answer on the cap per district.", {})]], 14, INK)


def r_why(s):
    head(s, "7. Why it works (if time)", "Porta: where the method's gain over city practice comes from (summer shade gained = 100%)")
    parts = [("Wider palette", 13859, TREE, "30 species instead of the city's 7"),
             ("Species choice", 5269, RAIN, "inside the same rules"),
             ("Placement", 916, HEAT, "which one where")]
    x, w, tot = M, W - 2 * M, 20044
    for lab, v, c, note in parts:
        ww = w * v / tot
        box(s, x, 1.6, ww, 0.75, c, radius=0)
        tw = max(ww, 1.7)
        tx, al = (x, PP_ALIGN.LEFT) if x + tw <= W - M else (W - M - tw, PP_ALIGN.RIGHT)
        text(s, tx, 2.45, tw, 1.2, [[(f"{100 * v / tot:.0f}%", {"bold": True, "color": c, "size": 26})],
             [(lab, {"bold": True})], note], 13, INK, align=al)
        x += ww
    reading(s, M, 3.85, W - 2 * M, [("Critical reading", "Two thirds of the gain is the wider species list, which the city could adopt "
            "without any tool. The method's own part, choosing the species and their place, is about a third.", MUTED)])
    question(s, "Is the contribution the wider palette, or the method that chooses inside it? How should I frame it in the thesis?")
    source(s, "Shade and Sponge, gain decomposition on the Porta replacement (same positions, same rules).")


def r_winter(s):
    head(s, "5. The whole city: summer wins, winter and diversity pay", "Every plane in 67 barris, city-wide 15% cap, balanced layout (as Porta)")
    pic_h(s, "city_all_map", M, 1.35, 4.1, 4.2)
    x = M + 4.6
    reading(s, x, 1.4, W - M - x, [("90% vs 81%", "summer shade, method vs city practice; 2 barris lose by < 1 point, 1 ties", TREE),
                                   ("105% vs 96%", "winter shade, method vs city practice: above today, against H1", HEAT),
                                   ("5.1 vs 6.3", "effective species: the method is less diverse than practice", HEAT)])
    question(s, "H1 allows no more winter shade than today. Should the city use the weights that meet it (summer 89%, "
             "winter 100%), and hold diversity at practice's 6.3?")
    source(s, "Open Data BCN, arbrat viari and barri outlines; ICGC, LiDAR 2021; Pla director de l'arbrat 2017–2037.")


def pic(s, path, x, y, h, w_max):
    """Picture sized by height, capped at w_max, centred in w_max."""
    from PIL import Image
    import make_rm_personal as R
    iw, ih = Image.open(path).size
    w = h * iw / ih
    if w > w_max:
        w, h = w_max, w_max * ih / iw
    return R.picture(s, path, x + (w_max - w) / 2, y, w, crop_top=0)


def r_utci(s):
    head(s, "1. Felt temperature: Infrared City on Porta", "UTCI, mean 12–17 h on 15 July, near the 832 planes: every plane replaced")
    h = 3.55
    w = h * 2365 / 913
    x0 = M + (W - 2 * M - w) / 2
    pic(s, FIG / "infrared_utci_porta.png", x0, 1.3, h, w)
    for k, (big, small, c) in enumerate((("28.3 °C", "  today", MUTED), ("28.6 °C", "  city practice", HEAT),
                                         ("28.5 °C", "  method", TREE))):
        text(s, x0 + k * w / 3, 4.88, w / 3, 0.55, [[(big, {"bold": True, "color": c, "size": 22}), (small, {})]], 14, INK)
    question(s, "Can Infrared run inside the tool as an on-demand UTCI check for one project area? "
             "Terms in a public tool, credits or the user's own key, waiting time?")
    source(s, "Infrared City (UTCI, Porta); ICGC, LiDAR 2021; Open Data BCN, arbrat viari.")


def r_sure(s):
    head(s, "2. How sure are the degrees?", "Where the method is cooler than city practice (blue)")
    pic(s, FIG / "infrared_utci_porta_diff.png", M, 1.3, 4.1, 4.2)
    x = M + 4.6
    reading(s, x, 1.4, W - M - x, [("−0.12 °C", "method vs city practice, near the 832 planes", TREE),
                                   ("−0.24 °C", "method vs the city's own plan, near its 513 positions, same diversity", TREE),
                                   ("< 0.8 °C", "every difference is below the gap between two UTCI models (Ladybug vs ENVI-met): "
                                    "same direction as the shade proxy, size not proven", MUTED)])
    question(s, "Is a Ladybug / Honeybee cross-check on one or two Porta streets worth the time, or is Infrared enough?")
    source(s, "Infrared City; Mannucci et al. 2025 (Ladybug vs ENVI-met, UTCI MBE 0.8–2.3 °C); ICGC, LiDAR 2021.")


def r_transfer(s):
    head(s, "3. Does it travel? Florence", "Firenze Nova, 10 sites, 133 planes replaced: new trees' summer shade, % of today's planes")
    pic_h(s, "florence_sites_map", M, 1.3, 4.1, 4.2)
    x = M + 4.6
    reading(s, x, 1.4, W - M - x, [("92% vs 74%", "method (≥ 9.4 effective species) vs city practice; wins 10 of 10 sites. "
                                    "Announced mix 71%, Florence's own recent plantings 63%", TREE),
                                   ("Mataró 127% vs 106%", "six streets, wins 6 of 6", TREE),
                                   ("Critical reading", "today's crowns from each city's LiDAR, new trees from Barcelona's species crowns", MUTED)])
    question(s, "Are two cities with borrowed species crowns enough to say the method transfers, or what would convince you?")
    source(s, "Comune di Firenze, LiDAR 2023 and Alberi (CC BY 4.0); Ajuntament de Mataró, arbrat; ICGC, LiDAR 2021.")


def r_plan(s):
    head(s, "4. Real project areas", "One per-tree plan so far: Parcs i Jardins, 513 Porta planes")
    pic_h(s, "porta_cityplan_species", M, 1.3, 4.1, 5.6)
    x = M + 6.0
    reading(s, x, 1.4, W - M - x, [("101% vs 98%", "summer shade, method vs the city's plan, same diversity (9.7)", TREE),
                                   ("−0.24 °C", "UTCI near the 513 positions", TREE),
                                   ("−0.45 / −0.13 °C", "UTCI, method vs city practice on two past projects "
                                    "(Av. Rio de Janeiro, C. Piquer); below 0.8 °C", TREE)])
    question(s, "Are there other real project areas with a city species plan we could test on? Who could share them?")
    source(s, "Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona, planned species for Porta (2026); Infrared City; ICGC, LiDAR 2021.")


def r_scale(s):
    head(s, "6. How to scale the full tool to the other barris?", "What runs city-wide today, and what still runs only in Porta")
    cols = [("Runs city-wide", TREE, ["Species choice on every plane position (67 barris)", "One 15% cap for the whole city",
                                     "Summer shade, winter shade, runoff per position", "Adding trees in the 3 barris without planes"]),
            ("Only in Porta", HEAT, ["The 30-species palette", "Free / conditional / blocked spots, utilities",
                                    "Keep, move, add for every tree", "The project tool (draw an area, compare, report)"])]
    cw = (W - 2 * M - 0.4) / 2
    for k, (t, c, items) in enumerate(cols):
        x = M + k * (cw + 0.4)
        box(s, x, 1.5, cw, 2.9, tint(c, 0.10))
        ico(s, "circle-check" if k == 0 else "circle-dashed", c, x + 0.25, 1.7, 0.42)
        text(s, x + 0.8, 1.65, cw - 1.0, 0.5, t, 18, c, True)
        text(s, x + 0.3, 2.35, cw - 0.5, 2.8, [f"-  {i}" for i in items], 15, INK)
    question(s, "For the other barris, is the city view a planning layer with the full tool per project, or must every step "
             "(spots, utilities, all four actions) run on the whole city?")
    source(s, "Shade and Sponge, city run (67 barris) and Porta tool; Pla director de l'arbrat 2017–2037.")


def r_cost(s):
    head(s, "8. Cost and who decides (if time)", "The method changes the species, not the works")
    reading(s, M, 1.4, 6.0, [("Same cost", "≈ 39,000 replacements city-wide: 7–42 M€, for the method as for city practice", HEAT),
                             ("10 M€ ≈ +6 ha", "≈ 8,500 replacements; more ground shaded on summer afternoons than city practice", TREE),
                             ("Not priced", "four years of watering, the value of the trees cut, moving a lamp or a sign", MUTED)])
    x = M + 6.6
    box(s, x, 1.45, W - M - x, 3.7, tint(TREE, 0.10))
    text(s, x + 0.3, 1.6, W - M - x - 0.5, 3.5, [[("Who decides", {"bold": True, "color": TREE, "size": 18})],
         [("Ajuntament ", {"bold": True}), ("pays and approves", {})],
         [("BIMSA ", {"bold": True}), ("runs the investment, commissions the design", {})],
         [("Designer ", {"bold": True}), ("uses the tool", {})],
         [("Parcs i Jardins ", {"bold": True}), ("decides the species: 93 green technicians", {})],
         [("Neighbours ", {"bold": True}), ("comment, and get the shade", {})]], 15, INK)
    question(s, "Is “same cost, more shade” a strong enough argument, or must the defence price maintenance and the trees lost?")
    source(s, "CYPE, Generador de precios; BOPB project approvals (2025); BIMSA; Parcs i Jardins de Barcelona.")


def r_all(s):
    head(s, "The questions", "One answer each is enough")
    qs = ["Infrared inside the tool as an on-demand UTCI check: terms, credits, waiting time?",
          "Ladybug / Honeybee cross-check on one or two Porta streets: worth it?",
          "Two transfer cities with borrowed crowns: enough, or what would convince you?",
          "Other real project areas with a city species plan: which, and who has them?",
          "Whole city: weights that keep winter shade at today's level, and diversity at 6.3?",
          "Other barris: a planning layer plus the project tool, or every step city-wide?",
          "Is the contribution the wider palette, or the method that chooses inside it?",
          "“Same cost, more shade”: enough, or price maintenance and lost trees?"]
    targets = ["r_utci", "r_sure", "r_transfer", "r_plan", "r_winter", "r_scale", "r_why", "r_cost"]
    for k, q in enumerate(qs):
        y = 1.4 + k * 0.62
        text(s, M, y, 0.6, 0.55, str(k + 1), 22, WARN, True)
        link(text(s, M + 0.7, y + 0.05, W - 2 * M - 0.7, 0.55, q, 17, INK), targets[k])


SLIDES = [r_title, r_new, r_glance, r_utci, r_sure, r_transfer, r_plan, r_winter, r_scale, r_why, r_cost, r_all]


LINKS = []   # (shape, target): target = a review slide function name or a final-deck tag; resolved in make_combined_1dec.py


def link(shape, target):
    LINKS.append((shape, target))


def build(prs=None):
    """Build the review; with prs, append to it and return {function name: slide} without saving."""
    own = prs is None
    if own:
        OUT.mkdir(exist_ok=True)
        prs = Presentation()
        prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    got = {}
    for fn in SLIDES:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = rgb(BG)
        fn(s)
        page_number(s)
        got[fn.__name__] = s
    if not own:
        return got
    for shp, target in LINKS:       # links inside the review only
        if target in got:
            shp.click_action.target_slide = got[target]
    out = OUT / "review_1dec.pptx"
    prs.save(out)
    print("wrote", out.relative_to(ROOT), f"({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
