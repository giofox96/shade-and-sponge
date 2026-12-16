# Results {#sec:results}

<!-- Draft 3, 8 Dec 2026. All numbers from thesis/results_numbers.md (rebuilt 8 Dec from the CSVs: Porta re-run 27 Nov,
barris 28 Nov–4 Dec, whole city 28 Nov, cost 7 Dec). Feedback integrated (notes/tutor_feedback_24nov.md, 1 Dec):
readable units, results on maps, why the method works, where it loses, every result labelled with its comparison. -->

This chapter reports what the method does, from one neighbourhood to the whole city. Every result states what it is compared with:

- **Porta, the 832 planes,** against today (S0), the announced mix (S1a) and city practice (S1b);
- **the city's own plan** for 513 of those planes (S1c);
- **69 barris, one at a time,** against S1a and S1b;
- **the whole city with one shared cap,** keeping 15% planes, against S1b, and replacing every plane as a stress test;
- **cost and scale.**

The back-test and the transfer tests are in Chapter 6.

**Units.** Summer shade is reported as a share of today's (S0), on the hot-afternoon window, 12–17 h. Where an area helps, it is also given as the **average shaded area**: the open ground that the crowns shade, on average, over that afternoon (the sum over six hourly sun positions, divided by six). Runoff is in cubic metres for the T2-60 design storm. Unless stated otherwise, "the method" is the balanced layout (weights: summer 0.50, winter 0.25, runoff 0.25), and "city practice" is S1b: synthetic layouts rebuilt from the open inventory, drawing at random from the mix the city really planted where planes were replaced in 2018–2026.

## Porta: replacing the plane trees {#sec:res-porta}

@tbl:porta-r compares the method with today and with the city's two baselines.

| Scenario | Summer shade, % of today | Average shaded area (m²) | Winter shade, % of today | Total runoff (m³) | Effective species |
|---|---|---|---|---|---|
| S0 today | [100]{custom-style="Better"} | [60,020]{custom-style="Better"} | [100]{custom-style="Better"} | 17,649 | (planes) |
| S1a announced mix | [98.3]{custom-style="Better"} | [59,023]{custom-style="Better"} | [107.7]{custom-style="Worse"} | 17,653 | [7.8]{custom-style="Worse"} |
| **S1b city practice** | **97.6** | **58,591** | **106.4** | **17,660** | **15.8** |
| S1 random palette | [91.4]{custom-style="Worse"} | [54,870]{custom-style="Worse"} | [108.3]{custom-style="Worse"} | 17,681 | [28.5]{custom-style="Better"} |
| Method, no diversity floor | [103.2]{custom-style="Better"} | [61,932]{custom-style="Better"} | [98.4]{custom-style="Better"} | 17,647 | [7.1]{custom-style="Worse"} |
| **Method, diversity floor 15.6** | [**102.2**]{custom-style="Better"} | [**61,352**]{custom-style="Better"} | [**98.8**]{custom-style="Better"} | **17,648** | **15.6** |

