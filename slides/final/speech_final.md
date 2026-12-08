# Shade and Sponge: the defence speech

Draft 1, 30 Nov 2026. One section per slide, in the order of the deck. The tag after `##` is the slide's key in
`scripts/make_final_new.py`: the build copies each section into that slide's speaker notes, so this file is the single
source of the notes. `§` marks a chapter divider. Sections marked *(optional)* are backup slides: skip them when time is
short and the story still holds. Numbers are the deck's own; do not add a number here that is not on
a slide or in `thesis/results_numbers.md`.

## OLD M1 · Shade and Sponge
Good afternoon. My thesis is called Shade and Sponge. It starts from a sentence a street designer in Barcelona could say: "I am redesigning this street. Which trees do I keep, move or replace, and where do I add new ones, so the street is cooler in summer and no worse when it rains, within the city's rules?" This thesis builds a computational method that answers that question, tree by tree.

## NEW N15 · Context: replacing trees one at a time
First, the problem. Barcelona replaced almost eleven thousand street trees between 2018 and 2026; each dot on the first map is one of them. Most were replaced one at a time. The city's tree master plan caps any species at fifteen percent, and the plane tree, at twenty-nine percent of street trees, is above that cap in most neighbourhoods. So planes will be replaced. But the plan says how much of each species, not which species where. And the canopy gap is real: Porta, my study area, has twenty percent canopy against a target of thirty.

## NEW N33 · Why a tree is replaced
Why is a tree replaced at all? The city's own documents give an order for replacing a plane or an elm: road safety first, then dead trees, trees that cannot recover, unifying a stretch, and street works last. A project is an occasion to replace a tree that already qualifies. The inventory agrees: of almost eleven thousand replacements since 2018, almost half stand alone, and only eight percent come in groups of ten or more. So the tool does not decide which trees go. It takes them as an input, keeps every other tree by default, and chooses what comes next.

## NEW N16 · Same trunk, different crowns
Why does the choice matter? Because at the same trunk size, the thirty species the city can plant cast very different shade. Each circle is a species' crown at the plane's trunk size; the dashed circle is today's median plane. Some crowns are much larger, some much smaller, some are evergreen. Every replacement is a choice between these, and today that choice is not measured for heat or for rain.

## §The gap
So what does research already offer?

## OLD M4 · State of the art and gap
Each piece exists, but they are rarely joined. Some models measure heat and runoff very well, but do not choose species. Other tools, like SylvCiT in Montreal, choose species, but for diversity and carbon, and their authors list heat and runoff as missing. Of the eighteen tools and studies I reviewed, seven cover both heat and runoff, one chooses species, and none chooses them tree by tree, inside a city's own rules. That is the gap this thesis fills.

## §The question
This gives the question.

## NEW N1 · Research question
When a street project in Barcelona must replace trees, can a trait-based method, inside the city's tree rules, choose the new species and positions so that summer cooling and rain interception improve, or at least do not get worse, compared with the city's practice and with today? Two hypotheses. H1: the method is no worse than the city's practice on heat or runoff, better on summer shade, and casts no more winter shade than today. H2: the heat-best and the runoff-best layouts use different species. Four sub-questions follow from it: heat, runoff, their trade-off, and how much of the canopy gap new trees can close. One boundary is declared from the start: extreme storms on saturated soil are outside what street trees can change.

## OLD M6 · What is fixed, what is free
The method works inside a real project. The project fixes the street layout. The city fixes the fifteen percent cap, and the sidewalk width fixes the tree size. What stays free are four actions per tree: keep, move, replace or add, and never remove without replacing. The tool advises; the designer decides.

## NEW N12 · Who decides, who uses it, who benefits
And who decides in a real Barcelona project? The Ajuntament pays and approves, the District promotes the works, and BIMSA runs the investment and commissions the design. A consultancy drafts the project, with architects, agronomists and biologists, and works with the utilities' service plans. Parcs i Jardins' technicians review every project with trees and orient the species choice: ninety-three green technicians. So the agronomists are already there, and the tool does not replace them. It gives them and the designer the same rules and the same numbers to compare. The neighbours comment in the public exhibition, and they get the shade.

## §The method
Now the method.

## OLD M7 · Method overview
The method has four steps. Heat and floods decide which data I need, from LiDAR to storms and sidewalks. Every tree and every free spot is screened. The designer sets an action for each tree, and an exact optimiser picks the species within the city's rules. Finally, I compare the result with today's trees and with the city's practice.

