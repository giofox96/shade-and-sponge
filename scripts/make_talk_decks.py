"""Defence talks of 15 and 7 minutes (Giovanni 1 and 7 Dec): the story in slides/final/story_15_7min.md, told by scenarios
(S1a announced mix, S1b city practice, S1c the city's plan for Porta), every result labelled with what it is compared with.
Reuses the slides of make_final_new.py and three midterm slides; the new ones are below. Speaker notes = the story sections.
The full deck (make_final_new.py) stays as the backup for questions.
Outputs: slides/final/talk_15min.pptx, slides/final/talk_7min.pptx. Run from the repo root: python scripts/make_talk_decks.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches
import make_final_new as F
import make_midterm_pechakucha as MT
from make_final_new import pic_h, results_panel, dumbbell, divider, GREY
from make_rm_personal import ico, ROOT, INK, MUTED, BG, HEAT, RAIN, TREE, WARN, W, M, rgb, tint, text, box, head, source
import make_rm_personal as R
from make_midterm_pechakucha import page_number, BCN

OUT = ROOT / "slides/final"
# one colour per comparison, the same on every slide (Giovanni 1 Dec)
VS = {"S0": ("vs today", INK), "S1a": ("vs S1a, announced mix", GREY),
      "S1b": ("vs S1b, city practice", RAIN), "S1c": ("vs S1c, city plan", WARN)}
# Porta, tool_v0_summary_barcelona_sizeexact_trunkTERCERA.csv (27 Nov, after the needle fix): % of today, mean of 10 draws
PORTA = {"S1a": (98.3, 107.7), "S1b": (97.6, 106.4), "method": (103.2, 98.4)}


def vs(s, *keys):
    """Comparison pills, right, on the title's line (Giovanni 8 Dec): what every number on this slide is compared with."""
    x = W - M
    for k in reversed(keys):
        lab, c = VS[k]
        w = 0.1 * len(lab) + 0.3
        x -= w
        box(s, x, 0.5, w, 0.32, tint(c, 0.14), radius=0.5)
        text(s, x, 0.5, w, 0.32, lab, 11, c, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        x -= 0.12


def t_hook(s):
    pic_h(s, "context_replaced", 6.9, 0.6, 6.2, 5.9)
    text(s, M, 1.6, 6.3, 1.6, "10,976", 96, TREE, True)
    text(s, M, 3.15, 6.0, 0.9, "street trees replaced in Barcelona, 2018–2026", 24, INK, True)
    text(s, M, 4.25, 6.0, 1.4, ["Each one shapes a street for decades.", "The published plan gives no numbers for its shade or rain."], 20, MUTED)
    source(s, "Ajuntament de Barcelona, Open Data BCN, arbrat viari 2018–2026.")


GAIN, LOSS = TREE, "#B0563C"                                   # green up = gain, red down = cost (Giovanni 8 Dec)


def t_measure(s):
    head(s, "What the method measures", "Two numbers for every species in every spot")
    cw = (W - 2 * M - 0.4) / 2
    for k, (ic, c, t, sub) in enumerate((("sun", HEAT, "Heat", "sun on the sidewalk, 12–17 h"),
                                         ("droplets", RAIN, "Rain", "what the crowns hold, where the rest flows"))):
        x = M + k * (cw + 0.4)
        box(s, x, 1.5, cw, 4.75, tint(c, 0.10))
        ico(s, ic, c, x + 0.4, 1.8, 0.9)
        text(s, x + 1.55, 1.8, cw - 1.8, 0.9, t, 32, c, True, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 0.4, 2.85, cw - 0.8, 0.4, sub, 15, MUTED)
    x = M
    for k, (up, col, big, small) in enumerate(((True, GAIN, "Summer shade", "a gain"), (False, LOSS, "Winter shade", "a cost"))):
        y = 3.55 + k * 1.2
        ico(s, "arrow-up" if up else "arrow-down", col, x + 0.4, y, 0.8)   # lucide icons, as every other icon (Giovanni 8 Dec)
        text(s, x + 1.35, y, cw - 1.6, 0.8, [[(big, {"bold": True, "size": 24}), ("  " + small, {"color": col, "bold": True})]], 20, INK,
             anchor=MSO_ANCHOR.MIDDLE)
    x = M + cw + 0.4
    ico(s, "equal", RAIN, x + 0.4, 3.55, 0.8)
    text(s, x + 1.35, 3.4, cw - 1.6, 1.1, [[("Runoff", {"bold": True, "size": 24})], [("never worse than today", {"color": RAIN, "bold": True})]],
         20, INK, anchor=MSO_ANCHOR.MIDDLE)
    source(s, "ICGC, LiDAR 2021; Anys & Weiler 2024 (interception); USDA SCS curve number; Barcelona, PDISBA design storms.")


def t_timeline(s):
    head(s, "Better than what?", "Each comparison needs its own data: what a city has decides which one we can make")
    steps = [("Old guideline", "Old table", "Nou Barris replacement table", "qualitative, Porta mostly does not follow it: cited only", MUTED),
             ("Public announcement", "S1a: announced", "the mix the city says it will plant", "an announcement, not what happens", GREY),
             ("Open tree inventory", "S1b: practice", "what the city really planted: 1,444 planes replaced, 2018–2026", "the main comparison, possible wherever an inventory is open", RAIN),
             ("City's internal list", "S1c: the plan", "Parcs i Jardins' species for each Porta tree: 513 planes", "we have it for Porta only", WARN)]
    n = len(steps)
    cw = (W - 2 * M) / n
    y = 2.0
    box(s, M + cw / 2, y + 0.33, cw * (n - 1), 0.05, "#DCD8CE", radius=0)
    for k, (when, name, what, limit, c) in enumerate(steps):
        x = M + k * cw
        o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + cw / 2 - 0.2), Inches(y + 0.15), Inches(0.4), Inches(0.4))
        o.fill.solid(); o.fill.fore_color.rgb = rgb(c); o.line.fill.background()
        text(s, x, y - 0.45, cw, 0.45, when, 15, MUTED, True, align=PP_ALIGN.CENTER)
        box(s, x + 0.1, y + 0.75, cw - 0.2, 3.05, tint(c, 0.12))      # one box per scenario (Giovanni 8 Dec)
        text(s, x + 0.2, y + 0.9, cw - 0.4, 0.5, name, 20, c, True, align=PP_ALIGN.CENTER)
        text(s, x + 0.25, y + 1.4, cw - 0.5, 1.45, what, 15, INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)   # centred in the space
        box(s, x + 0.25, y + 2.85, cw - 0.5, 0.02, tint(c, 0.4), radius=0)
        text(s, x + 0.25, y + 2.87, cw - 0.5, 0.93, limit, 13, MUTED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, M, 6.05, W - 2 * M, 0.45, "Same streets, same tree positions: only the species change. More specific data, a closer comparison.",
         15, INK, True)
    source(s, "Parcs i Jardins, Arbrat viari: selecció d'espècies (2004); Open Data BCN, arbrat viari 2018–2026; "
              "Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona (2026).")


