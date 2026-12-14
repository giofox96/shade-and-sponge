# Results numbers for the thesis (one source of truth)

*Rebuilt 8 Dec 2026 from the CSVs on `main` (and, where marked, on the deck branch `claude/project-thread-725lwk`, not yet merged). It replaces the 26 Nov sheet: Porta, the diversity series and the co-benefits were re-run on 27 Nov with the post-fix crown pool (PR #193, #198); the barri runs were redone after the fix (28 Nov–4 Dec); Mataró now uses real LiDAR crowns (PR #200); Florence, the whole city, the add-only barris and Infrared City are new. Every number below was recomputed from the file named in its section. The chapters quote only from this sheet. When a run changes, update this sheet first, then the chapters.*

Conventions:
- **Porta** means 832 plane positions replaced. The palette is Barcelona's (30 species), the sizing rule is exact, and the trunk class is TERCERA where the city has enough trees of the species, else SEGONA (9 of 30 species).
- **Method** means the balanced layout `S4_s0.50_w0.25_r0.25` (weights: summer 0.50, winter 0.25, runoff 0.25), unless stated otherwise.
- Summer and winter shade are a % of today's (S0). The window is 12–17 h on the design days, six hourly sun positions.
- **S1a** is the announced mix, **S1b** is city practice (the main comparison), **S1c** is Parcs i Jardins' per-tree plan for Porta. S1a and S1b are the mean of 10 draws.
- **Runoff hot** is the runoff at the flood hotspots in the T2-60 design storm, in m³.

## 1. Porta, plane replacement (R)
Source: `databases/barcelona/tool_v0_summary_barcelona_sizeexact_trunkTERCERA.csv` (re-run 27 Nov).

| Scenario | Summer % | Winter % | Runoff hot m³ | Total runoff m³ | Interception m³ | Effective species |
|---|---|---|---|---|---|---|
| S0 today | 100 | 100 | 2,702.8 | 17,649.2 | 801.5 | (planes) |
| S1a announced mix | 98.3 | 107.7 | 2,703.0 | 17,653.2 | 802.8 | 7.8 |
| S1b city practice | 97.6 | 106.4 | 2,704.5 | 17,660.5 | 793.9 | 15.8 |
| S1 random | 91.4 | 108.3 | 2,709.1 | 17,680.5 | 768.2 | 28.5 |
| **Method (balanced)** | **103.2** | **98.4** | **2,697.4** | **17,646.7** | **812.2** | **7.1** |
| Summer only (s=1) | 103.8 | 130.6 | 2,699.5 | 17,643.2 | 817.8 | 6.3 |
| Runoff only (r=1) | 103.0 | 98.8 | 2,697.3 | 17,647.6 | 811.8 | 7.6 |
| Winter only (w=1) | 75.3 | 82.5 | 2,719.5 | 17,721.5 | 704.7 | 5.4 |
| s0.50 w0.50 r0 | 103.2 | 96.9 | 2,701.2 | 17,648.5 | 812.7 | 6.9 |

- **HEADLINE (Giovanni 13–14 Dec, as the deck): balanced layout with diversity floor 15.6 (≈ S1b)**, `tool_v0_summary_barcelona_div15.6_sizeexact_trunkTERCERA.csv`, row S4_s0.50_w0.25_r0.25: summer **102.2**, winter **98.8**, total runoff 17,648.0 (−12.5 vs S1b, −5.2 vs S1a, −1.2 vs S0), hot 2,697.4, interception 812.6, eff. species 15.6, top genus Celtis 18.3%; average shaded area 61,352 m² (+2,761 vs S1b, +1,332 vs S0). Species: Gleditsia 176, Celtis australis 127, Melia 72, Grevillea 63, Tipuana 53, Tilia × europaea 53. The rows below are the layout without a floor (a bound; Infrared UTCI, gain split and weight sweep use it).
- **Method vs city practice:** +5.6 pts of summer shade (103.2 vs 97.6), 98.4% vs 106.4% winter shade (more winter sun). Total runoff 17,646.7 vs 17,660.5 m³ (−13.8 m³), below Δmin = 91 m³ (a total-runoff threshold), so **equal**. Hotspot runoff −7.1 m³ is reported, not tested against Δmin.
- **Method vs today:** +3.2 pts summer, −1.6 pts winter, total runoff −2.5 m³ (equal).
- **Balanced layout's species** (`web/public/data/porta-barcelona/meta.json`): Gleditsia triacanthos 376 (45.2%), Celtis australis 127, Grevillea robusta 84, Tilia × europaea 64, Melia azedarach 42, Prunus cerasifera 20, Acer campestre 20, Brachychiton 15, others. **City practice** (draw 0): Celtis australis 127, Melia 112, Gleditsia 94, Grevillea 72, Koelreuteria 59, Styphnolobium 50, Jacaranda 50.
- **Cap headroom (Porta-local 15%):** 423 = floor(0.15 × 2,825 Porta street trees) per species minus the trees already there (Celtis 127 = 423 − 296; Gleditsia 376). The city's cap is city-wide (Parcs i Jardins, 7 Dec 2026); the per-area cap is our local reading.
- **Average shaded open ground** (m² h ÷ 6): S0 60,020 m², S1b 58,591, method 61,932. Method − S1b = **+3,341 m²**; method − S0 = +1,912 m². Winter: S0 31,187, S1b 33,174, method 30,693 m².
- **Why 106.7 became 103.2:** the Barcelona palette's crowns are medians over Porta and 32 barris; the crown-pool update of 27–28 Nov changed several species (Tilia × euchlora 5.46 → 7.67 m, Celtis 8.20 → 8.14 m; Firmiana 7.55 → 7.66 m, already 7.55 since 25 Nov), and Firmiana dropped from 423 trees to 2 (PR #193).

## 2. Where the gain comes from (Porta, back-test)
Source: `gain_decomposition_porta.csv`, `gain_decomposition_backtest_guide.csv` (PR #193). Summer m² h over city practice, mean of 10 draws.
- **Porta:** placement (city practice's species, best positions) +916; species choice within the city's 7 species +5,269; the wider 30-species palette +13,859; total +20,044 m² h. So 69% of the gain is the palette, 26% the species choice, 5% the placement.
- **Back-test (26 groups):** species choice 71%, wider palette 29%, placement ≈ 0% (single-species groups: placement n/a).

## 3. S1c, the city's own per-tree plan (513 of Porta's planes)
Source: `tool_v0_summary_barcelona_*_replporta_plan_planes.csv` (run 25 Nov, before the 27 Nov crown update; not re-run). The plan is raw data kept out of the repo. Credit: Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona. Parcs i Jardins (7 Dec 2026): the per-tree list is the city's official reference, firm in principle and applied when a tree dies; works on a whole stretch may consider other options.

| Scenario | Summer % | Winter % | Runoff hot m³ | Effective species |
|---|---|---|---|---|
| S1c city plan | 98.2 | 104.4 | 2,699.8 | 9.7 |
| S1b on the same 513 positions | 98.3 | 101.8 | — | 14.3 |
| Method, no floor | 101.4 | 97.7 | 2,699.5 | 5.7 |
| **Method, floor 9.7 (plan's diversity)** | **101.4** | **98.1** | **2,699.6** | 9.7 |

- At the plan's diversity the method gives **+3.2 pts** of summer shade, more winter sun, equal runoff.

## 4. Diversity floor (Porta)
Source: `databases/barcelona/diversity_series.csv` (27 Nov, balanced layout). Diversity = effective number of species, exp(Shannon) (Nicol et al. 2026).

| Floor | Summer % | Winter % | Top species share % | Summer lost vs no floor (pts) | Carbon % of S0 |
|---|---|---|---|---|---|
| none (7.1) | 103.2 | 98.4 | 45.2 | 0 | 56.0 |
| 7.5 | 103.2 | 98.3 | 45.2 | 0.01 | 55.6 |
| **9.4 (≈ S1a)** | **103.0** | 98.5 | **40.6** | **0.19** | 55.1 |
| 10 | 103.0 | 98.5 | 38.2 | 0.21 | 54.9 |
| **15.6 (≈ S1b)** | **102.2** | 98.8 | 21.2 | **0.97** | 52.6 |
| 20 | 101.1 | 98.7 | 13.8 | 2.10 | 50.7 |

- Matching city practice's diversity costs about 1 pt of summer shade, and the method still beats practice (102.2 vs 97.6).

## 5. Co-benefits (Porta; indicators, not objectives)
Source: `cobenefits_porta.csv` (27 Nov; S1a/S1b draw 0). Carbon from Jucker et al. (2017) allometry; every new tree starts at the same trunk size, so all replacements start below today's mature planes.

| Scenario | Carbon % of S0 | Pollen % of S0 (lower bound) | Effective species |
|---|---|---|---|
| S1a | 45.1 | 5.8 | 7.7 |
| S1b city practice | 45.2 | 7.9 | 15.7 |
| Method (balanced) | 56.0 | 11.0 | 7.1 |

- **Allergenic load (13 Dec, replaces the 2014 range):** Cariñanos & Marinangeli (2021) class 0–4 for all 30 species (`databases/traits/pollen_class_carinanos2021*.csv/md`), load = class × crown area × height class, % of today's planes: method floor 15.6 **29.3**, no floor 28.8, S1b 24.9, S1a 25.0 (10 draws). Carbon floor 15.6: **52.6** (§4).
- Pollen is a range (unscored species at 0 to the index maximum); quote it only with that caveat.

## 6. Back-test: 26 groups the city really replaced (2018–2026)
Source: `backtest_works_guide.csv` (25 Nov, post-fix). Guide sizing on measured sidewalks, same positions, same trunk size.
- **23 of 26** groups won (gain > 1%); median shade per new tree 76 → 130 m² h (**1.7×**); +45% over all 366 positions; hotspot runoff never worse (0 of 26). Variants: small species capped 20/26; façade test only 15/26.
- Losses: el Poble-sec 1107 (Tecoma vs Hibiscus, −60%), el Camp de l'Arpa del Clot 3050 (Cercis vs Catalpa, −8.7%), el Parc i la Llacuna 3707 (Gleditsia vs Melia, −3.5%). Largest win: Sant Andreu 1114, +554%.
- Winter shade: method lower than the city's in 14 of 26 groups.
- **Survival of the species chosen** (`backtest_survival_species.csv`, age-standardised share still standing in the latest inventory, species with ≥ 30 plantings, 58 species): method 84.7% vs city 83.7% on the 366 positions (`backtest_works_guide_positions.csv`); small-species-capped variant 86.7% vs 83.7% (the deck's 87% vs 84%). All 10,976 replacements 2018–2026: 79.3% still stand, 68.6% of those planted 5+ years earlier (`backtest_survival_age.csv`).
- **Infrared City on two groups** (`infrared_backtest.csv`, deck branch): Av. Rio de Janeiro (group 6128) mean UTCI before 27.91, city 27.59, method 27.15 °C (**−0.45 °C** vs the city); C. Piquer (4506) before 26.85, city 27.19, method 27.06 (−0.13 °C).

## 7. Barcelona: 69 barris, one at a time (30-species palette)
Source: `tool_v0_summary_<barri>_barcelona_sizeexact_trunkTERCERA.csv` (69 barris incl. la Barceloneta (PR #269); Porta not included).
- Medians, balanced layout: method **93.7%** of today's summer shade, S1a 89.3, S1b 88.8; margin over S1b **+3.9 pts** (over S1a +3.2).
- The method beats S1b and S1a in **69 of 69**; total runoff never above S1b's (69/69); winter shade ≤ today in 59 of 69 (median 97.4% vs S1b 101.7%).
- Narrow palette (7 species) instead of 30, best summer layout per barri: median 1.2 pts less (range −4.3 to +12.4) over 67 barris.
- City-palette (7 species) runs, best summer layout each (`barris_summary.csv`): 69/69 wins (incl. Porta), median margin over S1b 4.5 pts.

## 8. The whole city: one city-wide 15% cap (70 barris)
Source: `citylp_city_balanced.csv` (10 Dec run, deck PR #270; `scripts/citylp_balanced.py`) from `citylp_city.csv` and `citylp/` (PR #269). City palette (7 species), every plane in 70 barris (40,137 trees; la Barceloneta, Sants and Vilapicina added).

| Layout | Summer % | Winter % | Runoff hot change % | Effective species |
|---|---|---|---|---|
| S1a announced mix | 83.3 | 99.3 | +0.85 | 6.0 |
| S1b city practice | 81.7 | 95.7 | +0.92 | 6.3 |
| Method, per barri, summed | 88.5 | 106.6 | +0.64 | 6.4 |
| Method, city LP, summer only | 90.6 | 113.2 | +0.70 | 5.5 |
| **Method, city LP, balanced (headline)** | **90.0** | **104.9** | **+0.52** | **5.2** |

- Balanced city LP vs S1b per barri: **65 wins, 1 tie (Can Baró), 2 losses (la Salut, Sants-Badal, −0.7 pts each)** of the 68 barris with a per-barri S1b. Sants and Vilapicina have none (city palette infeasible under a per-barri cap) and are grey on the map.
- A layout that keeps winter shade at or below today exists: s0.50 w0.50 gives summer 88.8%, winter 99.1% (summed from `citylp/`, 70 barris).
- Three barris have no planes (la Clota, Ciutat Meridiana, Torre Baró): add-only runs on free spots (`citylp_add_only.csv`), 843 trees, summer shade +41.8% / +316.7% / +222.1% of today vs S1b +38.2 / +280.7 / +194.7; the last two only with the Barcelona palette (city palette infeasible). Not in the city totals.

## 9. Mataró transfer test (real LiDAR crowns)
Source: `databases/mataro/transfer_test.csv` (PR #200, 27 Nov; ICGC flight 20 Jul 2021). Six streets with the most planes, 640 trees. % of the planes' summer shade, pooled (weighted by trees).
- Method **123.2%**, S1b (Barcelona practice) 100.6, S1a 97.9, S1m (Mataró's own recent plantings) 82.6, random 81.3. Wins **6 of 6** streets vs S1b.
- Runoff below S1b on 6/6; winter shade below S1b on 6/6.

## 10. Florence transfer test
Source: `databases/florence/transfer_test.csv` (`scripts/florence_transfer_test.py`). Ten sites, 133 planes (200 m grid squares with at least 5 planes; the 15 m / ≥ 8 grouping was a discarded first run), Comune di Firenze LiDAR 2023 crowns for today's trees; LAI of new species from Barcelona's medians. Pooled % of the planes' summer shade:
- **Method with diversity floor 9.4 (pooled): 91.7%** (headline); method without floor 97.5; S1b (Barcelona practice) 73.6; S1a 70.5; S1f (Florence's recent plantings) 62.6; random 59.2.
- Wins **10 of 10** sites vs S1b; runoff below S1b on 10/10; winter shade below S1b on 10/10.

## 11. Felt temperature: Infrared City UTCI, Porta
Source: `infrared_utci_porta.csv` (PR #217, #219). Mean UTCI 12–17 h CEST on 15 July, cells near the planes (37,037 cells).
- Today 28.34 °C, S1b 28.58, method 28.46: **method −0.12 °C vs city practice, +0.12 °C vs today** (fails "no worse than today" on UTCI: young crowns at equal trunk size).
- S1c 28.53 vs method on the plan's positions 28.44: −0.09 °C over the area; **−0.24 °C near the 513 changed positions** (`plot_infrared_porta.py`).
- All differences are below 0.8 °C, the lower end of the Ladybug vs ENVI-met UTCI bias of 0.8–2.3 °C (Mannucci et al. 2025): same direction as shade, size not proven.

## 12. New planting spots (A), Porta
Source: `porta_planting_spots.csv`, `porta_spots_utilities_synthetic.csv`.
- 267 candidates: 153 free, 103 conditional, 11 blocked. With the synthetic utilities layer, 72 of the 153 free spots become conditional.

## 13. Validation and sensitivity (unchanged)
- **Heat proxy vs Ladybug UTCI** (mesh rerun, 7-species pre-fix layouts): r = −0.73 across points in S0, −0.82 on the S4 − S0 change (opaque crowns; −0.76 with LAI opacity). Slope ≈ −0.5 °C UTCI per hour of full shade. Python chain vs Grasshopper: bias −0.01 °C, r = 0.999. Honeybee Tier 2 on Pg Andreu Nin: +0.06 opaque / −0.15 °C porous.
- **Interception** s = 1.75 mm per unit LAI, calibrated on Anys & Weiler (2024): 16 urban Tilia cordata / Acer platanoides, Apr–Sep 2021, 51 events ≥ 1 mm; lime 1.85, maple 1.60; event RMSE 0.9–3.2 mm. At s = 0.86 and 0.83 the ranking holds (differences < 1%).
- **Δmin** = 91 m³ of Porta's total runoff: 1 mm interception error over 10.40 ha of S0 crowns = 104 m³ interception = 102 m³ runoff at T2-60; minimum event RMSE 0.89 mm → 91 m³.
- **Flow routing vs RESCCUE:** AUC 0.52 overall; the top 0.5% of open ground by upstream area is wet in 58–80% of cases (1.7–2.6× random).

## 8b. Whole city, 30-species palette, one shared cap (14 Dec, PR #288/#290)
`citylp_barcelona_comparison.csv`: S1a 87.2/101.9/11.2, S1b 86.6/102.5/17.7, balanced no floor 92.3/95.9/8.6, **balanced floor 17.7 91.4/96.0/17.8** (summer/winter % of today, eff. species). `citylp_barcelona_div17.7_balanced_per_barri.csv`: wins **69 of 70**, median gain +3.3 pts, loss Can Baró −0.1. Figure `ch7_city_map_bcn30.png` (crop of `slides/fig_v7/res_08_city_all_bcn30.png`). Headline for the city since Giovanni's go (14 Dec). Budget on this run (Giovanni 14 Dec): gain per tree = 4.8% × 19,371,249 / 6 / 40,137 ≈ 3.9 m²; 10 M€ (8,547 trees) ≈ 3.3 ha; 10,976 observed replacements ≈ 4.3 ha; nursery mix method ~194 € vs practice ~199 € (Sabadell, deck thread); Porta 1,950 m² unchanged; winter 96.0 vs 102.5 (H1 holds city-wide).

## 14. Cost and scale
Source: `cost_per_layout.csv`, `scripts/cost_per_layout.py`; the whole-city row of that CSV is the summer-only city LP (90.5%), so the balanced whole-city gain (90.0%, 6.7 m² per tree) comes from `citylp_city_balanced.csv`.
- Planting a street tree: **185 €** excl. VAT, average of Parcs i Jardins' latest planting contract (pers. comm. 7 Dec 2026). High bound 1,070 € with a large stump (CYPE); widening a pit +100 €.
- Replacing every plane, same cost for the method and city practice: **Porta 832 trees, 0.15–0.89 M€; whole city 40,137 trees, 7.4–42.9 M€** (47.0 M€ with every pit widened). The method's extra cost over city practice is **0**.
- **10 M€** at the high unit cost (1,170 €/tree) ≈ **8,500 replacements**; at the city-wide gain per tree (6.7 m² balanced, 7.2 m² summer only) the method shades **≈ 6 ha** more than city practice on summer afternoons (5.7–6.1 ha). The deck's budget slide uses the 10,976 observed replacements × 6.7 m² ≈ 7.3 ha, at no extra cost.
- City replacements 2018–2026: 10,976 observed, 13% of them planes; 47% of replacements are isolated single trees (`notes/tutor_feedback_10nov.md`).

## Whole city, 15% planes kept (MAIN city result since 14 Dec evening, Giovanni)

PR #300, `city_lp.py --keep=0.15`: 21,061 planes kept (largest LiDAR crowns, Ø ≥ 8.4 m, ASSUMPTION = the plan's large avenues; 15% of 140,404 street trees), 19,076 replaced in 70 barris; Barcelona palette, floor 17.7, balanced. S1b redrawn on the same replaced positions (10 draws); no S1a in this run.
`citylp_barcelona_div17.7_keep0.15_balanced_city.csv`: method 102.7 summer / 102.7 winter / 17.8 eff. species; S1b 100.8 / 105.5 / 17.5. Hotspot runoff −0.03% vs +0.06% of today. Per barri (`_balanced_per_barri.csv`): wins 68 of 69 replacing barris, median +1.3 pts, Can Baró −0.1 (loss: 99.8 vs 99.9), Vallbona keeps all planes. +3.2 m² per replaced tree → 10 M€ (8,547 trees) ≈ 2.7 ha; 10,976 replacements ≈ 3.5 ha. Cost 19,076 × 185 € = 3.5 M€ to × 1,069 € = 20.4 M€.
Do NOT use the S1a/S1b rows of `citylp_barcelona_div17.7_keep0.15_city.csv` (all-planes runs). The all-planes 30-species run (91.4 vs 86.6, 69 of 70) is now the STRESS TEST.
- Keep 15%, winter-weighted S4_s0.25_w0.75_r0.00 (summed over the 70 tool_v0_citylp_barcelona_div17.7_keep0.15_*.csv): summer 101.9%, winter 100.3% of today. No swept layout has winter <= 100 and summer > 100.8 (those with winter < 100 have summer <= 96.8).
