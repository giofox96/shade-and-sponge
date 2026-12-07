# Tutor feedback, 1 Dec 2026 (A. Chronis): sorted, with actions to 15 Dec

*Written 1 Dec from Giovanni's two voice messages, sent straight after the session. Raw transcripts: `/mnt/project-files/review_1dec/feedback_1dec_raw.md`. Deck shown: `/mnt/project-files/final_deck/shade_and_sponge_1dec_all.pptx`. Previous round: `notes/tutor_feedback_24nov.md`.*

Status marks: ✅ already true, 🟡 partly, ⬜ to do, ❓ decision for Giovanni.

**The message in one line.** Angelos did not look at the data: he wants the 15 Dec talk to be a **story that sells the method**, clear enough for a 12-year-old, keeping the thesis structure (problem, research question, hypotheses), with a hook, the difficulties and their fixes, a return to the research question, and a demo of at most one minute. Only the web app was shown; the five prepared questions were not asked.

## 1. Feedback, sorted

### 1a. Format and length

| # | What was said | Action |
|---|---|---|
| F1 | Talk of **7 minutes at most**. Giovanni said 7 is too short and proposed ~15; Angelos said that can work, as long as it tells a story | ⬜ Plan the deck for **15 min** (≈ 15–18 content slides + 1 min demo), with a 7-minute cut ready in case the jury slot is shorter ❓ D1 |
| F2 | Rehearse on a person outside the project and ask whether they understood | ⬜ One rehearsal with a non-expert (Giovanni's call, optional) |

### 1b. Tone: sell it, do not apologise

| # | What was said | What is true today | Action |
|---|---|---|---|
| T1 | Giovanni presents "the modest researcher's way" (results are small, etc.). Not wrong in general, but here present it as the best thing ever made: the skill is selling the product in the future | The deck leads with small margins (e.g. Porta summer shade 106.7% of today vs city practice 99.0%, `thesis/results_numbers.md` §1) | ⬜ Rewrite headlines as claims of what the method achieves; move caveats to a single "limits" slide and the Q&A |
| T2 | Inspire, do not bore; be catchy, like a TED talk or *Two Minute Papers* | Speech is a sequence of "I did X, then Y" | ⬜ New speech as a story (§2) |
| T3 | Say it was hard, there were difficulties, and the benefits **grow over time** even if they look small today | Trees grow for decades; each replacement is a 50-year decision | ⬜ One slide: "small per tree today, large per city over time" (city-wide budget sentence: two versions exist, "10 M€ ≈ up to 20,000 replacements" in `thesis/results_numbers.md` and "10 M€ ≈ 8,500 replacements ≈ +6 ha" on the deck's budget slide after the 28 Nov whole-city run; **reconcile before using**) |
| T4 | Selling must stay honest (Claude's note, not tutor feedback) | Some results do not support a bold claim: Infrared UTCI near planes is −0.12 °C vs city practice but **+0.12 °C vs today**, both under the 0.8 °C inter-model threshold (Mannucci 2025); whole-city balanced layout winter 105% > H1's 100% | ⬜ Bold wording only on claims that hold (wins vs city practice: Porta, back-test 23 of 26 groups, Mataró 6/6 streets, Florence 10/10 sites, whole-city run; the whole-city count appears as 64/67 and as 68/68 in different notes, **reconcile in `thesis/results_numbers.md` before the freeze**); state the UTCI and winter results plainly on the limits slide |

### 1c. Story structure

| # | What was said | Action |
|---|---|---|
| S1 | Keep the thesis structure: problem, research question, hypotheses | ✅ Already the backbone of the deck; keep it |
| S2 | **Hook** the audience at the start with a striking sourced fact, e.g. "trees are responsible for X% of …; by changing specific … we can increase by 20%" | ⬜ Pick one sourced opener (§2, step 1). **No number goes in without a source** |
| S3 | Explain the methodology well | ⬜ One clear method slide (flow: data → candidate spots → species palette → LP optimiser → check), drawn, not boxes |
| S4 | Tell the difficulties and the fixes: "fix 1, fix 2, fix 3" | ⬜ See §2, step 4 (Giovanni's idea: structure by scenarios) |
| S5 | Come back to the research question at the end and say **yes, and why**: the results validate the hypothesis | ⬜ Closing slide: RQ → H1, H2 → verdict with the one number that supports each |
| S6 | The hypotheses **can be revised** if the results suggest it, to make the story better | ❓ D2: revise H1 wording to what the results show |
| S7 | Make everything clear, very specific, simple enough for a 12-year-old | ⬜ Plain words on slides; one idea per slide; no m²h, no jargon on screen (already partly done after 24 Nov) |

### 1d. The tool and the demo

| # | What was said | Action |
|---|---|---|
| A1 | Fonts in the web app are too small; make the text bigger | ⬜ Tool thread: raise base font size in the app (labels, panels, legends) |
| A2 | The example area shown today gave poor results; Giovanni: normal for that test | ✅ Nothing to fix in the method |
| A3 | **Demo of 1 minute at most** | ⬜ Recorded and cut video; load a ready-made project file for a known area to skip setup |
| A4 | Angelos wrote "**validate**" | Most likely reading: show that the results are validated (Infrared UTCI, back-test, transfer cities), not only claimed ❓ D3 |
| A5 | (Giovanni) Pick for the demo an area he knows gives a positive result | ⬜ OK for a demo; on screen say it is one example, and show the overall wins next to it (whole-city count, once reconciled), so it cannot read as cherry-picking |

### 1e. Questions prepared for today, not asked

Angelos steered the session to the presentation, so none of (a)–(e) got an answer. They stay open:
(a) Infrared City as an on-demand UTCI check inside the tool (T&Cs, credits, latency); (b) Ladybug/Honeybee cross-check on 1–2 Porta streets; (c) other real project areas with a city species plan; (d) scaling to other barris; (e) H1-compliant whole-city layout.

⬜ Decide which still matter before the 6 Dec freeze; (a) and (b) can go by email or to Tue 8 Dec; (c)–(e) we can answer ourselves in the talk (e is already answered: a layout with summer 88.9%, winter 99.6% exists).

## 2. Proposed storyline for 15 min (draft, for Giovanni to cut)

1. **Hook (30 s).** One sourced fact about street trees and heat or runoff in Barcelona, plus the city's own numbers: 10,976 observed street-tree replacements 2018–2026, canopy in Porta 20.1% vs the city's 30% target. Then the promise: "every replacement is a 50-year decision; what if each one were the best possible?"
2. **Problem (1.5 min).** The city's master plan fixes *how much* of each species, not *which species where*, and quantifies neither heat nor runoff. A project that must replace a tree has no tool to choose.
3. **Research question and hypotheses (1 min).** RQ, H1 (do no harm, improve where possible), H2 (heat-best and runoff-best differ in species).
4. **The journey, scenario by scenario (Giovanni's idea, 5 min).** Each scenario was born from a data problem and its fix, so difficulties and results tell one story:
   - *Fix 1, no city rule to compare with* → S1a, the city's **announced** mix (master plan) → result.
   - *Fix 2, announced is not what happens* → S1b, the city's **observed** practice from the inventory → result.
   - *Fix 3, a real plan* → S1c, Parcs i Jardins' **per-tree plan for Porta** → result (method 101.4% vs plan 98.2%).
   - *Fix 4, "does it only work in Porta?"* → all 68 barris, then Mataró and Florence.
   - Other fixes worth one line each if time allows: synthetic LAI data replaced by LiDAR; winter shade added as a cost; needle-tree correction.
   Check: the scenario order must match the order things really happened (to verify against the notes before writing).
5. **Method (2 min).** The flow, drawn; HiGHS LP in one sentence ("it tests every combination exactly, not by trial and error").
6. **Demo (1 min).** Recorded.
7. **Validation (1.5 min).** Infrared UTCI, back-test (23/26), transfer cities.
8. **Back to the RQ (1 min).** Yes, because… ; benefits grow over time; city-wide budget sentence.
9. **Limits and future (30 s).** One slide.

## 3. Decisions for Giovanni

| # | Question | Recommendation |
|---|---|---|
| D1 | Length: 15 min or 7? | **Decided (Giovanni, 1 Dec): two versions, max 15 min and 7 min, each with a 1-min tool demo.** The thesis booklet follows the presentation structure, so the structure is agreed first |
| D2 | Revise H1? | Yes, minimally: keep "no worse than city practice and better on summer shade" (holds everywhere tested) and move "no more winter shade than today" to a stated trade-off, since the city-wide balanced layout is at 105% |
| D3 | What does "validate" mean? | Read it as "show the validation", i.e. step 7 of the storyline; ask Angelos by email in one line if unsure |
| D4 | Structure by scenarios? | Yes, it holds: each scenario really was a response to a data gap, so it gives "difficulty → fix → result" for free |

## 4. Next steps

- ⬜ Giovanni: answer D1–D4.
- ⬜ Deck thread: rebuild the speech and slide order on §2, after the 6 Dec freeze for numbers.
- ⬜ Tool thread: bigger fonts (A1); ready-made project file for the demo area (A3).
- ⬜ Find one sourced hook number (S2).

## 5. Addendum 7 Dec: Parcs i Jardins answers that touch these items

Source: Parcs i Jardins written answers of 7 Dec (summary `/mnt/project-files/parcs_jardins/answers_7dec.md`). Giovanni decides the changes in the institutions thread; this only marks which 1 Dec items they affect.

| 1 Dec item | What the 7 Dec answer changes |
|---|---|
| §2 step 4, Fix 3 (S1c) and §3 "planned, not approved" | The per-tree Excel is the city's **official reference**; NOM_SUBST is firm in principle, applied when a tree dies, while whole-stretch works may consider other options. S1c can be called the city's official replacement plan for Porta, keeping that nuance |
| §2 step 2 (problem) and the user of the tool | In street reforms a **consultancy drafts** the project and Parcs i Jardins **reviews the species**: this names the user (the designer) and the decision maker (Parcs i Jardins) |
| T3 (budget sentence) | Planting cost **185 € excl. VAT per tree** (latest contract) replaces the 500 € subsidy cap as the unit cost; the "10 M€ ≈ N replacements" sentence must be recomputed from it |
| 15% cap in the method slide | Cap is **city-level** (maybe per district later, never per barri): the tool's Porta-local cap stays a stated local reading |
| Sources on slides | Cite the Parcs i Jardins *Plec de prescripcions tècniques* for green spaces, rev. May 2024 (§5.3.6 p.108; §5.3.9 p.116, pits 1×1 m minimum, 1.5×1.5 m optimum). The 2013 diversification document is internal and unpublished: do not cite it as a public source |

**Decided (Giovanni, 7 Dec, all four points approved in the institutions thread):**
- **Budget:** 185 € per tree replaces only the **low** cost bound (tool thread reruns the cost per layout).
- **Sources:** cite the 2024 Plec; cite the 2013 document as internal and unpublished.
- **Story and user:** whole-stretch works, with the consultancy that drafts the project as the user and Parcs i Jardins reviewing species.
- **Cap:** the per-barri 15% cap is kept and stated as a limitation (the city's cap is city-level).
