# Allergenic class per species (all 30 palette species + planes)

Source: Cariñanos, P. & Marinangeli, F. (2021). An updated proposal of the Potential Allergenicity of 150 ornamental
Trees and shrubs in Mediterranean Cities. Urban Forestry & Urban Greening 63, 127218. doi:10.1016/j.ufug.2021.127218.
Table 3, agreed VPA class: 0 nil, 1 low, 2 moderate, 3 high, 4 very high (VPA = ap x pe x ppp, 0-36).
Read from the open PDF on botanica.ugr.es (13 Dec 2026). Two values are congener ASSUMPTIONS (see `note`).

Use (13 Dec 2026, deck): allergenic load = sum over trees of class x crown area x height class (as scripts/cobenefits.py,
with the class in place of the 2014 ap x pe x ppp, which scored only 11 of the 30 species). Porta, % of today's planes:
method with diversity floor 15.6 = 29.3, no floor = 28.8, city practice S1b = 24.9 (mean of 10 draws), announced S1a = 25.0.
Crowns and heights from the palette medians in web/public/data/porta-barcelona/meta.json (reproduces the 2014-based
cobenefits_porta values within 0.1 pt).
