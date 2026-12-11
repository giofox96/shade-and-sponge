# Shade and Sponge: the story (15 and 7 minutes)

*Draft of 6 Dec 2026, built on the agreed outline (`scaletta_15_7min`, v2). The talk text is in English. The assessment of the narrative logic is in Italian, at the end.*

*Numbers are taken from the current result files (Porta: run of 27 Nov after the needle fix). `thesis/results_numbers.md` still has the 26 Nov values for Porta (106.7% vs 99.0%) and has to be updated to 103.2% vs 97.6%.*

---

## Version 15 minutes (about 1,850 words of talk + 1 minute of demo)

### 1. Hook (0:30)
Between 2018 and 2026, Barcelona replaced almost eleven thousand street trees. Each one was a choice that will shape a street for decades: how much shade it gets, how much rain it holds. The city's experts choose the species, but the published plan gives no numbers for what each choice means in shade or rain. What if a tool could show that, tree by tree?

### 2. Problem: one tree at a time (0:45)
Three numbers on the map. Of those replacements, 1,444 were plane trees, spread over the whole city. Plane trees are 29% of the street trees, almost twice the 15% the plan allows for one species, so many of them will be replaced. And Porta, my site, has 20% canopy, where the city wants 30%. Almost half of the replacements are a single tree in its pit, following the city's list. But when a street project redoes a whole stretch, the choice is open again: which species, and where.

### 2b. Why Porta (0:30)
Why Porta? I wrote the rule before ranking. A neighbourhood qualifies only if flood hazard, summer heat and plane trees are all above the city's sixtieth percentile. Seven of seventy-two qualify, and Porta, in Nou Barris, comes first.

### 3. Problem: same trunk, different shade (0:45)
And that choice matters. Here are trees with the same trunk size, from the city's own LiDAR scan. Same trunk size, and yet their crowns are very different: some wide and dense, some narrow and light. The species decides how cool the sidewalk will be.

### 4. Who uses it (0:30)
Who makes that choice in a street project? The team that drafts it, usually a consultancy commissioned by BIMSA. Parcs i Jardins reviews every project with trees and orients the species. The tool gives both the same rules and the same numbers to compare. It does not replace the technicians.

### 4b. The gap (0:45)
Barcelona has a tree master plan, and it is a good one. It says how much of each species the city may have: no species above 15%, for pests, climate and diversity. Its public text does not say which species goes where, and gives no numbers for heat or rainwater. In a street project, some things are fixed: the street layout, the 15% cap, the sidewalk width, traffic lights and driveways. What is free is what happens to each tree: keep it, move it, replace it, or add one. Both teams have rules and experience, but no tool that puts a number on each option. Underground utilities also decide where a tree can go. Real data are confidential, so the tool uses a synthetic layer, and whoever has the utility plans can load them.

### 4c. The rules on one street (0:20)
These are the rules every new tree has to follow, from the Parcs i Jardins specification of 2024: the sidewalk width sets the tree size and the spacing, and every tree keeps clear of traffic lights and signs.

### 5. Question and hypotheses (1:00)
So my question is: when a street project must replace trees, can a method choose the species and positions, inside the city's own rules, so that the street gets cooler and holds more rain, or at least does not get worse, than what the city does today?
Two hypotheses. One: the method is never worse than the city's practice, and better on summer shade. Two: the best species for heat and the best species for rain are different ones, so the method has to trade one against the other.

### 6. The method (1:00)
The method works in four steps. First, it reads the street: every tree, every pit, every free spot, the sidewalks, the buildings, the slope, from open data and LiDAR. Second, it checks the city's rules for each spot: sidewalk width, distance from lamps, signs and crossings. Third, it scores every species in every spot: how much summer shade it gives, how much winter sun it takes, how much rain it holds. Fourth, an exact optimiser, HiGHS, picks the best combination in one solve, never breaking the 15% cap. It does not guess and it does not try at random: it finds the best answer.

### 7. The menu: 30 species (0:45)
The method chooses from 30 species, all of them already planted in Barcelona's streets, all of them allowed by the city. Here they are from the side, at one scale, next to a person: each has a measured crown, height, width and leaf density, taken from the trees the city already has.

### 8. What it measures (0:45)
It measures two things. Heat: for every hour of a hot afternoon, where the sun hits the sidewalk and how much of it each crown stops. Summer shade is a gain; winter shade is a cost, because in winter people want the sun. And rain: how much water each crown holds and where the rest flows. For rain, the rule is simple: never make it worse.

### 9. Who do we compare with? (1:00)
Now the hardest part was not the method. It was the question: better than what? Each possible answer needs its own data, and what a city makes available decides which comparison you can make.
An old guideline, like the 2004 replacement table for Nou Barris, is qualitative, and Porta mostly does not follow it.
A public announcement gives the mix the city says it will plant: scenario S1a.
An open tree inventory shows what the city really plants: scenario S1b, city practice. Any city with an open inventory allows this comparison.
And the city's own internal list, tree by tree, is the closest comparison of all: scenario S1c. In Barcelona we have it for Porta.
Every result I show you says which of these it is compared with.