# Co-benefits, Porta, method vs city practice (thesis/results_numbers.md §5, cobenefits_porta.csv): indicators, not objectives
COBEN = [[("Co-benefits, indicators only: ", {"bold": True, "color": MUTED}),
          ("carbon 56% of today's (city 45%); pollen 11–32% (city 8–43%)", {"color": MUTED})]]


def porta_vs(s, key, title, sub):
    head(s, title, sub)
    vs(s, "S0", key)
    if key == "S1b":
        pic_h(s, "porta_result_species", M, 1.45, 4.9, 7.3)
    else:                                   # no map for an announced mix: today vs method, with the legend (Giovanni 9 Dec)
        pic_h(s, "porta_today_method", M, 1.45, 4.9, 7.3)
    c, m = PORTA[key], PORTA["method"]
    lab = {"S1a": "Announced mix", "S1b": "City practice"}[key]
    results_panel(s, [("sun", "Summer shade", c[0], m[0], HEAT), ("snowflake", "Winter shade", c[1], m[1], RAIN)], lab)
    if key == "S1b":
        text(s, M + 8.1, 5.45, W - 2 * M - 8.1, 0.7, COBEN, 12, MUTED)
    source(s, "ICGC, LiDAR 2021; Open Data BCN, arbrat viari; " + BCN)


