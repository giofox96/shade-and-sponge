"""Whole-city figure for the final deck: every plane replaced in all barris under one city-wide 15% cap.
Input: databases/barcelona/citylp_summary.csv + citylp_city.csv (python scripts/city_lp.py --all),
       web/public/data/barris.geojson (official outlines, Open Data BCN, CC BY 4.0; scripts/make_barris_web.py).
       databases/barcelona/citylp_add_only.csv if present (barris with no planes: trees added in free spots, shown apart).
--per-barri: plot the per-barri runs instead (barris_summary.csv; each barri with its own cap), the baseline.
--balanced: the joint city LP at the balanced weights S4_s0.50_w0.25_r0.25 (user, 28 Nov; citylp_city_balanced.csv from
            citylp_balanced.py, per-barri shares from citylp/tool_v0_citylp_<slug>.csv) instead of the summer-only layout.
--bcn30: the 14 Dec run (Barcelona palette, 30 species, city-wide diversity floor 17.7 = city practice), balanced weights:
          citylp/tool_v0_citylp_barcelona_div17.7_<slug>.csv against each barri's own Barcelona-palette S1b (mean of its draws in
          tool_v0_summary_<slug>_barcelona_sizeexact_trunkTERCERA.csv); city totals from citylp_barcelona_comparison.csv.
Output: slides/fig_v7/res_08_city_all[_per_barri|_balanced|_bcn30].svg/.png. Run from scripts/: python make_citywide_all.py [--per-barri|--balanced|--bcn30]
"""
import json, math, re, sys, unicodedata
import numpy as np
import pandas as pd
import make_infographics as mi
from make_infographics import t, para, rect, save, ROOT, INK, MUTED, GRID, BG, TREE, WARN, RAIN, HEAT

mi.OUT = ROOT / "slides/fig_v7"
DB = ROOT / "databases/barcelona"
PER = "--per-barri" in sys.argv
BAL = "--balanced" in sys.argv
B30 = "--bcn30" in sys.argv
K15 = "--keep15" in sys.argv   # 14 Dec run: city keeps 15% planes (largest crowns), S1b redrawn on the same replaced positions
key = lambda n: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", str(n)).encode("ascii", "ignore").decode().lower())

if PER:
    d = pd.read_csv(DB / "barris_summary.csv").drop_duplicates("barri").rename(columns={"summer_pct_tool": "method"})
    m = "method_per_barri_sum"
else:
    d = pd.read_csv(DB / "citylp_summary.csv").rename(columns={"summer_pct_citylp": "method"})
    m = "method_city_lp"
d["gain"] = d.method - d.summer_pct_s1b                      # points of today's summer shade, method vs city practice
c = pd.read_csv(DB / "citylp_city.csv").set_index("scenario")
if BAL:
    sys.path.insert(0, str(ROOT))
    from shade_sponge.site import slug
    sh = lambda r: r.loc["S4_s0.50_w0.25_r0.25"].shade_summer_m2h / r.loc["S0_current"].shade_summer_m2h
    d["method"] = [round(100 * sh(pd.read_csv(DB / f"citylp/tool_v0_citylp_{slug(b)}.csv").set_index("scenario")), 1) for b in d.barri]
    d["gain"] = d.method - d.summer_pct_s1b
    c, m = pd.read_csv(DB / "citylp_city_balanced.csv").set_index("scenario"), "method_city_lp_balanced"
if B30:
    sys.path.insert(0, str(ROOT))
    from shade_sponge.site import slug
    pct = lambda r, s0: round(100 * r.shade_summer_m2h / s0.shade_summer_m2h, 1)
    d = pd.read_csv(DB / "citylp_barcelona_div17.7_summary.csv")[["barri"]]
    meth, prac = [], []
    for b in d.barri:
        lp = pd.read_csv(DB / f"citylp/tool_v0_citylp_barcelona_div17.7_{slug(b)}.csv").set_index("scenario")
        own = pd.read_csv(DB / f"tool_v0_summary{'' if b == 'Porta' else '_' + slug(b)}_barcelona_sizeexact_trunkTERCERA.csv")
        meth.append(pct(lp.loc["S4_s0.50_w0.25_r0.25"], lp.loc["S0_current"]))
        prac.append(pct(own[own.scenario.str.startswith("S1b")].mean(numeric_only=True), own.iloc[0]))
    d["method"], d["summer_pct_s1b"] = meth, prac
    d["gain"] = (d.method - d.summer_pct_s1b).round(1)
    d.to_csv(DB / "citylp_barcelona_div17.7_balanced_per_barri.csv", index=False)
    c = pd.read_csv(DB / "citylp_barcelona_comparison.csv", comment="#")
    c = c[c.diversity_floor.isna() | (c.scenario == "method_city_lp_balanced") & (c.diversity_floor == "17.7")]
    c = c[~((c.scenario == "method_city_lp_balanced") & c.diversity_floor.isna())].set_index("scenario")
    m = "method_city_lp_balanced"