### 10. Fix 1: the announced mix (0:45)
I tested the method in Porta, a neighbourhood of Nou Barris where 832 plane trees will have to be replaced. Against the announced mix, the method wins: 103% of today's summer shade, against 98%. The runoff is practically the same: six cubic metres less in a two-year storm, well inside the model's error. But an announcement is not what happens in the street.

### 11. Fix 2: what the city really does (0:45)
So I rebuilt what the city really plants. From the inventory, 1,444 plane trees replaced between 2018 and 2026, and the species that took their place. That is city practice. Against it, the method still wins: 103% of today's summer shade, against 98%. More shade in summer, and more sun in winter: 98% of today's winter shade, against 106%. And the rain stays the same.

### 12. Fix 3: the city's own plan (0:45)
For Porta, Parcs i Jardins has a plan: the species planned for every tree. Five hundred and thirteen planes change. On exactly those trees, at exactly the same diversity, the method gives 101% of today's summer shade. The city's plan gives 98%, with practically the same runoff. This list is the city's official reference today, applied when a tree dies. But when works redo a whole stretch, the city says other options may be considered. That is exactly where the method fits.

### 13. Is more shade really cooler? (0:45)
Shade is not temperature. So I checked Porta with Infrared City, which computes how hot it feels to a person. The method's street is cooler than the city's practice, and cooler than the city's own plan. Against today's adult planes, every new layout is a little warmer, the method by a tenth of a degree, because the new trees are young. The differences are small, a few tenths of a degree, and different simulation models disagree by more than that. So this confirms the direction, not the size.

### 14. Fix 4: real projects (0:30)
But Porta is one place. So I went back in time. Twenty-six real projects where the city replaced trees, and I asked: what would the method have chosen there? It wins in 23 of 26.

### 15. Av. Rio de Janeiro (0:30)
Here is one of them, Avenida Rio de Janeiro. With the same simulator, the street with the method's trees feels almost half a degree cooler to people walking there than with the city's choice.

### 16. The whole city (0:45)
Then the whole city. Every plane tree in 70 neighbourhoods, almost 40,000 trees, one 15% cap for all of Barcelona. The method keeps 90% of today's summer shade, the city's practice 82%. It wins in 65 neighbourhoods, loses 2 by less than a point, ties 1; two more can only be solved in the city-wide plan, so they have no neighbourhood comparison.

### 17. Demo (1:00)
*[Recorded demo, preloaded area: draw the project, see the species, see the gain.]*

### 18. Beyond Barcelona (0:45)
Does it only work in Barcelona? I took it to Mataró, with its own LiDAR: against Mataró's own practice, it wins on 6 of 6 streets. And to Novoli, in Florence, a different country, different rules: against Florence's own practice, it wins on 10 of 10 sites, 92% of today's summer shade against 63%.

### 19. Back to the question (0:45)
So, can a method choose better trees inside the city's rules? Yes. It beats what the city announces, what it really does, and what it plans, in Porta, in 23 of 26 real projects, in 65 of 68 neighbourhoods, and in two other cities, with practically the same runoff. Hypothesis one holds.
Hypothesis two surprised me: the best tree for heat and the best tree for rain are the same tree, a big dense crown. The real trade-off is another one: summer shade against winter sun. And that is the trade-off the method lets the designer choose.

### 20. Honest limits (0:45)
Six limits, all on the slide. The new trees are drawn at their median Barcelona crown, from LiDAR; growth is not modelled. Heat is shade on a hot day: a fast proxy, checked with Ladybug and Infrared City, not a full simulation for every layout. Interception uses one rate per unit of leaf area; species rates would not change the ranking. Runoff barely moves, below what the model resolves, so it is a do-no-harm check. The free spots are an upper bound: there is no open data on underground services, and the conditional spots need a field check. And I read the 15% cap locally, on street trees, while the city applies it city-wide.

### 21. What it buys (0:30)
Remember the almost eleven thousand trees Barcelona replaced. One replacement costs about 1,200 euros, mostly removing the old stump; the young tree itself is less than a hundred. That is roughly thirteen million euros. Chosen with the method, the same trees would give over seven more hectares of shade on summer afternoons. And it costs almost nothing extra: the works are the same, only the nursery price of the species changes, about one percent. In Porta alone, the city's own plan would gain almost two thousand square metres. Thank you.

---

## Version 7 minutes (about 780 words of talk + 1 minute of demo)

### 1. Hook (0:30)
Between 2018 and 2026, Barcelona replaced almost eleven thousand street trees, each a choice that shapes a street for decades. The published plan gives no numbers for what each choice means in shade or rain. What if a tool could show that?