def t_fix1(s):
    porta_vs(s, "S1a", "More shade than the city announces", "Porta, 832 planes replaced: method vs the announced mix")


def t_fix2(s):
    porta_vs(s, "S1b", "More shade than the city really plants", "Porta, 832 planes: method vs what the city planted in 1,444 real replacements")


def t_fix3(s):
    F.n_cityplan(s)
    vs(s, "S0", "S1c")


def t_porta_both(s):
    head(s, "Porta: more shade than the city", "Summer shade of the new trees, % of today's: vs what the city plants, and vs its plan")
    vs(s, "S1b", "S1c")
    pic_h(s, "porta_result_species", M, 1.45, 4.9, 7.3)
    x = M + 8.1
    dumbbell(s, x, 1.5, W - M - x, "sun", "832 planes, vs city practice", 97.6, 103.2, "City practice", side=True)
    dumbbell(s, x, 3.1, W - M - x, "sun", "513 planes, vs the city's plan", 98.2, 101.4, "City plan", side=True)
    text(s, x, 4.8, W - M - x, 0.8, [[("Runoff: ", {"bold": True, "color": RAIN}), ("the same. ", {}),
         ("Winter: ", {"bold": True, "color": RAIN}), ("more sun with the method.", {})]], 15, INK)
    text(s, x, 5.45, W - M - x, 0.7, COBEN, 12, MUTED)
    source(s, "ICGC, LiDAR 2021; Open Data BCN, arbrat viari; Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona (2026).")


def t_fixed(s):
    """'What is fixed, what is free' with one icon per fixed item and the utilities as a fixed item (Giovanni 9 Dec)."""
    R.s5(s)
    for shp in list(s.shapes):                                  # drop the text list, redraw it as icon rows
        if shp.has_text_frame and shp.text_frame.text.startswith("Street layout"):
            shp._element.getparent().remove(shp._element)
    rows = [("route", "Street layout"), ("chart-pie", "15% cap per species"), ("ruler", "Sidewalk width → tree size"),
            ("traffic-cone", "Traffic lights, driveways"), ("cable", "Underground utilities")]
    for k, (ic, t) in enumerate(rows):
        y = 2.55 + k * 0.74
        box(s, M + 0.3, y, 4.4, 0.6, tint(MUTED, 0.10), radius=0.3)
        ico(s, ic, MUTED, M + 0.45, y + 0.1, 0.4)
        text(s, M + 1.05, y, 3.6, 0.6, t, 17, INK, anchor=MSO_ANCHOR.MIDDLE)


def t_rules(s):
    """Street-tree rules after 'What is fixed': three sidewalk types in the style of Plec 2024 Fig. 50 (Giovanni 9 Dec)."""
    head(s, "The rules of the street", "The sidewalk width sets the tree size and the spacing; same scale, a 1.7 m person")
    pic_h(s, "rules_streets", M, 1.5, 4.9, W - 2 * M)             # after Plec 2024 Fig. 50 (Giovanni 9 Dec); make_rules_fig.py
    source(s, "Parcs i Jardins de Barcelona, Plec d'espais verds (rev. 2024), §5.3.6, Fig. 50; ICGC, LiDAR 2021 (crowns).")