: Porta, the 832 plane positions replaced. Barcelona palette (30 species), sizing rule by sidewalk width, all species at the same trunk size class (TERCERA where the city has enough trees of the species, else SEGONA). S1a, S1b and random are means of 10 draws. The method's headline layout is the balanced one with a diversity floor of 15.6 effective species, the diversity of city practice (see Diversity below); the layout without a floor is shown as a bound. Green: better than city practice (S1b); terracotta: worse. Runoff differences are below what the model resolves (Chapter 6) and are not coloured. The city's plan (S1c) names a species for 513 of the 832 positions only, so it is compared on those positions in its own table (@tbl:s1c). {#tbl:porta-r}

**Summer.** City practice keeps slightly less shade than today's planes (97.6%). At the same diversity, the method gives **102.2%**, 4.6 points more. As an area, the method shades about **2,800 m² more** open ground than city practice on an average summer afternoon, and about 1,300 m² more than today's planes. Without the floor it gives 103.2%.

**Winter.** In winter, shade is a cost, because it takes sun from people who want it. City practice casts 6% more winter shade than today's planes. The method casts slightly less than today (98.8%). The method therefore gives more summer shade **and** more winter sun than city practice.

**Runoff.** Total runoff over Porta is 17,648 m³ with the method against 17,660 m³ with city practice, a difference of 12 m³ (5 m³ against the announced mix). That is well below Δmin = 91 m³, the smallest total-runoff difference the model can resolve (Chapter 6). The result is read as **equal**: the method does no harm to runoff. At the flood hotspots the method sends 2,697 m³, against 2,705 m³ for city practice; this is reported because it shows where the water goes, but it is not tested against Δmin.

**Chance.** A random choice from the same palette, under the same rules, gives 91.4%. Choosing species well is worth about 11 points of summer shade over choosing them at random, and city practice already captures more than half of that gain.

![Porta: the species planted at the 832 plane positions by city practice (S1b, one draw, left) and by the method (balanced layout with the diversity floor of 15.6, right)](fig/ch7_porta_practice_vs_method.png){#fig:porta-map}

@fig:porta-map places the two layouts on the map. City practice spreads many species evenly over the streets. The method groups species by street: the large, dense crowns of *Gleditsia triacanthos* and *Celtis australis* go on the wide sidewalks, and smaller species where the sidewalk allows only those.

### The trade-off between the objectives {#sec:res-tradeoff}

The weight sweep produces 15 layouts, from summer shade only to runoff only. Five of them show the shape of the trade-off (@tbl:porta-sweep, @fig:porta-tradeoff).

| Layout (weights summer / winter / runoff) | Summer % | Winter % | Total runoff (m³) |
|---|---|---|---|
| Summer only (1 / 0 / 0) | [103.8]{custom-style="Better"} | [130.6]{custom-style="Worse"} | 17,643 |
| Summer and winter (0.75 / 0.25 / 0) | [103.2]{custom-style="Better"} | [99.3]{custom-style="Better"} | 17,646 |
| **Balanced (0.50 / 0.25 / 0.25)** | [**103.2**]{custom-style="Better"} | [**98.4**]{custom-style="Better"} | **17,647** |
| Runoff only (0 / 0 / 1) | [103.0]{custom-style="Better"} | [98.8]{custom-style="Better"} | 17,648 |
| Winter sun only (0 / 1 / 0) | [75.3]{custom-style="Worse"} | [82.5]{custom-style="Better"} | 17,722 |

: Porta, five layouts of the weight sweep. Green: better than city practice (S1b: 97.6% summer, 106.4% winter); terracotta: worse. Runoff is not coloured (below model resolution). {#tbl:porta-sweep}

Three readings follow.

- **Summer shade and runoff agree.** The summer-only and runoff-only layouts differ by less than one point of summer shade, and their runoff is equal within model resolution. Both reward large, dense crowns. The runoff weight rewards rain held upstream of the flood hotspots, not the total over Porta, so the runoff-only layout need not have the lowest total; its 5 m³ more than the summer-only layout is far below Δmin = 91 m³.
- **Winter sun is almost free.** Moving a quarter of the weight from summer shade to winter sun costs 0.6 points of summer shade and removes 31 points of winter shade: the summer-only layout plants 356 evergreen *Grevillea robusta* on the wide sidewalks, and a small winter weight replaces most of them with the deciduous *Gleditsia* of the same size class. The balanced layout takes this gain.
- **Winter sun alone is a different design.** Optimised only for winter sun, the layout gives up a quarter of the summer shade. No designer would choose it, but it marks the edge of the trade-off.

![Porta: summer shade against winter shade for the 15 layouts of the weight sweep, with the 10 draws of city practice, the announced mix and the random palette, and today](fig/ch7_porta_tradeoff.png){#fig:porta-tradeoff}

## Why the method works {#sec:res-why}

The method and city practice fill the same positions, under the same rules. The difference lies in **which species goes where** (@tbl:why-species, @fig:species-photos).

| Species | Crown diameter (m) | LAI proxy | Size class | Leaf habit | Method | City practice |
|---|---|---|---|---|---|---|
| *Gleditsia triacanthos* | 8.87 | 2.65 | large | deciduous | 376 | 94 |
| *Celtis australis* | 8.14 | 3.51 | large | deciduous | 127 | 127 |
| *Grevillea robusta* | 8.12 | 2.96 | large | evergreen | 84 | 72 |
| *Tilia × europaea* | 7.61 | 3.83 | large | deciduous | 64 | — |
| *Melia azedarach* | 8.01 | 2.92 | medium | deciduous | 42 | 112 |
| *Platanus × hispanica* (today) | 8.69 | 2.81 | large | deciduous | — | — |

: The species behind the result, at equal trunk size, and how many of each the method (balanced, no floor) and city practice (draw 0) plant in Porta. With the floor of 15.6 the method plants 176 *Gleditsia*, 127 *Celtis*, 72 *Melia* and 63 *Grevillea*. Crown and LAI are medians of the species' Barcelona street trees measured by LiDAR. {#tbl:why-species}

![The plane and the five species the method plants most in Porta. Photographs from Wikimedia Commons: Platanus, Richard Croft (CC BY-SA 2.0); Gleditsia, Plant Image Library (CC BY-SA 2.0); Celtis, Friedrich Haag (CC BY-SA 4.0); Grevillea, James H (CC BY 4.0); Tilia, Ptelea (CC BY-SA 4.0); Melia, O Tupinólogo (CC BY 4.0)](fig/ch7_species_photos.png){#fig:species-photos}

- *Gleditsia triacanthos* has the widest crown of the palette at equal trunk size, wider than the plane's. The method plants it up to its headroom under the cap: 376 trees.
- *Celtis australis*, the city's most planted replacement, has a dense crown too, but Porta already has 296 of them. Under the cap read within Porta (15% of Porta's 2,825 street trees, 423 per species), only 127 more fit. Both the method and city practice use all 127.
- *Tilia × europaea* has the densest crown in the palette. City practice planted none in its first draw.
- City practice plants many *Melia azedarach*, a medium-sized species with a lighter crown.

**Where the gain comes from.** The gain over city practice can be split in three steps (@tbl:gain-split). The first places city practice's own species in the best positions. The second lets the method choose among the city's seven usual species. The third opens the full 30-species palette.

| Step | Summer shade gained over city practice (m² h) | Share |
|---|---|---|
| Placement: the same species, placed by the method | +916 | 5% |
| Species choice within the city's 7 species | +5,269 | 26% |
| The wider 30-species palette | +13,859 | 69% |
| **Total** | **+20,044** | 100% |

: Porta, the gain of the method (balanced layout without a diversity floor) over city practice split into three steps (mean of 10 draws of city practice). {#tbl:gain-split}

![The gain over city practice split into placement, species choice and the wider palette, in % of city practice's summer shade: Porta and the pooled back-test (left), and each back-test group (right)](fig/ch7_gain_decomposition.png){#fig:gain-split}

Most of the gain comes from **which** species are planted, not from **where** they are placed: placement alone adds only 5%. The palette matters most. Species that the city's catalogue allows, but that it rarely plants, give the largest crowns for each sidewalk class. In the 26 back-test groups the split is similar: species choice 71%, the wider palette 29%, placement close to zero.

## The city's own plan (S1c) {#sec:res-s1c}

Parcs i Jardins keeps an internal per-tree replacement plan for Porta, which it shared for this thesis. It names a new species for 513 of the 832 planes. Parcs i Jardins describes it as the city's official reference today: firm in principle, applied when a tree dies, while works that rebuild a whole stretch may consider other options (pers. comm., 7 December 2026). It is the most direct baseline there is: what the city intends to plant, tree by tree. We obtained such a list for Porta only; whether Parcs i Jardins keeps similar lists for other barris is not known, so this comparison is made in Porta alone.

| Scenario | Summer % | Winter % | Runoff at hotspots (m³) | Effective species |
|---|---|---|---|---|
| S0 today | [100]{custom-style="Better"} | [100]{custom-style="Better"} | 2,702.8 | — |
| S1c city plan | 98.2 | 104.4 | 2,699.8 | 9.7 |
| S1b city practice, same 513 positions | 98.3 | [101.8]{custom-style="Better"} | — | [14.3]{custom-style="Better"} |
| **Method, same diversity as the plan (9.7)** | [**101.4**]{custom-style="Better"} | [**98.1**]{custom-style="Better"} | **2,699.6** | **9.7** |

: The city's per-tree plan for 513 of Porta's planes against the method on the same positions. The other planes are kept. Computed with Porta's crowns separated and the palette from before the barris' crowns were separated (see the sensitivity to crown segmentation, below). Credit: Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona. Green: better than the city's plan (S1c); terracotta: worse. Runoff is not coloured (below model resolution). {#tbl:s1c}

![Porta: the city's plan (S1c, left) and the method at the plan's diversity (right) on the same 513 positions. Plan: Parcs i Jardins de Barcelona, Institut Municipal. Ajuntament de Barcelona](fig/ch7_porta_cityplan_vs_method.png){#fig:s1c-map}

- The plan keeps the shade close to today, at 98.2%, the same as city practice on those positions.
- At the **same diversity** as the plan, the method gives 101.4%, **3.2 points more**. It turns a small loss into a small gain.
- The method casts less winter shade (98% against 104%), and runoff is equal.
- Infrared City confirms the direction in felt temperature: near the changed positions the method is 0.24 °C cooler than the plan (Chapter 6).

The margin is smaller than against city practice in @tbl:porta-r mainly because only 513 positions change, not 832.

## Diversity {#sec:res-diversity}

Without a constraint, the method concentrates on the species that give the most shade. In Porta it reaches 7.1 effective species, against 15.8 for city practice. Here diversity is the effective number of species, the exponential of Shannon's index, as used by SylvCiT [@nicol2026]. The 15% cap alone does not prevent this: for a species that Porta barely has, the cap leaves room for about half of the 832 new trees.

The method therefore has a **diversity floor**: a minimum effective number of species among the new trees. @tbl:diversity shows what it costs.

| Floor (effective species) | Summer % | Winter % | Top species share (%) | Summer shade given up (points) |
|---|---|---|---|---|
| none (7.1) | [103.2]{custom-style="Better"} | [98.4]{custom-style="Better"} | 45.2 | 0 |
| 9.4 (≈ the announced mix) | [103.0]{custom-style="Better"} | [98.5]{custom-style="Better"} | 40.6 | 0.19 |
| 10 | [103.0]{custom-style="Better"} | [98.5]{custom-style="Better"} | 38.2 | 0.21 |
| 15.6 (≈ city practice) | [102.2]{custom-style="Better"} | [98.8]{custom-style="Better"} | 21.2 | 0.97 |
| 20 | [101.1]{custom-style="Better"} | [98.7]{custom-style="Better"} | 13.8 | 2.10 |

: Porta, the balanced layout under increasing diversity floors. Green: better than city practice (S1b: 97.6% summer, 106.4% winter); terracotta: worse. {#tbl:diversity}

![Porta: summer shade against the effective number of species, for the balanced and summer-only layouts under the diversity floors, with city practice, the announced mix and today](fig/ch7_diversity_series.png){#fig:diversity-series}

![Porta, all street trees by species: today, with the planes as they stand, and after the method's replacement (balanced layout, no floor)](fig/ch7_diversity_map.png){#fig:diversity-map}

- **Matching the announced mix** (9.4) costs **0.2 points** of summer shade.
- **Matching city practice** (15.6) costs **1 point**, and the method still gives 102.2% against practice's 97.6%.
- **At 20 effective species**, more diverse than anything the city plants, the method still gives 101.1%.

Diversity is cheap. Several species in the palette give almost as much shade as the best one, so the floor moves trees between them at little loss. Diversity rules of thumb, such as the 10% rule for one species [@santamour1990], have no empirical basis [@kendal2014]; this result does not give them one.

**Recommendation.** Reported without a floor, the method looks less diverse than the city. The method should be run with a floor at least equal to the baseline it is compared with: 9.4 against the announced mix, 15.6 against city practice, 9.7 against the city's plan. The headline result for Porta (@tbl:porta-r) therefore uses the 15.6 floor.

## Co-benefits {#sec:res-cobenefits}

Carbon storage, pollen and diversity are not objectives of the method. They are reported as indicators, so that a gain in shade is not bought with a hidden loss (@tbl:cobenefits).

| Scenario | Carbon stock, % of today | Allergenic load, % of today | Effective species |
|---|---|---|---|
| S1a announced mix | [45.1]{custom-style="Worse"} | [25.0]{custom-style="Worse"} | [7.7]{custom-style="Worse"} |
| S1b city practice | 45.2 | 24.9 | 15.7 |
| Method, no floor | [56.0]{custom-style="Better"} | [28.8]{custom-style="Worse"} | [7.1]{custom-style="Worse"} |
| **Method, floor 15.6** | [**52.6**]{custom-style="Better"} | [**29.3**]{custom-style="Worse"} | **15.6** |

: Porta, co-benefit indicators (carbon and effective species: one draw of S1a and S1b; allergenic load: mean of 10 draws). Carbon from an allometry on tree height and crown diameter [@jucker2017]. Allergenic load: each tree's allergenicity class, from nil (0) to very high (4) [@carinanos2021], times its crown area and height class, summed; every palette species has a class. Green: better than city practice (S1b); terracotta: worse; for pollen, lower is better. {#tbl:cobenefits}

- **Carbon.** Every replacement stores less carbon than today's planes, because all new trees are taken at the same trunk size and today's planes are large. At city practice's diversity the method keeps 53% of today's stock, against 45% for city practice (56% without the floor). The larger crowns that give more shade also hold more wood.
- **Pollen.** Every replacement lowers the allergenic load well below today's plane-dominated streets. The method's load, 29% of today's, is higher than city practice's, 25%: its larger crowns carry more pollen, and some of its species have a moderate class. The cost is real but small next to the drop from today.
- **Diversity** is lower without a floor, as shown above; with the floor at the announced mix's level, carbon barely moves.

Survival is not in this table because it comes from a different comparison. It is measured in the back-test (Chapter 6), on the 366 positions the city really replaced, from the city's own records of which trees still stand: 84.7% expected for the method's species against 83.7% for the city's choice. The co-benefits above are for the replacement of all 832 planes in Porta.

## New trees in free spots {#sec:res-additions}

The streets of Porta have room for more trees than they hold. The tool finds the empty places for new trees in four steps, with the rules of Chapter 5 (@sec:method-rules):

1. **Where:** only sidewalks at least 2.5 m wide, within 15 m of a street centreline; a spot sits 0.7 m in from the kerb.
2. **How many:** spots are laid out along the kerb at the minimum spacing of the sidewalk's class (7, 9 or 13 m), measured from every existing street tree and from each other. This gives **267 candidate spots**.
3. **What is in the way:** each spot is checked against the street furniture of the city's open inventories and of OpenStreetMap, each object with its clearance (3 m for signs and crossings, half the Plec distance for lamps, 1 m for bollards, 8 m for bus stops, 3 m for traffic lights and driveways), and takes the strictest class among the objects it touches (@fig:spots-obstacles).
4. **What is underground:** a spot whose pit would touch a service line becomes conditional.

Steps 1 to 3 divide the spots into **153 free** (nothing in the way), **103 conditional** (a sign, a crossing, a lamp, a bollard or a bus stop within clearance, which a street project could move) and **11 blocked** (a traffic light or a driveway) (@fig:spots-map).

![Porta: the 153 free, 103 conditional and 11 blocked planting spots among the street trees of today and the 832 planes, before the check against underground services. Sources: Open Data BCN; OpenStreetMap](fig/ch7_spots_map.png){#fig:spots-map}

Underground services are not in the open data, so the free spots are an upper bound. With the synthetic layer of services that the public tool uses, 72 of the 153 free spots become conditional. Street trees alone cannot close Porta's canopy gap to the city's 30% target: the free spots are few, and most sidewalks are narrow. That is a finding for the city as much as for the method.

Three barris have no planes at all: la Clota, Ciutat Meridiana and Torre Baró. There the method can only add trees in free spots. Filling them, it raises the summer shade of the street trees by 42%, 317% and 222% of today, against 38%, 281% and 195% for city practice on the same spots: 843 new trees in all.

## Barcelona: 70 barris, one at a time {#sec:res-barris}

The method was run on every barri with planes, 70 with Porta: 69 besides Porta, each on its own, with the same rules and the same 30-species palette.

| Median of 69 barris | Value |
|---|---|
| Method (balanced), summer shade, % of today | 93.7 |
| Announced mix (S1a) | 89.3 |
| City practice (S1b) | 88.8 |
| Gain over city practice, points | +3.9 |
| Barris where the method beats S1a / S1b | 69 / 69 |
| Barris where total runoff is above city practice's | 0 |
| Winter shade, method / city practice, % of today | 97.4 / 101.7 |

: The 69 barris, 30-species palette, balanced layout, medians. Each barri reads the 15% cap within its own street trees. {#tbl:barris}

- In every barri the method keeps more summer shade than both baselines, with runoff never above city practice's.
- In most barris, any replacement loses shade against today's planes. The planes are large, and the rules allow only smaller species on many sidewalks. The method loses less.
- Δmin was derived for Porta only, so runoff changes in the other barris are read as "not above city practice", not as gains.

## The whole city: one shared cap {#sec:res-city}

The barri runs read the 15% cap barri by barri. The city's cap, though, is city-wide (Chapter 3), and the city does not plan to remove every plane: the master plan keeps planes on the large avenues, and the cap lets them stay at up to 15% of the street trees. The main whole-city run therefore keeps 15% of the city's 140,404 street trees as planes, **21,061 trees**, and replaces the other **19,076 planes** in 70 barris with one linear programme under one city-wide 15% cap, with the 30-species Barcelona palette and a diversity floor equal to city practice's (17.7 effective species). Which planes stay is an assumption (`ASSUMPTION`): those with the largest LiDAR crowns (Ø 8.4 m or more), as a stand-in for the plan's large avenues. City practice is drawn on the same replaced positions (10 draws). There is no announced-mix baseline in this run (@tbl:city-keep).

| Layout | Summer % | Winter % | Effective species |
|---|---|---|---|
| S1b city practice | 100.8 | 105.5 | 17.5 |
| **Method, balanced, floor 17.7** | [**102.7**]{custom-style="Better"} | [**102.7**]{custom-style="Better"} | [**17.8**]{custom-style="Better"} |

: The whole city keeping 15% planes: 21,061 planes kept, 19,076 replaced in 70 barris, one city-wide 15% cap, 30-species palette, as a % of today's shade. Green: better than city practice (S1b); terracotta: worse. {#tbl:city-keep}

![Barcelona: summer shade gain of the method over city practice per barri, keeping 15% planes (largest crowns) and replacing the rest, one city-wide 15% cap, 30-species palette, diversity floor 17.7, balanced layout. Ochre: below city practice (1 barri); light rust: no planes, trees added in free spots (3); light grey: all planes kept (1). Right: summer shade of the whole city, barris where the method wins, effective species and winter shade, method against city practice. Sources: Open Data BCN, street-tree inventory and barri outlines; ICGC, LiDAR 2021; Ajuntament de Barcelona, Pla director de l'arbrat 2017–2037](fig/ch7_city_map_keep15.png){#fig:city-map-keep}

- The method keeps **102.7%** of today's summer shade against **100.8%** for city practice, 1.9 points more, at the same diversity (17.8 against 17.5 effective species). It beats city practice in **68 of the 69 barris** that replace planes, with a median margin of 1.3 points; the one loss is Can Baró, by 0.1 points, and Vallbona keeps all its planes (@fig:city-map-keep).
- With the largest planes kept, both layouts end above today's summer shade, and both cast more winter shade than today: the method 102.7%, city practice 105.5%. The method casts less winter shade than practice, but not less than today, so at city scale this layout does not meet the winter part of H1. A layout weighted towards winter sun (summer 0.25, winter 0.75, runoff 0) brings winter shade to about today's level (100.3%) and keeps 101.9% of summer shade, still ahead of practice; no layout of the sweep casts less winter shade than today and still beats practice in summer.
- Runoff at the flood hotspots changes by −0.03% of today with the method and +0.06% with city practice: equal within what the model resolves.
- Each replaced tree adds on average **3.2 m²** of shaded ground over city practice's choice on a summer afternoon.

**The stress test: every plane replaced.** To test the method at the largest scale, the same joint programme was also run replacing all 40,137 planes in 70 barris. That is not the city's plan, which keeps planes on the large avenues: it is a stress test, not a proposal. The baselines are each barri's own S1a and S1b draws with the 30-species palette, summed (@tbl:city30).

| Layout | Summer % | Winter % | Effective species |
|---|---|---|---|
| S1a announced mix | [87.2]{custom-style="Better"} | [101.9]{custom-style="Better"} | [11.2]{custom-style="Worse"} |
| S1b city practice | 86.6 | 102.5 | 17.7 |
| Method, balanced, no floor | [92.3]{custom-style="Better"} | [95.9]{custom-style="Better"} | [8.6]{custom-style="Worse"} |
| **Method, balanced, floor 17.7** | [**91.4**]{custom-style="Better"} | [**96.0**]{custom-style="Better"} | [**17.8**]{custom-style="Better"} |

: Stress test: every plane replaced, 30-species palette, 70 barris and 40,137 planes, one city-wide 15% cap, as a % of today's shade. Green: better than city practice (S1b); terracotta: worse. {#tbl:city30}

![Barcelona, stress test with every plane replaced: summer shade gain of the method over city practice per barri, one 15% cap, 30-species palette, diversity floor 17.7, balanced layout. Brown: below city practice; light rust: no planes, trees added in free spots](fig/ch7_city_map_bcn30.png){#fig:city-map30}

- At city practice's diversity the balanced layout gives **91.4%** of today's summer shade against **86.6%**, 4.8 points more. It beats city practice in **69 of 70** barris, with a median margin of 3.3 points; the one loss is Can Baró, by 0.1 points (@fig:city-map30). It casts less winter shade than today (96.0%). The floor costs 0.9 points of summer shade.
- With the full palette the balanced weights are enough to keep winter shade below today's, which they were not with the seven-species palette (below).
- The layout that maximises summer shade alone casts more winter shade than today once the floor is set (108.4%); the balanced weights avoid this.

**The city's narrow palette.** The stress test was also run with only the seven species the city plants most, to compare directly with them (@tbl:city).

| Layout | Summer % | Winter % | Effective species |
|---|---|---|---|
| S1a announced mix | [83.3]{custom-style="Better"} | [99.3]{custom-style="Worse"} | [6.0]{custom-style="Worse"} |
| S1b city practice | 81.7 | 95.7 | 6.3 |
| Method, each barri on its own, summed | [88.5]{custom-style="Better"} | [106.6]{custom-style="Worse"} | [6.4]{custom-style="Better"} |
| **Method, one city-wide cap, balanced** | [**90.0**]{custom-style="Better"} | [**104.9**]{custom-style="Worse"} | [**5.2**]{custom-style="Worse"} |

: The whole city with the seven-species palette, 70 barris and 40,137 planes replaced, summer and winter shade as a % of today's. Green: better than city practice (S1b); terracotta: worse. {#tbl:city}

- With seven species the method keeps 90.0% of today's summer shade against 81.7% for city practice, and wins in 65 of the 68 barris that have a barri-by-barri baseline (Sants and Vilapicina have none: under a 15% cap of their own the seven species cannot replace their planes).
- Sharing the cap puts each species where it does most: the city-wide layout gains 1.5 points over the sum of the barri-by-barri layouts.
- It is less diverse, 5.2 effective species against 6.3, and it casts 5% more winter shade than today, against 4% less for city practice. A layout with more weight on winter sun (0.50 / 0.50 / 0) keeps winter shade just below today's level (99.1%) for 1.2 points of summer shade (88.8%).

## Cost and scale {#sec:res-cost}

**Cost per layout.** The method replaces the same trees as the city, at the same positions. The works are the same, and so is the cost. Parcs i Jardins' latest planting contract gives an average of **185 €** per street tree, before VAT (pers. comm., 7 December 2026). A full replacement with the removal of a large stump costs up to about 1,070 € (CYPE, direct cost), and widening a pit from 1 to 1.5 m² about 100 € more.

| Case | Trees replaced | Cost, low–high (M€) | Summer shade, practice → method (% of today) | Extra cost of the method |
|---|---|---|---|---|
| Porta | 832 | 0.15–0.89 | 97.6 → 102.2 | 0 |
| Whole city, 15% planes kept | 19,076 | 3.5–20.4 | 100.8 → 102.7 | 0 |
| Whole city, every plane (stress test) | 40,137 | 7.4–42.9 | 86.6 → 91.4 | 0 |

: Cost of the replacements, the same for the method and city practice. The last row is the stress test of @sec:res-city, not a planned programme. {#tbl:cost}

**What the species costs.** Most of a replacement's cost is the work: felling the old tree and removing its stump. The young tree is the cheapest part. The Plec asks for street trees with a trunk circumference of 18–20 cm (small), 20–25 cm (medium) or 25–30 cm (large) and a clear trunk of 2.25–2.5 m [@parcsjardins2024plec, Fig. 42]. A 2025 nursery tender in Sabadell prices 23 of the 30 palette species at 18/20 cm [@sabadell2025arbrat, annex 1]. Most of them (16 of 23) cost between 110 € and 280 €; the flowering and fruit species cost more, up to 462 € for *Citrus*. Weighted by the species each layout plants across the city in the stress test, with the full palette at the same diversity, a tree of the method's mix costs about 194 € and a tree of city practice about 199 € (our estimate; the seven species without a price are left out). The choice of species therefore changes the cost of a replacement by a few per cent at most.

**What 10 million euros would change.** At the high unit cost, with every pit widened (1,170 € per tree), 10 M€ pays for about **8,500 replacements**. Chosen with the method, at the whole-city gain per replaced tree with 15% planes kept (3.2 m² of average shaded area), they shade about **2.7 ha** more open ground than city practice on a summer afternoon, at no extra cost. The figure excludes watering and the value of the trees that are cut, and the gain grows as the trees grow. Read backwards, the 10,976 replacements the city made from 2018 to 2026 cost about 13 M€ at about 1,200 € each; chosen with the method, at the same gain per tree, they would shade about 3.5 ha more (an upper bound, since the gain per tree is measured on planes). In Porta, the 513 trees of the city's own plan would shade about 1,950 m² more with the method's species.

![What a budget buys. Top: one replacement costs about 1,200 € (felling and large stump 912 €, tree and planting 185 €, wider pit 100 €; direct cost, no VAT); the method's species cost no more (nursery tree about 194 € against 199 €); in Porta the method's species would shade about 1,950 m² more on the 513 trees of the city's plan. Bottom: what the replacements of 2018–2026 would have bought with the method: 10,976 street trees replaced, about 13 M€ at about 1,200 € each, and about 3.5 ha more shade on summer afternoons (3.2 m² per tree, whole-city gain with 15% planes kept; an upper bound). Sources: Open Data BCN, arbrat viari; Parcs i Jardins (pers. comm., 7 December 2026); CYPE; Plec 2024](fig/ch7_budget.png){#fig:budget}

## Sensitivity to crown segmentation {#sec:res-robustness}

Segmenting single crowns from LiDAR is a known source of error. Where two crowns touch, the segmentation can give one tree part of its neighbour's canopy, which leaves tall, narrow "needle" crowns and distorts both trees. The tool therefore separates touching crowns before it computes crown traits. In Porta this cuts the needle crowns from 136 to 27, with the total crown area unchanged.

The palette's crowns are medians over Porta and the barris, so the segmentation moves them too. Separating touching crowns in the barris as well enlarges some species (*Tilia × euchlora* from Ø 5.5 to Ø 7.7 m), and *Firmiana simplex* drops from 423 trees in the method's Porta layout to 2. Before any separation the method keeps about 103.4% of today's summer shade and city practice about 95.5%; with Porta's crowns separated, 106.7% and 99.0%; with the barris' crowns separated too, 103.2% and 97.6%. The margin moves between 7.9, 7.7 and 5.6 points, and no comparison changes sign. Single numbers depend on crown geometry; the comparison between layouts is more robust than any of them. The comparison with the city's plan (S1c) and the back-test of Chapter 6 use Porta's separated crowns, with the palette from before the barris' crowns were separated.

## Where the method loses, or does not matter {#sec:res-limits}

A critical reading of the results has to say where the method does not help.

- **Narrow sidewalks.** Where only small species fit, the palette offers little, and the city's choice can be as good or better. One of the three back-test losses is of this kind (Chapter 6).
- **Runoff.** In Porta every total-runoff difference between layouts is below what the model resolves. The method does not make runoff worse, but it cannot claim to make it better.
- **Diversity.** Without a floor the method is less diverse than city practice. The floor fixes this at little cost, but it must be set.
- **Winter at city scale.** With 15% planes kept, the balanced whole-city layout casts less winter shade than city practice but 2.7% more than today. In the stress test with every plane replaced it casts less than today with the full palette, but not with the seven usual species, where a layout with more weight on winter sun is needed (1.2 points of summer shade).
- **Against today.** In most of the city any replacement keeps less shade than today's large planes, because the new trees are compared at a smaller trunk size. The method reduces that loss; it does not remove it.
- **Heat in degrees.** Infrared City finds the method 0.12 °C cooler than city practice in Porta, but 0.12 °C warmer than today, and every difference is within model error (Chapter 6). The method's result is more shade, not a proven drop in felt temperature.

## Summary {#sec:res-summary}

| Question | Result | Compared with |
|---|---|---|
| Does the method keep more summer shade than city practice? | Yes: 102.2% vs 97.6% in Porta, at the same diversity; 69 of 69 barris one at a time; 68 of 69 with one city-wide cap and 15% planes kept (102.7% vs 100.8%); 69 of 70 and 65 of 68 in the stress tests with every plane replaced | S1b |
| Does it keep more than the city's own plan? | Yes, +3.2 points at the same diversity | S1c |
| Does it cost winter sun? | No in Porta (98.8% vs 106.4%). City-wide with 15% planes kept it casts less winter shade than practice but more than today (102.7% vs 105.5%), about today's with a winter-weighted layout (100.3%); with every plane replaced, less than today (96.0%) | S1b, S0 |
| Does it worsen runoff? | No; differences are below model resolution | S1b |
| Does diversity cost much? | 0.2 points at the announced mix's level, 1 at city practice's | S1a, S1b |
| Does it cost more? | No: same trees, same works, same cost | S1b |

: The results in one table. {#tbl:res-summary}

<!--
ARITHMETIC (average shaded area = m² h ÷ 6 hourly sun positions, 12:00–17:00 CEST, heat.py hours_utc=range(10,16)):
S0 360,119 / 6 = 60,020; S1a 354,135 / 6 = 59,023; S1b 351,548 / 6 = 58,591; random 329,221 / 6 = 54,870; method 371,591 / 6 = 61,932.
Method − S1b = 3,341 m²; method − S0 = 1,912 m². Floor 15.6 (tool_v0_summary_barcelona_div15.6_sizeexact_trunkTERCERA.csv): 368,111 / 6 = 61,352; − S1b = 2,761 m²; − S0 = 1,332 m²; total runoff 17,648.0 vs S1b 17,660.5 (−12.5), S1a 17,653.2 (−5.2). Pollen: databases/traits/pollen_class_carinanos2021_README.md.
City, 30 species: databases/barcelona/citylp_barcelona_comparison.csv (PR #288, 14 Dec): S1a 87.2/101.9/11.2, S1b 86.6/102.5/17.7, balanced no floor 92.3/95.9/8.6, balanced floor 17.7 91.4/96.0/17.8, max summer floor 91.7/108.4/17.8.
Whole city per tree: (17,432,832 − 15,821,557) / 6 / 40,137 = 6.69 m²; 8,547 × 6.69 = 57,180 m² ≈ 5.7 ha (summer-only LP: (17,550,229 − 15,821,557) / 6 / 40,137 = 7.18 m², 6.1 ha).
Random gap: 102.2 − 91.4 = 10.8 pts; practice − random = 6.2 pts, more than half (no floor: 11.8).
Summer only → s0.75 w0.25: 103.80 → 103.22 summer (−0.6), 130.6 → 99.3 winter (−31.3).
Florence/Mataró: Chapter 6.
CITATION KEYS: nicol2026, santamour1990, kendal2014 (as in ch. 2–5).
-->
