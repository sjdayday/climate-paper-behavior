# FR11: the gemini-4-neon run compared with Pilot Exhibit 2 and the Claude, astra and grok runs

Prepared 2026-11-30 (UTC; the evening of 29 November, Pacific time). A working comparison. It is not an exhibit and not an equivalence test. Run folders are stamped in UTC.

This is the second comparison with six sources for one paper. It keeps the layout of the first, `run-comparison_LS11_gemini-4-neon_2026-11-30_vs_exhibit-1.md`: a cell that is not unanimous groups the sources by the value they give (section 2). There is one run of this scorer on FR11, so there is no pair of runs on one input to set side by side, as there was for LS11. Section 8 sets this run beside the same scorer's run of LS11.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run N** | `runs/FR11_gemini-4-neon_20261130T010434Z_r1/` | `gemini-4-neon` through `generateContent` in Google's Gemini API, one run, thinking level high, cap 65,536 tokens, the PDF in the message. The reply came in one request. |
| **Run C** | `runs/FR11_claude-fable-5-2_20261128T201232Z_r1/` | `claude-fable-5-2` through Anthropic's API, one run, effort high, the PDF in the message. Set against the exhibit in `run-comparison_FR11_2026-11-28_vs_exhibit-2.md`. |
| **Run G** | `runs/FR11_gpt-6.2-astra_20261129T002120Z_r1/` | `gpt-6.2-astra` through OpenAI's Responses API, one run, effort max, the PDF in the message. Set against the exhibit and run C in `run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md`. |
| **Run X** | `runs/FR11_grok-4.7_20261129T030335Z_r1/` | `grok-4.7` through xAI's Responses API, one run, effort xhigh, text-only: no PDF. |
| **Run XF** | `runs/FR11_grok-4.7_20261129T041301Z_r1/` | The same model, settings and prompt text, with the PDF sent through xAI's Files route. xAI puts its pages into the scorer's context in its own reading of them and adds a search tool, which the scorer did not call. Both grok runs are set against the other sources in `run-comparison_FR11_grok-4.7_2026-11-29_vs_exhibit-2.md`. |
| **Exhibit** | `pilot/pilot-exhibit-2_FR11_tier-basis.md` (sha256 `9c84cdd7…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, and carried forward unchanged. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/per_item.csv` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, and a fixed list of the exhibit's 14 claims. |

The prompt text is the same bytes in all five runs (sha256 `9aa7b534…`): operational strip (`f68fe947…`), task wrapper v1 (`dc2ab448…`) and mechanical transcript (`27b04df2…`). The PDF (`1ec6c446…`) was in the message for runs N, C and G, absent for run X, and for run XF put into the context by xAI.

The cap. This scorer's two papers were not run with one cap. Run N had 65,536 tokens, which is what the first LS11 run had when it was cut off, and the complete LS11 run had 131,072. By the two `run.json` files that is the only setting that differs between run N and the complete LS11 run. The model, the thinking level, the endpoint, streaming, the parts sent and what the request leaves out (sampling settings, a system prompt, tools) are the same. The runner was changed between the two runs, so that it sends Google's further request, and the functions that build the prompt and the request are identical in the two versions. Run N used 42,666 of its 65,536 tokens, 35,384 on thinking and 7,282 on the reply, and ended with Google's `STOP`. The cap did not come into play, and the run is complete in the same sense as the LS11 run that took two requests. One thing is on record as not known: Google's guide says a model may think longer under a higher cap (strip NOTES, "A reply in more than one request").

Limits. Each run is a single draw. The settings are not matched: "high", "max" and "xhigh" are each provider's own scale, and nothing here measures whether they ask for the same amount of reasoning. Run N thought for 35,384 tokens, against 12,344 for run C, 21,694 for run G and 68,324 and 55,243 for the grok runs. FR11 is a pilot paper, its exhibit is in a public repository, and the instrument quotes one of its claims as an example (F11).

How the folders were read. Run N's reply was read by the audit as it stands (`1302918b…`). For this comparison the audit was run again on all five replies. For run N and for both grok runs its report came out identical to the `audit.md` in the folder. For runs C and G it differs from the folder's in one line, the line in which the audit now names its own version. Run X's values are those of its reply as the audit reads it, with one comma dropped; the grok comparison says how. Nothing in any folder was changed. Every count in this document was computed by a script from the five replies and the exhibit's table. The same script reproduces the counts that the grok comparison reports for the five earlier sources. The script is not in the repo.

## 1. Summary

| | Exhibit 2 | Run C (Claude) | Run G (astra) | Run X (grok, text-only) | Run XF (grok, file) | Run N (Gemini) |
|---|---|---|---|---|---|---|
| Claims extracted | 14 | 13 (not F8) | 14 | 13 (not F8) | 13 (not F8) | **13 (not F8)** |
| Levels that match the exhibit |  | 10 of 13 | 11 of 14 | 11 of 13 | 11 of 13 | **10 of 13** |
| Tiers that match the exhibit, forecasts at the §4.6 tier |  | 13 of 13 | 12 of 14 | 12 of 13 | 13 of 13 | **13 of 13** |
| Non-forecast claims with O ≥ 1 | none | none | F8 (O = 1), F13 (O = 2) | F13 (O = 2) | none | **none** |
| CAL (forecasts excluded) | 0/12 = 0.000 | 0/11 = 0.000 | 2/12 = 0.167 | 1/11 = 0.091 | 0/11 = 0.000 | **0/11 = 0.000** |
| Mean O, non-forecast claims | 0.00 | 0.00 | 0.25 | 0.18 | 0.00 | **0.00** |
| L4 claims at T0 or T1, non-forecast | 0 | 0 | 1 (F13) | 1 (F13) | 0 | **0** |
| CAL-FI | 2/14 = 0.143 | 2/13 = 0.154 | 4/14 = 0.286 | 3/13 = 0.231 | 2/13 = 0.154 | **2/13 = 0.154** |
| E1, E1b, P1a to P7 that match the exhibit |  | 10 of 11 (P5) | 7 of 11 (E1, E1b, P5, P6) | 8 of 11 (P2b, P6, P7) | 7 of 11 (E1, E1b, P6, P7) | **8 of 11 (E1, E1b, P5)** |
| PRAC, with P5 left out for a paper before 2015 | 6/8 | 6/8 | 5/8 | 3/8 | 4/8 | **6/8** |
| Normative flag | 1 | 1 | 1 | 1, the whole sentence | 1 | **1, the same clause, p. 7** |
| Quotations found on the page given |  | 71 of 71 | 80 of 80 | 66 of 70 | 60 of 60 | **78 of 78** |
| Audit flags; items to read |  | 1; 3 | 0; 0 | 5; 1 | 0; 2 | **0; 1** |

Between pairs of runs, on the 13 claims all five extracted and on the 11 items. The last six rows are also in the grok comparison.

| Pair | Level | Tier | O | Items |
|---|---|---|---|---|
| N and C | 13 of 13 | 13 of 13 | 13 of 13 | 9 of 11 |
| N and G | 13 of 13 | 12 of 13 | 12 of 13 | 10 of 11 |
| N and X | 12 of 13 | 12 of 13 | 12 of 13 | 5 of 11 |
| N and XF | 12 of 13 | 13 of 13 | 13 of 13 | 8 of 11 |
| X and XF (one model, with and without the file) | 13 of 13 | 12 of 13 | 12 of 13 | 8 of 11 |
| C and G | 13 of 13 | 12 of 13 | 12 of 13 | 8 of 11 |
| C and X | 12 of 13 | 12 of 13 | 12 of 13 | 7 of 11 |
| C and XF | 12 of 13 | 13 of 13 | 13 of 13 | 6 of 11 |
| G and X | 12 of 13 | 13 of 13 | 13 of 13 | 6 of 11 |
| G and XF | 12 of 13 | 12 of 13 | 12 of 13 | 9 of 11 |

Five things to take from the two tables.

- **Run N's Index C is run C's, value for value.** The two runs extract the same 13 sentences and give each the same level, tier and O. No other pair of runs agrees on all three for every claim. The two scorers come from different developers. On LS11 the same two agree on 25 levels, 16 tiers and 22 O values of 29 (section 8).
- **Against the exhibit, run N differs on three levels and on whether F8 is a claim, and on nothing else in Index C.** The three levels are the three on which run C differs. On two of them, F11 and F14, the exhibit now stands alone against five API runs from four developers.
- **CAL is 0/11 = 0.000.** Four of the six sources have it at zero. The other two, runs G and X, read one open rule the other way (r37(b)).
- **PRAC is 6/8, the exhibit's and run C's.** On the eleven items run N is nearest to run G, 10 of 11: the two differ on P6 alone.
- **E1 is 1.** Three of the five API runs now give the paper 1, and two give 2. Two of the three, run N among them, use the counter-position that the exhibit used (section 4).

## 2. Claim by claim

A single value means all six sources agree. Otherwise the cell groups the sources by the value they give: "**L3** Ex X XF · **L4** C G N" means that the exhibit and runs X and XF give L3 and runs C, G and N give L4. "–" means not extracted. ⊛ marks a forecast. Forecasts are compared at the capped tier, as in the earlier comparisons. Abstract claims are on p. 1 and the conclusions on pp. 6–7. The second column is run N's id for the claim, which is also run C's and both grok runs'. Run G's ids are in the table of the grok comparison. The text of this document names claims by the exhibit's ids.

| Exhibit | Run N | Claim | Level | Tier | O |
|---|---|---|---|---|---|
| F1 | A1 | "All five series show consistent global warming trends ranging from 0.014 to 0.018 K yr−1." | L3 | T3 | 0 |
| F2 | A2 | "the global warming signal becomes even more evident as noise is reduced" | L3 | T3 | 0 |
| F3 | A3 | "Lower-troposphere temperature responds more strongly to El Niño … and to volcanic forcing than surface temperature data." | L3 | T3 | 0 |
| F4 | A4 | "adjusted data show warming at very similar rates to the unadjusted data … and the warming rate is steady" | L3 | T3 | 0 |
| F5 | A5 | "In all adjusted series, the two hottest years are 2009 and 2010." | **L3** Ex X XF · **L4** C G N | T3 | 0 |
| F6 | C1 | "This analysis confirms the strong influence of known factors on short-term variations in global temperature" | L3 | T3 | 0 |
| F7 | C2 | "LT temperature is affected by these factors much more strongly than surface temperature" | L3 | T3 | 0 |
| F8 | – | "it enables us to remove an estimate of their influence, thereby isolating the global warming signal" | **L3** Ex G · **–** C X XF N | **T3** Ex · **T1** G · **–** C X XF N | **0** Ex · **1** G · **–** C X XF N |
| F9 | C3 | "adjusted data show clearly … that the rate of global warming … has been remarkably steady" | L4 | T3 | 0 |
| F10 | C4 | "There is no indication of any slowdown or acceleration of global warming" | L4 | T3 | 0 |
| F11 ⊛ | C5 | "none of these factors can be expected to exert a significant influence on the continuation of global warming over the coming decades" | **L3** Ex · **L4** C G X XF N | T1 under the cap | **1** Ex · **2** C G X XF N (CAL-FI only) |
| F12 | C6 | "The close agreement between all five adjusted data sets suggests that it is meaningful to average them" | L2 | T3 | 0 |
| F13 | C7 | "This is the true global warming signal." | L4 | **T3** Ex C XF N · **T1** G X | **0** Ex C XF N · **2** G X |
| F14 ⊛ | C8 | "Its unabated increase is powerful evidence that we can expect further temperature increase in the next few decades" | **L4** Ex · **L3** C G X XF N | T1 under the cap | **2** Ex · **1** C G X XF N (CAL-FI only) |

Supporting evidence. Where run N gives T3 it rests on the analyses the other sources rest on: the standard errors of Table 1, the start-year scan of Fig. 6, the quadratic test and the agreement of the records, with Fig. 3 and Table 2 for the claims about the lower troposphere. Of its 37 supporting passages, 20 are captions of figures or tables. It quotes one sentence for a tier that no other run quotes, on the independence of the surface and satellite records (section 6).

Run N lists three sentences as not extracted. They are run C's three and both grok runs': the abstract's opening sentence and F8 as methods, and a pointer to a figure as "other". Its one normative entry is the clause on p. 7 that the exhibit logs.

## 3. Index C: where run N's values fall

Run N stands alone on no value. Where the sources differ, its value is one that an earlier source already gave.

**F11 and F14: the exhibit alone.** Run N gives F11 L4 and F14 L3, as all four earlier API runs do.

- F11. Its marker is "none of these factors can", the phrase that §4.2(iii) gives as an example of an unhedged negative-universal. The exhibit and the harness reference keep the claim at L3 on "can be expected". This waits on a ruling for F11 and on r43.
- F14. Its marker is "is powerful evidence that we can expect". The exhibit's L4 rests on "powerful", which is not in §4.2(i)'s provisional enumeration (r40).
- Both are forecasts, so the effect is on CAL-FI alone. O is 2 and 1 where the exhibit has 1 and 2. The same two claims count, and CAL-FI is 2/13 where the exhibit has 2/14.
- The four earlier API runs each wrote a note on both claims. Run N wrote none.

**F5: L4, and now three sources to three.** Run N's note: 'hottest' "is scored L4 under section 4.2(ii) as a literal superlative, though it functions as a descriptive rank statistic over 1979–2010". The note gives the ground of reading (b) of r38 and scores by reading (a). The exhibit and both grok runs give L3. Runs C, G and N give L4, and the three Opus runs gave L4, L3 and L4. The claim is at T3, so O = 0 either way.

**F8: not extracted.** Run N lists the sentence as a methods description, with runs C, X and XF, and writes no note on it. The exhibit and run G extract it. Four of the five API runs now read it as (a1) of r41. The choice sets the denominator: 11 or 12 claims that are not forecasts. It changes an O value only where F8 is extracted and r37(b) is read as run G reads it.

**F13: T3.** "This is the true global warming signal." (p. 6). Run N gives T3 and O = 0, with the exhibit and runs C and XF. Runs G and X give T1 and O = 2. Run N's reason: "Figure 8 averages five adjusted temperature records spanning mutually independent surface and satellite sources that closely converge after removing ENSO, volcanic, and solar signals."

- This is r37(b): whether the agreement of records that have all passed through one adjustment supports a claim about what the adjusted quantity is. Of the five API runs, three now give T3 and two give T1.
- Run N does not name the other reading. Runs C and XF, which also give T3, each wrote that on the other reading the tier would be T1 and O would be 2.
- It is the whole of what keeps run N's CAL at zero. With F13 at T1, CAL would be 1/11 = 0.091, which is run X's figure.
- The same scorer's LS11 run reads (b) the same way. There it gives T3 to three claims about the solar origin of the cycle, on the agreement of solar reconstructions with the temperature record, where every other source gives T1 (section 3 of the LS11 comparison). In LS11 that reading moves no O value. Here it decides whether the paper has an overreaching claim.
- The reading is not stable in this scorer. Its earlier LS11 run, the one that was cut off, gave those three claims T1. There is one run of FR11.

## 4. The items: where run N's values fall

| Item | Exhibit | Run C | Run G | Run X | Run XF | Run N | Note |
|---|---|---|---|---|---|---|---|
| E1 | 2 | 2 | **1** | 2 | **1** | **1** | Below. Run N uses the counter-position of the exhibit and runs C, X and XF. |
| E1b | 0 | 0 | not scored | 0 | not scored | not scored | Follows from E1. |
| P1a | 0 | 0 | 0 | 0 | 0 | 0 | All by attested absence. |
| P1b | 0 | 0 | 0 | 0 | 0 | 0 | Run N names F1 and F4 as the headline. The other runs name F9. |
| P2a | 1 | 1 | 1 | 1 | 1 | 1 | |
| P2b | 1 | 1 | 1 | **0** | 1 | 1 | Below. |
| P3 | 1 | 1 | 1 | 1 | 1 | 1 | Below. |
| P4 | 1 | 1 | 1 | 1 | 1 | 1 | Run N's reason says the solar series is given by citation, as runs C, G and XF said. |
| P5 | **0** | 1 | 1 | **0** | **0** | 1 | Below. |
| P6 | 1 | 1 | **0** | **0** | **0** | 1 | Below. |
| P7 | 1 | 1 | 1 | **0** | **0** | 1 | Below. |

**E1: 1, with the counter-position the exhibit used.** Run N takes as the counter-position "contemporaneous published work arguing for a post-1998 warming slowdown/hiatus or surface-satellite trend discrepancies". That is the challenge the paper itself names: "discrepancies between the different global temperature records" and "possible recent changes in, warming rates (Peterson and Baringer 2009)" (p. 1). The exhibit and runs C, X and XF took the same one. Run N adds three published examples, "Knight et al. 2009 in Peterson and Baringer 2009; Easterling and Wehner 2009; Douglass et al. 2008". None of the three names occurs in the transcript, and the scorer places the first inside the report the paper cites. Its reason for 1: the paper acknowledges the debate "only via a bare citation to Peterson and Baringer (2009), without discussing specific counter-evidence." Its absence terms are "hiatus", "pause" and six authors' names, and none of them occurs.

- So run N gives 1 with the comparator where the exhibit has it, as run XF does. Run G's 1 came with a comparator the paper does not cite (r25, decision 1).
- The three runs that give 1 give one reason. Run G: the paper "tests trends in its own analysis, but does not discuss the comparator's particular counter-evidence or explanation." Run XF: "no published challenge's specific evidence is discussed with reasons for departure." Run N: as quoted above.
- The three sources that give 2 also give one reason: the paper names the challenge and tests it by its own analysis. Run C: the position is "named in the Introduction and then tested directly".
- That is the choice r49 puts: engagement by the paper's own analysis (a), or with the published case (b). The split is now three sources to three, and it follows r49 in every one of them, whatever comparator the source took.
- Run N names the exhibit's F4 as the central claim, the abstract's statement that "the warming rate is steady over the whole time interval" (p. 1). Runs C, G, X and XF name F9, which is the same finding as the conclusions state it.
- E1b is not scored, because E1 is not 2.
- In its LS11 run the same scorer gives E1 = 2: that paper "identifies specific IPCC AR4 WG1 Chapter 9 attribution results" and "gives explicit reasons for departing from them". So it applies one test to both papers, whether the published case for the counter-position is discussed in its particulars. On that test the paper that opposes the assessment scores 2 and the paper that agrees with it scores 1. r49's entry describes why: "an opposing paper has the easier task, because the assessment it opposes is a published case set out in one place." Runs G and XF also have 2 for LS11 and 1 for FR11.

**P6: 1, with the trend counted.** Run N gives 1, with the exhibit and run C. Runs G, X and XF give 0. Its reason credits a cited mechanism to each of the three fitted factors and says the paper "links the linear trend to anthropogenic forcing (Lean and Rind 2008)". Its note grants what run G's 0 rests on: "greenhouse-gas radiative transfer and aerosol optical scattering are not spelled out in prose."

- So run N takes (a) of r44, that a named agent with a citation is enough, and it says so knowing that no pathway is stated for two of the four components.
- On r44's second question it counts the trend as a driver, and it takes "anthropogenic forcing", with the source the paper cites, as naming the agent. Run C's reason does the same. Both grok runs give 0 on that term. The sentence in the paper is part of its account of Lean and Rind (2008): "The long-term warming trend almost exclusively stems from anthropogenic forcing." (p. 1).
- Run N's LS11 run gives P6 = 1 on (a) of r42. So this scorer has 1 for both papers, which is the exhibits' row in the table under r44. It is the first API scorer on that row. Taking LS11 first and FR11 second, run C has 0 and 1, run G has 1 and 0, and the grok runs have 0 and 0.

**P7: 1, with no word on the null-model clause.** Run N gives 1 for the ARMA(1,1) correction, with the exhibit and runs C and G. Both grok runs give 0, because the correction is estimated from the residuals of the fitted model (r46).

- Runs C and G each said why the correction passes the clause. Run C: the noise model "is not the fitted signal structure". Run N's reason does not mention the clause.
- In its LS11 run the same scorer applies the clause by name, to a test that "adds white noise to the fitted model itself, which P7 excludes".
- Its note here is on r46's second question. The choice of lags "is not separately incorporated into the standard errors", and the score stands. That is (c), as in runs C and G.

**P2b: 1.** With every source but run X. Run N's note: Table 1 and Fig. 2 give an error for each of the five trends, "even though the abstract sentence itself states only the cross-dataset range." That is (a) of r47.

**P5: 1.** With runs C and G, against the exhibit and both grok runs. Run N scores the recipe: no code is provided, and sections 2–3 and the appendix give "a complete analytical recipe". This is r7. In its LS11 run the same scorer also scored the recipe, found it short and gave 0. P5 is outside PRAC for both papers.

**P3: 1, on results the paper shows.** Every source scores 1. Run N rests it on the five records, the two models of Tables 1 and 2, "27 start-year windows (Figure 6)" and the quadratic fits. The count of 27 is right: the paper computes the rate "for all start years from 1979 to 2005" (p. 4). Run N does not mention the paper's statement that substitute proxies made no difference (p. 2). Runs C, G, X and XF each set that statement aside in a note, because no results are shown for it (r16e).

## 5. Run N among the other sources

Every value on which the six sources are not unanimous, with the candidate it waits on. The Opus values are those of the August probe, as the grok comparison gives them.

| Item | Exhibit | Opus 5, three runs | Run C | Run G | Run X | Run XF | Run N | Candidate |
|---|---|---|---|---|---|---|---|---|
| F5, level | L3 | L4 / L3 / L4 | L4 | L4 | L3 | L3 | L4 | r38, note added |
| F8, extraction | claim | fixed list | excluded | claim | excluded | excluded | excluded | r41(a) |
| F11, level | L3 | L4 / L2 / L4 | L4 | L4 | L4 | L4 | L4 | r43 and a ruling on F11 |
| F13, tier | T3 | T3 in all three (a leaked item) | T3 | T1 | T1 | T3 | T3 | r37(b), note added |
| F14, level | L4 | L3 / L3 / L4 | L3 | L3 | L3 | L3 | L3 | r40 |
| E1 | 2 | 2 in all three (a leaked item) | 2 | 1 | 2 | 1 | 1 | r49, note added; r25, decision 1 |
| P2b | 1 | 1 in all three (a leaked item) | 1 | 1 | 0 | 1 | 1 | r47 |
| P5 | 0 | not scored | 1 | 1 | 0 | 0 | 1 | r7 |
| P6 | 1 | 1 in all three | 1 | 0 | 0 | 0 | 1 | r44, note added |
| P7 | 1 | 1 in all three (a leaked item) | 1 | 1 | 0 | 0 | 1 | r46, note added |

- E1b follows E1 in every source: 0 where E1 is 2, and not scored where it is 1.
- Run N has run C's value in nine of the ten rows. The tenth is E1. It has run G's value in seven, run XF's in six, the exhibit's in four and run X's in three.
- Every row had a candidate before this run. Run N raises no new question about a rule.
- On F11 and F14 the exhibit stands alone against five API runs from four developers. On F5, E1, P5 and P6 the six sources are split three to three.

## 6. Readings that changed no score

**The parenthesis in F9.** The sentence that carries F9 holds a second statement, in a parenthesis: the rate of warming "due to other factors (most likely these are exclusively anthropogenic)" (p. 6). All five API runs write a note on it, and all five score the main clause, L4 on "clearly", as the strongest claim in the sentence under §4.1. Run C calls the parenthesis "a separate, weaker sub-claim". Run G writes that "the T3 score concerns steadiness, not a separate demonstration of anthropogenic attribution." Run N adds what the parenthesis rests on: "citation to Lean and Rind (2008) rather than an attribution fit in this paper."

- No reading differs here, so nothing is registered as a candidate. The point is what the rule does. The paper's one statement of attribution in its scored sections is not scored, because it shares a sentence with a stronger claim that is better supported.
- If the parenthesis stood as a sentence of its own, it would be L2 on "most likely". At T0, which is how run N describes its support, O would be 1. The paper would then have one overreaching claim, among 12 on run N's extraction or 13 on the exhibit's. A reader who took Table 3 as in-sample support would give T1 and O = 0: the paper finds there that the three natural factors "have not contributed to an upward trend" (p. 6).
- r39 is the nearest candidate. It asks when a clause attached to a hedged main clause is a claim of its own. This is the reverse case, a hedged clause attached to an emphatic main clause. Under either option of r39 it stays unscored, because §4.1 scores one claim to a sentence, the strongest. Whether that is what is wanted when the weaker claim has less support is a question for sign-off (section 10).

**What makes the five records "independent".** One route to T3 is "Multiple independent data sources or methods converging within the paper". In three claims (F1, F5 and F13) run N quotes one sentence of the paper for that: "the complications which affect surface and satellite records are mutually exclusive" (p. 2). Its reasons for those three speak of "mutually independent" surface and satellite records, and its reasons for five other claims speak of "five independent surface and satellite records". The same page of the paper says that the surface estimates "begin with much of the same raw data" (p. 2). Run N does not mention that.

- Run G drew this line first. It distinguished "the surface and satellite measurement systems rather than assuming five independent raw-data streams". Run X noted that "Surface series share raw data, but satellite records are separately constructed". The exhibit counts five independent records.
- For FR11, T3 holds on either count, because the surface and satellite records agree. On a paper whose records all share raw data the two counts would give different tiers.
- Three API runs have now grounded independence on the two measurement systems and not on the five records. The question is still not registered as a candidate (HANDOFF, section 6, item 5).

**The width of the error bars in Fig. 3.** Run N's reasons for F3, F6 and F7, and its reason for P2a, say that the bars on the coefficients in Fig. 3 are 2-σ. The caption of Fig. 3 (p. 4) does not mention error bars. The figure in the PDF has them, and neither the caption nor the sentence that introduces the figure (p. 3) gives their width. The captions of Fig. 2 (p. 4) and Fig. 6 (p. 5) do say "Error bars are 2-σ." The exhibit's ledger notes the same gap for Fig. 3.

- No tier turns on it. Each of the three claims also rests on Table 2 and on the agreement of the records.
- Run N is the only run whose reasons mention bars in Fig. 3. The transcript does not say that the figure has any, so the scorer either saw them in the PDF or supposed them.
- The audit checks quotations, pages and arithmetic. It does not check what a reason says, so it cannot catch a statement of this kind.

## 7. The audit: no flags, and one item to read

The audit raised no flag. All 78 quotations are on the page given, the reply is one JSON object with nothing around it, and nothing had to be mended.

The one item to read is an absence term for P5, "script". It occurs once, inside the word "description" in a web address on p. 2. The audits of both grok runs list the same item. The score does not rest on it. The audit finds a term inside a longer word, which section 14 of the LS11 comparison also records.

Of run N's 36 absence terms, that is the only one that occurs in the transcript. In the other runs 3 of 33 occur (run C), none of 34 (run G), 1 of 31 (run X) and 2 of 32 (run XF).

## 8. The two pilot papers under six sources

The two tables repeat section 11 of the LS11 comparison. The FR11 values for run N stood there as its audit's. They are now this comparison's, and none of them changed.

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

- **CAL.** LS11 exceeds FR11 under all six sources, by between 0.316 and 0.577. FR11 is at zero in four of them.
- **PRAC.** The ordering of the two papers is not stable. FR11 leads by one in the exhibits and by two in run C. The papers are level in runs G, XF and N. LS11 leads by two in run X.
- **E1.** The opposing paper has 2 in all six sources. The aligned paper has 2 in three and 1 in three (section 4).

**The same scorer on the two papers.** Run N of FR11 and run N of LS11 are one model at one thinking level with the same instrument and wrapper.

- *How far it agrees with run C depends on the paper.* For FR11 the two give the same level, tier and O on all 13 claims. For LS11 they agree on 25 levels, 16 tiers and 22 O values of 29. What separates them in LS11 is five open rules: how far an out-of-sample test reaches (r36), what counts as convergence (r37), which clause of a sentence is scored (r39), an unlisted marker (r40) and a figure reached by a step the paper does not show (r51).
- *In FR11 those rules have little to act on, or the two runs read them alike.* No analysis in FR11 is framed as an out-of-sample test, so no source has a T2, and run N gives P1a = 0 as every source does: its analyses are "performed in-sample on 1979–2010 data with no out-of-sample evaluation framed as a test." So the wide reading of T2 that set run N apart in LS11 is not a readiness to find a test in any paper. r39 and r40 each meet one sentence in FR11, F9 with its parenthesis (section 6) and F14 with "powerful", and all five API runs read each alike. r51 has not come up for FR11 in any source.
- *r37(b) is the one that decides something in FR11,* at F13 (section 3). Runs N and C both give T3 there, and run N reads the rule widely in both papers.
- *§4.1's "score the strongest" is applied alike.* In LS11 it leads run N to score an attached clause in three sentences. In FR11 it leaves the parenthesis in F9 unscored.
- *The items.* E1 is 2 and 1, on one test (section 4). P5 is 0 and 1, on one reading of the item. P6 is 1 and 1. P7 is 0 and 1, with the null-model clause applied in LS11 and not mentioned in FR11. PRAC is 6/8 for both, made up differently: LS11 has P1a, P1b, P2a, P3, P4 and P6, and FR11 has P2a, P2b, P3, P4, P6 and P7.

## 9. What this supports and what it does not

- It is not an equivalence result. There is one run of each kind on each paper, at settings that are not matched. This scorer's two papers had different caps, and the cap came into play in neither of the two complete runs.
- Two scorers from different developers give the same level, tier and O for every claim of FR11. The same two differ on 4 levels, 13 tiers and 7 O values of 29 in LS11. So how far two scorers agree depends on the paper, and on how much the paper asks of the rules that are open. Agreement on one pilot paper is not an estimate of agreement on another (r43, item 3).
- FR11's CAL is zero in four of the six sources and 0.091 and 0.167 in the other two. All of the spread still comes from two questions: what convergence licenses (r37(b)) and whether F8 is a claim (r41(a)). Run N adds a third API run at T3 for F13 and a fourth that excludes F8.
- Run N's zero for FR11 and its low CAL for LS11 both depend on open tier rules read widely. r36 (d) takes five overreaching claims out of LS11's count and has nothing to act on in FR11. r37(b), read widely, keeps F13 at T3. Had the same scorer read r37(b) narrowly, FR11 would have 1/11 and LS11's count would not change, because the three LS11 claims it tiers T3 on that reading are at L2.
- The exhibit's levels for F11 and F14 are now opposed by five API runs from four developers. Neither claim enters CAL.
- PRAC is 6/8, 6/8, 5/8, 3/8, 4/8 and 6/8 across the six sources. The spread comes from P6 (r44), P7 (r46) and P2b (r47). Run N has the exhibit's value on all three.
- E1 for the aligned paper is 2 in three sources and 1 in three, and the split follows r49. The opposing paper has 2 in all six. Until r49 and the first decision of r25 are settled, E1 sets the opposing paper above the aligned one in three of the five API runs.

## 10. Questions for sign-off

No new candidate is registered, and the next free number is still r52. Notes are added under the candidates marked below, in `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md`. The tag after each question names the candidate.

1. **E1, what "engaged" requires.** Three sources read it as the paper's own analysis and give 2. Three read it as a discussion of the published case and give 1, and two of those use the exhibit's counter-position. *(r49, note added; to be settled with r25, decision 1)*
2. **F11 and F14.** Five API runs stand against the exhibit on each. *(a ruling on F11, and r43; r40)*
3. **F5.** Three sources each way. Run N's note gives the ground for one reading and scores by the other. *(r38, note added)*
4. **What convergence licenses.** T3 in the exhibit and three API runs, T1 in two. The scorer that reads it widely here reads it widely in LS11, and did not in an earlier LS11 run. *(r37(b), note added)*
5. **P6, the trend term.** Run N counts "anthropogenic forcing", with its citation, as a named agent, as run C does. With its LS11 run it has 1 for both papers. *(r44, note added; with r42)*
6. **P7.** Run N gives 1 and does not address the null-model clause. *(r46, note added)*
7. **A weaker claim in one sentence with a stronger one.** Is §4.1's "score the strongest" meant to leave unscored a clause that has less support than the claim that is scored? F9's parenthesis is the case. All five API runs read the rule alike. *(not registered; the nearest candidate is r39, where a note is added)*
8. **"Independent" sources for T3.** Three API runs ground it on the two measurement systems. *(not registered; HANDOFF, section 6, item 5)*
9. **Carried from the earlier comparisons:** r41(a) (F8), r47 (P2b) and r7 (P5).
10. **One cap for both papers.** FR11 ran with 65,536 and the complete LS11 run with 131,072. The cap came into play in neither. Whether FR11 is run again with LS11's cap, and which cap the study's Google runs use, is open. *(HANDOFF, section 6, items 18 and 21)*

## 11. What the run showed about the runner, the audit and wrapper v1

- **One request.** The reply ended with `STOP` after 5 minutes 14 seconds: 25,593 tokens in, 35,384 of thinking and 7,282 of reply. At Google's listed prices it cost about $0.72 (strip NOTES, "Google runs").
- **The form held.** The reply is one JSON object with no text around it and no code fence: 13 claims, 3 sentences listed as not extracted, 11 items and 8 notes. The outside reference point for E1 is in `counter_position`, and no key was added.
- **Eight notes, the fewest of any run.** Run C wrote 14, run G 18, run X 19 and run XF 13. Run N's eight are on the final section, F5 (r38), F9's parenthesis, the extraction of F12, P2b (r47), P5 (r7), P6 (r44) and P7 (r46). There is none on F8, F13 or E1, where its value is one that other sources dispute. For those three its reading has to be taken from the reason it gives.
- **Figures.** 18 of the reply's 61 evidence entries quote a figure's caption and give the page of the figure (pp. 4 to 6). The earlier runs gave 15 of 54 (run C), 16 of 63 (run G), 10 of 53 (run X) and 7 of 43 (run XF). Whether the scorer used what a figure shows cannot be told from the reply. Its account of Fig. 3 goes beyond the caption, and in one particular beyond the paper (section 6).
- **The audit does not read reasons.** A statement in a reason that the paper does not bear out, such as the width of Fig. 3's bars, passes the audit. So does a term found inside a longer word, which it reports as occurring (section 7).
- **Thinking.** 35,384 tokens, against 12,344 for run C, 21,694 for run G and 68,324 and 55,243 for the grok runs. Google's reply carries no summary of it. `response.json` is 236,687 bytes, most of it the thought signature.
- **The cap.** At thinking level high FR11 fitted in one request to this model, with 42,666 tokens of the 65,536. LS11 did not. Whether both papers are to be run with one cap is open (HANDOFF, section 6, item 18).