if K15:
    sys.path.insert(0, str(ROOT))
    from shade_sponge.site import slug
    C = ["shade_summer_m2h", "shade_winter_m2h"]
    d = pd.read_csv(DB / "citylp_barcelona_div17.7_keep0.15_summary.csv")[["barri"]]
    tot, rows, cnt = {}, [], {}
    for b in d.barri:
        lp = pd.read_csv(DB / f"citylp/tool_v0_citylp_barcelona_div17.7_keep0.15_{slug(b)}.csv").set_index("scenario")
        sp = list(lp.columns[lp.columns.get_loc("eff_species") + 1:])
        s1b = lp[lp.index.str.startswith("S1b")]
        r = {"S0": lp.loc["S0_current"], "method_city_lp_balanced": lp.loc["S4_s0.50_w0.25_r0.25"],
             "S1b_city_practice": s1b.mean(numeric_only=True) if len(s1b) else lp.loc["S0_current"]}   # no S1b: every plane kept
        for k, v in r.items():
            tot[k] = tot.get(k, 0) + v[C]
            if k != "S0":
                cnt[k] = cnt.get(k, 0) + v[sp].fillna(0)
        rows.append((round(100 * r["method_city_lp_balanced"].shade_summer_m2h / r["S0"].shade_summer_m2h, 1),
                     round(100 * r["S1b_city_practice"].shade_summer_m2h / r["S0"].shade_summer_m2h, 1) if len(s1b) else np.nan))
    d["method"], d["summer_pct_s1b"] = zip(*rows)
    d["gain"] = (d.method - d.summer_pct_s1b).round(1)
    d.to_csv(DB / "citylp_barcelona_div17.7_keep0.15_balanced_per_barri.csv", index=False)
    eff = lambda c: (lambda q: round(float(np.exp(-(q * np.log(q)).sum())), 1))((c.astype(float) / c.astype(float).sum())[c.astype(float) > 0])
    c = pd.DataFrame([dict(scenario=k, summer_pct_of_today=round(100 * tot[k].shade_summer_m2h / tot["S0"].shade_summer_m2h, 1),
                           winter_pct_of_today=round(100 * tot[k].shade_winter_m2h / tot["S0"].shade_winter_m2h, 1), eff_species=eff(cnt[k]))
                      for k in cnt]).set_index("scenario")
    c.to_csv(DB / "citylp_barcelona_div17.7_keep0.15_balanced_city.csv")
    m = "method_city_lp_balanced"
fa = DB / "citylp_add_only.csv"
add = pd.read_csv(fa) if fa.exists() else pd.DataFrame(columns=["barri", "spots", "summer_added_pct_method"])


