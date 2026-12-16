# Validation {#sec:validation}

<!-- Draft 2, 8 Dec 2026. Numbers from thesis/results_numbers.md (8 Dec): §6 back-test, §9 Mataró (LiDAR crowns), §10 Florence, §11 Infrared City, §13 validation. -->

A method that chooses trees has to be checked in two ways:

- **Its parts:** do the models inside it measure what they claim to measure?
- **The method as a whole:** does it choose better than the people who choose today?

This chapter answers both. It describes what each part was checked against, and how far each check goes. It then tests the method on what Barcelona really planted, and in a second city. The results for Porta follow in Chapter 7.

## Validation strategy {#sec:val-strategy}

No field data exist that would measure a layout before it is planted. Validation therefore rests on four kinds of evidence, each matched to one part of the method (@tbl:val-strategy):

- **Calibration:** a parameter fitted on open field measurements;
- **Cross-model checks:** the fast models inside the optimiser compared with slower, more complete ones;
- **Resolution:** the smallest difference the model can tell apart, so that smaller differences are not read as results;
- **Back-testing:** the method given the same choice the city faced, at the same positions, and compared with what the city did.

| Part of the method | Checked against | Type of check | Section |
|---|---|---|---|
| Rain held by a crown | Field interception data from Freiburg | Calibration | [Interception](#sec:val-interception) |
| Heat proxy (shade) | Ladybug UTCI, Tier 1 and Tier 2 | Cross-model | [Heat proxy](#sec:val-heat) |
| Flood hotspots from flow routing | RESCCUE flood model maps | Cross-model | [Routing](#sec:val-routing) |
| Runoff differences | Error of the calibration | Resolution | [Resolution](#sec:val-resolution) |
| The whole method | What the city planted, 26 groups | Back-test | [Back-test](#sec:val-backtest) |
| Shade as felt temperature | Infrared City UTCI, Porta and two back-test streets | Cross-model | [Infrared](#sec:val-infrared) |
| The whole method elsewhere | Mataró and Florence, their streets and their practice | Transfer test | [Transfer](#sec:val-transfer) |

: What each part of the method is validated against. {#tbl:val-strategy}

The back-test is the main validation. It is the only check that compares the method with real decisions, made by the city, in real streets. The other checks say how far each number can be trusted.

## Interception: calibration on field data {#sec:val-interception}

The runoff model stores rain on each crown up to a depth of s × LAI (Chapter 5). The parameter s was fitted on open field data from Freiburg [@anys2024]:

- 16 urban trees, small-leaved lime and Norway maple;
- April to September 2021, leaf-on;
- 51 events of at least 1 mm.

The pooled median is **s = 1.75 mm per unit of LAI** (lime 1.85, maple 1.60). Per event, the error of the fitted model is 0.9–3.2 mm (RMSE, from the best to the worst tree).

![Calibration of canopy storage on the Freiburg field data of Anys and Weiler (2024). Left: fitted storage S of each tree against its measured LAI, with the least-squares line through the origin (1.73 mm per unit of LAI; the method uses the pooled median of the per-tree ratios, 1.75). Right: the bucket model against observed interception for one tree](fig/ch6_interception_calibration.png){#fig:interception}

**Is 1.75 mm plausible?** At an LAI of 2.3, a crown then holds about 4 mm. That is within the first 2–4 mm of a storm that leafy crowns are reported to hold [@kuehler2017]. The fitted value includes the evaporation during an event. For Barcelona's short, intense storms the true value may be lower. Two lower values were therefore tested:

- 0.86 mm, the surface storage measured in a rainfall simulator [@xiao2016];
- 0.83 mm per unit LAI, for *Quercus ilex* [@hassan2017].

With either, every difference between layouts shrinks roughly in proportion to s, and keeps its sign. The ranking of layouts does not change, and every difference stays below 1% of Porta's runoff.

**Limit.** The calibration trees are two temperate species in Germany, not Mediterranean street trees. No open interception data for a Barcelona street tree were found. The same s is used for all species (`ASSUMPTION`). A test with one storage factor per species did not change the ranking either.

## Heat proxy against Ladybug {#sec:val-heat}

The optimiser cannot run a UTCI simulation for each of thousands of layouts. It uses a shade proxy instead: effective shade on sunlit open ground, with crown opacity from LAI (Chapter 5). The proxy is only useful if it moves the way felt temperature moves.

**The check.** On one street, Passeig d'Andreu Nin, the proxy was compared with Ladybug's UTCI at the same 1,974 points, the same hours (12–17 h) and the same crowns (Tier 1):

- **Across points,** in today's layout, more proxy shade means lower UTCI: **r = −0.73**.
- **On the change between layouts** (optimised minus today), **r = −0.82** with opaque crowns, and −0.76 with LAI opacity.
- **The slope** is about −0.5 °C of UTCI per hour of full shade.

So the proxy ranks points and layout changes the way Ladybug does. Its correlation is close to the rank agreement of a published UTCI surrogate (Kendall 0.84) [@tanliu2026]. A different measure, though, so the two numbers are not directly comparable.

**A second chain.** The Ladybug chain was rebuilt in Python, so that crowns could pass light through τ = exp(−0.5 × LAI), as proposed by @peng2026. Against the Grasshopper run, the Python chain has a bias of −0.01 °C and r = 0.999 over 4,271 points in Porta. It reproduces Ladybug, and it can be run on all of Porta without opening Rhino.

**All of Porta.** Over the 21,352 points of Porta's plane streets, the optimised layout differs from today by −0.04 °C of UTCI with opaque crowns and −0.11 °C with porous crowns. A Honeybee run with porous crowns on Passeig d'Andreu Nin (Tier 2) gives −0.15 °C. Per point, the change ranges over about ±1 °C.

**What this allows us to say.** The method's heat claim is about **shade**, not degrees:

- The proxy ranks points and layout changes as the simulation does. That supports a ranking, not a claim in degrees: on Passeig d'Andreu Nin, with opaque crowns, the optimised layout was 0.12 °C warmer than today, and the sign of the change flips between opaque and porous crowns. The defensible statement is "no worse within model uncertainty", not "cooler".
- The difference between layouts, averaged over a district, is a tenth of a degree. That is below the lower end of the error of Ladybug against ENVI-met (UTCI bias 0.8–2.3 °C) [@mannucci2025].
- Ladybug treats trees as shade only. The cooling from transpiration is missing from both tools [@mannucci2025].

The thesis therefore reports summer shade as the heat result, and says "cooler" only where the simulation shows it.

**Two engines on one street.** With today's trees on Passeig d'Andreu Nin, Infrared City gives a mean UTCI of 30.00 °C and Honeybee, with opaque crowns, 30.81 °C (15 July, 12 to 17 h): a gap of 0.81 °C, at the lower end of the 0.8–2.3 °C bias between Ladybug and ENVI-met reported by @mannucci2025 (@fig:ir-hb). Point by point the two agree at r = 0.88. This Infrared run may sit one hour later than the Honeybee window, so part of the gap may be timing. Absolute degrees therefore depend on the engine; differences between layouts computed with one engine are what the thesis compares.

![Passeig d'Andreu Nin, today's trees: mean UTCI from 12 to 17 h on 15 July from Infrared City and from Honeybee with opaque crowns, and their difference. Weather: El Prat TMYx 2011–2025](fig/ch6_infrared_vs_honeybee.png){#fig:ir-hb}

These Ladybug runs used seven-species layouts computed with the crowns before touching crowns were separated (Chapter 7). The final layouts were checked with a second, independent engine, Infrared City, in the next section.

## Felt temperature: Infrared City {#sec:val-infrared}

Infrared City computes UTCI on a 1 m grid [@chronis2020] from the same buildings and terrain; each tree is given by its genus, height and crown diameter, with the engine's default canopy (no LAI). Its terms of use do not allow its results to train a surrogate model, so it is used here only as a check on finished layouts, never inside the optimiser.

**Porta.** The mean UTCI from 12 to 17 h on 15 July, over the 37,037 cells near the planes, is 28.34 °C today, 28.58 °C with city practice and 28.46 °C with the method (@fig:infrared-porta). The method is **0.12 °C cooler than city practice**, the direction the shade proxy predicts. It is also **0.12 °C warmer than today**: every new tree enters with the median crown of its species at one trunk size class (Chapter 5), while today's planes are mature trees, many of them larger than that class. On the 513 positions of the city's own plan (S1c), the method is 0.24 °C cooler than the plan near the changed trees, and 0.09 °C cooler over the whole area.

![Porta, mean UTCI from 12 to 17 h on 15 July (Infrared City): today, city practice (S1b), the city's plan (S1c; Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona) and the method (balanced layout, all 832 positions). Top row: the four layouts; titles give the mean of the cells within 4 m of all 832 planes. Bottom row: the method minus today, minus city practice and, for the method layout restricted to the plan's 513 positions, minus the plan (mean near those positions); blue is cooler. The −0.09 °C against S1c in the text is that restricted layout over the whole area](fig/ch6_infrared_porta.png){#fig:infrared-porta}

**Two back-test streets.** On Av. Rio de Janeiro (group 6128) the mean UTCI near the replaced trees is 27.59 °C with the city's choice and 27.15 °C with the method's, **0.45 °C cooler** (@fig:rio-utci). On Carrer de Piquer (group 4506) the method is 0.13 °C cooler than the city's choice; there, both replacements are warmer than the trees they replaced.

**Reading.** Every difference is below 0.8 °C, the lower end of the UTCI bias between Ladybug and ENVI-met (0.8–2.3 °C) [@mannucci2025]. Infrared City confirms the **direction** of the shade result against city practice and against the city's plan. It does not prove its size, and it shows that no replacement at equal trunk size reaches today's mature planes on felt temperature in the first years.

## Flood hotspots: routing against RESCCUE {#sec:val-routing}

The runoff objective counts water at flood hotspots. The method finds where water converges by routing it over the terrain model (Chapter 5). Barcelona's RESCCUE project mapped where the drainage system floods in a design storm. The two were compared over Porta's open ground:

- **Overall,** upstream area barely separates wet from dry cells: ROC AUC 0.52, close to chance.
- **At the top,** the top 0.5% of open ground by upstream area is wet in 58–80% of cases. That is 1.7–2.6 times what chance would give.

![Porta: surface-water routing (no sewer) against the RESCCUE 1D/2D flood depth. Left: for the 10-year storm today, RESCCUE wet cells against the same area of highest upstream area. Right: share of picked cells that RESCCUE floods, as more open ground is picked, for four storms (dotted: random pick). Source: PDISBA'19-RESCCUE, Barcelona Regional and Ajuntament de Barcelona](fig/ch6_routing_vs_resccue.png){#fig:routing}

The routing finds the main points where water converges. It is not a flood map. A likely reason, not yet tested, is that the sewer network, which RESCCUE models and the routing does not, decides much of where water ends up. The hotspots used in the objective therefore stay tied to the city's Resilience Atlas index, and the routing only says which trees drain towards them.

## What the runoff model can resolve {#sec:val-resolution}

A difference in runoff means something only if it is larger than the error of the model that computes it. That error comes from the interception calibration (above), and turning it into cubic metres takes three steps.

1. **The error per square metre of crown.** Against the measured storms, the calibrated model gets the interception of an event wrong by 0.89 mm on average (the smallest RMSE of the calibration). That is 0.89 litres of water per square metre of crown.
2. **From one square metre to Porta.** Today's street crowns cover 10.4 ha of Porta, 104,000 m². An error of 1 mm over that area is 104,000 litres, or 104 m³ of water held, or not held, by the crowns.
3. **From water held to runoff.** Not all of the water that the crowns fail to hold runs off: part of it soaks into the ground. Running the runoff model with 1 mm more interception on every crown, in the 2-year, 60-minute storm (T2-60), lowers Porta's total runoff by 102 m³.

So an interception error of 0.89 mm is a runoff error of 0.89 × 102 ≈ **91 m³**. This is **Δmin**: two layouts whose total runoff differs by less than 91 m³ cannot be told apart by the model. It is about 0.5% of Porta's runoff in the design storm (about 17,650 m³). For example, the method and city practice differ by 12 m³, less than a seventh of Δmin, so they are read as equal.

The calculation treats the error as the same for every tree (`ASSUMPTION`). If the errors of single trees were independent, they would partly cancel and Δmin would be smaller; the calibration cannot tell which case holds, so the larger, safer value is used.

**Consequence.** Δmin is a difference in Porta's total runoff. Every total-runoff difference between layouts in Porta is below it (Chapter 7). Hotspot runoff is reported, but not tested against Δmin, because Δmin was not derived at that scale; nor is it applied to other barris. Runoff is therefore used as a **do-no-harm check**: a layout passes if it is not worse than city practice. It is never claimed as a gain.

## Back-test: what the city really planted {#sec:val-backtest}

The strongest test of a method that advises a decision is to give it a decision that was already taken, and compare. Barcelona's quarterly tree inventory makes that possible. It records, position by position, when a species changed between 2018 and 2026.

**The groups.** A group is a place where the city replaced many trees at once:

- at least 10 trees changed species in the same quarter, within 25 m of each other;
- at least half of the new trees are in the smallest trunk class, so that they look like a real planting and not a re-coding of the inventory;
- the barri has LiDAR tree crowns.

This gives **26 groups and 366 positions** across Barcelona (@fig:backtest-map). Street works were found in city notices or the press for some of them: on Carrer de Piquer, the works and the tree change are both confirmed. The others are probably replacement campaigns. In every case, the inventory records what the city actually planted.

**City practice is not a rule.** In the 26 groups, about one new tree in five is of a larger size class than its sidewalk allows under the sizing rule of the Plec of 2024 (36 of 171 trees with a known class on both sides, @fig:practice-rule). The method is held to the sizing rule, so the back-test compares it with a city that does not always follow it; the comparison is conservative for the method.

**The test.** In each group, every other tree is kept as measured. The same positions are then given three answers:

- **before:** the species the city removed;
- **city:** the species it planted;
- **method:** the species the method chooses, with the balanced weights and the city's rules (the 15% cap, the sizing rule by sidewalk width of the 2011 street-tree guide, unchanged in the Plec of 2024 [@parcsjardins2024plec], and the Barcelona palette).

All species are compared at the same trunk size (`ASSUMPTION`). The comparison is therefore between species, not between young trees and old ones. Shade is scored within 40 m of the positions (`ASSUMPTION`), which holds every summer shadow in the 12–17 h window.

![The 26 back-test groups across Barcelona: dot size is the number of trees, colour the method's summer shade gain over what the city planted (%)](fig/ch6_backtest_map.png){#fig:backtest-map}

![The 26 back-test groups: share of the city's new trees that are larger than the sidewalk allows (green: all within the rule; terracotta: all larger). Dot size is the number of new trees (legend). Sources: Open Data BCN, street-tree inventory 2018–2026; Parcs i Jardins, sizing rule](fig/ch6_practice_vs_rule.png){#fig:practice-rule}

**Result.** The method gives more summer shade than the city's choice in **23 of the 26 groups** (@tbl:backtest).

| Measure | Method compared with the city's choice |
|---|---|
| Groups where the method gives more summer shade (gain > 1%) | 23 of 26 |
| Summer shade per new tree, median (m² h) | 130 against 76 |
| The same as average shaded area per tree (m²) | 21.6 against 12.6 |
| Summer shade, all 366 positions together | +45% |
| Groups where the method sends more runoff to the flood hotspots | 0 of 26 |
| Groups where the method casts less winter shade (more winter sun) | 14 of 26 |

: Back-test on 26 groups the city replaced between 2018 and 2026, same positions, same trunk size. Average shaded area = m² h over the six hourly sun positions from 12:00 to 17:00, divided by six. Green: better than the city's choice; terracotta: worse. {#tbl:backtest}

Read as an area: each new tree chosen by the city shades, on average over a summer afternoon, about 13 m² of open ground. The same tree chosen by the method shades about 22 m². That is **1.7 times** as much, for the same works and the same cost (Chapter 7).

**Where the method loses.** Three groups go the other way:

- In el Poble-sec, ten positions on a narrow street, where the city planted *Tecoma stans* and the method *Hibiscus syriacus*: −60%. Only small species fit, and both choices give little shade.
- In el Camp de l'Arpa del Clot (20 positions) and el Parc i la Llacuna del Poblenou (11), by 9% and 3%. These are small margins.

The three losses have different causes:

- **el Poble-sec (narrow sidewalks):** seven of the ten positions are "small" sidewalks. Where the sidewalk allows only small trees, the palette offers little, and the city's choice can be as good or better.
- **el Camp de l'Arpa del Clot (unmeasured positions):** all 20 positions lack a façade-bounded sidewalk width, so only the façade test applies to the method.
- **el Parc i la Llacuna del Poblenou (rule asymmetry):** the city planted large *Gleditsia* on medium sidewalks. The city's choice is not held to the sizing rule, while the method's is. The largest wins are where large species fit. In Sant Andreu, the city planted *Fraxinus ornus* where the method chooses *Celtis australis*, and the method gives more than six times the shade per tree.

**Two streets as people see them.** On Carrer de Piquer the works and the change of species are both on record, and the street can be seen before and after (@fig:piquer). On Av. Rio de Janeiro, the largest group with a felt-temperature check, the method's trees keep the pavement cooler than the city's along the whole row (@fig:rio-utci).

![Carrer de Piquer, el Poble-sec, before (left, January 2022) and after (right, August 2024) the replacement recorded in the inventory. Images: © Google Street View, captured January 2022 and August 2024](fig/ch6_piquer_before_after.jpg){#fig:piquer}

![Av. Rio de Janeiro (group 6128): mean UTCI from 12 to 17 h, method minus the city's choice, Infrared City. Blue is cooler with the method; circles are the replaced positions](fig/ch6_rio_utci.png){#fig:rio-utci}

**Does it depend on how the rules are read?** The test was run under three readings of the sizing rules (@tbl:backtest-rules).

| Reading of the rules | Groups won | Median per tree, city → method (m² h) | All positions |
|---|---|---|---|
| Sizing by sidewalk width (headline) | 23 of 26 | 76 → 130 | +45% |
| Guide sizing, small species held to the guide's adult size | 20 of 26 | 76 → 129 | +44% |
| Façade test only (crown radius ≤ distance to façade) | 15 of 26 | 76 → 110 | +36% |

: Back-test under three readings of the sizing rules. {#tbl:backtest-rules}

The façade-only reading is stricter than the city's own practice. On narrow streets with balconies it leaves only the smallest species. Under all three readings the method wins most groups, and its overall margin stays between +36% and +45%.

**Do the chosen species survive?** A layout that wins on shade would be of little use if its species died young. The city's own records give a check. For every replacement planted from 2018 to 2026, the latest quarterly inventory shows whether a tree of the same species still stands at the position. Of the 10,976 replacements, 79% still stand; of those planted more than five years earlier, 69%. A missing tree is not proof of a death, so these shares are lower bounds. For each species with at least 30 plantings (58 species), the share still standing is standardised by years since planting, so that species planted earlier are not penalised for having had more time to fail. Weighted by the species each layout puts on the 366 back-test positions, the expected survival is **84.7% for the method and 83.7% for the city's choice** (95–97% of positions covered). With small species held to the guide's adult size, the method's figure is 86.7%. The method does not buy its shade with fragile species. Survival is a check here, not an objective: the optimiser does not see it.

**Limits of the back-test.**

- All trees are compared at the same trunk size. The test compares species, not the years a young tree needs to grow.
- The city's choice is not held to the sizing rule or to façade clearance; the method's is. This favours the city, which makes the comparison conservative.
- Trees removed without replacement, or added at new spots, are not in the test.
- The groups were selected by rule, not at random. They represent group replacements, not the one-by-one replacements that make up most of the city's work.

## Transfer tests: Mataró and Florence {#sec:val-transfer}

A method built in one district could fit that district alone. The transfer tests ask whether it travels: first to another Catalan city with the same regional data, then to a city in another country, with other rules and other data.

Both are **forward what-ifs**, not back-tests. Neither city has a series of inventories from which a replacement could be replayed. Instead, on each test site, every plane is replaced at the same positions, with the new species at the method's equal trunk size, by:

- **the method:** the same core as in Barcelona, with the 30-species palette, the 15% cap, façade clearance and the balanced weights;
- **the city's own practice, the baseline:** the species mix of its youngest trees (trunk girth below 30 cm), read as recent plantings (`ASSUMPTION`): S1m in Mataró, S1f in Florence;
- **a random palette;**
- **Barcelona's mixes, S1a and S1b, for reference only:** Barcelona's practice is not a baseline in another city, but it shows how much of the gain comes from the palette rather than from the place.

Each practice and the random palette are drawn five times. Summer shade is given as a share of the shade of today's planes as measured by LiDAR, pooled over the sites and weighted by the number of trees.

### Mataró {#sec:val-mataro}

Mataró, a coastal city 30 km north-east of Barcelona, was chosen because it publishes a full design storm, its tree inventory could be obtained, and its LiDAR comes from the same regional survey as Barcelona's (ICGC, flight of 20 July 2021, leaf-on). Every existing tree takes its own LiDAR crown, and buildings take their LiDAR roof heights. The test sites are the six streets with the most plane trees, 640 positions in five barris.

| Street (barri, planes) | Method | S1m, Mataró's practice | Random | S1a (Barcelona) | S1b (Barcelona) |
|---|---|---|---|---|---|
| Jaume Isern (Eixample, 76) | [179]{custom-style="Better"} | 121 | [124]{custom-style="Better"} | 145 | 150 |
| Ronda Alfons X el Savi (Eixample, 124) | [94]{custom-style="Better"} | 62 | [60]{custom-style="Worse"} | 75 | 74 |
| Francesc Layret (Pla d'en Boet, 137) | [131]{custom-style="Better"} | 89 | [82]{custom-style="Worse"} | 111 | 107 |
| Foneria (Vista Alegre, 150) | [90]{custom-style="Better"} | 56 | [57]{custom-style="Better"} | 71 | 72 |
| València (Cerdanyola, 89) | [123]{custom-style="Better"} | 91 | [88]{custom-style="Worse"} | 98 | 106 |
| Ronda Miguel de Cervantes (Palau-Escorxador, 64) | [176]{custom-style="Better"} | 114 | [116]{custom-style="Better"} | 123 | 141 |
| **All six streets, pooled** | [**123**]{custom-style="Better"} | **83** | [**81**]{custom-style="Worse"} | **98** | **101** |

: Mataró transfer test: summer shade of the new trees as a % of the shade of today's planes, as measured by Mataró's LiDAR. Green: better than S1m, Mataró's own practice; terracotta: worse. Barcelona's mixes are shown for reference and not coloured. {#tbl:mataro}

![Mataró: the six streets with the most plane trees, summer shade of the method against Mataró's own practice (S1m), as a share of the planes' shade. Sources: Ajuntament de Mataró, arbrat (2026); ICGC, LiDAR 2021; Overture Maps (ODbL)](fig/ch6_mataro_map.png){#fig:mataro-map}

- **Summer shade:** the method beats Mataró's own practice on **all six streets**, with 123% of the planes' shade against 83%. Several streets exceed 100%: there the new trees cast more shade than today's planes as LiDAR measures them. For reference, Barcelona's practice would reach 101%.
- **Runoff:** the method's runoff is below Mataró's practice on all six streets, and within ±1.3% of today's planes.
- **Winter shade:** the method casts less winter shade than Mataró's practice on five of the six streets.

### Florence {#sec:val-florence}

Florence is the harder test: another country, no species cap, no sizing rule by sidewalk width, and a different inventory. The test area is Firenze Nova, where the Life Escapos census records every public tree and the Comune's LiDAR of 2023 gives each one a crown [@comunefirenze2023lidar]. The test sites are the plane groups in a 200 m grid, with at least five planes each: ten sites, 133 planes.

**Crowns from LiDAR.** In Florence the census records height and crown width, so the LiDAR crowns can be checked tree by tree (@fig:florence-lidar). Over 1,420 trees, LiDAR height has r = 0.97 against the census (bias +1.08 m, RMSE 1.55 m) and crown width r = 0.81 (bias +0.22 m, RMSE 2.15 m). The census values are themselves most likely derived from remote sensing, so this is agreement between two remote-sensing methods, not accuracy against field measurement.

![Firenze Nova: LiDAR 2023 against the Life Escapos census, for height (left) and crown width (right), 1,420 trees; agreement between two remote-sensing sources, not field accuracy. LiDAR data provided by the Comune di Firenze, from the aerial survey of May–June 2023](fig/ch6_florence_lidar_check.png){#fig:florence-lidar}

| Pooled over 10 sites | Summer shade, % of the planes' |
|---|---|
| **Method, diversity floor 9.4 (headline)** | [**91.7**]{custom-style="Better"} |
| Method, no floor | [97.5]{custom-style="Better"} |
| **S1f, Florence's recent plantings (baseline)** | **62.6** |
| Random palette | [59.2]{custom-style="Worse"} |
| S1b, Barcelona's city practice (reference) | 73.6 |
| S1a, Barcelona's announced mix (reference) | 70.5 |

: Florence transfer test, Firenze Nova: summer shade of the new trees as a % of the shade of today's planes, as measured by the Comune's LiDAR. Green: better than S1f, Florence's own practice; terracotta: worse. Barcelona's mixes are shown for reference and not coloured. {#tbl:florence}

![Florence, Firenze Nova: the ten test sites, summer shade of the method against Florence's own practice (S1f), as a share of the planes' shade. Sources: Comune di Firenze, LiDAR 2023 and Alberi (CC BY 4.0); Overture Maps (ODbL)](fig/ch6_florence_map.png){#fig:florence-map}

- **Summer shade:** the method beats Florence's own practice on **all ten sites**, with or without the diversity floor. With the floor at Barcelona's announced-mix level (9.4 effective species over the pooled project), it keeps 91.7% of the planes' shade against 62.6% for Florence's recent plantings. For reference, Barcelona's practice would reach 73.6%.
- **Runoff and winter:** the method's runoff is below Florence's practice on all ten sites, with or without the floor. Its winter shade is lower than Florence's practice on all ten sites without the floor, and on eight of ten with the floor at 9.4.

**Why the gain is so large.** The method and Florence's practice plant the same positions, at the same trunk size and with the same Barcelona crowns, so the whole gap comes from which species go where. Three things widen it in Florence:

- **Florence's practice is close to a random draw.** Its recent mix keeps 62.6% of the planes' shade, a random palette 59.2%. The mix comes from all public trees, parks included, so it is not chosen for street shade; the method, instead, takes the species with the widest crown that fits each position, *Gleditsia triacanthos* on most sites.
- **No sizing rule applies.** Sidewalk widths are not measured in Florence, so only façade clearance limits the crowns. In Barcelona the sizing rule keeps small species on narrow sidewalks; here large species can go almost everywhere, for the method and the practices alike, and the method uses that room more.
- **Above 100% on some sites.** Where the method exceeds today's planes (F2, F3, F9, F10), the new trees take Barcelona's median crowns, which can be larger than the crowns the Comune's LiDAR measures on those planes today.

The margin is therefore an upper bound on what the method would add in Florence, not a forecast.

### What the transfer tests carry {#sec:val-transfer-limits}

The two tests share a set of approximations, which must be stated whenever they are shown:

1. **New trees take Barcelona's crowns.** The palette species are given their Barcelona LiDAR medians in both cities. In Florence, the LAI of every tree is also taken from Barcelona, because the Florence point cloud is unclassified and its LAI proxy is about twice Porta's for the same species.
2. **Buildings.** Mataró uses its LiDAR roof heights; Florence uses Overture Maps, with 9 m where no height is given. The ground is flat in both.
3. **Runoff.** Neither city has a pluvial hazard map usable here, so runoff counts all open ground, and Barcelona's T2-60 storm is used only to rank layouts.
4. **Sizing.** Sidewalk widths are not measured in either city, so only façade clearance applies, to the method and to the practices alike.
5. **The 15% cap** is the method's rule, applied in both cities; neither has such a rule.
6. **Local practice** (S1m, S1f) is inferred from trunk girth, not from planting dates. In Florence it comes from all public trees, parks included.
7. **One species per site.** Without a floor, the balanced layout plants mostly one species on each Florence site (*Gleditsia triacanthos*); the floor of 9.4 holds over the pooled project, not on each site.
8. **The palette is Barcelona's.** The 30 species, their crowns and their leaf calendars come from Barcelona. Whether each one suits Florence's colder winters and its nurseries was not checked, and the city's own rules (its *Regolamento del patrimonio arboreo*) are not encoded.

The transfer tests therefore show that the method runs elsewhere and ranks species consistently against each city's own practice. They do not show how large the gain would be there: that needs the local palette, crowns and rules.

## What the validation supports {#sec:val-summary}

| Claim | Evidence | Verdict |
|---|---|---|
| The method chooses species that give more summer shade than the city's choice | Back-test 23 of 26; 69 of 69 barris; Mataró 6 of 6; Florence 10 of 10 | Supported, at equal trunk size |
| The proxy ranks points and layout changes as UTCI does | Proxy vs Ladybug r = −0.73 (points), −0.82 (change) | Supported for ranking |
| More shade is cooler to stand in | Infrared City: −0.12 °C vs city practice in Porta, −0.45 °C on Av. Rio de Janeiro | Direction supported; size within model error |
| The method is no warmer than today | Infrared City: +0.12 °C in Porta | Not supported in the first years |
| The method does not increase runoff against city practice | Back-test 0 of 26 worse; Mataró and Florence never worse | Supported as do-no-harm |
| The method reduces runoff | All total-runoff differences in Porta below Δmin = 91 m³ | Not resolved |
| The method transfers to another city | Mataró 6 of 6, Florence 10 of 10 | Supported, with Barcelona's crowns for the new trees |

: What the validation supports, and how strongly. {#tbl:val-summary}

<!--
FIGURES TO PRODUCE (ch. 6)
- fig/ch6_validation_strategy.png  flowchart: module → check → section (from @tbl:val-strategy); rendered image, not native shapes (Giovanni's slide rule).
- fig/ch6_backtest_map.png  Barcelona map, 26 group centroids (backtest_works_guide.csv x,y), dot size = n, colour = gain % method vs city (clip ±100), barri boundaries. Existing deck map in scripts/make_backtest_deck.py can be reused.
- optional: per-group bar pairs (city vs method m² h per tree), as in the back-test deck slide "Summer shade per new tree".
- optional: one localised group (Av. Rio de Janeiro or Piquer) before / city / method, aerial + crowns (tutor P2–P3; Street View stays private).

PROVISIONAL CITATION KEYS (new in this chapter; others as in chapters 2–5)
hassan2017     #8   Hassan, Ghimire & Lubczynski 2017, J. Hydrol. 555:489–505
tanliu2026     #80  Tan & Liu 2026, Sustain. Cities Soc. 149:107726 (already used in ch. 4)
Already in ch. 2–5: anys2024, kuehler2017, xiao2016, peng2026, mannucci2025.
Data credits in prose (Appendix B): Open Data BCN arbrat viari (quarterly, 2018–2026); ICGC LiDAR 2021; RESCCUE; Ajuntament de Mataró tree inventory (Llicència oberta d'ús d'informació – Catalunya); Overture Maps (ODbL); Comune di Firenze LiDAR 2023.
Mataró choice: notes/catalan_transfer_city.md §5b (design storm), §3b (tree data); ICGC LiDAR flight 20 Jul 2021 (mataro_transfer_test.md).
-->
