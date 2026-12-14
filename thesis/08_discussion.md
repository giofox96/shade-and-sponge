# Discussion {#sec:discussion}

<!-- Draft 2, 8 Dec 2026. Every number comes from thesis/results_numbers.md (rebuilt 8 Dec), whose sections name their CSV.
Other sources: notes/topic_decision.md §11; notes/tutor_feedback_24nov.md, tutor feedback 1 Dec; notes/transferability.md;
Parcs i Jardins answers of 7 Dec 2026 (pers. comm.). -->

This chapter reads the results of Chapters 6 and 7 against the question of Chapter 1. It first answers each sub-question and hypothesis with a verdict. It then says where the method loses or does not matter, how sure we can be, and what its limits are. It ends with how far the method travels and what it could change for the city.

All numbers are for the balanced layout (summer 0.50, winter 0.25, runoff 0.25), with Barcelona's 30-species palette, unless stated otherwise. Shade is given as a share of today's shade.

## Answers to the sub-questions {#sec:disc-answers}

@tbl:verdicts summarises the answers. The paragraphs after it give the evidence for each.

| Question | Verdict | Main evidence |
|---|---|---|
| SQ1 heat (shade) | Supported | Porta 102.2% of today's summer shade vs 97.6% for city practice, at the same diversity; 23 of 26 back-test groups; 69 of 69 barris; 68 of 69 with one city-wide cap and 15% planes kept |
| SQ1 heat (UTCI) | Direction supported, size within model error | Infrared City: −0.12 °C vs city practice in Porta, −0.24 °C vs the city's plan near its 513 changed positions (−0.09 over the area), −0.45 °C on Av. Rio de Janeiro; +0.12 °C vs today |
| SQ2 runoff | Equal (do no harm holds) | Total runoff −12 m³ vs city practice in Porta, below the 91 m³ the model resolves; never above city practice in the back-test and the barris, or above local practice in Mataró and Florence |
| SQ3 trade-off | Heat–runoff: different species, same outcome; summer–winter: a real trade-off | Summer-only and runoff-only layouts within 0.8 pts of summer shade and within model resolution on runoff; winter-only layout at 75% summer shade |
| SQ4 additions | Partly answered | 267 candidate spots in Porta, 153 free; add-only runs in three barris without planes |
| H1 | Supported in Porta; city-wide better than practice in summer and winter, but winter shade 2.7% above today | Better than practice in summer and in UTCI, equal runoff, winter shade 98.8% of today |
| H2 | Supported in species, not in outcome | The corner layouts lead with different species, but give almost the same shade and runoff |

