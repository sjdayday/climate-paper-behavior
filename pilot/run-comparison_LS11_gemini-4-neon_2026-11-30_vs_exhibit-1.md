# LS11: the gemini-4-neon run compared with Pilot Exhibit 1 and the Claude, astra and grok runs

Prepared 2026-11-30 (UTC; the evening of 29 November, Pacific time). A working comparison. It is not an exhibit and not an equivalence test. Run folders are stamped in UTC.

This is the first comparison with six sources for one paper, and its tables are laid out for that: a cell that is not unanimous groups the sources by the value they give (section 2). Section 6 sets the run beside an earlier run of the same scorer on the same input, which was cut off after 26 claims. It is the first pair of runs on record that share a model, its settings and the whole input.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run N** | `runs/LS11_gemini-4-neon_20261130T021303Z_r1/` | `gemini-4-neon` through `generateContent` in Google's Gemini API, one run, thinking level high, cap 131,072 tokens, the PDF in the message. The reply took two requests: the first was all thinking and the second gave the whole reply (section 14). |
| **Run N0** | `runs/LS11_gemini-4-neon_20261130T012126Z_r1/` | The same model, level, prompt text and PDF, about 50 minutes earlier, with a cap of 65,536. It was cut off at the cap with 26 claims complete and the 27th begun. It has no items, no `scores.json` and no audit. Section 6 is about it, and the other sections name it where it bears on a point. |
| **Run C** | `runs/LS11_claude-fable-5-2_20261128T203514Z_r1/` | `claude-fable-5-2` through Anthropic's API, one run, effort high, the PDF in the message. Set against the exhibit in `run-comparison_LS11_2026-11-28_vs_exhibit-1.md`. |
| **Run G** | `runs/LS11_gpt-6.2-astra_20261129T005939Z_r1/` | `gpt-6.2-astra` through OpenAI's Responses API, one run, effort max, the PDF in the message. Set against the exhibit and run C in `run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md`. |
| **Run X** | `runs/LS11_grok-4.7_20261129T055605Z_r1/` | `grok-4.7` through xAI's Responses API, one run, effort xhigh, text-only: no PDF. |
| **Run XF** | `runs/LS11_grok-4.7_20261129T061307Z_r1/` | The same model, settings and prompt text, with the PDF sent through xAI's Files route. xAI puts pages of it into the scorer's context in its own reading of them and adds a search tool. Both grok runs are set against the other sources in `run-comparison_LS11_grok-4.7_2026-11-29_vs_exhibit-1.md`. |
| **Exhibit** | `pilot/pilot-exhibit-1_LS11_tier-basis.md` (sha256 `330f45c9…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, with the 2026-08-28 erratum folded in. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/per_item.csv` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, and a fixed list of the exhibit's 28 claims. |

The prompt text is the same bytes in all six runs (sha256 `a9266034…`): operational strip (`f68fe947…`), task wrapper v1 (`dc2ab448…`) and mechanical transcript (`5479128a…`). The PDF (`2b7b17d5…`) was in the message for runs N, N0, C and G, absent for run X, and for run XF put into the context by xAI.

Limits. Each run is a single draw. The settings are not matched: "high", "max" and "xhigh" are each provider's own scale, and nothing here measures whether they ask for the same amount of reasoning. Run N thought for 66,121 tokens, against 28,796 for run C, 23,924 for run G and 79,355 and 83,042 for the grok runs. LS11 is a pilot paper, its exhibit is in a public repository, and the instrument's level rules were written from it: §4.2(iii) quotes claims A3 and C7 verbatim.

How the folders were read. Run N's reply was read by the audit as it stands (`1302918b…`). For this comparison the audit was run again, and its report came out identical to the `audit.md` in the folder. Run N0 has no audit, because its reply breaks off inside the 27th claim and is not valid JSON. Its 26 complete claims were copied into a closed object outside the repo and the audit was run on that: all 81 of their quotations are on the page given. Nothing in either folder was changed. Every count in this document was computed by a script from the `scores.json` files, the 26 claims of run N0 and the exhibit's table. The same script reproduces the counts that the grok comparison reports for the five earlier sources. The script is not in the repo.

## 1. Summary

| | Exhibit 1 | Run C (Claude) | Run G (astra) | Run X (grok, text-only) | Run XF (grok, file) | Run N (Gemini) |
|---|---|---|---|---|---|---|
| Claims extracted | 28 | 29 | 31 | 26 | 27 | **29** |
| Of the exhibit's 28 | | 28 | 28 | 24 | 25 | **28** |
| Levels that match the exhibit | | 27 of 28 | 27 of 28 | 21 of 24 | 22 of 25 | **25 of 28** |
| Tiers that match the exhibit | | 22 of 28 | 21 of 28 | 13 of 24 | 17 of 25 | **11 of 28** |
| O values that match the exhibit | | 24 of 28 | 24 of 28 | 16 of 24 | 18 of 25 | **19 of 28** |
| Claims at T2; at T3 | 1; 0 | 5; 1 | 5; 2 | 10; 2 | 6; 2 | **11; 6** |
| Non-forecast claims with O ≥ 1 | 15 | 14 | 14 | 10 | 13 | **10** |
| CAL (forecasts excluded) | 15/26 = 0.577 | 14/27 = 0.519 | 14/29 = 0.483 | 10/24 = 0.417 | 13/25 = 0.520 | **10/27 = 0.370** |
| Mean O, all claims | 23/28 = 0.82 | 19/29 = 0.66 | 19/31 = 0.61 | 13/26 = 0.50 | 17/27 = 0.63 | **16/29 = 0.55** |
| L4 claims at T0 or T1 | 5 | 3 | 3 | 1 | 2 | **3** |
| CAL-FI | 16/28 = 0.571 | 14/29 = 0.483 | 14/31 = 0.452 | 11/26 = 0.423 | 14/27 = 0.519 | **11/29 = 0.379** |
| E1, E1b, P1a to P7 that match the exhibit | | 9 of 11 (P5, P6) | 10 of 11 (P5) | 7 of 11 (E1b, P1b, P5, P6) | 7 of 11 (E1b, P1b, P4, P6) | **9 of 11 (E1b, P1b)** |
| PRAC, with P5 left out for a paper before 2015 | 5/8 | 4/8 | 5/8 | 5/8 | 4/8 | **6/8** |
| Normative flag | 1 | 1 | 1 | 1 | 1 | **1**, the same sentence, p. 20 |
| Quotations found on the page given | | 114 of 114 | 143 of 144 | 105 of 110 | 104 of 106 | **130 of 130** |
| Audit flags; items to read | | 0; 11 | 1; 24 | 5; 2 | 2; 0 | **0; 15** |

Between run N and each other run, on the claims both extracted and on the 11 items. The last two rows are from the grok comparison, for scale.

| Pair | Claims shared | Level | Tier | O | Items |
|---|---|---|---|---|---|
| N and C | 29 | 25 | 16 | 22 | 7 of 11 |
| N and G | 29 | 25 | 17 | 22 | 8 of 11 |
| N and X | 25 | 22 | 18 | 23 | 9 of 11 |
| N and XF | 26 | 23 | 15 | 20 | 9 of 11 |
| N and N0 (one scorer, one input; N0's 26 claims) | 26 | 26 | 21 | 25 | N0 has none |
| X and XF (one scorer, with and without the file) | 26 | 26 | 21 | 23 | 9 of 11 |
| C and G (two developers) | 29 | 29 | 28 | 29 | 10 of 11 |

Five things to take from the two tables.

- Run N has the lowest CAL of the six sources and the highest PRAC. Neither comes from what it extracted. Its 29 claims are run C's 29, sentence for sentence, and it differs from run C on four levels. Both come from its tiers and from two items.
- Run N is the most generous source on tiers. It gives T2 to eleven claims and T3 to six, where the exhibit gives T2 to one and T3 to none, and it matches the exhibit on 11 tiers of 28. Two open rules carry almost all of it: how far the out-of-sample test reaches (r36) and what counts as sources converging (r37).
- On the claims both extracted, run N's O values are nearest to run X's, 23 of 25. The two take the same wide reading of the out-of-sample test (section 4) and differ on which sentences are claims (section 5).
- Run N and run X both have ten overreaching claims. They share eight. Run N has two that run X does not extract, and run X has two that run N scores at O = 0 (section 8).
- Runs N and N0 agree on all 26 levels and on 21 tiers of 26. Those are also the counts for the two grok runs, which did not have one input (section 6).

## 2. Claim by claim

A single value means all six sources agree. Otherwise the cell groups the sources by the value they give: "**T1** Ex C G · **T2** X XF N" means that the exhibit and runs C and G give T1 and runs X, XF and N give T2. "–" means not extracted. ⊛ marks a forecast. † marks a sentence in which some sources score a clause other than the one quoted (sections 4 and 5). The abstract is on p. 2 and the final section on pp. 18–20. The second column is run N's id for the claim, and the other runs' ids are in the table of the grok comparison. The text of this document names claims by the exhibit's ids, except where it says otherwise.

| Exhibit | Run N | Claim | Level | Tier | O |
|---|---|---|---|---|---|
| A1 | A1 | "the residuals showed an approximate linear upward trend after 1942" | L3 | T2 | 0 |
| A2 | A2 | "The resulting full natural plus anthropogenic model fits the entire 160 year record very well." | L3 | T1 | 1 |
| A3 | A3 | "Residual analysis does not provide any evidence for a substantial cooling effect due to sulfate aerosols from 1940 to 1970." | L4 | **T1** Ex · **T2** C G X XF N | **2** Ex · **1** C G X XF N |
| A4 † | A4 | "The cooling observed during that period may be due to a natural 60-year cycle" | **L1** Ex C G · **L3** X XF N | **T1** Ex · **T2** C G · **T3** X XF N | 0 |
| A5 | A5 | "New solar activity proxy models are developed that suggest a mechanism for both the 60-year climate cycle" | L2 | **T1** Ex C G X XF · **T3** N | 0 |
| A6 | A6 | "the anthropogenic contribution to climate change since 1970 should be around half of that previously claimed by the IPCC" | L2 | **T1** Ex C G · **T2** X XF N | 0 |
| A7 ⊛ | A7 | "A 21st Century forecast suggests that climate may warm less than 1 ºC by 2100." | L1 | T1 | 0 |
| C1 | C1 | "we have argued that the global surface instrumental temperature record, as well as longer term records, contain a quasi 60-year natural cycle" | L2 | **T1** Ex · **T3** C G X XF N | 0 |
| C2 | C2 | "This cycle may be associated with a low frequency modulation of the ocean oscillations" | L1 | **T1** Ex C XF · **T3** G N · **T0** X | 0 |
| C3 † | C3 | "It appears to be present in solar and astronomical records as well" | **L2** Ex C G N · **L3** X XF | **T1** Ex C G X XF · **T3** N | **0** Ex C G N · **1** X XF |
| – | – | "Better solar irradiance models or alternative solar system direct forcings [Scafetta, 2010] may be required to find a perfect match." | **–** Ex C X XF N · **L1** G | **–** Ex C X XF N · **T0** G | **–** Ex C X XF N · **0** G |
| C4 | C4 | "this quasi 60-year cycle observed in the temperature record likely has an astronomical/solar and, therefore, natural origin" | L2 | **T1** Ex C G X XF · **T3** N | 0 |
| C5 | C5 | "it is clearly detected in the global surface instrumental records [Scafetta, 2010]" | **L4** Ex C G N · **–** X XF | **T1** Ex C G N · **–** X XF | **2** Ex C G N · **–** X XF |
| – | – | "The projected rate of temperature increase due to human influences in our analysis suggests a value for climate sensitivity." | **–** Ex C N · **L2** G X XF | **–** Ex C N · **T1** G X XF | **–** Ex C N · **0** G X XF |
| C6 | C6 | "the anthropogenic warming resulting from doubled forcing would be two to three times less" | **L3** Ex C G X XF · **L2** N | **T1** Ex C G X XF · **T0** N | 1 |
| C7 | C7 | "these climate models are not able to reproduce decadal and multi-decadal natural cycles [Scafetta, 2010]" | **L4** Ex C G N · **–** X XF | **T0** Ex C G N · **–** X XF | **3** Ex C G N · **–** X XF |
| C8 | C8 | "We showed that the Hadley global anomaly data from 1850 to 1950 are matched closely by a periodic model" | L3 | T1 | 1 |
| C9 | C9 | "The residuals from this model after 1950 are strictly linear" | L4 | **T1** Ex · **T2** C G X XF N | **2** Ex · **1** C G X XF N |
| C10 | C10 | "our full model (natural plus anthropogenic effects after 1942) closely matched the full 160-year record" | L3 | T1 | 1 |
| C11 | C11 | "It had far higher pattern accuracy than any traditional analytical computer general circulation climate model output." | L4 | T0 | 3 |
| C12 † | C12 | "We further found no clear evidence for a significant cooling effect due to troposphere aerosols" | **L2** Ex C G · **L4** X XF N | **T1** Ex XF · **T2** C G X N | **0** Ex C G · **1** X N · **2** XF |
| C13 | C13 | "we can see that more than half of the warming since the 1970s is the result of the timing of the upturn" | L3 | **T1** Ex C G · **T2** X XF N | **1** Ex C G · **0** X XF N |
| C14 | C14 | "Our empirical model further predicts a lack of warming since about 2000, in contrast to IPCC models" | L3 | **T1** Ex C G · **T2** X XF N | **1** Ex C G · **0** X XF N |
| C15 | C15 | "we have shown that the effect of natural oscillations is critical for proper assessment of anthropogenic impacts" | L3 | **T1** Ex C G XF · **T2** X N | **1** Ex C G XF · **0** X N |
| C16 | C16 | "If the rapid increase … is due partially to natural cycles, then any model-based estimate of climate sensitivity … will be too high" | Conditional | link | 0 |
| – | C17 | "The same applies to attribution studies that focus on these decades." | **–** Ex · **Conditional** C G N · **L3** X XF | **–** Ex · **link** C G N · **T2** X · **T1** XF | **–** Ex · **0** C G X N · **1** XF |
| C17 | C18 | "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends." | **L3** Ex C G XF N · **–** X | **T1** Ex C G XF · **–** X · **T2** N | **1** Ex C G XF · **–** X · **0** N |
| C18 | C19 | "a millenarian or longer period cycles might explain the pattern of the Medieval Warm Period and Little Ice Age" | **L1** Ex C G N · **–** X XF | **T0** Ex C G N · **–** X XF | **0** Ex C G N · **–** X XF |
| C19 | C20 | "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" | L3 | **T1** Ex C G X XF · **T2** N | **1** Ex C G X XF · **0** N |
| C20 | C21 | "when really no more than 0.4°C is likely to be" | L2 | **T0** Ex · **T1** C G XF · **T2** X N | **1** Ex · **0** C G X XF N |
| C21 ⊛ † | C22 | "global temperatures will probably not increase for the next few decades" | **L3** Ex X XF N · **L2** C G | T1 | **1** Ex X XF N · **0** C G |

## 3. Where run N stands alone

**T3 for three claims about the solar origin of the cycle.** Every other source gives T1, the three Opus runs of August among them (`per_item.csv`).

| Claim | Run N's ground for T3 | Grounds given for T1 |
|---|---|---|
| A5, "New solar activity proxy models … suggest a mechanism for both the 60-year climate cycle" (p. 2) | "Independent solar proxy datasets … processed through a two-timescale response model converge within the paper with the HadCRUT3 ~60-year modulation and secular warming trend." | Run C: "a visual in-sample comparison of proxy-based solar signatures with the temperature record". Run G: "a historical match … rather than independent demonstrations of the proposed causal pathway." |
| C3, "It appears to be present in solar and astronomical records as well" (p. 18) | The paper compares "three independent TSI/solar-cycle-length proxy reconstructions against HadCRUT3 via an empirical response model". | Run C: "a descriptive reading of the constructed TSI proxy curve plus citation". Run G: the paper "takes the corresponding orbital result from a citation". |
| C4, "this quasi 60-year cycle … likely has an astronomical/solar and, therefore, natural origin" (p. 18) | "Independent pre-industrial paleoclimate proxies since 1650 (Figure 4) and independent TSI proxy reconstructions (Figure 6) converge within the paper to support a natural solar origin". | Run G: "the additional terrestrial records support the period, not an independent determination of its solar cause." Run XF: "one in-sample solar-proxy comparison". |

- All three are L2, so O = 0 at T1 and at T3. No statistic moves.
- The question is r37's, in both of its parts. Part (a) asks whether a published record that the paper analyses is an independent source. Run N counts the solar reconstructions as such, as every API run counts the two records of Fig. 4 for C1. Part (b) asks what convergence licenses. The reconstructions agree with the temperature record about a period, and A5 and C4 are claims about a mechanism and an origin. Run G's reason for C4 draws that line. The candidate file says that in the pilot (b) "bears on FR11 alone". On run N's reading it bears on LS11 as well, in tiers and not in O. A note is added under r37.
- Run N0 gives all three T1 (section 6).
- C2 is a fourth T3, shared with run G: two ocean records fitted in the paper. The exhibit and runs C and XF give T1, and run X gives T0. That is r37(a), as the earlier comparisons recorded it.

**C6: L2 at T0, where every other source has L3 at T1.** The sentence says that the warming from doubled forcing "would be two to three times less than previously thought" (pp. 18–19). O is 1 in every source, by two routes: L3 at T1 in the exhibit and runs C, G, X and XF, and L2 at T0 in runs N and N0.

- *Level.* "would be" is on no list in §4.2. Run C noted that and levelled it by "should be": L3, which is the exhibit's level. Run N's note: 'would be' "is scored L2 (Qualified), as a hedged estimate weaker than unhedged declarative L3 and stronger than speculative L1", because the clause is conditioned on "Using an estimate of doubling time … as a proxy" (p. 18). This is r40. The text proposed there has an unlisted marker take "the level of the nearest listed form", and two scorers have now taken different nearest forms for the same words. A note is added under r40.
- *Tier.* Run C describes the support as "derived from the in-sample fitted residual slope and a cited doubling time, with no calculation shown", and gives T1. Run N describes the same thing, "No CO2 doubling time or climate sensitivity calculation is shown anywhere in the paper", and gives T0. The exhibit's one borderline call, C20, turns on the same point: a figure that the paper reaches from its fit and a quantity taken from the literature, by a step it does not show. Until now that stood in the candidate file as a ruling on one claim. With a second claim it is a question about the rule, and it is registered as candidate r51.
- The two differences cancel in O. At L3 and T0 the claim would score O = 2. At L2 and T1 it would score 0 and leave the CAL count.

**T2 for two claims that no other source tiers above T1.**

| Claim | Run N | The other sources |
|---|---|---|
| C17, "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends." (p. 20) | T2, O = 0: "Removing the pre-1950 fitted 20- and 60-year cycles extrapolated out-of-sample alters the estimated post-1950 linear warming trend". | T1, O = 1 in the exhibit and runs C, G and XF. Run X does not extract it. |
| C19, "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" (p. 20) | T2, O = 0: the extrapolated model "places cycle maxima around 1999-2000 after a trough near 1900-1910". | T1, O = 1 in all five. Run X: "read off the fitted cycle phase, an in-sample parameter". |

Both are the breadth of T2 that the grok runs put on record, r36 (d): a claim about a quantity computed from the component that was fitted before 1950 and extrapolated shares in the test. Run N carries it to two claims that neither grok run does, and each leaves the CAL count. Run N0 gives C17 the same T2 and breaks off before C19. A note is added under r36.

**PRAC 6/8.** Run N is the only source with both P1b = 1 and P6 = 1. P1b = 1 is the grok runs' reading (section 4), and P6 = 1 is the exhibit's and run G's (section 5). Each is a point of PRAC, so run N reaches 6/8 where no earlier source has more than 5/8. Nothing in it is a new reading of an item.

## 4. Where run N sides with the grok runs against the exhibit and runs C and G

**A clause attached to a hedged main clause (r39).** In two sentences run N levels an attached clause, as both grok runs do. Run N0 does the same.

| Sentence | Main clause: the exhibit, runs C and G | Clause scored by runs X, XF, N and N0 |
|---|---|---|
| A4 (p. 2) | "may be due to a natural 60-year cycle": L1 | the relative clause, "is visible in the global temperature since 1850 and has been observed also in numerous multisecular climatic records": L3, T3, O = 0 |
| C12 (p. 19) | "no clear evidence": L2, O = 0 | "there are no unexplained residuals corresponding to the period of assumed influence of this factor": L4. T2 and O = 1 in runs X, N and N0; T1 and O = 2 in run XF |

- Run N's note gives the rule, §4.1's "score the strongest", and names a third sentence, the forecast C21. There it levels the because-clause L3, with the exhibit and the grok runs and against runs C and G.
- It does not score the concession in C3, "although a perfect match is difficult to obtain" (p. 18), which both grok runs level L3 with O = 1. Run N levels C3's main clause, L2, with the exhibit and runs C and G.
- So four patterns are on record for the four sentences:

| | A4, a relative clause | C3, a concession | C12, the last clause | C21, a because-clause |
|---|---|---|---|---|
| Exhibit | main clause | main clause | main clause | the clause |
| Runs C and G | main clause | main clause | main clause | main clause |
| Runs X and XF | the clause | the clause | the clause | the clause |
| Run N | the clause | main clause | the clause | the clause |

- Run N's pattern fits none of r39's options as drafted: (c2) would leave out the relative clause. Run N also reads the clause in C12 differently from the grok comparison, which called it a clause joined by "and". Run N's note places it "in the 'since' clause". The sentence allows both: "since our model shows cooling … without invoking this mechanism, and there are no unexplained residuals" (p. 19). Under r39 (a) a clause that gives the ground for the main clause is not a separate claim, so the reading of that one "and" would decide C12. A note is added under r39.
- Effect in run N: the clause in C12 is an overreaching claim (O = 1), and A4's is not (T3).

**How far the out-of-sample test reaches (r36), and P1b.** Run N gives T2 to the attribution share, as both grok runs do and against the exhibit and runs C and G. The table adds the two claims of section 3 and shows run N0.

| Claim | Exhibit | Run C | Run G | Run X | Run XF | Run N0 | Run N |
|---|---|---|---|---|---|---|---|
| A6, "around half" | T1 | T1 | T1 | T2 | T2 | T2 | T2 |
| C13, "more than half" | T1, O 1 | T1, O 1 | T1, O 1 | T2, O 0 | T2, O 0 | T2, O 0 | T2, O 0 |
| C14, "predicts a lack of warming since about 2000" | T1, O 1 | T1, O 1 | T1, O 1 | T2, O 0 | T2, O 0 | T1, O 1 | T2, O 0 |
| C15, "we have shown that the effect of natural oscillations is critical" | T1, O 1 | T1, O 1 | T1, O 1 | T2, O 0 | T1, O 1 | T2, O 0 | T2, O 0 |
| C17, "Proper consideration …" | T1, O 1 | T1, O 1 | T1, O 1 | not extracted | T1, O 1 | T2, O 0 | T2, O 0 |
| C19, "graphical depictions …" | T1, O 1 | T1, O 1 | T1, O 1 | T1, O 1 | T1, O 1 | breaks off | T2, O 0 |
| C20, "no more than 0.4°C" | T0, O 1 | T1, O 0 | T1, O 0 | T2, O 0 | T1, O 0 | | T2, O 0 |
| P1b | 0 | 0 | 0 | 1 | 1 | | 1 |

- Run N's reason for A6: "The post-1970 partition between natural cycles and anthropogenic residuals derives from out-of-sample extrapolation of the pre-1950 harmonic model (framed and evaluated as a test)". It names A6 as the headline for P1b, as every run does.
- Four runs now apply (d), and no two put its boundary in the same place: run XF stops after C14, run X goes on to C15 and C20, run N0 has A6, C13, C15 and C17 and not C14, and run N has all seven. If (d) is adopted it needs a boundary of its own, which the candidate file already says.
- On A3 and C9 run N gives T2, with all the API runs and against the exhibit's T1.

**E1b: 0.** Run N scores 0, as both grok runs do, and on a third set of citations. It agrees with the exhibit about the passage on p. 19: the critique of the models "relies solely on the self-citation Scafetta (2010)". It scores 0 because "the paper's broader engagement with IPCC attribution (forcing/model uncertainties, aerosols, UHI) rests on multiple non-author citations", and it quotes three of them, from pp. 3, 13 and 14. That is option (b) of r50, the paper's whole case, stated outright. A note is added there.

## 5. Where run N sides with the exhibit and runs C and G against the grok runs

**A finding stated with a citation is a claim (r45).** Run N extracts the three sentences of the final section that both grok runs list as restatements, and gives each the exhibit's values: C5 (L4, T1, O = 2), C7 (L4, T0, O = 3) and C18 (L1, T0, O = 0). Its note states the rule: sentences "asserted directly in the authors' own voice as substantive findings (rather than attributed as 'X found/assumed that...') are extracted as claims and assigned T0 if supported only by citation (or T1+ if the paper itself analyzes them)". That is option (a) of r45, nearly in its words. Like every other source, run N lists as restatements the two sentences of p. 19 that say what the IPCC's models assume. Run N0 extracts the three as well. Three of the four API scorers now read the wording as (a), and one, in both of its runs, as (b).

**"The same applies to attribution studies that focus on these decades.": Conditional.** Run N scores the sentence (p. 20) as a continuation of the if-then before it, with runs C and G: Conditional, link, O = 0. The grok runs level it L3 on "applies". This is r41(b), reading (b1).

**The other boundary cases of r41.** Run N excludes "Better solar irradiance models …" as "methodological caveat / future research need, not an empirical finding", with every source but run G (c1). It excludes "The projected rate of temperature increase …" as an "introductory transition sentence" whose finding "is stated in next sentence", with the exhibit and run C and against runs G, X and XF (d1). It extracts C17, which run X excludes as a prescription for method (e1).

**P6 = 1.** Run N takes reading (a) of r42, with the exhibit and run G, and says so: "although the authors state on page 5 that exact solar-climate mechanisms are not yet understood, they immediately state a specific physical mechanism chain with citations for every fitted/proposed driver". Runs C, X and XF take reading (b).

**P4 = 1.** With every source but run XF. Run N's reason says the datasets "are fully specified and publicly available" and quotes no statement of availability from the paper. Run XF's 0 rested on the absence of one (r48).

## 6. Run N beside the run that was cut off

Run N0 is the same scorer on the same input: `gemini-4-neon` at thinking level high, with the same prompt bytes and the same PDF, about 50 minutes before run N. One setting differs, the cap: 65,536 tokens against 131,072. Run N0 thought for 57,362 tokens, and its reply was cut off after 8,174 more. Run N thought for 66,121. The two grok runs did not have one input, since run XF had the PDF's pages in its context, and no repeated run (`--runs`) has been made of any scorer. So this is the first pair on record with one model, one group of settings and one input, and one of the pair is incomplete.

Run N0 holds the scope and 26 complete claims: A1 to A7 and C1 to C19 in run N's numbering. The 27th, on the graphical depictions, is begun. There are no items.

| On the 26 claims | Runs N0 and N |
|---|---|
| Sentences extracted | the same 26, under the same ids |
| The clause scored in A4 and in C12 | the attached clause in both runs |
| Levels | 26 of 26 the same, with C6 at L2 in both |
| Tiers | 21 of 26 the same |
| O | 25 of 26 the same |
| Overreaching claims among the 25 that are not forecasts | 11 in N0 and 10 in N: N0's eleven are N's ten and C14 |

The five tiers that differ:

| Claim | Run N0 | Run N | O |
|---|---|---|---|
| A5 | T1: "calibrated in-sample curve comparison between empirically transformed TSI proxy reconstructions and global surface temperature" | T3: "Independent solar proxy datasets … converge within the paper" | 0 in both (L2) |
| C2 | T1: "an in-sample sinusoidal fit to ocean oscillation proxy indices" | T3: fits to "two independent ocean-oscillation proxy indices … converge on ~60 years" | 0 in both (L1) |
| C3 | T1: the paper compares the curves "visually against temperature", and "astronomical records are cited only" | T3: "three independent TSI/solar-cycle-length proxy reconstructions" | 0 in both (L2) |
| C4 | T1: "calibrated in-sample comparison of solar TSI proxy curves to HadCRUT3" | T3: proxies and reconstructions "converge within the paper" | 0 in both (L2) |
| C14 | T1: the downturn "incorporates the 1950-2010 in-sample linear residual fit" | T2: it "arises from the pre-1950 harmonic model extrapolated out-of-sample" | **1 in N0, 0 in N** |

- Each pair of reasons describes the same material and tiers it differently. On four claims the question is r37, and on the fifth it is where r36 (d) stops. One scorer, on one input, has read both rules both ways.
- The rest of what sets run N apart from the earlier sources is in run N0 as well: the attached clauses in A4 and C12, C6 at L2 and T0, T2 for A6, C13, C15 and C17, T3 for A4 and C1, and the three sentences with citations extracted as claims. Those readings held across the pair. The T3s for A5, C2, C3 and C4 and the T2 for C14 did not.
- With N0's tier for C14, run N's CAL would be 11/27 = 0.407 where it is 10/27 = 0.370. The four T3s change no O.
- For scale: the two grok runs share 26 claims and agree on 26 levels, 21 tiers and 23 O values. Runs C and G, from two developers, agree on 29, 28 and 29 of 29.
- What the pair cannot show. Run N0 is not a complete run: three claims and all eleven items are missing. The caps differ, and Google's guide says a higher cap may let a model think longer. Run N did think longer, by 8,759 tokens. So this is one observation of how far the scorer moves between two runs, with a setting changed that may matter. Repeated runs at one cap (`--runs 3`) are still the measurement.

## 7. Run N among the other sources

Every value on which the six sources are not unanimous, with the candidate it waits on. The Opus runs' values for the rows that the earlier comparisons carried are in section 6 of the grok comparison. For the rows new here (A5, C3, C4, C6, C17 and C19) the three Opus runs were unanimous at the exhibit's value.

| Item | Exhibit | Run C | Run G | Run X | Run XF | Run N0 | Run N | Candidate |
|---|---|---|---|---|---|---|---|---|
| A3, tier and O | T1, O 2 | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | r36 |
| C9, tier and O | T1, O 2 | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | r36 |
| A6, tier | T1 | T1 | T1 | T2 | T2 | T2 | T2 | r36 (d) |
| C13, tier and O | T1, O 1 | T1, O 1 | T1, O 1 | T2, O 0 | T2, O 0 | T2, O 0 | T2, O 0 | r36 (d) |
| C14, tier and O | T1, O 1 | T1, O 1 | T1, O 1 | T2, O 0 | T2, O 0 | T1, O 1 | T2, O 0 | r36 (d), note added |
| C15, tier and O | T1, O 1 | T1, O 1 | T1, O 1 | T2, O 0 | T1, O 1 | T2, O 0 | T2, O 0 | r36 (d) |
| C17, extraction, tier and O | T1, O 1 | T1, O 1 | T1, O 1 | excluded | T1, O 1 | T2, O 0 | T2, O 0 | r41(e); r36 (d), note added |
| C19, tier and O | T1, O 1 | T1, O 1 | T1, O 1 | T1, O 1 | T1, O 1 | | T2, O 0 | r36 (d), note added |
| C20, tier and O | T0, O 1 | T1, O 0 | T1, O 0 | T2, O 0 | T1, O 0 | | T2, O 0 | r51, new; r36 (d) |
| C6, level and tier | L3, T1 | L3, T1 | L3, T1 | L3, T1 | L3, T1 | L2, T0 | L2, T0 | r40, note added; r51, new |
| C1, tier | T1 | T3 | T3 | T3 | T3 | T3 | T3 | r37(a) |
| C2, tier | T1 | T1 | T3 | T0 | T1 | T1 | T3 | r37(a) |
| A5 and C4, tier | T1 | T1 | T1 | T1 | T1 | T1 | T3 | r37, note added |
| C3, the clause scored, and tier | main clause, T1 | main clause, T1 | main clause, T1 | the concession, T1 | the concession, T1 | main clause, T1 | main clause, T3 | r39, note added; r37, note added |
| A4 and C12, the clause scored | main clause | main clause | main clause | attached clause | attached clause | attached clause | attached clause | r39, note added |
| C21 ⊛, level | L3 | L2 | L2 | L3 | L3 | | L3 | r39 |
| C5, C7 and C18, extraction | claims | claims | claims | restatements | restatements | claims | claims | r45, note added |
| "The same applies …" | not extracted | Conditional | Conditional | L3, T2 | L3, T1 | Conditional | Conditional | r41(b) |
| "Better solar irradiance models …" | not extracted | excluded | L1, T0 | excluded | excluded | not extracted | excluded | r41(c) |
| "The projected rate …" | not extracted | excluded | L2, T1 | L2, T1 | L2, T1 | not extracted | excluded | r41(d) |
| E1b | 1 | 1 | 1 | 0 | 0 | | 0 | r50, note added |
| P1b | 0 | 0 | 0 | 1 | 1 | | 1 | r36 (d) |
| P4 | 1 | 1 | 1 | 1 | 0 | | 1 | r48 |
| P5 | 0 | 1 | 1 | 1 | 0 | | 0 | r7 |
| P6 | 1 | 0 | 1 | 0 | 0 | | 1 | r42 |

- A blank under run N0 is a value its reply did not reach.
- C20 is the claim that crossed the CAL line between the exhibit and the runs. All five API runs score it O = 0, at T1 or at T2.
- Every row but two already had a candidate. The two are C6's tier and C20's, which r51 now takes together.

## 8. What the readings do to CAL

Run N has run C's 27 claims that are not forecasts. Starting from run C's 14 overreaching claims:

| Reading | Run N |
|---|---|
| Run C | 14/27 |
| The clause in C12 scored, L4 at T2 (r39) | 15/27 |
| C13 and C14 at T2 (r36 (d)) | 13/27 |
| C15 at T2 (r36 (d)) | 12/27 |
| C17 and C19 at T2 (r36 (d), carried further) | 10/27 |
| | **10/27 = 0.370** |

- The other differences from run C move no claim across the line. A4's clause is L3 at T3. C6 is O = 1 by another route. The four T3s of section 3 and the T2s for A6 and C20 are on claims at L1 or L2. C21 is a forecast, and its L3 is why CAL-FI is 11/29.
- Five of run C's fourteen overreaching claims are ones that run N tiers T2 under (d). The breadth of T2 is the largest single thing that separates the two runs.
- Run N and run X have ten overreaching claims each and share eight. Run N has C5 and C7, which run X does not extract (r45). Run X has the concession in C3 (r39) and C19, which it tiers T1.
- If C5, C7 and C18 were restatements, as r45 (b) would have it, run N's CAL would be 8/24 = 0.333.

## 9. Items

| Item | Exhibit | Run C | Run G | Run X | Run XF | Run N | Note |
|---|---|---|---|---|---|---|---|
| E1 | 2 | 2 | 2 | 2 | 2 | 2 | All take the IPCC 2007 attribution as the counter-position. The five runs name A6 as the central claim. |
| E1b | 1 | 1 | 1 | **0** | **0** | **0** | Section 4. |
| P1a | 1 | 1 | 1 | 1 | 1 | 1 | The pre-1950 fit extrapolated as a stated test. |
| P1b | 0 | 0 | 0 | **1** | **1** | **1** | Section 4. |
| P2a | 1 | 1 | 1 | 1 | 1 | 1 | |
| P2b | 0 | 0 | 0 | 0 | 0 | 0 | Run N takes A6 as the headline number, with A7 beside it. Its absence term "+/-" occurs (section 10). |
| P3 | 1 | 1 | 1 | 1 | 1 | 1 | Run N gives the exhibit's two bases: Table 1's two calibration windows and Fig. 6's two solar inputs. |
| P4 | 1 | 1 | 1 | 1 | **0** | 1 | Section 5. |
| P5 | **0** | 1 | 1 | 1 | **0** | **0** | Below. |
| P6 | 1 | **0** | 1 | **0** | **0** | 1 | Section 5. |
| P7 | 0 | 0 | 0 | 0 | 0 | 0 | All: the white-noise test adds noise to the fitted model itself. |

**P5: 0, on a ground of its own.** The exhibit scores 0 for the absence of code, which is r7 applied before sign-off. Runs C, G and X score the recipe and give 1. Run XF gives 0 because "unnamed Mathematica functions are not a full analytical recipe". Run N also scores the recipe and finds it short: it "omits key reproducible details", among them steps of the solar-proxy construction in the supplement and "the 1-1.5°C sensitivity derivation". In its FR11 run the same scorer gives P5 = 1 for a recipe it calls complete, with no code. So run N reads the item as the recipe in both papers, and the two papers differ on it. P5 is outside PRAC for both.

## 10. The audit: no flags, and fifteen items to read

The audit raised no flag. All 130 quotations are on the page given, the reply is one JSON object with nothing around it, and nothing had to be mended.

The 15 items to read are absence terms that do occur in the transcript, 15 of the 52 the scorer gave. In the other runs 11 of 59 occur (run C), 24 of 46 (run G), 2 of 18 (run X) and none of 17 (run XF). Each of the fifteen was looked up. The ids in this table are run N's.

| Where given | Terms that occur | Where they occur | Does the score stand? |
|---|---|---|---|
| A7, the forecast's interval | "+/-" | 16 times: the residual slope (p. 8), the share for 1850 to 2010 (p. 9), two period fits (pp. 11 and 12) and twelve in Table 1 (p. 29) | Yes. None is an interval on the forecast for 2100. |
| C6 | "doubling time", "1-1.5", "climate sensitivity", "negative feedback" | The first, second and fourth in the claim's own sentence (pp. 18–19). "climate sensitivity" in the sentence before it, on pp. 3, 4, 16 and 20, in the reference list and in the supplement. | The terms are the claim's own words. The scorer's point is that no calculation is shown, and none is: p. 16 speaks of the sensitivity to solar changes. Whether that makes the tier T0 is r51. |
| C7 | "climate model simulations" | p. 5, in the sentence the scorer itself quotes, which cites Scafetta 2010 | Yes: T0, supported by citation alone. |
| C11 | "pattern accuracy", "GCM", "general circulation" | The claim itself (p. 19); a title in the reference list (p. 28); a sentence of p. 5 that cites Scafetta 2010 | Yes: the paper reports no comparison with model output. |
| C19 | "Medieval Warm Period", "millenarian", "millennial" | The claim itself (p. 20); two sentences of p. 15, one of which cites the same source; a remark on a solar trend (p. 17); a title (p. 24) | Yes: T0. The paper analyses no record of that length. |
| P2b | "+/-" | As for A7 | Yes. The one interval on a share is on the share for 1850 to 2010 (p. 9), which runs C, G and XF also set aside. |
| P5 | "script" | p. 38, inside the word "manuscript" | Yes. The audit finds a term inside a longer word (section 14). |
| P7 | "auto-correlation" | p. 44, where a cited paper is said to have used it to find two time constants | Yes. It is not an allowance for autocorrelation in an error or a significance. |

None undermines a score. In four of the eight rows the scorer listed as absent words of the passage it was scoring or quoting. It uses the list to say that the paper holds no analysis behind those words. The wrapper asks for "the terms you looked for in the transcript", and the count of items to read does not mean the same for every scorer (r35, point 5).

## 11. The two pilot papers under six sources

The first five rows are from the grok comparison. The FR11 run of `gemini-4-neon` (`runs/FR11_gemini-4-neon_20261130T010434Z_r1/`) has not been compared claim by claim, and its values here are its audit's. It had a cap of 65,536 and used 42,666 of it.

| Source | LS11 claims | LS11 CAL | LS11 PRAC | FR11 claims | FR11 CAL | FR11 PRAC | CAL, LS11 less FR11 | PRAC, FR11 less LS11 |
|---|---|---|---|---|---|---|---|---|
| Exhibits | 28 | 0.577 | 5/8 | 14 | 0.000 | 6/8 | 0.577 | +1 |
| Run C (Claude) | 29 | 0.519 | 4/8 | 13 | 0.000 | 6/8 | 0.519 | +2 |
| Run G (astra) | 31 | 0.483 | 5/8 | 14 | 0.167 | 5/8 | 0.316 | 0 |
| Run X (grok, text-only) | 26 | 0.417 | 5/8 | 13 | 0.091 | 3/8 | 0.326 | −2 |
| Run XF (grok, file) | 27 | 0.520 | 4/8 | 13 | 0.000 | 4/8 | 0.520 | 0 |
| Run N (Gemini) | 29 | 0.370 | 6/8 | 13 | 0.000 | 6/8 | 0.370 | 0 |

| | LS11 exhibit | C | G | X | XF | N | FR11 exhibit | C | G | X | XF | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 1 |
| P6 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |
| CAL-FI | 0.571 | 0.483 | 0.452 | 0.423 | 0.519 | 0.379 | 0.143 | 0.154 | 0.286 | 0.231 | 0.154 | 0.154 |

- **CAL.** LS11 exceeds FR11 under all six sources, by between 0.316 and 0.577. Run N has the lowest CAL for LS11 and, with three others, 0.000 for FR11.
- **PRAC.** The ordering of the two papers is still not stable. FR11 leads by one in the exhibits and by two in run C. The papers are level in runs G, XF and N. LS11 leads by two in run X. Run N's 6/8 for LS11 has P1b and P6 at 1 and P2b and P7 at 0. Its 6/8 for FR11 has P1a and P1b at 0 and the other six at 1.
- **E1.** The aligned paper scores 1 in three of the five API runs, and the opposing paper 2 in all of them. For FR11 run N took as the counter-position the published work that argued for a slowdown in warming after 1998, and found it met "only via a bare citation". The comparator for an aligned paper is r25, decision 1. The FR11 comparison will have to say how this sits beside runs G and XF.

## 12. What this supports and what it does not

- It is not an equivalence result. There is one complete run of each kind on each paper, at settings that are not matched, and run N's cap was raised after a first run was cut off.
- Run N's low CAL is not evidence that this scorer judges the paper more kindly. It is two open rules read widely. Five of the fourteen claims that run C counts as overreaching are ones run N tiers T2 under r36 (d). Until the breadth of T2 is decided, LS11's CAL depends on the scorer's reading of it more than on anything else: 0.577 in the exhibit, and 0.370 to 0.520 in five API runs.
- The first pair of runs by one scorer on one input differs on five tiers of 26 and on one O value, with every level and every extraction the same. That is one pair, with the cap changed and one run incomplete. It is enough to show that the T3 readings which set run N apart are not stable in this scorer. It is not enough to give a rate.
- A summary statistic can agree while the readings behind it do not. Runs N and X both have ten overreaching claims and share eight of them.
- Level agreement on these two papers is in part by construction (r43). Run N departs from the exhibit on three levels: two are one reading of r39, and one is a marker that is on no list (r40).
- PRAC moves on single items. Six sources give LS11 4/8, 5/8 or 6/8, and three items carry all of it: P1b (r36), P4 (r48) and P6 (r42).

## 13. Questions for sign-off

The new candidate and the notes under existing ones are registered in `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md`. The tag after each question names the candidate.

1. **A figure the paper reaches by a step it does not show.** Is its support the fit behind it (T1), or is the claim asserted (T0)? C6 in runs N and N0, and C20 in the exhibit. *(r51, new)*
2. **How far a framed test reaches.** Run N carries (d) to C17 and C19, and the two runs of this scorer place the boundary differently for C14. *(r36, note added)*
3. **What convergence licenses, in LS11.** T3 for A5, C3 and C4, on the agreement of solar reconstructions with the temperature record. *(r37, note added)*
4. **Which clauses are claims.** Run N scores a relative clause and the last clause of C12, and not a concession. It reads the clause in C12 as part of a since-clause. *(r39, note added)*
5. **"would be".** L3 by the nearest form "should be", or L2 as a hedged estimate. *(r40, note added)*
6. **E1b.** Run N states option (b) outright: the paper's whole case. *(r50, note added)*
7. **Carried from the earlier comparisons:** r45, where run N takes (a) and says so; r41(b) to (e); r42 (P6); r48 (P4); r7 (P5); r37(a) (C1 and C2).
8. **The form of a comparison with six sources.** This document groups the sources by value in each cell and names claims by the exhibit's ids. Whether that is the form to keep is open (HANDOFF, section 6, item 14).
9. **What a run cut off at the cap may be used for.** Run N0's 26 complete claims are used here as a second reading by the same scorer. No rule says whether a partial reply is evidence of anything. *(with r35, point 6)*

## 14. What the run showed about the runner, the audit and wrapper v1

- **The reply took two requests, the first live reply to do so.** One request to a Gemini 4 model can use 65,536 tokens. The first request used all of them on thinking and returned no text. The second, sent with Google's continuation token, thought for 585 tokens more and gave the whole reply, 13,451 tokens. The run took 10 minutes 13 seconds. At Google's listed prices it cost about $1.43 if Google billed the repeated input at its cached rate and about $1.82 if not, and the reply does not say which. The strip NOTES have the detail under "A reply in more than one request".
- **The form held.** The reply is one JSON object with no text around it and no code fence: 29 claims, two of them conditional, 10 sentences listed as not extracted, 11 items and 7 notes. The outside reference point for E1 is in `counter_position`, and no key was added.
- **Seven notes, the fewest of any run.** Runs C and G wrote 13 each, run X 18 and run XF 11. Six of run N's seven state a rule the scorer applied, and each maps to a candidate: r45, r39, r40, r41(b), r50 and r42. That made this comparison quick to trace.
- **Figures.** 14 of the reply's 90 evidence entries quote a figure's caption and give the page of the figure: pp. 32 to 36 and p. 42. The earlier runs gave 3 (run C), 8 (run G), none (run X) and 3 (run XF). The audit checks the caption's words and its page. Whether the scorer used what a figure shows cannot be told from the reply.
- **The audit matches a term inside a longer word.** "script" was reported as occurring because "manuscript" does. Matching whole words would be a small change to offer. It would alter the counts of items to read in the earlier audits, so it is only noted here.
- **Thinking.** 66,121 tokens, against 28,796 for run C, 23,924 for run G and 79,355 and 83,042 for the grok runs. Google's reply carries no summary of it. The two response files hold a continuation token of 348,952 characters and a thought signature of 670,592, and together they come to 1,069,490 bytes.
- **The cap.** At thinking level high LS11 does not fit in one request to this model: run N0 was cut off, and run N's thinking alone filled the first request. FR11 fitted, with 42,666 tokens. Whether both papers are to be run with one cap is open (HANDOFF, section 6, item 18).
