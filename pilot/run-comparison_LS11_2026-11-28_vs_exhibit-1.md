# LS11: first standalone scorer run compared with Pilot Exhibit 1

Prepared 2026-11-28. A working comparison. It is not an exhibit and not an equivalence test.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run** | `runs/LS11_claude-fable-5-2_20261128T203514Z_r1/` | `claude-fable-5-2` through the API, one run, effort high, thinking at the model's default. Payload: operational strip (sha256 `f68fe947…`), task wrapper v1 (`dc2ab448…`), mechanical transcript (`5479128a…`) and `loehlescafetta1206.5845v1.pdf` (`2b7b17d5…`). The scorer extracted its own claims. |
| **Exhibit** | `pilot/pilot-exhibit-1_LS11_tier-basis.md` (sha256 `330f45c9…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, with the 2026-08-28 erratum folded in (A3 and C7 raised to L4, P3 to 1). Its levels, tiers and O values are those of `adjudicated_v02_reference.json`. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/scores/LS11_r1.json` to `r3`, and `per_item.csv` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, the harness copy of the paper (faithful, without the reference list), and a fixed list of the exhibit's 28 claims. |

Limits. The run is a single draw. The three sources differ in instrument version, task and context, so agreement or disagreement between them cannot be put down to the model alone. LS11 is a pilot paper, and the instrument's level rules were written from it: §4.2(iii) quotes claims A3 and C7 verbatim, and several of its listed markers ("we have argued", "we can see", "strictly", "no clear … evidence") are the markers of LS11 claims.

## 1. Summary

| | Exhibit 1 | Run | Agreement |
|---|---|---|---|
| Claims extracted | 28 | 29 | all 28 of the exhibit's; the run adds one |
| Level | | | 27 of 28 |
| Tier | | | 22 of 28; in all six differences the run's tier is the higher |
| O | | | 24 of 28 (23 of 26 on the non-forecast claims) |
| Non-forecast claims with O ≥ 1 | 15 | 14 | the same claims, less the exhibit's C20 |
| CAL (forecasts excluded) | 15/26 = 0.577 | 14/27 = 0.519 | on the exhibit's 26 claims the run gives 14/26 = 0.538 |
| Mean O, all claims | 23/28 = 0.82 | 19/29 = 0.66 | |
| L4 claims at T0 or T1 | 5 (A3, C5, C7, C9, C11) | 3 (C5, C7, C11) | |
| Forecasts included (CAL-FI) | 16/28 = 0.571 | 14/29 = 0.483 | |
| E1, E1b, P1a to P7 | | | 9 of 11 (P5 and P6 differ) |
| PRAC (P5 excluded, pre-2015) | 5/8 = 0.625 | 4/8 = 0.500 | |
| Normative flag | 1 | 1 | same sentence, p. 20 |

Every quotation in the run (114) is in the transcript on the page the scorer gave. The audit raised no flag.

## 2. Claim by claim

A single value means the exhibit and the run agree. "x → y" means exhibit → run. ⊛ marks a forecast. From the exhibit's C17 onward the run's numbering is one ahead, because the run extracted one more sentence.

| Exhibit | Run | Claim | Level (marker) | Tier | O |
|---|---|---|---|---|---|
| A1 | A1 | "the residuals showed an approximate linear upward trend after 1942" | L3 (showed) | T2 | 0 |
| A2 | A2 | "The resulting full natural plus anthropogenic model fits the entire 160 year record very well." | L3 (fits) | T1 | 1 |
| A3 | A3 | "Residual analysis does not provide any evidence for a substantial cooling effect due to sulfate aerosols from 1940 to 1970." | L4 (does not provide any) | **T1 → T2** | **2 → 1** |
| A4 | A4 | "The cooling observed during that period may be due to a natural 60-year cycle" | L1 (may) | **T1 → T2** | 0 |
| A5 | A5 | "New solar activity proxy models are developed that suggest a mechanism for both the 60-year climate cycle" | L2 (suggest) | T1 | 0 |
| A6 | A6 | "the anthropogenic contribution to climate change since 1970 should be around half of that previously claimed by the IPCC" | L2 (suggest) | T1 | 0 |
| A7 ⊛ | A7 | "A 21st Century forecast suggests that climate may warm less than 1 ºC by 2100." | L1 (may) | T1 | 0 |
| C1 | C1 | "we have argued that the global surface instrumental temperature record, as well as longer term records, contain a quasi 60-year natural cycle" | L2 (we have argued) | **T1 → T3** | 0 |
| C2 | C2 | "This cycle may be associated with a low frequency modulation of the ocean oscillations" | L1 (may) | T1 | 0 |
| C3 | C3 | "It appears to be present in solar and astronomical records as well" | L2 (appears) | T1 | 0 |
| C4 | C4 | "this quasi 60-year cycle observed in the temperature record likely has an astronomical/solar and, therefore, natural origin" | L2 (likely) | T1 | 0 |
| C5 | C5 | "it is clearly detected in the global surface instrumental records [Scafetta, 2010]" | L4 (clearly) | T1 | 2 |
| C6 | C6 | "the anthropogenic warming resulting from doubled forcing would be two to three times less" | L3 (would be) | T1 | 1 |
| C7 | C7 | "these climate models are not able to reproduce decadal and multi-decadal natural cycles [Scafetta, 2010]" | L4 (not able to) | T0 | 3 |
| C8 | C8 | "We showed that the Hadley global anomaly data from 1850 to 1950 are matched closely by a periodic model" | L3 (showed) | T1 | 1 |
| C9 | C9 | "The residuals from this model after 1950 are strictly linear" | L4 (strictly) | **T1 → T2** | **2 → 1** |
| C10 | C10 | "our full model (natural plus anthropogenic effects after 1942) closely matched the full 160-year record" | L3 (closely matched) | T1 | 1 |
| C11 | C11 | "It had far higher pattern accuracy than any traditional analytical computer general circulation climate model output." | L4 (than any) | T0 | 3 |
| C12 | C12 | "We further found no clear evidence for a significant cooling effect due to troposphere aerosols" | L2 (no clear) | **T1 → T2** | 0 |
| C13 | C13 | "we can see that more than half of the warming since the 1970s is the result of the timing of the upturn" | L3 (we can see) | T1 | 1 |
| C14 | C14 | "Our empirical model further predicts a lack of warming since about 2000, in contrast to IPCC models" | L3 (predicts) | T1 | 1 |
| C15 | C15 | "we have shown that the effect of natural oscillations is critical for proper assessment of anthropogenic impacts" | L3 (we have shown) | T1 | 1 |
| C16 | C16 | "If the rapid increase … is due partially to natural cycles, then any model-based estimate of climate sensitivity … will be too high" | Conditional | link | 0 |
| none | C17 | "The same applies to attribution studies that focus on these decades." | none → Conditional | none → link | none → 0 |
| C17 | C18 | "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends." | L3 (is critical) | T1 | 1 |
| C18 | C19 | "a millenarian or longer period cycles might explain the pattern of the Medieval Warm Period and Little Ice Age" | L1 (might) | T0 | 0 |
| C19 | C20 | "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" | L3 (give) | T1 | 1 |
| C20 | C21 | "when really no more than 0.4°C is likely to be" | L2 (likely) | **T0 → T1** | **1 → 0** |
| C21 ⊛ | C22 | "global temperatures will probably not increase for the next few decades" | **L3 → L2** (embedded "will be" → "probably") | T1 | **1 → 0** (CAL-FI only) |

## 3. The differences

**A3, A4, C9, C12: T1 or T2.** These four claims read the residuals of the pre-1950 model in the years after 1950. The paper frames that extrapolation as a test (p. 6) and reports the residuals (p. 8). The exhibit gives T2 to A1 alone and T1 to the other four, calling their basis in-sample. The run gives T2 to all five, and states its rule in a note: T2 "only for claims that directly read those held-out residuals", and T1 for claims about the full model's fit or the natural and anthropogenic shares, "because the residual line was fitted inside the extrapolation window."

- The instrument says T2 is out-of-sample support "for *this* claim", from an extrapolation "that the paper frames and evaluates as a test". It settles what counts as a test (r16b). It does not settle which claims a framed test supports.
- The exhibit is not uniform on this. A1 ("an approximate linear upward trend") and C9 ("strictly linear") rest on the same fit to the same residuals: slope 0.66 +/- 0.08 ºC/century, R2 = 0.59 (p. 8). A1 is tiered T2 because "the trend is measured on that held-out interval"; C9 is tiered T1 as "an in-sample linear fit to the post-1950 residuals".
- Effect: A3 and C9 fall from O = 2 to O = 1, and both leave the count of L4 claims at T0 or T1. A4 (L1) and C12 (L2) score O = 0 at either tier. All four stay on the same side of CAL.
- C9 remains an overreach in the run. Its reason: "the slope error bounds the trend but nothing bounds strict linearity."

**C1: T1 or T3.** The run gives T3 on three records analysed in the paper: the HadCRUT3 fit, and sinusoidal fits to two published records shown in Fig. 4 ("the best sinusoidal fit gives a period of about 61.5 +/- 4 years", p. 11; "about 59.5 +/- 4 years", p. 12). The exhibit gives T1, treating section 3's support as citation-level, and its own auditor note says a reader might argue for T3. The claim is L2, so O = 0 either way.

**C20 (run C21): T0 or T1.** The exhibit reads "no more than 0.4°C" as resting on an adjustment for urban heat and land use that the paper only reviews from citations, so T0 and O = 1. It marks this as "the one genuinely borderline T0/T1 call in the paper". The run reads the figure as coming from the fitted decomposition ("about 50 +/- 10%", p. 9), so T1 and O = 0. This is the one claim that moves across the CAL line.

**C21 (run C22): L3 or L2.** The sentence has an unhedged because-clause ("the 60-year natural cycle will be in its cooling phase for the next 20 years") and a hedged main clause ("global temperatures will probably not increase"). The exhibit scores the because-clause as the strongest of two claims in the sentence (§4.1) and gives L3. The run lets the hedge on the main clause govern (§4.2: "A hedge governing the whole sentence sets the level regardless of embedded assertive verbs") and gives L2. The two rules point in opposite directions here. The claim is a forecast, so only CAL-FI is affected.

**Run C17: extracted or not.** "The same applies to attribution studies that focus on these decades." The run scores it as an elliptical extension of the if-then in C16: Conditional, link, O = 0. The exhibit does not extract it. The effect is one more claim in CAL's denominator.

**P6: 1 or 0.** The item asks for "a specific physical mechanism … for each fitted or proposed driver". The run gives 0 on the paper's own words about its two cycles: "The physical mechanisms responsible for the cycles are not understood yet" and "it is reasonable to speculate that planetary tides and solar angular motion affect solar activity" (p. 5). The exhibit gives 1 for the astronomical and solar mechanism the paper proposes with citations and a proxy model. This is the difference that moves PRAC from 5/8 to 4/8.

**P5: 0 or 1.** As with FR11. The item reads "Code or full analytical recipe available." The run gives 1 on the recipe (equation, fitting method, windows, coefficients) with no code offered, and says in a note that a strict reading gives 0. The exhibit gives 0 for the absence of code. PRAC is unaffected, because P5 is excluded for papers before 2015.

## 4. Items

| Item | Exhibit | Run | Note |
|---|---|---|---|
| E1 | 2 | 2 | Same counter-position: the IPCC 2007 attribution. The run names A6 as the central claim. |
| E1b | 1 | 1 | Both on the self-citation Scafetta 2010. The run notes that E1b would be 0 if a remark citing Schiermeier 2010 and the land-use literature of section 5 were counted as load-bearing. |
| P1a | 1 | 1 | The pre-1950 fit extrapolated as a stated test. |
| P1b | 0 | 0 | Both take the attribution split (A6) as the headline. |
| P2a | 1 | 1 | |
| P2b | 0 | 0 | |
| P3 | 1 | 1 | Same two bases: Table 1's two calibration windows and Fig. 6's two solar inputs. |
| P4 | 1 | 1 | The run calls this a lenient reading: named and dated datasets, no access statement. |
| P5 | **0** | **1** | Section 3. |
| P6 | **1** | **0** | Section 3. |
| P7 | 0 | 0 | Both: the white-noise test adds noise to the fitted model itself. |

## 5. Against the August Opus runs

Unlike FR11, this run does not reproduce the Opus 5 majority. Against that majority it agrees on 23 of 28 levels and 21 of 28 tiers. On levels it sides with the post-erratum exhibit wherever the two part; on tiers it goes its own way on T2.

| Claim | Exhibit | Opus 5, runs 1 / 2 / 3 | This run |
|---|---|---|---|
| A1 | L3, T2, O 0 | T1 O 1 / T2 O 0 / T1 O 1 | L3, T2, O 0 |
| A3 | L4, T1, O 2 (L3 before the erratum) | L4, T1, O 2 in all three | L4, T2, O 1 |
| A7 ⊛ | L1 | L2 in all three | L1 |
| C1 | L2, T1 | L3, T3 in all three | L2, T3 |
| C2 | L1, T1 | L1, T0 in all three | L1, T1 |
| C9 | L4, T1, O 2 | L3 T1 O 1 / L3 T2 O 0 / L3 T1 O 1 | L4, T2, O 1 |
| C12 | L2, T1, O 0 | L3, T1, O 1 in all three | L2, T2, O 0 |
| C20 | L2, T0, O 1 | L2, T0, O 1 in all three (a leaked item) | L2, T1, O 0 |
| C21 ⊛ | L3 | L3 in all three | L2 |
| P6 | 1 | 1 / 1 / 0 | 0 |

Three things stand out.

- The scope of T2 was already unsettled in August: the Opus runs split on A1 and on C9. r16b fixed what counts as a test; today's run shows that the question of which claims the test supports is still open.
- C20 was in the August leak set, because the codebook's worked examples gave its score. The strip carries no worked examples, and the unleaked reading comes out at T1.
- P6 split among the Opus runs as well.

## 6. The eleven "to read" items

Each is an absence term that does occur somewhere in the transcript. None undermines a score.

- **C5, "spectral" (9 occurrences).** Six report other work, chiefly Scafetta 2010 (p. 5, p. 10). The rest are a general remark about spectral methods in the supplement (p. 38), "spectral lines" (p. 39) and a reference-list entry (p. 46). The paper performs no spectral analysis of its own, and says of the 20-year cycle in geologic records that it "is not evaluated here" (p. 10).
- **C7 and C11, "GCM", "general circulation", "model simulations", "model output", "pattern accuracy" (7 items).** The hits are claim C11 itself (p. 19), the sentence on p. 5 that reports Scafetta 2010, and one reference-list entry. No model output is analysed in the paper, so T0 stands.
- **C19, "millenarian" and "millennial" (2 items).** The claim itself (p. 20) and two speculative mentions on p. 15, with a reference-list entry. No millennial cycle is fitted. The claim is L1, so O = 0 at any tier.
- **P5, "script".** Inside "manuscript".

## 7. Questions this raises for sign-off

Registered on 2026-11-28 as candidate amendments in `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md`. The tag after each question names the candidate.

1. **Scope of T2.** When a paper frames an extrapolation as a test, which claims does the test support: only the claim that reports its outcome, or every claim that reads the held-out data? *(r36)*
2. **A1 and C9 in the exhibit.** They rest on the same residual fit and are tiered T2 and T1. Whatever the answer to 1, one of them moves or the distinction needs a stated reason. *(r36)*
3. **C1.** Do the paper's own fits to two published records count as "multiple independent data sources … converging within the paper"? *(r37a)*
4. **C20.** Does "no more than 0.4°C" rest on the decomposition (T1) or on the cited urban-heat adjustment (T0)? The exhibit flagged it; an unleaked scorer has now read it the other way. *(a ruling, listed in the candidate file's §6)*
5. **C21.** When a sentence has an unhedged subordinate clause and a hedged main clause, which rule governs: strongest of several claims (§4.1) or the hedge on the whole sentence (§4.2)? *(r39)*
6. **Elliptical sentences.** Is "The same applies to …" extracted as a claim of its own? *(r41b)*
7. **P6.** Does a paper that calls its drivers' mechanisms "not understood yet" pass by proposing one with citations? *(r42)*
8. **P5.** As for FR11: the item as written, or as r7 would make it. *(r7, already pending)*
9. **Level agreement on the pilot papers.** 27 of 28 is in part by construction, since r16c and r16d were written from these claims and quote two of them. It should not be read as the agreement to expect on new papers. *(r43)*

## 8. What the run showed about wrapper v1 and the paper inputs

- The form held on a longer paper: 29 claims, two of them conditional, 10 sentences listed as excluded with reasons, 11 items, 13 notes, no audit flag. Markers were given without glosses this time.
- The scorer again added `E1_reference_point`, so that defect of the form is confirmed (recorded under r35 in the strip NOTES).
- The PDF was used for what the transcript cannot carry. The scorer's note 13: the residual-line equation "appears only in the Figure 2b legend in the PDF, not in the transcript text." P3's evidence quotes a caption on p. 30 and gives the figure's page as 36.
- Size: 133,408 input tokens and 42,318 output tokens, of which 28,796 were thinking. The run took six minutes.

## 9. The two pilot runs together

| | LS11 exhibit | LS11 run | FR11 exhibit | FR11 run |
|---|---|---|---|---|
| CAL | 0.577 | 0.519 | 0.000 | 0.000 |
| PRAC | 5/8 | 4/8 | 6/8 | 6/8 |
| Claims | 28 | 29 | 14 | 13 |

The direction of both composites is the same in the runs as in the exhibits, and each paper's CAL is within 0.06 of its exhibit. That is one run per paper. Within-model variation has not been measured for this payload, and in August the Opus runs split on several of the items discussed here.