: Verdicts on the sub-questions and hypotheses (Porta unless stated). {#tbl:verdicts}

**SQ1, heat.** On shade the answer is clear, at every scale.

- **Porta:** replacing the 832 planes, the method keeps 102.2% of today's summer shade at city practice's diversity, against 97.6% for city practice and 98.3% for the announced mix. A random choice of fitting species keeps 91.4%, so the gain comes from the choice, not from the palette alone.
- **The city's own plan:** for the 513 planes Parcs i Jardins plans to change, the method at the plan's diversity gives 101.4%, against the plan's 98.2%.
- **Back-test:** in 23 of the 26 groups the city really replaced, the method's species, at the same positions and trunk size, give more summer shade, 1.7 times as much per new tree at the median.
- **The city:** ahead of city practice in all 69 barris run one at a time. With one city-wide cap, keeping 15% of the street trees as planes and replacing the other 19,076, it keeps 102.7% of today's summer shade against 100.8% and wins in 68 of 69 barris (the one loss, Can Baró, by 0.1 points). In the stress test that replaces every plane it wins in 69 of 70 (91.4% against 86.6%; with the seven usual species, 65 of 68 and 90.0% against 81.7%).

The question was asked in UTCI. Two engines answer it. Ladybug agrees with the proxy on which points are hotter (r = −0.73) and which layout change cools more (r = −0.82). Infrared City, on the final layouts, finds the method 0.12 °C cooler than city practice over Porta, 0.24 °C cooler than the city's plan near its 513 positions, and 0.45 °C cooler than the city's choice on Av. Rio de Janeiro. The direction is the one the proxy predicts. The size is below 0.8 °C, the lower end of the UTCI bias between Ladybug and ENVI-met [@mannucci2025], so the thesis claims the direction and not the size.

**SQ2, runoff.** The method does no harm, and it does no measurable good.

- In Porta, total runoff in the 2-year, 60-minute storm is 17,648 m³ for the method and 17,660 m³ for city practice. The smallest difference the model can resolve is 91 m³ (Chapter 6), so the honest verdict is "equal".
- In the back-test, the method's hotspot runoff is never higher than the city's choice (0 of 26 groups). In the 69 barris the method's runoff is never above city practice's, and in Mataró and Florence never above each city's own practice.

This is why runoff is a check in H1 and not a target. At the scale of a design storm, the choice of species among trees of the same trunk size moves interception by a small share of the rain. Pits, grouping and sealed surfaces matter more (Chapter 2).

**SQ3, trade-off.** The answer splits in two.

- **Heat against runoff: different species, almost the same result.** The summer-only layout leads with the evergreen *Grevillea robusta* (356 trees), whose dense crown shades the most. The runoff-only layout leads with the deciduous *Gleditsia triacanthos* (376), whose wide crown holds the most rain where it drains to a hotspot. Yet their summer shade differs by less than one point (103.8% and 103.0%), and their runoff by less than the model resolves. Both objectives reward a large, dense crown; they differ only in which of the large crowns they prefer.
- **Summer against winter: a real trade-off.** The winter-only layout, which keeps the most winter sun, falls to 75% of today's summer shade. The summer-only layout casts 131% of today's winter shade, because of its evergreen *Grevillea*. A quarter of the weight on winter sun removes almost all of that winter shade for 0.6 points of summer shade. The balanced layout sits there, at 103.2% summer and 98.4% winter shade.

**SQ4, additions.** Of 267 candidate spots on Porta's sidewalks, 153 are free, 103 are conditional on moving an object (a sign, a crossing, a lamp, a bollard, a bus stop) and 11 are blocked by traffic lights or driveways. With a synthetic layer of underground services, 72 of the free spots become conditional. The spots are too few, and the sidewalks too narrow, to close Porta's gap to the 30% cover target with street trees alone. In the three barris without planes, the method can only add trees; there it adds more shade than city practice on the same spots.

**H1, do no harm.** In Porta, H1 holds on each of its parts:

- no worse than city practice on runoff (equal within what the model resolves);
- better in summer (+4.6 points of shade at the same diversity; −0.12 °C UTCI for the layout without a floor);
- no more winter shade than today (98.8% of today; city practice casts 106.4%).

It also holds against the city's per-tree plan (+3.2 points in summer, 98% against 104% winter shade, equal runoff). At city scale, keeping 15% planes, the balanced layout beats city practice in summer (102.7% against 100.8%) and in winter (102.7% against 105.5% winter shade), but casts 2.7% more winter shade than today, so the balanced layout does not meet the winter part of H1 there; a layout weighted towards winter sun brings it to about today's level (100.3%) while staying ahead in summer (101.9% against 100.8%). In the stress test that replaces every plane, it is met with the full palette (96.0% winter shade against 102.5%), and with the seven usual species only with more weight on winter sun (88.8% summer, 99.1% winter). H1 is therefore supported in Porta and against city practice everywhere; against today's winter sun it depends on the weights, which are the designer's lever.

**H2, the heat-best and runoff-best layouts differ in species.** Supported in species, not in outcome. The two corner layouts lead with different species, as H2 predicted. But H2 assumed that the difference would matter: that species would trade cooling against interception, through leaf habit or transpiration. In the method as built, both objectives follow crown area and leaf density, transpiration is not modelled, and the large crowns win on both. The trade-off that matters is between summer and winter, and that is where a designer's choice of weights has an effect.

**Why the method works.** The gain over city practice comes mostly from **which** species are planted, not from **where**. For the layout without a floor in Porta, placing city practice's own species in the best positions adds 5% of the gain; choosing among the city's seven usual species adds 26%; opening the full palette of 30 species adds 69%. In the back-test, species choice gives 71% and the wider palette 29%. The city's catalogue already allows the species that do best; its practice rarely plants them.

## Where the method loses, or does not matter {#sec:disc-loses}

A method that wins everywhere should be distrusted. This one does not.

- **It loses in some places.** In 3 of the 26 back-test groups, the city's choice gave more summer shade than the method's. With a stricter reading of the sizing rule, the method wins 20 of 26; with only the façade test, 15 of 26. The margin depends on how the city's rules are read, and the headline reading is the city's own sizing rule. With one city-wide cap, it loses in 1 of 70 barris with the full palette (Can Baró, by 0.1 points), 2 of 68 with the seven usual species.
- **Runoff does not move.** Every total-runoff difference in Porta is below what the model resolves. The method can claim "no worse", never "better".
- **Diversity falls without a floor.** Left free, the balanced layout puts 376 of Porta's 832 positions, 45%, on one species. Its effective number of species is 7.1, against 15.8 for city practice. The 15% cap is respected, but a neighbourhood with nearly half its new trees of one species repeats the plane's problem on a smaller scale. A diversity floor fixes this cheaply: matching city practice's diversity costs 1 point of summer shade, and the method still beats practice. The thesis therefore recommends running the method with a floor at least equal to the baseline's diversity, and its Porta headline uses the 15.6 floor; the result without a floor is a bound.
- **Winter is a cost.** Any layout that maximises summer shade also casts more winter shade, unless winter is weighted. At city scale with the seven usual species the balanced weights are not enough; with the full palette they are.
- **Felt temperature against today.** Infrared City finds the method 0.12 °C warmer than today's mature planes over Porta. Every replacement at equal trunk size is; the method is the least warm of them.
- **Carbon drops with any replacement.** At equal trunk size, every replacement starts with less stored carbon than today's mature planes. At the same diversity the method keeps 53% of today's stock against 45% for city practice. Allergenic load falls with any replacement, but the method's is higher than city practice's (29% against 25% of today's).

## How sure we are {#sec:disc-confidence}

Four kinds of uncertainty bear on the results.

**The heat proxy is a ranking, not a temperature.** It agrees with Ladybug and with Infrared City on direction. Ladybug treats trees as shade only and underestimates vegetation cooling against ENVI-met [@mannucci2025]. Both errors understate what trees do. Whether they could reverse a ranking between species has not been tested.

**The crowns come from LiDAR segmentation, which can mislead.** Where neighbouring trees share canopy, segmentation can produce tall, narrow "needle" crowns. Separating touching crowns cuts Porta's needle trees from 136 to 27, with the total crown area unchanged, and changes the palette's median crowns. Depending on how far the separation goes, the method's Porta result without a diversity floor ranges from 103.2% to 106.7% of today's summer shade and city practice's from about 95.5% to 99.0%. The margin changes, and no comparison changes sign. Single numbers depend on crown geometry, and the comparison between layouts is more robust than any of them.

**Some results rest on approximations.**

- **S1c and the back-test** were run before the last update of the crown pool and were not re-run.
- **The whole-city run** keeps the 15% of planes with the largest crowns, as a stand-in for the large avenues where the plan keeps them (`ASSUMPTION`); the run that replaces every plane is a stress test, not a proposal.
- **Mataró and Florence** give the new trees Barcelona's crowns. In Florence, all LAI values come from Barcelona.
- **Underground services:** the free spots are an upper bound. We obtained real utility plans for one project area only; they cannot be shared or shown, so the public tool and the figures use a synthetic layer, and a design team holding real plans can load them into the tool as a CAD file, which stays in its browser.

**The parameters are sourced or declared.** Every parameter in the code is either cited or marked `ASSUMPTION` in the open code. The interception rate is calibrated on Freiburg field data [@anys2024], and its sensitivity is reported in Chapter 6.

## Limits {#sec:disc-limits}

The method takes the following as given. Each limit is a place where a result could change if the assumption were dropped.

- **New trees at today's size.** Each species enters at its median crown in Barcelona's LiDAR, at equal trunk size. Growth over the decades after planting is not modelled, nor are mortality and pruning. The comparison is fair between species; it is not a forecast.
- **Heat as shade on a hot day.** The optimiser scores shade with a fast proxy, checked against two UTCI engines. Transpiration is not modelled: Ladybug is shade-only [@mannucci2025], and a meta-analysis found transpiration cooling lowest in Mediterranean climates and for trees in paved pits [@rahman2020meta].
- **One weather file.** The design days come from an airport weather file, which differs from a dense street canyon.
- **One interception rate.** 1.75 mm per unit of leaf area is calibrated on two temperate species [@anys2024]. Species-specific rates would not change the ranking, since the ranking follows leaf area.
- **Canopy from a height model.** The canopy height model counts everything above 2 m, tall shrubs included.
- **Free spots are an upper bound.** There are no open data on underground services, and conditional spots need a field check.
- **The cap's scope.** The city's cap counts all municipal trees, about 201,600 in the urban fabric [@ajuntament2017arbres]; Parcs i Jardins confirms that it is set city-wide today and may later be applied per district (pers. comm., 7 December 2026). The thesis counts street trees only; the Porta and barri runs read the cap within the area, and the whole-city run applies one cap to the city. Both are declared simplifications.
- **Baselines.** The announced mix (S1a) comes from press reports. City practice (S1b) comes from the city's own inventory, and that is why it is the reference. We obtained the city's per-tree plan (S1c) for Porta only; whether similar lists exist for other barris is not known.
- **No expert review yet.** The results have not been reviewed by the technicians of Parcs i Jardins. A review was not possible before the defence. The checks so far are against the city's own data: its replacements, its inventory and, for Porta, its per-tree plan.
- **Licences.** The flood hazard layer, the Mataró inventory, the Florence point cloud and the utility plans carry restrictions. Only aggregates are published.

## How far the method travels {#sec:disc-transfer}

The code is site-agnostic. The evidence is not. Moving the method means rebuilding local data and re-deriving local parameters, and four degrees of transfer differ in cost (@tbl:transfer).

| Degree | Case | What it needs | Status in this thesis |
|---|---|---|---|
| T0 | Another Barcelona neighbourhood | Nothing new: the same inventory, LiDAR, rainfall curves and flood model cover the city | Done: 69 barris, the whole city, back-test across the city |
| T1 | Another Catalan city with the same regional data | A new site adapter; the same LiDAR survey; local practice from the inventory | Done: Mataró, 6 of 6 streets |
| T2 | A city in another country, other rules and other data | As T1, plus a local point cloud and declared approximations for what is missing | Done: Florence, 10 of 10 sites |
| T3 | Another climate | Interception rate, leaf calendar, storm season and design days all lose their anchors | Not claimed |

: Four degrees of transfer. {#tbl:transfer}

Three inputs do not travel easily:

- **A classified, leaf-on point cloud.** Leaf density drives both objectives, and a surface model alone gives crown width but not density. Florence's cloud is unclassified, which is why its LAI was borrowed from Barcelona.
- **A pluvial flood map.** Neither transfer city has one usable here; runoff was counted over all open ground.
- **Traits and phenology.** These must be re-derived for each city's palette.

The question also travels less well than the method. Barcelona's 15% cap and its plane reduction make "which species replaces this plane" a live decision. Elsewhere the decision has to be restated, for example as the species for trees removed in the normal renewal cycle, with a diversity constraint in place of a named palette. The optimiser does not change; who supplies the positions and the cap does.

## What the method could change {#sec:disc-impact}

**Who decides, and where the tool enters.** In Barcelona the city approves and pays for street projects. A consultancy or engineering firm usually drafts the project, and the technicians of Parcs i Jardins review the preliminary project and orient the choice of species (Parcs i Jardins de Barcelona, pers. comm., 7 December 2026). The utility companies supply the plans of the services under the sidewalk, and residents can comment during the public display of a project. The tool enters at the point where the drafting team proposes species for a project area and Parcs i Jardins reviews them. It gives both the same numbers: what each allowed choice keeps or loses in shade, winter sun and runoff, against city practice and against today. Parcs i Jardins also states that in works that rebuild a whole stretch, options other than the planned species may be considered. That is where the method fits.

![Who uses the tool, who checks it, who benefits: the city commissions the street project (Ajuntament, district, BIMSA), the designer uses the tool, the technicians of Parcs i Jardins validate the trees and can use the same tool, and citizens get more shade in summer and no extra water on the street. Sources: Ajuntament de Barcelona, BOPB (2025); BIMSA; Parcs i Jardins de Barcelona (pers. comm., 7 December 2026)](fig/ch8_actors.png){#fig:actors}

**Same works, same cost.** The method replaces the same trees as city practice, at the same positions, so the works and their cost are the same. Only the species change. At Parcs i Jardins' average planting price of 185 € per tree, and up to about 1,070 € with the removal of a large stump, replacing every plane costs 0.15–0.89 M€ in Porta and 7.2–41.9 M€ across the city, whichever species are chosen.

**The 10 M€ question.** The tutor asked what the method would change with a budget of ten million euros. At the high unit cost, 10 M€ pays for about 8,500 replacements. Chosen with the method instead of city practice, they would shade about 2.7 ha more open ground on a summer afternoon, for the same money, with runoff no worse. Two caveats stay attached to this statement. It is shade, not degrees. And it holds at equal trunk size, so it describes the trees the city plants, not the trees they will become; the gain grows as they grow.

**What the city would gain beyond shade.** The method makes visible something the current rules do not: the cost of each rule. Running it with and without a constraint shows what that constraint costs in shade. Matching city practice's diversity costs 1 point in Porta. Planting only the seven species the city plants most, instead of the 30 its catalogue allows, costs a median of 1.3 points per barri and up to 12.5. These are policy numbers. They let the city decide, for example, whether a wider palette in practice is worth its management cost, with the trade-off in front of it.

<!--
CITATION KEYS (as in thesis/02–05): mannucci2025, anys2024, rahman2020meta, ajuntament2017arbres.
Pers. comm.: Parcs i Jardins de Barcelona, Institut Municipal, email of 7 Dec 2026 (parcs_jardins/answers_7dec.md, not in the repo).
-->