### 2. Problem (0:30)
Almost half of these replacements are one tree on its own. The city's master plan says how much of each species it may have, but its public text does not say which species goes where, nor gives numbers for heat or rain.

### 3. Question (0:30)
So: can a method choose the species and positions, inside the city's own rules, so that streets get cooler and hold more rain, or at least no worse, than the city does today? My hypothesis: yes, never worse than the city's practice, and better on summer shade.

### 4. Method (0:45)
The method reads the street from open data and LiDAR, checks the city's rules for every spot, scores 30 allowed species in each spot for summer shade, winter sun and rain, and an exact optimiser picks the best combination in one solve, never breaking the city's 15% cap. Underground utilities also decide where a tree can go. Real data are confidential, so the tool uses a synthetic layer, and whoever has the utility plans can load them.

### 5. Better than what? (0:45)
The hard part was the comparison: better than what? Each answer needs its own data. A public announcement gives the mix the city says it will plant; an open inventory shows what it really plants, rebuilt from 1,444 replacements; and the city's own list, tree by tree, we have for Porta. What a city makes available decides which comparison we can make.

### 6. Porta (0:45)
In Porta, 832 plane trees to replace. The method gives 103% of today's summer shade; what the city really plants gives 98%. On the 513 trees of the city's own plan, 101% against 98%. Same rain, more winter sun.

### 7. Demo (1:00)
*[Recorded demo.]*

### 8. It works everywhere (0:45)
It wins in 23 of 26 real past projects, in 65 of 68 Barcelona neighbourhoods, on 6 of 6 streets in Mataró and on 10 of 10 sites in Florence, always against what the city really does.

### 9. Answer (0:30)
So, yes. The method chooses better trees inside the city's own rules. And one surprise: the best tree for heat is also the best for rain; the real choice is summer shade against winter sun.

### 10. Close (0:15)
Same works, same money, more shade. Thank you.

---

## Valutazione della logica narrativa

**In sintesi: la progressione regge.** L'arco problema, domanda, metodo, "contro chi?", poi quattro fix, scala, risposta è chiaro, e gli scenari funzionano davvero come "difficoltà → fix → risultato". Ho trovato cinque punti da sistemare. Per ognuno dico cosa propongo.

1. **Infrared arriva troppo tardi (slide 17).** "Più ombra vuol dire più fresco?" è il dubbio che il pubblico ha subito dopo il primo risultato di Porta. Messo dopo Mataró e Firenze sembra un'aggiunta. **Proposta:** spostarlo subito dopo S1c (slide 12). Così la storia di Porta si chiude intera (S1a, S1b, S1c, sentito davvero) prima di uscire da Porta. Il back-test con Rio, che usa la stessa misura, diventa allora la naturale continuazione.
2. **Fix 1 (S1a) e Fix 2 (S1b) danno lo stesso numero, 98%.** Contro il mix annunciato la città fa 98,3%, con la pratica 97,6%: a voce sembrano uguali e la "svolta" di Fix 2 perde forza. **Proposta:** in Fix 2 la svolta non è il numero ma il fatto che il confronto ora è con quello che la città fa davvero. Lo dico così ("the result holds against reality"), e aggiungo il dato che cambia davvero, l'inverno (106%). In alternativa unisco 10 e 11 in una slide e risparmio 45 secondi.
3. **H2 non è confermata.** Angelos ha detto che le ipotesi si possono rivedere. Nel testo l'ho usata come colpo di scena ("hypothesis two surprised me"). Funziona bene in un talk e resta onesto, ma va deciso con te: tenerla come sorpresa, oppure riformulare H2 come "il trade-off vero è estate contro inverno" (decisione D2 del feedback).
4. **Non chiudere sui limiti.** Nella scaletta i limiti erano l'ultima slide. Per un talk che "vende" è meglio chiudere sull'impatto. **Già fatto nel testo:** limiti (19) prima, poi il budget (20) come chiusura con il "thank you".
5. **La demo a metà (slide 14) spezza la serie dei fix**, ma dà una pausa e mostra lo strumento subito dopo che il pubblico ha capito cosa fa. La tengo lì. Alternativa: subito dopo il metodo (slide 8), se vuoi che si veda prima dei risultati.

**Durate.** Il 15 minuti ha circa 1.850 parole: a un ritmo tranquillo (130 al minuto) sono 14 minuti, più la demo, quindi siamo al limite. Se alle prove sfora, il primo taglio è unire 10 e 11. Il 7 minuti ha circa 780 parole, cioè 6 minuti più la demo.

**Numeri.** Uso tutti quelli attuali. Porta: 103,2% metodo, 97,6% pratica, 98,3% mix annunciato. Tutta la città: 65 di 68. Budget: 8.500 sostituzioni.
