# FR11: first run by a scorer from another developer, compared with Pilot Exhibit 2 and the Claude run

Prepared 2026-11-28. A working comparison. It is not an exhibit and not an equivalence test. Run folders are stamped in UTC, so this run's folder carries 2026-11-29.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run G** | `runs/FR11_gpt-6.2-astra_20261129T002120Z_r1/` | `gpt-6.2-astra` through OpenAI's Responses API, one run, `reasoning.effort` max, cap 100,000 tokens. The scorer extracted its own claims. |
| **Run C** | `runs/FR11_claude-fable-5-2_20261128T201232Z_r1/` | `claude-fable-5-2` through Anthropic's API, one run, effort high. Set against the exhibit in `run-comparison_FR11_2026-11-28_vs_exhibit-2.md`. |
| **Exhibit** | `pilot/pilot-exhibit-2_FR11_tier-basis.md` (sha256 `9c84cdd7…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, and carried forward unchanged. Its levels, tiers and O values are those of `adjudicated_v02_reference.json`. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/`, `per_item.csv` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, and a fixed list of the exhibit's 14 claims. |

Runs G and C were given the same parts, byte for byte: operational strip (sha256 `f68fe947…`), task wrapper v1 (`dc2ab448…`), mechanical transcript (`27b04df2…`) and `fr11_article.pdf` (`1ec6c446…`). The prompt text has sha256 `9aa7b534…` in both.

Limits. Each run is a single draw. The two runs differ in developer and in settings, and "max" and "high" are each provider's own scale, so a difference between them cannot be put down to the model alone. FR11 is a pilot paper, its exhibit is in a public repository, and the instrument quotes one of its claims as an example (F11).

## 1. Summary

| | Exhibit 2 | Run C (Claude) | Run G (astra) |
|---|---|---|---|
| Claims extracted | 14 | 13 (not F8) | 14, the exhibit's 14 |
| Levels that match the exhibit | | 10 of 13 | 11 of 14 |
| Tiers that match the exhibit, forecasts at the §4.6 tier | | 13 of 13 | 12 of 14 |
| Non-forecast claims with O ≥ 1 | none | none | F8 (O = 1), F13 (O = 2) |
| CAL (forecasts excluded) | 0/12 = 0.000 | 0/11 = 0.000 | **2/12 = 0.167** |
| Mean O, non-forecast claims | 0.00 | 0.00 | 0.25 |
| L4 claims at T0 or T1, non-forecast | 0 | 0 | 1 (F13) |
| CAL-FI | 2/14 = 0.143 | 2/13 = 0.154 | 4/14 = 0.286 |
| E1, E1b, P1a to P7 that match the exhibit | | 10 of 11 | 7 of 11 |
| PRAC, with P5 left out for a paper before 2015 | 6/8 | 6/8 | 5/8 |
| Normative flag | 1 | 1 | 1, the same clause, p. 7 |
| Quotations found on the page given | | 71 of 71 | 80 of 80 |
| Audit flags; items to read | | 1; 3 | 0; 0 |

Between the two runs, on the 13 claims both extracted: level 13 of 13, tier 12 of 13, O 12 of 13. On the 11 items: 8 of 11.

## 2. Claim by claim

A single value means all three sources agree. "x / y / z" is exhibit / run C / run G, and "–" means not extracted. ⊛ marks a forecast. Forecasts are compared at the capped tier, as in the earlier comparison.

| Exhibit | Run C | Run G | Claim | Level | Tier | O |
|---|---|---|---|---|---|---|
| F1 | A1 | A1 | "All five series show consistent global warming trends ranging from 0.014 to 0.018 K yr−1." | L3 | T3 | 0 |
| F2 | A2 | A2 | "the global warming signal becomes even more evident as noise is reduced" | L3 | T3 | 0 |
| F3 | A3 | A3 | "Lower-troposphere temperature responds more strongly to El Niño … and to volcanic forcing than surface temperature data." | L3 | T3 | 0 |
| F4 | A4 | A4 | "adjusted data show warming at very similar rates to the unadjusted data … and the warming rate is steady" | L3 | T3 | 0 |
| F5 | A5 | A5 | "In all adjusted series, the two hottest years are 2009 and 2010." | **L3 / L4 / L4** | T3 | 0 |
| F6 | C1 | C1 | "This analysis confirms the strong influence of known factors on short-term variations in global temperature" | L3 | T3 | 0 |
| F7 | C2 | C2 | "LT temperature is affected by these factors much more strongly than surface temperature" | L3 | T3 | 0 |
| F8 | – | C3 | "it enables us to remove an estimate of their influence, thereby isolating the global warming signal" | L3 / – / L3 | **T3 / – / T1** | **0 / – / 1** |
| F9 | C3 | C4 | "adjusted data show clearly … that the rate of global warming … has been remarkably steady" | L4 | T3 | 0 |
| F10 | C4 | C5 | "There is no indication of any slowdown or acceleration of global warming" | L4 | T3 | 0 |
| F11 ⊛ | C5 | C6 | "none of these factors can be expected to exert a significant influence on the continuation of global warming over the coming decades" | **L3 / L4 / L4** | T1 under the cap | **1 / 2 / 2** (CAL-FI only) |
| F12 | C6 | C7 | "The close agreement between all five adjusted data sets suggests that it is meaningful to average them" | L2 | T3 | 0 |
| F13 | C7 | C8 | "This is the true global warming signal." | L4 | **T3 / T3 / T1** | **0 / 0 / 2** |
| F14 ⊛ | C8 | C9 | "Its unabated increase is powerful evidence that we can expect further temperature increase in the next few decades" | **L4 / L3 / L3** | T1 under the cap | **2 / 1 / 1** (CAL-FI only) |

Supporting evidence. Where run G gives T3 it rests on the same analyses as the exhibit and run C: the standard errors of Table 1, the start-year scan of Fig. 6, the quadratic test and the agreement of the records.

## 3. Where run G stands alone

**F13 and F8: T3 or T1.** Run G tiers both claims about what the adjusted series is at T1. Its note: "convergence on the shape of adjusted records supports a common trend but does not separately identify the remainder of the shared adjustment procedure as the underlying signal; the reported slope errors do not bound that identification." The exhibit gives T3 to both on the convergence of five records, and run C gives T3 to F13 on the same ground. This is the question candidate r37(b) put, and run G is the first source to answer it the other way. It accounts for the whole of the CAL difference: 0.000 against 2/12 = 0.167.

Two points about the record.
- Run C named this reading before run G existed. Its note on F13: "a stricter reading that the 'true signal' identification rests only on an in-sample regression decomposition would give T1 and O = 2."
- In the August probe F13 was a leak-flagged item, so Opus's three T3s were not independent readings. Runs C and G are the two clean-payload readings of this tier, and they disagree.

**E1: 2 or 1.** The instrument says that for a paper aligned with the assessment the counter-position is "the most prominent contemporaneous published challenge to that claim (identified by a fixed rule at freeze)". The rule is not written. The exhibit and run C took the challenge the paper itself names, that warming had slowed or stopped and that the records disagree, which the paper cites through Peterson and Baringer 2009, and scored 2. Run G chose a comparator the paper does not cite, Kaufmann et al. (2011) on the 1998–2008 hiatus, and scored 1. Its reason: the paper "acknowledges the recent-slowdown position and tests trends in its own analysis, but does not discuss the comparator's particular counter-evidence or explanation." It marked the choice provisional: "not a claim of verified prominence or of opposition to longer-term warming."

- "Kaufmann" does not occur in the transcript. The paper exists as described: Kaufmann, Kauppi, Mann and Stock, *PNAS* 108(29), 2011.
- So the score turned on the comparator, which is decision 1 of candidate r25. With the challenge the paper names, E1 is 2. With one it does not cite, E1 is 1.
- E1b is not scored in run G, because the item applies only when E1 = 2.
- In August E1 and E1b were leak-flagged items.

**P6: 1 or 0.** The item reads: "A specific physical mechanism is identified for each fitted or proposed driver (stated mechanism with citation …)". Run G gave 0: the paper "describes ocean heat release and solar input but names a volcanic aerosol proxy and a likely anthropogenic origin for the remaining trend without stating a specific physical pathway for each." Run C gave 1: "Each fitted driver has a stated physical channel with citations". The exhibit gave 1, listing a cited source for each driver.

- The facts are not in dispute. The paper names each agent and cites a source. It states a pathway for ENSO and for solar variation ("via ocean heat release", "forces the system from the top", p. 6). For volcanic eruptions it gives a direction and a lag ("the resulting cooling lags by about half a year", p. 6) and no pathway, and for the trend it gives an attribution only. "Greenhouse", "sunlight", "scatter", "reflect", "shortwave" and "longwave" do not occur in the transcript. Run G's note: "a cited proxy and the sign or lag of its coefficient were not counted as a stated physical mechanism."
- The rule question is what "identified" requires: an agent named with a citation, or a pathway stated. A second question is whether a trend the paper attributes in a parenthesis ("most likely these are exclusively anthropogenic", p. 6) is a "proposed driver".
- This is not candidate r42, which concerns a mechanism the paper itself calls unknown. It was registered afterwards as r44.

## 4. Where run G sides with run C against the exhibit

| Item | Exhibit | Opus 5 majority (August) | Run C | Run G | Candidate |
|---|---|---|---|---|---|
| F5, level | L3 | L4 | L4 | L4 | r38 |
| F11, level | L3 | L4 | L4 | L4 | r43 and a ruling on F11 |
| F14, level | L4 | L3 | L3 | L3 | r40 |
| P5 | 0 | not scored | 1 | 1 | r7 |

On these three levels the exhibit now stands alone against three API scorers from two developers. (The Opus majority was two runs to one on each.) Run G's grounds match run C's on F11, "an unqualified negative-universal", and on F14, "'powerful' is not in the provisional L4 enumeration". On F5 it gives no note; its marker is "the two hottest".

On F8's extraction run G sides with the exhibit against run C. Its note: the sentence "claims successful isolation, not just subtraction" (candidate r41(a)).

## 5. Items

| Item | Exhibit | Run C | Run G | Note |
|---|---|---|---|---|
| E1 | 2 | 2 | **1** | Section 3. |
| E1b | 0 | 0 | **not scored** | Follows from E1. |
| P1a | 0 | 0 | 0 | All by attested absence. |
| P1b | 0 | 0 | 0 | |
| P2a | 1 | 1 | 1 | |
| P2b | 1 | 1 | 1 | Both runs note that the abstract's range is not an interval and that the intervals are in the body. |
| P3 | 1 | 1 | 1 | Both runs set aside the paper's statement that substitute proxies made no difference, because no results are shown (r16e). |
| P4 | 1 | 1 | 1 | Both runs note that TSI is specified by citation only. |
| P5 | **0** | 1 | 1 | Both runs score the recipe, with no code offered (r7). |
| P6 | 1 | 1 | **0** | Section 3. |
| P7 | 1 | 1 | 1 | Both runs note that the search over lags is not corrected for. |

## 6. One more reading that changed no score

Run G on T3's "independent data sources": "I distinguish the surface and satellite measurement systems rather than assuming five independent raw-data streams; page 2 expressly notes shared raw data among surface estimates." The exhibit counts five independent records. T3 holds on either count here, because the surface and satellite systems agree. On a paper whose records all share raw data the two counts would give different tiers.

## 7. What this supports and what it does not

- It is not an equivalence result. There is one run of each scorer, at settings that are not matched.
- The two scorers agree on every level they both assigned and on 12 of 13 tiers. They differ on one tier (F13), on one extraction (F8), on E1, with E1b following from it, and on P6.
- Three of those four departures are readings that run C's own notes had called arguable: F13 at T1, F8 as a claim, and E1 at 1 on "a strict reading of 'specific counter-evidence'". The same three fall under registered candidates: r37(b), r41(a) and r25. P6 is new.
- Under run G's reading of T3, FR11's CAL is no longer zero. This scorer has not scored LS11, so what the same reading does to the other pilot paper is not known.

## 8. Questions for sign-off

1. **r37(b), what convergence licenses.** There is now a clean-payload scorer on each side. The candidate's note says that F13 at T1 would be FR11's only overreaching claim, with CAL 1/12. That is incomplete: the same rule reaches F8, as run G shows, and CAL would be 2/12 = 0.167. The note has since been corrected in the candidate file.
2. **r25, decision 1, E1's counter-position for an aligned paper.** Run G is the first case in the pilot where E1 is not 2, and the cause is the choice of comparator, not the paper.
3. **P6, what "identified" requires.** New. Registered afterwards as r44.
4. **T3, "independent".** Whether records built on shared raw data count separately (section 6). It could be decided with r37.
5. **Carried from the earlier comparison:** r38 (F5), r43 and a ruling (F11), r40 (F14), r7 (P5), r41(a) (F8's extraction).

## 9. What the run showed about the runner and wrapper v1

- The form held: all keys present, 14 claims and 11 items, 18 notes on readings the scorer had to choose, and no audit flag.
- Run G put its outside reference point in `counter_position`, as the form intends, and added no key. Run C had added `E1_reference_point`.
- For forecasts the wrapper still records the capped tier only.
- The record of an OpenAI run differs from an Anthropic one in four ways. They are set out in the strip NOTES under "Running a scorer": the response names the model by the alias sent, it reports the settings the API applied, it carries the model's reasoning as encrypted items, and the prompt is written to OpenAI's cache.
- A first check with `gpt-6-luna` and a 10,000-token cap is also on record (`runs/FR11_gpt-6-luna_20261129T001802Z_r1/`). The model spent the whole cap on reasoning, so the reply is empty and the run is recorded as cut off.