## NEW N17 · Why Porta
The study area is Porta, in Nou Barris. I wrote the selection rule before ranking: a neighbourhood qualifies only if flood hazard, surface heat and plane trees are all above the city's sixtieth percentile. Seven of seventy-two neighbourhoods qualify, and Porta ranks first.

## NEW N18 · Porta in numbers
Porta has eighty-four hectares, 2,825 street trees, and 832 of them are planes. Its canopy is twenty percent, and street trees hold less than half of it. So street trees alone cannot bring Porta to thirty percent. What is left to a street project is the choice of species and of new spots.

## OLD M8 · The screening
The screening fills one row for every tree and every free spot. It says what stands there, from the species to its leaf density, and where it stands, from the sidewalk width to whether the rain on it flows to a flood spot. Each row then scores all thirty species, and the optimiser picks one species per row.

## OLD B4 · How HiGHS picks the species *(optional)*
This is how the optimiser works, on five positions. Each position can take any species that fits its sidewalk. Each choice has a score for summer shade, winter shade and runoff. HiGHS, an exact linear-programming solver, finds the combination with the best total score while no species goes above the cap. It is exact, not a heuristic: the same inputs always give the same best layout.

## NEW N19 · The 30 species
These are the thirty species left after the screening, seen from above at one scale. Each crown is the species' median crown in Barcelona, measured from LiDAR. Colours show leaf habit and size: deciduous in ochre, evergreen in green.

## NEW N23 · The 30 species, side view
The same thirty species from the side, at one scale, next to a person: height, crown width and the height of the crown base, all from LiDAR.

## OLD M9 · City rules
The rules come from the city's street-tree guide. No tree on sidewalks under two and a half metres. Above that, the width decides between small, medium or large trees, and the spacing between them. With the fifteen percent cap, these are rules the optimiser never breaks.

## NEW N20 · Where new trees go
New trees need spots. In Porta I found 267 candidate spots. 153 are free, 103 are conditional, and 11 are blocked.

## NEW N24 · What stands in the way
The conditional spots have something in the way. Above ground, signs, lamps, crossings and bollards, which come from the city's open data and which a project can move. Each object has a minimum distance from a new tree: three metres from a traffic light or a sign, as the city's 2011 street-tree guide says, and for crossings, driveways and bus stops, where no written rule exists, distances I assumed and mark as such. Below ground, water, gas and power lines, for which there is no open data, so these spots need a field check before planting.

## NEW N2 · Heat module
The first module is heat. For each hour of a hot day, it asks where the sun hits the street where people walk, and how much of it each crown stops, using the crown's size and leaf density. Summer shade counts as a benefit. Winter shade counts as a cost, because evergreen crowns that shade in summer also take the winter sun. This is a fast proxy, so the optimiser can test thousands of options; I checked it against felt temperature with Ladybug and with Infrared City.

## NEW N26 · Runoff module
The second module is runoff. The city's two-year design storm falls on a one-metre grid. Crowns hold some water, the soil takes some, and the rest flows downhill towards the flood spots.

## NEW N25 · Where the water goes
This is where the water goes in Porta: the flow paths from the terrain, and the city's flood hotspots.

## OLD M11 · A crown is a bucket
A crown works like a bucket. One millimetre of rain on one square metre is one litre. In a two-year storm, about a thousand litres fall on a typical crown here, and the leaves hold about a hundred and twenty-five. So where rain heads to a flood hotspot, the method puts the species that hold the most water.

## OLD M12 · The tree on the hill
But position decides whether that water matters. On this terrain, rain on three positions in four never reaches a hotspot, so there the litres held change nothing. Only a tree uphill of a hotspot keeps water out of it. Placed by the method, trees hold 5.6 times more hotspot water than at random, but that is still only half a percent of the hotspot water. So runoff becomes a check: the method must not make it worse.

## OLD B1 · In the tool: priorities and trade-offs *(optional)*
In the tool, the designer sets the priorities on this triangle: summer shade, winter sun and runoff. Any point re-runs the optimiser in the browser, and every layout becomes a dot on the trade-off chart. The balanced layout I report weighs summer shade by one half, winter sun and runoff by one quarter each. I will show it live.

## NEW N3 · Scenarios
To judge the method, every scenario uses the same streets and the same tree positions; only the species change. S0 is today. Then three versions of the city's choice: S1a, the mix the city announced for 2026; S1b, what the city really planted where it removed a tree between 2018 and 2026; and S1c, the species the city has planned for each Porta tree. And the method.

