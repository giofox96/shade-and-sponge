# Conclusion: contribution to knowledge {#sec:conclusion}

<!-- Draft 2, 8 Dec 2026 (numbers from thesis/results_numbers.md, 8 Dec). Draft 1, 26 Nov 2026. Sources: notes/decisions/contribution_statement.md §1–§2; notes/lit/prior_art_matrix.csv (18 rows);
slides/outline_10nov.md §7 (funnel 18 → 7 → 1 → 0, as spoken: "Of eighteen tools that place or assess urban trees, seven
cover both services, one picks species, and none works tree by tree inside a city's rules"); notes/tutor_feedback_24nov.md
§3h, §3e; thesis/results_numbers.md. Funnel re-checked 26 Nov against the CSV: both heat and runoff = #25, 51, 56, 69, 82, 84, 85 (7; #86 is
qualitative); species optimised among them = #85 only (1). Validation types: column validation_type. -->

This thesis set out to build a computational method for choosing replacement street trees, species and positions, so that a street keeps its shade and its rain interception when a project changes its trees. This chapter states what the thesis adds, what it does not, and what should come next.

## What the thesis answers {#sec:concl-answer}

When a street project in Barcelona must replace trees, a trait-based layout method working inside the city's tree rules can choose species that keep more summer shade than the city's practice, without more runoff, and, with the right weights, without more winter shade than today.

- In Porta, replacing the 832 planes, the method keeps 102.2% of today's summer shade at city practice's diversity, against 97.6% for city practice. Winter shade stays below today's (98.8%), and total runoff is equal within what the model resolves.
- For the 513 planes in the city's own per-tree plan, the method gives 101.4% against the plan's 98.2%, at the same diversity.
- Against what the city really planted in 26 groups between 2018 and 2026, the method gives more summer shade in 23, 1.7 times the shade per tree at the median, and never more runoff.
- Across the city, it is ahead of city practice in all 69 barris run one at a time. With one city-wide cap, keeping 15% planes and replacing the other 19,076 at the same diversity as city practice, it keeps 102.7% of today's summer shade against 100.8% and wins in 68 of 69 barris, for the same cost.
- It travels: in Mataró it wins on six of six streets, and in Florence on ten of ten sites, against each city's own practice.
- Infrared City confirms the direction in felt temperature: 0.12 °C cooler than city practice in Porta (layout without a floor), 0.45 °C on Av. Rio de Janeiro, within model error.

H1, "do no harm, improve where possible", is supported in Porta. Across the city the method is better than city practice in summer and in winter, but with 15% planes kept it casts 2.7% more winter shade than today, so there the winter part of H1 depends on the weights. H2, that heat and runoff call for different species, is supported in species but not in outcome: the heat-best and runoff-best layouts lead with different large crowns, but give almost the same shade and runoff. The real trade-off the method finds is between summer shade and winter sun. Runoff stays a check. The choice of species moves it by less than the model can resolve, so the method can promise "no worse", never "better".

## Contribution {#sec:concl-contribution}

**What is new.** The review of Chapter 4 coded 18 tools and studies that place or assess urban trees for heat, runoff or both. Seven cover both services. One of those chooses species, and it does so as species proportions per grid cell, against an energy-based heat proxy [@dong2026]. None chooses species tree by tree, against pedestrian heat and event runoff together, inside a city's planting rules. The contribution of this thesis fills that place:

> **A computational method that chooses street-tree species and positions, tree by tree, against pedestrian-level shade and event runoff together, inside a real city's planting rules, and tests its choices against what the city actually planted.**

The contribution has four parts:

1. **The method.** Species-resolved crowns and leaf density from a leaf-on LiDAR flight, a seasonal heat proxy that counts summer shade as a benefit and winter shade as a cost, and a calibrated interception term in an SCS-CN runoff model. All of it is solved as an exact linear programme, with the city's rules as constraints: the 15% cap, the sidewalk size class and the façade clearance.
2. **The test against reality.** A back-test on 26 groups of trees the city replaced, with the same positions and trunk sizes, using the city's own quarterly inventory, and a comparison with the city's own per-tree plan. None of the 18 reviewed studies validates against the trees a city actually planted: they compare with simulations, field measurements or a random baseline. This one compares with the city's actual choices, and then tests the method in two other cities.
3. **The resolution limit.** The method reports when a difference is smaller than what its models can resolve (91 m³ of runoff in Porta), and calls it equal instead of ranking layouts on noise.
4. **The cost of a rule.** Running the method with and without a constraint measures what that constraint costs in shade. In Porta, matching city practice's diversity costs 1 point of summer shade. That is a number a city can use when it sets a cap or a palette.