def t_demo(s):
    divider(s, "Live: the tool")
    text(s, M, 4.1, W - 2 * M, 0.5, "giofox96.github.io/shade-and-sponge", 20, MUTED, name="Mono")


def t_transfer(s):
    head(s, "It works outside Barcelona", "Every plane replaced, with each city's own LiDAR crowns today")
    vs(s, "S1b")
    hw = (W - 2 * M - 0.4) / 2
    from PIL import Image
    mp = ROOT / "slides/midterm/fig/mataro_streets.png"
    iw, ih = Image.open(mp).size
    mw = min(hw, 4.1 * iw / ih)
    R.picture(s, mp, M + (hw - mw) / 2, 1.35, mw, crop_top=0)
    fp = pic_h(s, "florence_sites_map_talk", M + hw + 0.4, 1.35, 4.1, hw)     # sites outlined, Mataró-style labels (Giovanni 8 Dec)
    R.picture(s, ROOT / "slides/final/fig/keymap_firenze_nova.png", (fp.left + fp.width) / 914400 - 1.35, 1.8, 1.25,
              crop_top=0)                                       # Florence key plan, empty area under the scale bar (Giovanni 9 Dec)
    for k, (city, big, small) in enumerate((("Mataró", "6 of 6", "streets won"), ("Florence, Novoli", "10 of 10", "sites won: 92% of today's summer shade, vs 74%"))):
        x = M + k * (hw + 0.4)
        text(s, x, 5.55, hw, 1.0, [[(city + "  ", {"bold": True, "color": INK, "size": 18}), (big, {"bold": True, "color": TREE, "size": 30})],
                                  [(small, {"size": 14, "color": MUTED})]], 14, INK, align=PP_ALIGN.CENTER)   # centred under its map
    source(s, "Ajuntament de Mataró, arbrat (2026); ICGC, LiDAR 2021; Comune di Firenze, LiDAR 2023 and Alberi (CC BY 4.0); Overture Maps (ODbL).")