## NEW N21 · City practice, not a rule
The main reference, city practice, is not a rule but what the city really planted. In twenty-six real replacements, one new tree in five is larger than its sidewalk allows. I apply the same rules to both, and switching a rule off shows what that rule costs.

## §Results
Now the results.

## NEW N4 · Result: Porta
In Porta, replacing the 832 planes, the city's practice keeps 98% of today's summer shade. The method gives 103%. In winter, the method casts 98% of today's shade, against 106% for practice, so more winter sun. Runoff is the same. In Porta, H1 holds on the shade proxy.

## NEW N5 · The city's own plan
The city also has its own per-tree plan for 513 Porta planes. At the same diversity as that plan, the method gives 101% of today's summer shade against the plan's 98%, with more winter sun and the same runoff. This list is the city's official reference today, applied when a tree dies; when works redo a whole stretch, the city says other options may be considered. That is where the method fits.

## NEW N29 · Felt temperature: Porta
Is more shade really a cooler street? Infrared City computed felt temperature, UTCI, over all of Porta, from noon to five on a hot July day. Near the planes, today is 28.3 degrees, the city's practice 28.6, and the method 28.5. So the method is 0.12 degrees cooler than practice, and 0.24 degrees cooler than the city's own plan where the plan changes the trees. These differences are smaller than the 0.8-degree gap between two simulation models, so they confirm the direction of the shade result, not its size. And on felt temperature, every replacement is still slightly warmer than today, the method included.

## NEW N32 · Felt temperature: how sure are the degrees?
The map shows where the method is cooler than the city's practice, in blue: along the streets, by up to one degree or more in places. On average near the planes it is 0.12 degrees, and 0.24 degrees against the city's own plan where the plan changes the trees. Every one of these differences is below the 0.8-degree gap between two UTCI models, Ladybug and ENVI-met. So felt temperature confirms the direction of the shade result, but it cannot prove its size.

## NEW N6 · Back-test: what the city really did
Then the strongest test: reality. I went back to twenty-six places where the city really replaced a group of trees between 2018 and 2026. Same positions, same trunk sizes. The method gives more summer shade in twenty-three of them, 1.7 times the shade per tree at the median, and never more runoff at the flood spots.

## OLD B8 · Case study: Av. Rio de Janeiro *(optional)*
One of them, in Porta: Avinguda Rio de Janeiro. Twenty-two poplars were removed between 2022 and 2024 and replanted in 2025. Per tree, the city's new trees hold 54 litres of rain in a two-year storm; the method's would hold 219, more than the poplars removed. Runoff to the flood spots stays the same.

## NEW N35 · Felt temperature: Av. Rio de Janeiro
Is the extra shade a cooler street? Infrared City computed felt temperature at the hottest hours of a July day. Blue is where the method is cooler than the city's choice: near the 22 positions, 0.45 degrees cooler. That is below the gap between two simulation models, so it confirms the direction, not the size.

## NEW N34 · C. Piquer on the map
The same street on the map. On the left, the eleven trees removed, mostly Robinia. In the middle, the city's choice: ten Pyrus and one Jacaranda, 12 square-metre-hours of summer shade per tree against 28 before. On the right, the method on the same positions and within the same rules: five Pyrus, four Citrus, one Melia and one Gleditsia, 19 per tree.

## NEW N36 · Felt temperature: C. Piquer
On Carrer Piquer the method is 0.13 degrees cooler than the city's choice. Both new plantings are still warmer than the trees removed, because their crowns are young and small. Again below the gap between two models: direction, not size.

## NEW N31 · Before and after: C. Piquer
This is what a replacement looks like on the street. Carrer de Piquer, in Poble-sec, rebuilt in 2022. Before, mature trees with crowns up to the first-floor balconies. After, one row of young pears, a small species, as the guide allows on this sidewalk. On the same eleven positions, the city's new trees give 44% of the removed trees' summer shade; the method's choice gives 67%.

## NEW N7 · How we count diversity
One objection is diversity: does the method just plant one good species everywhere? To count diversity I use the effective number of species: how many equally common species a mix is worth. Ten species in equal shares are worth ten. Ten species with one at ninety percent are worth fewer than two. The city's announced mix is worth 9.4; what it really planted, 15.6.

