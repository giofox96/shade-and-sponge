"""Whole city, balanced layout (user, 28 Nov: the city-wide headline uses the balanced weights, as Porta).
No new LP: city_lp.py --all already solved the joint city LP for all 15 weights and re-scored each barri
(databases/barcelona/citylp/tool_v0_citylp_<slug>.csv). This sums the balanced row S4_s0.50_w0.25_r0.25 over the 67 barris
of citylp_summary.csv and sets it beside today and city practice (citylp_city.csv).
Output: databases/barcelona/citylp_city_balanced.csv. Run from the repo root: python scripts/citylp_balanced.py"""
import pathlib, sys, numpy as np, pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from shade_sponge.site import slug  # noqa: E402

DB = ROOT / "databases/barcelona"
BAL = "S4_s0.50_w0.25_r0.25"
summ = pd.read_csv(DB / "citylp_summary.csv")
city = pd.read_csv(DB / "citylp_city.csv").set_index("scenario")
sp = list(city.columns[city.columns.get_loc("eff_species") + 1:])
tot, per = 0, []
for _, r in summ.iterrows():
    d = pd.read_csv(DB / f"citylp/tool_v0_citylp_{slug(r.barri)}.csv").set_index("scenario")
    tot = tot + d.loc[[BAL, "S0_current"], ["shade_summer_m2h", "shade_winter_m2h", "runoff_hot_m3"] + sp].fillna(0)
    per.append(round(100 * d.loc[BAL].shade_summer_m2h / d.loc["S0_current"].shade_summer_m2h, 1) - r.summer_pct_s1b)
b, s0 = tot.loc[BAL], tot.loc["S0_current"]
q = b[sp] / b[sp].sum()
q = q[q > 0]
per = np.array(per)
row = dict(scenario="method_city_lp_balanced", barris=len(summ), summer_m2h=round(b.shade_summer_m2h),
           summer_pct_of_today=round(100 * b.shade_summer_m2h / s0.shade_summer_m2h, 1),
           winter_pct_of_today=round(100 * b.shade_winter_m2h / s0.shade_winter_m2h, 1),
           runoff_hot_change_pct=round(100 * (b.runoff_hot_m3 / s0.runoff_hot_m3 - 1), 2),
           eff_species=round(float(np.exp(-(q * np.log(q)).sum())), 1),
           barris_win=int((per > 0).sum()), barris_tie=int((per == 0).sum()), barris_lose=int((per < 0).sum()),
           **{k: int(b[k]) for k in sp})
out = pd.concat([city.reset_index(), pd.DataFrame([row])], ignore_index=True)
out.to_csv(DB / "citylp_city_balanced.csv", index=False)
print(out.T.to_string())