def t_everywhere(s):
    head(s, "It works everywhere we tested it", "Method vs what the city really plants")
    vs(s, "S1b")
    cards = [("23 of 26", "real past projects in Barcelona"), ("65 of 68", "Barcelona neighbourhoods, every plane replaced"),
             ("6 of 6", "streets in Mataró"), ("10 of 10", "sites in Florence")]
    cw = (W - 2 * M - 0.3) / 2
    for k, (big, small) in enumerate(cards):
        x, y = M + (k % 2) * (cw + 0.3), 1.5 + (k // 2) * 2.35
        box(s, x, y, cw, 2.1, tint(TREE, 0.10))
        text(s, x + 0.4, y, cw - 0.8, 2.1, [[(big, {"bold": True, "color": TREE, "size": 48})], [(small, {"size": 18})]], 18, INK,
             anchor=MSO_ANCHOR.MIDDLE)
    source(s, "Open Data BCN, arbrat viari 2018–2026; ICGC, LiDAR 2021; Ajuntament de Mataró; Comune di Firenze, LiDAR 2023.")


def t_thanks(s):
    """Closing image (Giovanni 8 Dec): a tree-lined Barcelona street, full bleed, the title slide's gradient scrim."""
    from PIL import Image
    from pptx.oxml.ns import qn
    p = ROOT / "slides/final/fig/thanks_photo.jpg"                # photo given by Giovanni (Google Maps)
    iw, ih = Image.open(p).size
    pic = s.shapes.add_picture(str(p), 0, 0, width=Inches(W))
    r = ih / iw * W / F.H
    if r > 1:
        pic.crop_top, pic.crop_bottom = (1 - 1 / r) * 0.35, (1 - 1 / r) * 0.65   # keep the crowns and the street
    else:
        pic.crop_left = pic.crop_right = (1 - r) / 2
    pic.height = Inches(F.H)
    sc = box(s, 0, 0, W, F.H, "#000000", radius=0, name="Scrim")
    sc.fill.gradient()
    sc.fill.gradient_angle = 0
    gs = sc.fill._xPr.find(qn("a:gradFill")).find(qn("a:gsLst"))
    for g in list(gs):
        gs.remove(g)
    for pos, al in ((0, 80000), (45000, 55000), (100000, 0)):
        g = gs.makeelement(qn("a:gs"), {"pos": str(pos)})
        c = g.makeelement(qn("a:srgbClr"), {"val": "000000"})
        c.append(c.makeelement(qn("a:alpha"), {"val": str(al)}))
        g.append(c)
        gs.append(g)
    text(s, 0.75, 2.4, 8.0, 1.2, "Thank you", 60, BG, True, name="Title")
    text(s, 0.75, 3.7, 7.0, 1.0, "Shade and Sponge: species and positions for the trees a project must replace", 20, BG)
    text(s, 0.75, 6.2, 11.0, 0.4, "giofox96.github.io/shade-and-sponge", 16, "#CFC9BC", name="Mono")
    text(s, 0.75, 6.75, 11.0, 0.3, "Image: Google Maps.", 9, "#CFC9BC")


def with_vs(fn, *keys):
    def f(s):
        fn(s)
        vs(s, *keys)
    return f


N = {k + 1: fn for k, (fn, _) in enumerate(F.SLIDES)}       # NEW N<k> of the full deck
TITLE, GAP, METHOD = MT.SLIDES[0], MT.SLIDES[5], MT.SLIDES[6]  # OLD M1, M6, M7
QUESTION = lambda s: F.n_question(s, sq=False)                 # sub-questions stay in the thesis (Giovanni 8 Dec)
ORDER15 = [TITLE, t_hook, N[15], N[17], N[16], N[12], t_fixed, t_rules, QUESTION, METHOD, N[23], t_measure, t_timeline, t_fix1, t_fix2, t_fix3,
           with_vs(N[29], "S0", "S1b", "S1c"), with_vs(N[6], "S1b"), with_vs(N[35], "S1b"),
           with_vs(N[30], "S1b"), t_demo, t_transfer,  # demo after the whole city (Giovanni 11 Dec)
           N[13], N[14], with_vs(N[11], "S1b"), t_thanks]
ORDER7 = [TITLE, t_hook, N[15], QUESTION, METHOD, t_timeline, t_porta_both, t_demo, t_everywhere, N[13], with_vs(N[11], "S1b"),
          t_thanks]


def notes(version):
    """The story's sections for one version, in order (the title slide has none)."""
    md = (OUT / "story_15_7min.md").read_text(encoding="utf-8")
    block = md.split(f"## Version {version} minutes")[1].split("\n## ")[0]
    secs = re.split(r"(?m)^### ", block)[1:]
    return [" ".join(x.split("\n", 1)[1].replace("---", "").split()) for x in secs]


def build(order, version, name):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(F.H)
    says = [""] + notes(version) + [""]                         # no notes on the title and the closing slide
    assert len(says) == len(order), (version, len(says), len(order))
    for fn, note in zip(order, says):
        s = prs.slides.add_slide(prs.slide_layouts[6])
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = rgb(BG)
        fn(s)
        for shp in s.shapes:
            if shp.name in ("Mono", "Sources"):
                for p in shp.text_frame.paragraphs:
                    for r in p.runs:
                        r.font.name = R.MONO
            if shp.has_text_frame and "Thesis midterm" in shp.text_frame.text:
                for p in shp.text_frame.paragraphs:
                    for r in p.runs:
                        r.text = r.text.replace("Thesis midterm", "Thesis defence")
        page_number(s)
        s.notes_slide.notes_text_frame.text = note
    prs.save(OUT / name)
    print("wrote", f"slides/final/{name}", f"({len(prs.slides)} slides)")


if __name__ == "__main__":
    build(ORDER15, 15, "talk_15min.pptx")
    build(ORDER7, 7, "talk_7min.pptx")
