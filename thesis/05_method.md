# Method: the Shade and Sponge tool {#sec:method}

<!-- Draft 1, 26 Oct 2026. Sources: the code in shade_sponge/ (site.py, topo.py, heat.py, runoff.py, season.py,
layout.py, __main__.py, web_export.py), shade_sponge/README.md, notes/methodology.md §3–§7, §4b, §5,
databases/data_inventory_barcelona.md §A, §B, §G–§I, notes/method_heat_validation.md §1, notes/sidewalk_width.md,
notes/topic_decision.md §9.9, §10.5–10.6, exchange/README.md, web/README.md. Results are in Chapter 7, not here.
Every parameter is either sourced or marked ASSUMPTION, as in the code. Citation keys are provisional. -->

This chapter describes the method as implemented in the Python package `shade_sponge`. It covers six parts:

- what the tool decides, and under which rules;
- the data it reads;
- the tree model;
- the two objective models, heat and runoff, and the season;
- the optimiser and the scenarios;
- the two front-ends through which designers use it.

Its results for Porta follow in Chapter 7, and its validation in Chapter 6.

## Overview {#sec:method-overview}

**The decision.** For each plane-tree position, the tool chooses which species is planted there. In Porta that means 832 positions, or fewer if the planes of Avinguda Meridiana are kept.