def fig():
    g = json.load(open(ROOT / "web/public/data/barris.geojson", encoding="utf-8"))["features"]
    gain = dict(zip(d.barri.map(key), d.gain))
    added = set(add.barri.map(key))
    rings = [(f["properties"]["name"], r) for f in g for poly in
             ([f["geometry"]["coordinates"]] if f["geometry"]["type"] == "Polygon" else f["geometry"]["coordinates"])
             for r in poly[:1]]
    lon = np.concatenate([np.array(r)[:, 0] for _, r in rings])
    lat = np.concatenate([np.array(r)[:, 1] for _, r in rings])
    kx = math.cos(math.radians(lat.mean()))
    s = min(860 / ((lon.max() - lon.min()) * kx), 640 / (lat.max() - lat.min()))
    px = lambda p: (60 + (p[0] - lon.min()) * kx * s, 170 + (lat.max() - p[1]) * s)
    hi = max(d.gain.max(), 1e-9)
    b = ""
    for name, r in rings:
        v = gain.get(key(name))
        fill, op = (HEAT, 0.6) if key(name) in added else (GRID, 1.0) if v is None or v != v else (WARN, 0.9) if v < 0 else (TREE, 0.15 + 0.85 * v / hi)
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(px, r))
        b += f'<polygon points="{pts}" fill="{fill}" fill-opacity="{op:.2f}" stroke="{BG}" stroke-width="0.8"/>'

    for i in range(6):                                         # legend
        v = i * hi / 5
        b += rect(980 + i * 50, 180, 50, 22, TREE, rx=0, op=0.15 + 0.85 * v / hi) + t(980 + i * 50, 222, f"{v:.0f}" if hi >= 6 else f"{v:.1f}", 13, MUTED)
    b += t(980, 168, "Summer shade gain over city practice (points)", 16, INK, "bold")
    b += rect(980, 236, 22, 22, WARN, rx=0, op=0.9) + t(1010, 253, "below city practice", 14, MUTED)
    b += rect(1180, 236, 22, 22, GRID, rx=0) + t(1210, 253, "all planes kept" if K15 else "no barri baseline" if BAL and not B30 else "not computed", 14, MUTED)
    if len(add):
        b += rect(1380, 236, 22, 22, HEAT, rx=0, op=0.6) + t(1410, 253, "no planes: trees added", 14, MUTED)

    y = 320                                                    # city totals: % of today's summer shade
    bars = [(lab, c.loc[k]) for lab, k in (("Method", m), ("City practice", "S1b_city_practice"), ("City announced mix", "S1a_city_announced_mix")) if k in c.index]
    b += t(980, y, "Whole city, summer shade (% of today)", 16, INK, "bold")
    for i, (lab, r) in enumerate(bars):
        yy = y + 30 + i * 52
        w = 3.6 * r.summer_pct_of_today
        b += t(980, yy + 20, lab, 16, INK, "bold" if i == 0 else "normal")
        b += rect(1150, yy, w, 30, TREE if i == 0 else MUTED, rx=3, op=0.9 if i == 0 else 0.5)
        b += t(1150 + w + 8, yy + 22, f"{r.summer_pct_of_today:.1f}%", 17, INK, "bold" if i == 0 else "normal")
    y += 220
    n_win = int((d.gain > 0).sum())
    for big, small in [(f"{n_win} of {d.gain.notna().sum()}", "barris where the method beats city practice"),
                       (f"{c.loc[m].eff_species:.1f} vs {c.loc['S1b_city_practice'].eff_species:.1f}",
                        "effective species of the new trees, method vs city practice")]:
        b += t(980, y, big, 40, TREE, "bold")
        b += para(980, y + 30, small, 560, 17, fill=MUTED)[0]
        y += 100
    if len(add):                                               # shade added where there are no planes, kept apart
        b += para(980, y, f"No planes in {', '.join(add.barri)}: {int(add.spots.sum())} trees added in free spots, "
                  "summer shade " + ", ".join(f"{r.summer_added_pct_method:+.0f}%" for r in add.itertuples()) +
                  " (not in the totals above)", 560, 16, fill=MUTED)[0]
    sub = ("Each barri with its own 15% cap" if PER else "One city-wide 15% cap" + (", 30 species, diversity as city practice" if B30 or K15 else "")) + \
          (f": 15% planes kept (largest crowns), the rest replaced in {len(d)} barris, against the city's own practice" if K15 else
           f": every plane replaced in {len(d)} barris, against the city's own practice")
    save("res_08_city_all" + ("_per_barri" if PER else "_keep15" if K15 else "_bcn30" if B30 else "_balanced" if BAL else ""), "The whole city: keep 15% planes, replace the rest" if K15 else "The whole city: same rules, every plane", sub, b,
         "Ajuntament de Barcelona, Open Data BCN (street tree inventory; barri outlines, CC BY 4.0); ICGC LiDAR 2021; "
         "Pla director de l'arbrat de Barcelona 2017-2037 (15% species cap). Heat = effective-shade proxy, not UTCI.")


if __name__ == "__main__":
    fig()