## NEW N8 · Diversity costs almost nothing
And diversity is cheap. Matching the city's announced diversity costs a fifth of a point of summer shade. At the diversity of the city's practice, the top species falls from 45 to 21 percent of the replacements. Even at twenty effective species, the method still beats the city's practice.

## NEW N27 · Co-benefits: reported, not optimised
The tool also reports co-benefits, without optimising them. Once the new trees have grown, the method stores 56% of today's carbon against 45% for city practice. Pollen falls with any replacement, because planes are highly allergenic, but the ranking between method and practice depends on how unscored species are counted, so I do not claim it. And survival, from the city's own records: of the species chosen in the twenty-six back-test groups, 87% of the method's would be expected to still stand, against 84% for the city's. So the method does not buy shade with fragile trees.

## NEW N30 · The whole city
Does it hold beyond Porta? I replaced every plane in sixty-seven neighbourhoods, with one fifteen percent cap for the whole city, and the balanced layout as in Porta. The method keeps 90% of today's summer shade, against 81% for the city's practice and 83% for its announced mix, and wins in sixty-four of sixty-seven neighbourhoods. It uses fewer effective species, 5.1 against 6.3. And here it casts 5% more winter shade than today, so at city scale the balanced layout does not meet the winter part of H1. A layout with more weight on winter sun meets that winter part: about 89% summer shade, with winter shade at today's level. Same replacements as the city, so the same cost.

## OLD B5 · Why Mataró
Does it travel to another city, with other data and another practice? Mataró has a full tree inventory, the same ICGC LiDAR as Porta, its own design storm, a pluvial flood risk, and planes too, but different planting choices.

## NEW N9 · Transfer: Mataró
On six plane streets in Mataró, replacing every plane, the method gives 127% of today's planes' summer shade, against 106% for Barcelona's practice, at the median of the six streets. It wins all six streets, by 17 to 35 points. Mataró's own recent plantings would give 90%. Runoff is never worse.

## NEW N28 · Transfer: Florence
And Florence, in another country, with its own LiDAR and its own inventory. In Firenze Nova, on ten sites with 133 planes, the method at the city's announced diversity gives 92% of today's planes' summer shade, against 74% for Barcelona's practice and 63% for Florence's own recent plantings. It wins all ten sites. Runoff rises by 0.14 percent for every option, the method included.

## §In practice
What would this mean in practice?

## NEW N10 · Cost of each action
Each action has a price. Keeping a tree costs about 44 euros, adding one about 260, replacing one between 185 and 1,070, and moving a young tree 700 to about 3,000. The method replaces the same trees as the city, so the works and the cost are the same: the gain comes from the choice of species.

## NEW N11 · What a budget buys
Real street projects the city approved cost between half a million and two million euros. If the 513 planes the city plans to change in Porta followed the method, about 1,950 square metres more ground would be shaded on summer afternoons, for the same money. With ten million euros, about 8,500 replacements, and, at the whole city's gain per tree, about six hectares more shade than the city's practice, at no extra cost.

## §Conclusions
To conclude.

## NEW N13 · What the results say
In Porta, with the same spots and the same works, two thirds of the gain come from the wider palette and a quarter from choosing species tree by tree. At the city's own diversity, the method still gains. It holds in twenty-three of twenty-six real replacements, in Mataró and in Florence. Runoff does not move at street scale, so it stays a do-no-harm check. So: H1 is supported on the shade proxy, in Porta. H2 is not supported as stated: heat and runoff both follow the crown's size and density, so they want the same species. The real trade-off the method finds is between summer shade and winter sun. The contribution is a method that chooses street-tree species and positions, tree by tree, for shade and runoff together, inside a real city's rules, and tests its choices against what the city actually planted.

## NEW N14 · Limits and assumptions
These are its limits. New trees are modelled at today's size, without growth. Heat is shade on a hot day, a fast proxy checked with Ladybug and Infrared City, not a full simulation for every layout. One interception rate for all species. Runoff differences are below what the model resolves. Free spots are an upper bound, without the utility plans. And the fifteen percent cap counts street trees only.

## NEW N22 · Next steps, further out
Further out, the same core can grow: from replaced trees to every tree in the city, with tree pits, soil type and evapotranspiration as new layers, each one a new input or a new objective for the optimiser.

## OLD M15 · Next
The two next steps are concrete: felt temperature inside the tool, so each project can check that more shade means a cooler street; and the utility plans, to know which spots are really free. Thank you.
