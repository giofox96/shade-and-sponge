"""One file for the 1 Dec meeting (Giovanni, 30 Nov): the review (new since 24 Nov + questions) first, then the whole final
deck, so he can jump between them. Cards on "New since 24 November" and the question list are links; every slide after the
title has a small "↩ questions" link back to the question list and a "↩ new" link to the new-since slide.
Output: slides/review_1dec/shade_and_sponge_1dec_all.pptx. Run from scripts/: python make_combined_1dec.py"""
from pptx import Presentation
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches
import make_review_1dec as RV
import make_final_new as F
from make_rm_personal import ROOT, BG, TREE, MUTED, W, H, M, rgb, text
from make_midterm_pechakucha import page_number

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(W), Inches(H)
rv = RV.build(prs)
s = prs.slides.add_slide(prs.slide_layouts[6])
s.background.fill.solid()
s.background.fill.fore_color.rgb = rgb(BG)
text(s, M, 2.9, W - 2 * M, 1.2, "The full deck", 44, TREE, True, name="Title")
text(s, M, 4.0, W - 2 * M, 0.6, "Final presentation, 15 Dec: every slide, for questions", 20, MUTED)
page_number(s)
tags = F.build(prs, tags=False)
for shp, target in RV.LINKS:
    shp.click_action.target_slide = rv.get(target) or tags[target]
for k, sl in enumerate(prs.slides):
    if k == 0:
        continue
    for lab, tgt, x in (("↩ new", rv["r_new"], W - 2.05), ("↩ questions", rv["r_all"], W - 1.35)):
        tb = text(sl, x, 0.12, 1.1, 0.3, lab, 10, MUTED, anchor=MSO_ANCHOR.MIDDLE)
        tb.click_action.target_slide = tgt
out = ROOT / "slides/review_1dec/shade_and_sponge_1dec_all.pptx"
prs.save(out)
print("wrote", out.relative_to(ROOT), f"({len(prs.slides)} slides)")