**What it builds on.** The reusable pieces are published, and the method combines them rather than replacing them:

- the LAI-based crown transmittance for Ladybug [@peng2026];
- per-tree interception from LiDAR crowns [@eslami2025];
- fast proxies or surrogates for heat [@tanliu2026; @schrodi2023];
- the known error of Ladybug against ENVI-met [@mannucci2025];
- the effective number of species as a diversity measure [@nicol2026].

**What it does not claim.**

- It does not claim a size in degrees. Its heat result is shade, and two UTCI engines confirm only its direction.
- It does not claim a runoff reduction. Its runoff result is "no worse".
- It does not claim to replace the technician's judgement of a site. It advises the team that drafts a project; Parcs i Jardins reviews and decides.
- It does not claim to be valid in another climate (Chapter 8).

## Future work {#sec:concl-future}

Ten extensions follow from the limits of this thesis:

- **The whole city in full detail.** The whole-city run of Chapter 7 already uses the full palette and a diversity floor under one city-wide cap, and every barri, with its free planting spots, can already be opened in the web tool one at a time. The next step is one joint programme that also fills the free spots, opened as a single layout in the tool. The data for all the barris already fill most of what GitHub Pages can host, so the whole city in one view needs hosting outside it, and the computation would benefit from running on a server rather than a laptop.
- **Park and square trees.** The city's 15% cap counts the trees of parks and squares too. The method reads it over street trees only; adding the other trees would make the cap exact.
- **Tree pits and water.** Pit size and soil volume, the soil type under each street, and an interception rate per species instead of one for all would let runoff become an objective rather than a check. Evapotranspiration would add the cooling that comes from water, not only from shade.
- **Review by Parcs i Jardins.** The first step after this thesis is a review of the method and its results by the technicians of Parcs i Jardins de Barcelona: the tool in Catalan and Spanish, and a summary of the thesis in one of the two languages, sent to them for comments.
- **From method to practice.** The method is open and tested on the city's own replacements. The next step after the review is pilot streets with Parcs i Jardins, within one to three years; the horizon is the city's own target for 2037: 30% cover and no species above 15%.
- **Growth over time.** New trees enter at today's crown for their trunk size. A growth model per species would show which choices keep their advantage over decades, and when a small young tree costs more shade than its adult form suggests.
- **Felt temperature in the loop.** Infrared City confirms the direction of the result, but only as a check on finished layouts. An on-demand UTCI check inside the web tool, for one project area at a time, would let a designer see degrees as well as shade.
- **More objectives, as modules.** Carbon and biodiversity are reported today as co-benefits, not optimised. They could enter the optimiser as further objectives. With more than two or three objectives, a genetic algorithm such as NSGA-II would replace the weighted-sum sweep.
- **Every tree a project replaces.** The plane is the validated case, but it is only 13% of the city's replacements. The same logic applies to any species the city removes, with the city's practice for that species as the baseline.
- **A tree-health proxy.** There is no open data on which trees will need replacing. A proxy from LiDAR vigour, vegetation-index change and age, validated against the trees removed between inventory releases, would let the method plan ahead of failures.

The tool and its code are open: https://giofox96.github.io/shade-and-sponge/ and https://github.com/giofox96/shade-and-sponge.

A last point concerns the city's own rules. Barcelona's 15% cap is a rule of thumb, like the caps in the diversity literature [@santamour1990; @kendal2014]. This thesis does not argue for a different number. It shows that a city can now see what its rules cost in shade, street by street, and decide with that number in front of it.

<!--
PROVISIONAL CITATION KEYS → references (keys as in thesis/02–05)
dong2026        #85  Dong et al. 2026, npj Urban Sustain. 6:47 (ch. 4 block)
peng2026        #53  Peng et al. 2026, Landsc. Ecol. (ch. 4 block)
eslami2025      #83  Eslami et al. 2025, UDM 2025 (ch. 4 block)
tanliu2026      #80  Tan & Liu 2026, Sustain. Cities Soc. 149:107726 (ch. 4 block)
schrodi2023     #87  Schrodi et al. 2023, arXiv:2310.05691 (ch. 4 block)
mannucci2025    #51  Mannucci et al. 2025 (ch. 4 block)
nicol2026       #28  Nicol et al. 2026, SylvCiT (ch. 4 block)
santamour1990   Santamour 1990 (ch. 3 block, #139)
kendal2014      Kendal, Dobbs & Lohr 2014 (ch. 3 block, #140)
-->