![Porta: the 832 plane-tree positions (dark rings) among the other trees of the city's inventory. Source: Open Data BCN, street-tree inventory](fig/ch5_porta_planes.png){#fig:porta-planes}

**The rules.** Every choice must satisfy the city's rules (Chapter 3):

- the 15% species cap;
- the tree size class allowed by the sidewalk width;
- clearance from façades;
- the species palette.

**The objectives.** Each layout is scored on three:

1. **Summer shade:** effective shade on sunlit open ground in summer, a benefit.
2. **Winter shade:** the same quantity in winter, a cost, because it takes winter sun.
3. **Runoff:** event runoff of a two-year, one-hour storm, in total and at the district's flood hotspots.

The tool also reports canopy cover and the largest genus and family shares, as indicators, not objectives.

**Design principles.** The software follows two principles. There is one core, in Python, with two front-ends: Grasshopper for computational designers, and a web application for non-specialists. And every parameter in the code is either taken from a cited source or marked as an assumption, with the range used to test it where it has been tested. The assumptions are collected in Appendix A.

![The method in one diagram: the data, the city screening, the project area, the design actions (keep, move, replace, add), the evaluation on heat, runoff and canopy against today and the city's baselines, and the validation](fig/ch5_method_flow.png){#fig:method-flow}

**The screening.** Every street-tree position in the project area, and every free spot, becomes one row of a table (@fig:city-screening). The row has three groups of columns. The first describes the existing tree: its species, trunk class, crown diameter, leaf area index and a replacement priority, which ranks the trees that are candidates for replacement. The second describes the place: the sidewalk width, the tree size it allows under the city's rule, and whether the rain on that position drains to a flood hotspot. The third holds a score for each of the 30 palette species at that position, the weighted sum of its summer shade, winter sun and water held; a species that does not fit the sidewalk gets no score. In Porta the table has one row for each of the 2,825 street-tree positions and the 153 free spots. The optimiser then picks one species per row.

![The screening table, with illustrative values: one row per street-tree position or free spot, with the existing tree (A), the place (B) and a score for each of the 30 palette species (C); the starred cell is the species the solver picks for that row](fig/ch5_city_screening.png){#fig:city-screening}

**The solver.** The choice of one species for every position is solved with HiGHS, an open-source solver for linear and mixed-integer programmes [@huangfu2018], called through SciPy. Each position scores each palette species; the city's rules become constraints (one species per position, only species that fit the sidewalk, no species above its cap); HiGHS returns the layout with the highest total score and, with it, a proof that no layout obeying the rules scores higher (@fig:highs). A greedy choice, the best species position by position, can break the cap or miss the best total; heuristic searches such as genetic or ant-colony algorithms obey the rules but cannot tell whether they found the best. Because the problem has the structure of a transportation problem, the solution comes out in whole trees, and in Porta it takes 0.1–0.3 s in the browser. The optimiser section below gives the details.

![How the exact solver works, with illustrative scores: each position scores each species, the city's rules become constraints, and HiGHS returns the best layout that obeys them together with a proof that no other scores higher. A greedy, position-by-position choice can break the cap or miss the best total. The time shown is the re-solve in the web application. Solver: HiGHS [@huangfu2018]](fig/ch5_highs.png){#fig:highs}

## Data {#sec:method-data}

All layers are reprojected to ETRS89 / UTM 31N (EPSG:25831) on a 1 m grid over Porta (83.7 ha).

| Input | Source | Use |
|---|---|---|
| Street-tree inventory: 140,404 trees; Porta 2,825 | Barcelona open data, `arbrat-viari` (CC BY 4.0) | Positions, species, planting date, trunk class |
| Airborne LiDAR, flown 26 Sept 2021 (leaf-on) | ICGC Territorial LiDAR, ≥ 8 points/m², classified (CC BY 4.0) | Terrain, building heights, tree height, crown and LAI proxy |
| Building footprints | City 1:1000 topographic map, layer `Polígons_construccions` (CC BY 4.0; OpenStreetMap until 12 Nov 2026), and LiDAR building points | Roofs, obstacles for shade and flow |
| NDVI 2017, 0.9 m | Barcelona open data, `cobertura-vegetal-ndvi` (CC BY 4.0) | Pervious ground |
| Flood-hazard index, present | Barcelona Resilience Atlas (Barcelona Regional; licence not stated) | Flood hotspots |
| Design rainfall | PDISBA sewer master plan 2019, city empirical IDF | Design storm |
| Storm months | @esbri2026 [Fig. 4]: intense storms 2014–2022 | Season weighting of runoff |
| Leaf calendar per species | `phenology_palette.csv`: literature, species guides and Barcelona iNaturalist photos (Chapter 2) | Leaf-on fraction per month |
| Sidewalk widths | 1:1000 topographic base map, read as SVG vectors from its WMS in 250 m tiles (CC BY 4.0) | Size class per position |

: Input data. Sources and licences are listed in full in Appendix B. {#tbl:input-data}

The LiDAR flight covering Porta is entirely from 26 September 2021, which falls in the leaf-on season. Crowns and LAI are therefore measured in full leaf, and the leaf calendar scales them for other months.

The site is built once and cached. A new site's geometry needs only two functions that return the same grids and tree table. The palette, the rules (cap, size classes, replacement mix), the design storm and the storm months are per-city data that a new site must replace (Chapter 8).

## The tree model {#sec:method-trees}

**Per-tree metrics from LiDAR.** Each inventory tree is used as a seed for a watershed segmentation of the canopy height model, with a maximum crown radius of 9 m. For each crown the tool records:

- height;
- crown diameter;
- crown base;
- a LAI proxy from the gap fraction, assuming an extinction coefficient k = 0.5.

Crown metrics were obtained for 2,600 of Porta's 2,825 inventory trees (92%). The 225 trees without crown metrics are left out of every evaluation, but they count in the species cap.

The LAI proxy is not calibrated and spans a narrow range: 1.9–2.9 across the medians of species with at least 30 trees. It is probably lower than LAI measured from the ground. Freiburg's 16 lime and maple trees, measured with an optical canopy analyser (LAI-2200C), ranged from 1.4 to 4.9, 13 of them at 2.5 or more [@anys2024]. The proxy is therefore used to rank species rather than as an absolute value (Chapter 6).

**Species traits.** A replacement tree at a position takes the median traits of its species. The default uses all of the species' LiDAR-measured trees in Porta. For the Barcelona palette, it uses Porta plus three city LiDAR tiles, and requires at least 20 measured trees (`ASSUMPTION`). The raw medians mix young and old trees, so they favour species that happen to be old in Porta. The thesis runs therefore compare species **at equal trunk size**:

- traits are the medians of each species' Porta trees in the inventory's third trunk class, 81–110 cm perimeter;
- a species with fewer than 20 trees there falls back to the second class, then to all classes (*Pyrus calleryana* has no third-class trees in Porta and uses the second);
- *Styphnolobium japonicum* has only five trees in Porta, so it takes the medians of a city-wide sample of 367 trees. That sample mixes all trunk classes, so this species is not at equal trunk size.

Equal trunk size is a fair comparison between species, not a forecast of how large a new tree will be (Chapter 8).

**Growth stage.** The same rule, applied to the second trunk class (41–80 cm), gives a second stage: about ten years after planting. Among the dated trees of the palette species in the city inventory, the median time from planting to the LiDAR flight is 9.7 years (n = 4,213). Planting dates are recorded only from 2007, so the third class gets no age; it is called *established*. The first class is not used: too few palette trees in Porta have crown metrics there, and their LiDAR heights are implausible. The two stages show the transition: what a replacement keeps of today's mature planes after about ten years, and once established (Chapter 7).

**Palettes.** Two palettes are available:

- **Method palette (30 species):** the species of the city's 2011 street-tree catalogue, minus the four it marks "avoid". It contains all six species the city actually plants where planes are replaced. This is the palette used in the thesis results.

- **Narrow palette (7 species):** the replacements named in city or press sources (Celtis, Melia, *Pyrus calleryana*, Jacaranda, Tipuana and *Styphnolobium japonicum*), plus *Brachychiton populneus*, common in Porta's recent plantings but named in no source. It is kept as a sensitivity, and for the whole-city run of Chapter 7: across 67 barris, the narrow list gives a median of 1.2 points less summer shade than the 30-species palette in each barri's best summer layout (range −4.3 to +12.4).

![The 30 species of the method palette, drawn from above at one scale: the median LiDAR crown at the method's equal trunk size, the values the optimiser uses; the dashed circle is the median plane crown, Ø 8.7 m. Colour shows the leaf habit](fig/ch5_species_palette.png){#fig:palette}

![The 30 palette species in elevation, at one scale, beside a 1.7 m person, with today's plane (*Platanus × hispanica*) on the left for comparison: median height, crown base and crown diameter at the method's equal trunk size, the values the optimiser uses. Colour: leaf habit (deciduous, semi-deciduous, evergreen), light to dark from small to large crown](fig/ch5_species_elevations.png){#fig:species-elev}

## Topography and flood hotspots {#sec:method-topo}

**Routing.** Surface water is routed over the LiDAR terrain, with buildings as obstacles. The routing uses a Priority-Flood algorithm (Barnes et al., 2014; reference to add), which fills depressions implicitly and gives every cell one downstream neighbour. Two results follow:

- for each cell, the open area that drains through it;
- for each cell, the flow distance to the nearest flood hotspot.

**Hotspots.** A hotspot is a cell of the Resilience Atlas flood-hazard index at or above 40, the same threshold used to select Porta.

**What the routing omits.** It has no sewer and no inflow from outside the grid. It therefore shows where surface water would converge, not where it ends up.

**Capture distance.** Runoff counts toward a hotspot only if its flow path reaches one within 100 m (`ASSUMPTION`; a test at 50–200 m is planned). This stands in for the sewer inlets that would take the water on the way. Without a limit, almost all open ground would drain to some hotspot (about 97%, a figure noted in the code but not saved as an output), and position would no longer matter.

![Porta: water flow paths routed over the LiDAR terrain (upstream area) and the flood hotspots of the Barcelona Resilience Atlas (hazard index ≥ 40), with the 832 planes. Sources: ICGC, LiDAR 2021; Barcelona Resilience Atlas](fig/ch5_porta_water.png){#fig:porta-water}

![Why position matters for runoff: the same tree holds the same rain anywhere, but only upstream of a flood hotspot does that rain count against the hotspot's water. Schematic section, not to scale](fig/ch5_hill.png){#fig:hill}

## The heat proxy {#sec:method-heat}

Ladybug UTCI is too slow to score every layout (Chapter 4), so the optimiser uses a fast proxy: **effective shade on sunlit open ground**, in m² h, summed over the design hours.

**Sun.** Solar positions come from the NOAA solar-position equations. The design days are 15 July, 12–17 h CEST, for summer and 15 January, 10–15 h CET, for winter (both `ASSUMPTION`). The summer window still has to be aligned with the decided heat metric, which uses 12–17 h standard time (13–18 h CEST) on a hot design day.

**Building shade.** A cell counts only where a pedestrian at 1.1 m sees the sun past the buildings. This is computed by marching towards the sun over the building surface model.

**Crown shadows.** Each crown is an ellipsoid and casts an elliptical shadow:

- the shadow is longer when the sun is low;
- it is shifted away from the sun by the height of the crown centre above 1.1 m, divided by the tangent of the solar altitude.

**Crown opacity.** Each shadow has an opacity:

::: {custom-style="Equation"}
*O* = *f* × (1 − e^−0.5\ LAI^) + (1 − *f*) × *O*~bare~
:::

- *f* is the species' leaf fraction in the month, from its leaf calendar.
- The in-leaf term is one minus the Beer–Lambert transmittance, with k = 0.5 as in Peng et al. [-@peng2026].
- *O*~bare~ = 0.35 is the irradiance reduction of a leafless crown (`ASSUMPTION`, tested at 0.25 and 0.54). Measured leafless crowns cut about 35% (McPherson, 1984, as cited in Thayer & Maeda, 1985). A leafless London plane cuts up to about 54% at the shadow centre (Heisler, 1982, 1984, as cited in Thayer & Maeda, 1985).

Where shadows overlap, the cell takes the largest opacity.

**Sign.** Summer shade is a benefit and winter shade a cost. The proxy has to be calibrated against Ladybug UTCI on the same layouts before it can be read as heat stress (Chapter 6).

**The Ladybug check.** In Grasshopper, the final layouts are scored with Ladybug's outdoor MRT and UTCI on a 2 m sidewalk grid at 1.1 m. Crowns there are opaque by default (Chapter 4). The planned correction runs the sky relation twice for each test point, once with buildings only and once with buildings and crowns. It then sets the direct-sun exposure to

::: {custom-style="Equation"}
*f*~bc~ + *τ* × (*f*~b~ − *f*~bc~),    *τ* = e^−0.5\ LAI^,
:::

which applies Peng et al.'s transmittance without changing Ladybug's code. Peng et al. give the correction as a reduction of direct radiation under the crown (their Eq. 7), but not how they wired it into Ladybug. This input-level construction is ours, from the structure of Ladybug's code.

## The runoff model {#sec:method-runoff}

**Storm.** The objective storm is the PDISBA design storm with a two-year return period and one-hour duration: 31.9 mm.

**Surfaces.** Each 1 m cell is one of three surfaces, each with an SCS curve number (CN):

| Surface | Share of Porta | How it is identified | CN |
|---|---|---|---|
| Roof | 29% | building footprint | 98 |
| Sealed open space | 52% | the rest | 98 |
| Pervious | 19% | NDVI ≥ 0.3 with canopy below 2 m, or an OSM green area | 74 (`ASSUMPTION`) |

: Surface classes and curve numbers in the runoff model. {#tbl:surface-cn}

The CN of 74 for pervious ground is the TR-55 value for open space in good condition on hydrologic soil group C.

**Canopy storage.** Under each street-tree crown, the canopy holds

::: {custom-style="Equation"}
*S* = *s* × LAI
:::

millimetres of rain before the rest falls through. Each crown is a disc: of the LiDAR crown diameter for a kept tree, and of the species' median diameter for a replacement. Two more rules apply:

- Crowns over roofs do not change roof runoff, which leaves through downpipes.
- All canopy outside today's street-tree discs is fixed background with a LAI of 2.3: 10.2 ha of park, square and private canopy, plus the parts of today's crowns that extend beyond their disc. Because that background stays in every layout, part of the planes' canopy is never removed, and the losses of a replacement are biased low.

The rain left on each cell, P − S, then goes through the SCS curve number, with an initial abstraction of 0.2 times the SCS retention, *S*~CN~ = 25.4 × (1000/CN − 10) mm.

![The canopy as a bucket, a worked example at full leaf: a *Celtis australis* replacement with its median LiDAR crown in the palette (Ø 8.1 m) and LAI (3.5) in the two-year, one-hour design storm. It holds about 320 of the 1,660 litres that fall on its crown](fig/ch5_bucket.png){#fig:bucket}

**Calibration.** The storage parameter s was calibrated on the open field data of Anys and Weiler [-@anys2024]: 16 urban lime and maple trees, April–September 2021, 51 events of at least 1 mm. The result is s = 1.75 mm per unit LAI, the pooled median (lime 1.85, maple 1.60). This effective value includes evaporation during events. For Barcelona's short, intense storms it may be lower, so the surface-storage value of 0.86 mm [@xiao2016] is the lower bound in the sensitivity runs. The same s is used for every species, so species differ in runoff only through crown size, LAI and leaf calendar.

**Outputs.** For each layout the model reports three quantities:

- **total runoff** over Porta;
- **hotspot runoff:** runoff generated on open ground whose flow path reaches a hotspot within the capture distance;
- **canopy interception.**

The optimiser works on hotspot runoff, while the hypothesis test uses total runoff (Chapter 6).

## The season {#sec:method-season}

LAI is measured in full leaf. For month *m*, each tree's LAI becomes

::: {custom-style="Equation"}
LAI(*m*) = LAI~LiDAR~ × (*R*~off~ + (1 − *R*~off~) × *f*(*m*))
:::

where *f*(*m*) is the species' leaf fraction. *R*~off~ = 0.5 is the storage of a leafless crown as a share of its full-leaf value (`ASSUMPTION`, tested at 0.3–0.7). Two studies are anchors for this value, though neither gives it directly:

- in a deciduous forest, leafless interception loss was 20% against 29% in leaf (Herbst et al., 2008);
- a deciduous pear intercepted 15% of winter rain, against 27% for an evergreen oak (Xiao et al., 2000, as cited in @kuehler2017).

The runoff objective is the expected runoff of the design storm, weighted by the share of intense storms in each month [@esbri2026]. The heat proxy uses the leaf fraction of the design month: July in summer, January in winter.

Species without a calendar keep full leaf (`ASSUMPTION`). These are some kept trees, and they are the same in every layout.

## Rules as constraints {#sec:method-rules}

The method only proposes what the city's own rules allow. This section takes the rules one at a time. For each, it gives what the source says, how the tool applies it, and where the tool departs from the source or fills a gap with its own reading (`ASSUMPTION`). The placement rules come from the Plec of Parcs i Jardins, revised in 2024 (Chapter 3). The Plec itself calls its distances indicative and leaves the final spacing to Parcs i Jardins [@parcsjardins2024plec, §5.3.6, p. 107]. The tool therefore treats them as the default a project starts from, not as a substitute for the technicians' review.

Two kinds of position are affected differently. A **replacement** reuses an existing pit, so its place in the street, its distance to lamps and signs and the services under it were settled when it was built: only the species rules (cap, size, façade) apply. An **addition** needs a new pit, so it must also pass the rules on spacing, street furniture and underground services. @tbl:rules sums the rules up.

| Rule | Source value | How the tool applies it | Applies to |
|---|---|---|---|
| Species cap | ≤ 15% of the street trees, city-wide | 15% of Porta's street trees, kept trees included | replacements, additions |
| Sidewalk width and tree size | < 2.5 m none; 2.5–3.5 m small; 3.5–6 m medium; > 6 m large | exact match of species class and sidewalk class | replacements, additions |
| Spacing | 7, 9, 13 m by class | same, also from every existing tree | additions |
| Façades and balconies | crown ≥ 0.5 m from balconies | crown radius ≤ distance to the building, no margin | replacements, additions |
| Lamp posts | ≥ 3, 4.5, 6.5 m by class | half the distance; conditional | additions |
| Traffic lights | > 3 m | 3 m; blocked | additions |
| Signs | > 3 m | 3 m; conditional | additions |
| Driveways | > 1 m | 3 m from the mapped parking entrance; blocked | additions |
| Crossings, bus stops, bollards | none written | 3 m, 8 m, 1 m; conditional | additions |
| Tree pit | ≥ 1 × 1 m, ideally 1.5 × 1.5 m | 1 × 1 m pit, for the services check | additions |
| Underground services | no pit over a service unless waterproofed and drained | pit on a line: conditional | additions |

: The placement rules, their source value and how the tool applies them. Sources: tree master plan [@ajuntament2017arbres, §2.1, pp. 24–25] for the cap, Plec of 2024 [@parcsjardins2024plec, §5.3.6, pp. 107–108; §5.3.9, p. 116; §2.2.6.2, p. 31] for the rest. Values the sources do not give are `ASSUMPTION`s of this thesis. {#tbl:rules}

### Species cap

**Source.** The tree master plan caps every species at 15% of the trees in the urban fabric [@ajuntament2017arbres, §2.1, pp. 24–25], for resilience to pests, diseases and climate change and for biodiversity [@ajuntament2017arbres, §1.4.4, §2.1]. Parcs i Jardins confirmed that the cap is applied city-wide, not per barri (Chapter 3).

**In the tool.** In Porta no species may exceed 15% of the barri's 2,825 street trees, counting the trees that are kept. Applying the cap within one barri is a local reading of the rule (`ASSUMPTION`), which lets a project be checked on its own. The whole-city run of Chapter 7 applies one city-wide cap to all of the city's planes instead. When trees are added, the cap is recomputed on the larger stock.

### Sidewalk width and tree size

**Source.** The Plec sorts trees into three size classes by adult crown and height: small (crown under 4 m, height under 6 m), medium (4–6 m, 6–15 m) and large (over 6 m, over 15 m) [@parcsjardins2024plec, §5.3.6, p. 107]. It sorts streets by sidewalk width: narrow (2.5–3.5 m) takes small trees, medium (3.5–6 m) medium trees and wide (over 6 m) large trees [@parcsjardins2024plec, §5.3.6, p. 108]. The 2011 guide advises against planting on sidewalks under 2.5 m [@ajuntament2011gestio, pp. 22–23].

**In the tool.** Each position gets a sidewalk class from its façade-to-kerb distance, measured on the city's 1:1000 base map, read from its WMS because the full download kept failing. From the nearest façade line, a ray runs through the tree to the first road line at least 4 m long, within 30 m; its length is the sidewalk width. This measures 1,545 of Porta's 2,825 street trees. In a check of 20 of them the ray crossed the sidewalk as intended in 18 and overestimated it at the 2 street corners (`notes/sidewalk_width.md`). Each species takes its class from the 2011 guide's catalogue [@ajuntament2011gestio, pp. 49–56], since the Plec has no species list.

- **Exact rule:** a species may go only where its class matches the sidewalk class. This is the rule of every run in the thesis. The code also offers a looser "at most" reading, which allows smaller trees on wider sidewalks; it is not used in the results. The back-test of Chapter 6 compares other readings of the sizing rules.
- **Unmeasured positions:** medians, boulevards and plaza edges have no façade-bounded sidewalk, so they are not filtered (`ASSUMPTION`).
- **Species without a class:** species that the 2011 guide does not list are not size-filtered (`ASSUMPTION`).
- **When nothing fits:** where no species fits a position, including the replacement positions on sidewalks under 2.5 m, the smallest-crowned species is assigned. The position stays planted, which departs from the rule (`ASSUMPTION`): the tree is already there, and the tool does not remove trees.

### Spacing

**Source.** Trees on narrow, medium and wide sidewalks stand at least 7, 9 and 13 m apart; the Plec recommends 8, 10 and 15 m [@parcsjardins2024plec, §5.3.6, pp. 108–109].

**In the tool.** Replacements keep today's spacing. Candidate spots for additions are laid out along the kerb at the minimum spacing of their class, measured from every existing street tree as well as from each other. The spot sits 0.7 m in from the kerb, the median kerb-to-trunk distance of Porta's measured trees, on sidewalks of at least 2.5 m and within 15 m of a street centreline (`ASSUMPTION`: half a carriageway plus the pit offset). This gives 267 candidate spots in Porta.

### Façades and balconies

**Source.** No adult crown may come within 0.5 m of a balcony or overhang [@parcsjardins2024plec, §5.3.6, p. 108], and no pit may touch a façade without waterproofing [@parcsjardins2024plec, §2.2.6.2, p. 31].

**In the tool.** A species fits a position only if its median crown radius does not exceed the distance from the trunk to the nearest building. A building is a footprint of the city's 1:1000 map or a LiDAR building point more than 3 m above ground. Balconies are not in the data, so the 0.5 m margin is not added (`ASSUMPTION`); the code takes a margin as a parameter for sensitivity tests.

### Street furniture and traffic

These rules apply only to added trees. Each of the 267 candidate spots takes the strictest class among the objects within its clearance. Every object of the city's inventories is counted; for OpenStreetMap objects only the first one found is recorded, so a few spots may have a further obstacle that is not counted. Objects come from the city's open inventories (traffic lights, sign supports, bollards; lamps from the 1:1000 base map) and from OpenStreetMap (crossings, driveways, bus stops). The classes reflect who would have to act:

- **free (153):** nothing within clearance;
- **conditional (103):** a sign support, a crossing, a lamp, a bollard or a bus stop, which a street project can move (a lamp at a cost);
- **blocked (11):** a traffic light (from the city's inventory or OpenStreetMap) or a driveway, which would mean changing the traffic or private property.

**Lamp posts.** The Plec asks for at least 3, 4.5 and 6.5 m between a small, medium or large tree and a lamp [@parcsjardins2024plec, §5.3.6, p. 108]. Of Porta's existing street trees with a sidewalk class, 51% stand closer to a lamp than that, so the city's own streets do not follow the distance to the letter. The tool applies half of it (`ASSUMPTION`, decided for this thesis). Applied in full, the lamp distance alone would remove most of the spots that street furniture removes.

**Traffic lights and signs.** The Plec asks for more than 3 m [@parcsjardins2024plec, §5.3.6, p. 108]. The tool applies 3 m to ground-standing traffic-light columns, which block a spot, and to sign supports, which make it conditional.

**Driveways.** The Plec asks for more than 1 m [@parcsjardins2024plec, §5.3.6, p. 108]. The only driveways in the data are the parking entrances mapped in OpenStreetMap, each as one point without its width, so the tool applies 3 m from the point: 1 m plus half of a driveway about 4 m wide (`ASSUMPTION`). Driveways not mapped there are missed.

**Crossings, bus stops and bollards.** The Plec gives no distance for these. The tool applies 3 m from a pedestrian crossing, the same as for signs, since crossings carry signs and need clear sight lines; 8 m from a bus stop, which keeps about 16 m of kerb free for the shelter and the bus doors; and 1 m from a bollard, about one pit (all three `ASSUMPTION`).

### Tree pit

**Source.** A pit is at least 1 × 1 m and, wherever possible, 1.5 × 1.5 m. Where 1 × 1 m does not fit, the open soil must still be at least 1 m², with no side under 0.8 m and a length at most three times the width; above 4 m² it becomes a planting bed [@parcsjardins2024plec, §5.3.9, p. 116] (@fig:tree-pit).

**In the tool.** Replacements reuse their pit. For an added tree the tool assumes a new 1 × 1 m pit. It is used in the check against underground services, where it is drawn as a disc of 0.5 m radius around the spot, the circle inscribed in the minimum pit (`ASSUMPTION`: the pit's orientation is not known).

### Underground services

**Source.** No pit may sit over an existing buried service unless the project provides waterproofing and drainage [@parcsjardins2024plec, §2.2.6.2, p. 31]. The Plec gives no distance between a pit and a service.

**In the tool.** A spot whose pit would touch a service line becomes conditional: the project can still plant there, but only with that extra work. The real utility plans cannot be shared or shown, so the public tool applies the rule to a synthetic layer, and a design team that holds the real plans can load them instead (@sec:method-frontends). Without the real plans, the free spots remain an upper bound.

### Optional rules

- **Diversity floor:** a minimum effective number of species, exp(Shannon H), among the replanted positions. It is linearised with a conservative piecewise-linear bound.
- **Kept avenue:** the planes of Avinguda Meridiana can be kept and removed from the decision set, since the city keeps planes on large avenues.

### Indicators, not constraints

Two indicators are reported for every layout:

- **Genus and family check:** the largest genus and family shares, against Santamour's 20% and 30% (Chapter 3).
- **Canopy cover:** crown discs plus the fixed background. It is a relative measure, comparable between layouts only, and it reads 23.3% today against 20.1% from the LiDAR canopy model.

![Porta: the conditional planting spots by what is in the way (traffic sign, street lamp, pedestrian crossing, bollard), over today's street trees and the 832 planes. One spot can have more than one obstacle. Sources: Open Data BCN; OpenStreetMap](fig/ch7_spots_obstacles.png){#fig:spots-obstacles}

## The optimiser {#sec:method-optimiser}

The optimiser works in three steps.

**1. Potentials per position.** For each position and each palette species, the tool computes what that species alone would contribute there, with no overlaps:

- its effective shade in summer;
- its effective shade in winter;
- its season-weighted interception over ground that drains to a hotspot.

**2. Weighted sum.** The three potentials are normalised and combined with weights on a simplex grid in steps of 0.25. That gives 15 weight sets, from summer shade only to runoff only. For each set, the best assignment of one fitting species per position, with species counts under the cap, is a transportation problem. It is solved exactly as a linear program with HiGHS, through SciPy, and the solution is integral. The diversity floor adds a few integer variables.

![The 15 weight sets on the simplex of summer shade, winter sun and runoff, in steps of 0.25; the large point is the balanced set (summer 0.5, winter 0.25, runoff 0.25)](fig/ch5_weight_triangle.png){#fig:weights}


**3. Re-scoring.** Every resulting layout is re-scored with the full raster models, overlaps included. The Pareto front is taken over all replacement layouts, the baselines included.

A weighted sum can miss parts of a front that is not convex. NSGA-II is the fallback if the swept front leaves gaps (Chapter 7 reports whether it does).

## Scenarios {#sec:method-scenarios}

| Scenario | What it is |
|---|---|
| **S0** | Today: the measured trees, planes included (807 planes have crown metrics, against 832 positions replanted in the other scenarios) |
| **S1b** | **City practice** (the reference baseline): what the city actually planted where planes were replaced, 2018–2026 (1,444 cases in the quarterly Open Data BCN inventory), used as relative weights of a random draw within the exact sizing rule and the cap. The most constrained positions are drawn first. 10 seeds |
| **S1a** | The announced mix: the 2026 press figures (Celtis 12, Melia 7.25, *Pyrus*, *Styphnolobium* and Tipuana 5 each), drawn in the same way. 10 seeds |
| **S1c** | The city's plan: Parcs i Jardins' internal per-tree replacement list, which names a new species for 513 of Porta's 832 planes (the other planes are kept). Obtained for Porta only; compared with the method on the same 513 positions (Chapter 7) |
| **S1 random** | Any fitting palette species at random under the cap. 10 seeds; a check of what optimisation adds over chance |
| **S4** | The optimised layouts of the weight sweep |

: Scenarios for the plane positions. {#tbl:scenarios}

Each baseline rests on a different kind of source, and which sources exist decides which comparison can be made: an old district guideline that is not visible in today's plantings (Chapter 3), a public announcement (S1a), the open inventory of what was actually planted (S1b) and the city's internal per-tree list (S1c, Chapter 7), which we obtained for Porta only. S1b is the reference because the inventory covers every barri. City practice is a practice, not a written rule: no published document sets which species replaces a plane, outside per-tree lists such as Porta's (S1c, Chapter 3). S1a reads the 2026 press figures as one weight per species (`ASSUMPTION`; Chapter 3).

The scenarios are combined with three planting options:

- **R:** replacement at the plane positions only;
- **A:** additions in free planting spots, with the planes kept;
- **R+A:** both.

For A and R+A, city practice is run with 5 seeds and the optimised layout with one weight set (summer 0.5, winter 0.25, runoff 0.25), not the full sweep. The candidate spots and their classes come from the placement rules of @sec:method-rules: 153 free, 103 conditional and 11 blocked of 267.

The A and R+A scenarios use the free spots by default; the conditional ones are added on request and flagged in the results. All spots are still an upper bound, because underground services and private ground-floor enclosures are not in the data.

**Project area.** Plane trees are replaced one at a time, when they die or when a street project rebuilds the ground (Chapter 3), so the web application lets a designer draw a project area. Only the plane positions inside it are decided, by the same optimisation; today's trees stay everywhere else. The comparison with today and with city practice is made for that area. These are browser estimates: today's exact metrics plus the calibrated change in the potentials of the positions inside the area. Today's planes are rescaled so that an area covering every position reproduces today's exact values. Two options widen the area. One replaces every street tree inside it, not only the planes, as in a street rebuild; those trees are scored with the sizing rule of their sidewalk. The other fills the free planting spots inside it. An exact Python run for an area is not yet implemented.

## Front-ends {#sec:method-frontends}

**Grasshopper.** The tool exchanges CSV files with Grasshopper in local coordinates, with an origin at 430,800 / 4,586,800 m in EPSG:25831. Each layout gives the position, species and crown of every decided position; the kept trees come in a separate file. Together they are ready to build crowns and run Ladybug. The designer can export their own positions or species to a return folder; scoring them in Python is planned, as is a Hops component.

**Web application.** The web application is the front-end for people who do not use Rhino: the drafting team in a meeting, and the Parcs i Jardins technician who reviews its proposal. It is static, runs in any browser, and is built with Vue, MapLibre and deck.gl, with charts in ECharts. It is online at https://giofox96.github.io/shade-and-sponge/, and all its code, with the Python core, is open at https://github.com/giofox96/shade-and-sponge.

It has two modes. The **guided mode** asks one question, "Which trees for this street?", and leads the user step by step: draw the project area, choose what happens to the trees in it (replace, or keep every tree and only add), choose the priorities, and read the comparison with city practice and with today (@fig:tool-guided). The **expert mode** opens the whole neighbourhood at once (@fig:tool-expert):

- **Map:** today's trees, city practice and the method's layout on a 3D map of the buildings, with overlays for the flood hotspots, the planting spots and the sidewalk classes;
- **Compare side by side:** today, city practice and the method on three maps, each with its summer shade, winter shade, runoff and canopy cover, and its species mix (@fig:tool-compare);
- **Species:** the palette as botanical cards, with a photograph, the LiDAR crown and height, and the leaf calendar of each species, and the statistics of the layout on screen (@fig:tool-species);
- **Schedule:** the order in which the replacements could be made.

Three functions sit behind both modes:

- **Live re-optimisation:** the user moves a point in a triangle of priorities (summer shade, winter sun, runoff), and the browser re-solves the same transportation problem with HiGHS compiled to WebAssembly, in about 0.1–0.3 s. The web data come from the same configuration as the thesis results: the exact sizing rule and traits at equal trunk size.
- **Add trees:** a user can place new trees by hand. The browser scores every palette species at that point with a port of the Python formulas.
- **Exact check:** browser results are estimates from summed potentials, calibrated on the saved layouts. Exact scores need a Python run.

All 69 barris with plane trees that the method was run on can be opened from a map of the city. The neighbourhoods where no result exists are marked "not computed". **Underground services.** A tree pit cannot sit on a utility line, so the services under the sidewalk decide which free spots can take a tree. The real utility plans were obtained for one project area through the utilities' own request channel, under terms that do not allow them to be shared or shown. They stay out of the public tool and of this booklet. The public tool therefore uses a synthetic layer. Only aggregate statistics of the real networks were kept (for each network, the share of façade length with a line in front, how long a continuous run is, and whether it lies under the sidewalk or the road), and the synthetic lines are random draws from those distributions. It is not Porta's real network: it shows how the constraint acts, since a free spot whose pit would fall on a line becomes conditional [@parcsjardins2024plec, §2.2.6.2, p. 31]. A design team that has been granted the utility plans by the city's utility companies can load them into the tool, as a CAD file (DXF, in EPSG:25831) or as GeoJSON. The plans replace the synthetic layer, the conditional spots are recomputed, and the file stays in the user's browser: nothing is uploaded or published.

![The web application, guided mode: the opening question. https://giofox96.github.io/shade-and-sponge/](fig/ch5_tool_guided.png){#fig:tool-guided}

![The web application, expert mode, Porta: the 3D map of today's trees and buildings, the city map of results per barri (left), and the triangle of priorities with the summer and winter trade-off chart (right)](fig/ch5_tool_expert.png){#fig:tool-expert}

![The web application, expert mode: today, city practice and the method side by side, with their metrics and species mix](fig/ch5_tool_compare.png){#fig:tool-compare}

![The web application, expert mode: the species view, with the statistics of the layout and a card for each species. Photographs: Wikimedia Commons, credited on each card](fig/ch5_tool_species.png){#fig:tool-species}

<!--
PROVISIONAL CITATION KEYS
anys2024      #1   Anys & Weiler 2024 (calibration data, FreiDok, CC BY-NC 4.0)
xiao2016      #3   Xiao & McPherson 2016
peng2026      #53  Peng et al. 2026
barnes2014    Barnes, Lehman & Mulla 2014, Priority-Flood (to add; not in matrix or papers/). Plain text for now.
esbri2026     #142 Esbrí et al. (year unresolved 2025/2026)
Secondary: McPherson 1984 and Heisler 1982/1984 as cited in Thayer & Maeda 1985 (only Thayer & Maeda goes in the reference list; not in matrix/papers — add and check). Herbst et al. 2008: not in matrix/papers — add and read before citing. Xiao et al. 2000: as cited in Kuehler 2017 (the code says "evergreen oak", the matrix "cork oak"; check).
TR-55 (USDA NRCS 1986) for CN 74: add a reference.
Data sources (Open Data BCN, ICGC, OSM, Resilience Atlas, PDISBA): reference list entries to add (Appendix B).
-->
