# LS11: the gpt-6.2-astra run compared with Pilot Exhibit 1 and the Claude run

Prepared 2026-11-28. A working comparison. It is not an exhibit and not an equivalence test. Run folders are stamped in UTC, so this run's folder carries 2026-11-29.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run G** | `runs/LS11_gpt-6.2-astra_20261129T005939Z_r1/` | `gpt-6.2-astra` through OpenAI's Responses API, one run, `reasoning.effort` max, cap 128,000 tokens. The scorer extracted its own claims. |
| **Run C** | `runs/LS11_claude-fable-5-2_20261128T203514Z_r1/` | `claude-fable-5-2` through Anthropic's API, one run, effort high. Set against the exhibit in `run-comparison_LS11_2026-11-28_vs_exhibit-1.md`. |
| **Exhibit** | `pilot/pilot-exhibit-1_LS11_tier-basis.md` (sha256 `330f45c9…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, with the 2026-08-28 erratum folded in. Its levels, tiers and O values are those of `adjudicated_v02_reference.json`. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/`, `per_item.csv` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, and a fixed list of the exhibit's 28 claims. |

Runs G and C were given the same parts, byte for byte: operational strip (sha256 `f68fe947…`), task wrapper v1 (`dc2ab448…`), mechanical transcript (`5479128a…`) and `loehlescafetta1206.5845v1.pdf` (`2b7b17d5…`). The prompt text has sha256 `a9266034…` in both.

Limits. Each run is a single draw. The two runs differ in developer and in settings, and "max" and "high" are each provider's own scale. LS11 is a pilot paper, its exhibit is in a public repository, and the instrument's level rules were written from it: §4.2(iii) quotes claims A3 and C7 verbatim, and several of its listed markers are the markers of LS11 claims.

## 1. Summary

| | Exhibit 1 | Run C (Claude) | Run G (astra) |
|---|---|---|---|
| Claims extracted | 28 | 29 | 31 |
| Levels that match the exhibit | | 27 of 28 | 27 of 28 |
| Tiers that match the exhibit | | 22 of 28 | 21 of 28 |
| O values that match the exhibit | | 24 of 28 | 24 of 28 |
| Non-forecast claims with O ≥ 1 | 15 | 14 | 14, the same 14 as run C |
| CAL (forecasts excluded) | 15/26 = 0.577 | 14/27 = 0.519 | 14/29 = 0.483 |
| Mean O, all claims | 23/28 = 0.82 | 19/29 = 0.66 | 19/31 = 0.61 |
| L4 claims at T0 or T1 | 5 | 3 | 3, the same three |
| CAL-FI | 16/28 = 0.571 | 14/29 = 0.483 | 14/31 = 0.452 |
| E1, E1b, P1a to P7 that match the exhibit | | 9 of 11 (P5, P6) | 10 of 11 (P5) |
| PRAC, with P5 left out for a paper before 2015 | 5/8 | 4/8 | 5/8 |
| Normative flag | 1 | 1 | 1, the same sentence, p. 20 |
| Quotations found on the page given | | 114 of 114 | 143 of 144 |
| Audit flags; items to read | | 0; 11 | 1; 24 |

Between the two runs, on the 29 claims both extracted: level 29 of 29, tier 28 of 29, O 29 of 29. On the 11 items: 10 of 11.

The two runs find the same 14 overreaching claims with the same O values. Their CAL differs only in the denominator: run G extracted two more sentences, neither of them an overreach.

## 2. Claim by claim

A single value means all three sources agree. "x / y / z" is exhibit / run C / run G, and "–" means not extracted. ⊛ marks a forecast.

| Exhibit | Run C | Run G | Claim | Level | Tier | O |
|---|---|---|---|---|---|---|
| A1 | A1 | A1 | "the residuals showed an approximate linear upward trend after 1942" | L3 | T2 | 0 |
| A2 | A2 | A2 | "The resulting full natural plus anthropogenic model fits the entire 160 year record very well." | L3 | T1 | 1 |
| A3 | A3 | A3 | "Residual analysis does not provide any evidence for a substantial cooling effect due to sulfate aerosols from 1940 to 1970." | L4 | **T1 / T2 / T2** | **2 / 1 / 1** |
| A4 | A4 | A4 | "The cooling observed during that period may be due to a natural 60-year cycle" | L1 | **T1 / T2 / T2** | 0 |
| A5 | A5 | A5 | "New solar activity proxy models are developed that suggest a mechanism for both the 60-year climate cycle" | L2 | T1 | 0 |
| A6 | A6 | A6 | "the anthropogenic contribution to climate change since 1970 should be around half of that previously claimed by the IPCC" | L2 | T1 | 0 |
| A7 ⊛ | A7 | A7 | "A 21st Century forecast suggests that climate may warm less than 1 ºC by 2100." | L1 | T1 | 0 |
| C1 | C1 | C1 | "we have argued that the global surface instrumental temperature record, as well as longer term records, contain a quasi 60-year natural cycle" | L2 | **T1 / T3 / T3** | 0 |
| C2 | C2 | C2 | "This cycle may be associated with a low frequency modulation of the ocean oscillations" | L1 | **T1 / T1 / T3** | 0 |
| C3 | C3 | C3 | "It appears to be present in solar and astronomical records as well" | L2 | T1 | 0 |
| – | – | C4 | "Better solar irradiance models or alternative solar system direct forcings [Scafetta, 2010] may be required to find a perfect match." | – / – / L1 | – / – / T0 | – / – / 0 |
| C4 | C4 | C5 | "this quasi 60-year cycle observed in the temperature record likely has an astronomical/solar and, therefore, natural origin" | L2 | T1 | 0 |
| C5 | C5 | C6 | "it is clearly detected in the global surface instrumental records [Scafetta, 2010]" | L4 | T1 | 2 |
| – | – | C7 | "The projected rate of temperature increase due to human influences in our analysis suggests a value for climate sensitivity." | – / – / L2 | – / – / T1 | – / – / 0 |
| C6 | C6 | C8 | "the anthropogenic warming resulting from doubled forcing would be two to three times less" | L3 | T1 | 1 |
| C7 | C7 | C9 | "these climate models are not able to reproduce decadal and multi-decadal natural cycles [Scafetta, 2010]" | L4 | T0 | 3 |
| C8 | C8 | C10 | "We showed that the Hadley global anomaly data from 1850 to 1950 are matched closely by a periodic model" | L3 | T1 | 1 |
| C9 | C9 | C11 | "The residuals from this model after 1950 are strictly linear" | L4 | **T1 / T2 / T2** | **2 / 1 / 1** |
| C10 | C10 | C12 | "our full model (natural plus anthropogenic effects after 1942) closely matched the full 160-year record" | L3 | T1 | 1 |
| C11 | C11 | C13 | "It had far higher pattern accuracy than any traditional analytical computer general circulation climate model output." | L4 | T0 | 3 |
| C12 | C12 | C14 | "We further found no clear evidence for a significant cooling effect due to troposphere aerosols" | L2 | **T1 / T2 / T2** | 0 |
| C13 | C13 | C15 | "we can see that more than half of the warming since the 1970s is the result of the timing of the upturn" | L3 | T1 | 1 |
| C14 | C14 | C16 | "Our empirical model further predicts a lack of warming since about 2000, in contrast to IPCC models" | L3 | T1 | 1 |
| C15 | C15 | C17 | "we have shown that the effect of natural oscillations is critical for proper assessment of anthropogenic impacts" | L3 | T1 | 1 |
| C16 | C16 | C18 | "If the rapid increase … is due partially to natural cycles, then any model-based estimate of climate sensitivity … will be too high" | Conditional | link | 0 |
| – | C17 | C19 | "The same applies to attribution studies that focus on these decades." | – / Conditional / Conditional | – / link / link | – / 0 / 0 |
| C17 | C18 | C20 | "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends." | L3 | T1 | 1 |
| C18 | C19 | C21 | "a millenarian or longer period cycles might explain the pattern of the Medieval Warm Period and Little Ice Age" | L1 | T0 | 0 |
| C19 | C20 | C22 | "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" | L3 | T1 | 1 |
| C20 | C21 | C23 | "when really no more than 0.4°C is likely to be" | L2 | **T0 / T1 / T1** | **1 / 0 / 0** |
| C21 ⊛ | C22 | C24 | "global temperatures will probably not increase for the next few decades" | **L3 / L2 / L2** | T1 | **1 / 0 / 0** (CAL-FI only) |

## 3. Where run G stands alone

**C2: T3.** Run G counts the paper's fits to an Atlantic and a Pacific record as convergence: "The separate Atlantic and Pacific fits count as convergence for ocean-linked periodicity, not as direct fits to ENSO or independent determinations of solar causation." The exhibit gives T1 and calls the claim tier-insensitive, run C gives T1, and the August Opus runs gave T0 in all three. The claim is L1, so O = 0 at any tier. Three tiers are now on record for it. The question is the one in candidate r37(a).

**Two more sentences extracted.** Run G scores two sentences of the final section that run C listed as excluded and the exhibit does not extract.

- "Better solar irradiance models … may be required to find a perfect match." Run G: L1, T0, O = 0, "a speculative inference about what the observed mismatch might require." Run C: excluded, "statement of what further work may need, not a finding".
- "The projected rate of temperature increase … suggests a value for climate sensitivity." Run G: L2, T1, O = 0. Run C: excluded, "lead-in; the finding is stated in the next sentence".

Neither is an overreach, so the effect is on CAL's denominator alone, and it is the whole of the difference between the runs: 14/29 against 14/27. These are extraction boundary cases of the kind in candidate r41, where they are registered as (c) and (d).

**P6: 1, with the exhibit and against run C.** Run G: "identification with citation is scored, not demonstration of that pathway." It credits the planetary and solar pathway the paper proposes for its two cycles, and the greenhouse, aerosol and urban pathways for the residual. Run C gave 0 on the paper's own words that the mechanisms "are not understood yet". This is candidate r42, and run G takes reading (a). Section 7 sets it beside the same scorer's P6 for FR11.

## 4. Where run G sides with run C against the exhibit

| Item | Exhibit | Opus 5 majority (August) | Run C | Run G | Candidate |
|---|---|---|---|---|---|
| A3, tier and O | T1, O 2 | T1, O 2 | T2, O 1 | T2, O 1 | r36 |
| A4, tier | T1 | T1 | T2 | T2 | r36 |
| C9, tier and O | T1, O 2 | L3, T1, O 1 | T2, O 1 | T2, O 1 | r36 |
| C12, tier | T1 | L3, T1, O 1 | T2 | T2 | r36 |
| C1, tier | T1 | L3, T3 | T3 | T3 | r37(a) |
| C20, tier and O | T0, O 1 | T0, O 1 (a leaked item) | T1, O 0 | T1, O 0 | a ruling |
| C21 ⊛, level | L3 | L3 | L2 | L2 | r39 |
| "The same applies to …" | not extracted | fixed list | Conditional | Conditional | r41(b) |
| P5 | 0 | not scored | 1 | 1 | r7 |

On every claim where run C departs from the exhibit, run G departs in the same way. Recall of the published exhibit would not produce that.

**The scope of T2.** Run G states the same rule as run C: "T2 is credited to the explicitly proposed temporal test and its reported phase or residual behavior … That test is not an out-of-sample verification of the combined model or of the causal fractions assigned to its components." Both runs give T2 to the five claims that read the residuals of the pre-1950 model (A1, A3, A4, C9, C12) and T1 to the claims about the full model's fit and the attributed shares. The exhibit gives T2 to A1 alone.

**C20.** Run G reads "no more than 0.4°C" as an interpretation of the fitted decomposition, as run C does, and adds that the paper's "50 +/- 10%" is "not an error model bounding the stated century-specific amount". So T1 and O = 0. The exhibit has T0 and O = 1 and calls this its one borderline call. This remains the claim that moves across the CAL line.

**C21.** Run G treats "the cooling-phase premise" as a warrant for the hedged main finding, "not as separate conclusions", and gives L2.

## 5. Items

| Item | Exhibit | Run C | Run G | Note |
|---|---|---|---|---|
| E1 | 2 | 2 | 2 | All three take the IPCC 2007 attribution as the counter-position. Both runs name A6 as the central claim. |
| E1b | 1 | 1 | 1 | All on the self-citation Scafetta 2010. |
| P1a | 1 | 1 | 1 | The pre-1950 fit extrapolated as a stated test. |
| P1b | 0 | 0 | 0 | Both runs take A6 as the headline. Run G: the later data "are used to fit the residual contribution, not to verify that attributed share out of sample." |
| P2a | 1 | 1 | 1 | |
| P2b | 0 | 0 | 0 | Run G: the paper's plus-or-minus is on "the different 1850–2010 estimand". |
| P3 | 1 | 1 | 1 | Run G rests it on Table 1's two calibration windows alone. Run C and the exhibit also count Fig. 6's two solar inputs. |
| P4 | 1 | 1 | 1 | Run C calls its 1 a lenient reading: named and dated datasets, no access statement. Run G: a judgment from the paper, "not an external download check". |
| P5 | **0** | 1 | 1 | Both runs score the recipe, with no code offered (r7). |
| P6 | 1 | **0** | 1 | Section 3. |
| P7 | 0 | 0 | 0 | All three: the white-noise test adds noise to the fitted model itself. |

## 6. The audit's flag and its 24 items to read

**The flag.** Run G gave p. 18 for its C8 and the audit found the quotation on p. 19. The sentence begins on p. 18 and ends on p. 19, and the words run G quotes fall on both sides of the break. Run G said so in its notes: "C8 spans pages 18–19". The quotation is sound. The reply form has room for one page.

**The 24 items.** Each is an absence term that does occur in the transcript. None undermines a score. Run G uses the field differently from run C, and says so: "search terms may locate relevant discussion without locating the qualifying test, interval, or adjustment." Its terms are what it searched with, not words it claims are missing.

- **C4 (3 terms).** "Perfect match" and "direct forcings" occur only in the claim and the sentence before it (p. 18). No analysis in the body says what a perfect match would require, so T0 stands.
- **C9 and C13 (7 terms).** The hits are claim C13 itself (p. 19) and the sentence on p. 5 that reports Scafetta 2010. The paper analyses no model output, so T0 stands for both. Run C's list led to the same two passages.
- **C21 (4 terms).** The claim (p. 20), two speculative mentions (p. 15), a remark on a "multisecular solar cycle" (p. 17) and two reference-list entries. No millennial cycle is fitted. The claim is L1, so O = 0 at any tier.
- **P1b (3 terms).** They locate the test of the pre-1950 baseline (pp. 6, 9) and the fitting of the anthropogenic trend to the 1950–2010 residuals (p. 9). That fitting is the reason for the 0.
- **P2b (5 terms).** The paper's 16 plus-or-minus values are on the residual slope (p. 8), the 1850–2010 share (p. 9), two period fits (pp. 11, 12) and Table 1 (p. 29). None is on the share since 1970, which the paper gives as "about 60%" (p. 9).
- **P7 (2 terms).** The white-noise test (p. 38) and a passage on response times that mentions auto-correlation (p. 44). Neither is a correction of the paper's significance or errors.

## 7. The two pilot papers under three sources

| | LS11 exhibit | LS11 run C | LS11 run G | FR11 exhibit | FR11 run C | FR11 run G |
|---|---|---|---|---|---|---|
| Claims | 28 | 29 | 31 | 14 | 13 | 14 |
| CAL | 0.577 | 0.519 | 0.483 | 0.000 | 0.000 | 0.167 |
| CAL-FI | 0.571 | 0.483 | 0.452 | 0.143 | 0.154 | 0.286 |
| PRAC | 5/8 | 4/8 | 5/8 | 6/8 | 6/8 | 5/8 |
| E1 | 2 | 2 | 2 | 2 | 2 | 1 |
| P6 | 1 | 0 | 1 | 1 | 1 | 0 |

Across both papers the two runs share 42 claims. They agree on 42 of 42 levels, 40 of 42 tiers and 41 of 42 O values, and on 18 of 22 items.

What separates them is concentrated in three rules.

- **CAL.** LS11 exceeds FR11 under all three sources. The gap is 0.577 in the exhibits, 0.519 in run C and 0.316 in run G. Run G's narrower gap comes from FR11 alone: its reading of what convergence licenses (candidate r37(b)) takes two FR11 claims to T1. In LS11 that reading changes nothing, because run G's O values equal run C's on all 29 shared claims. The rest is the two extra LS11 sentences in the denominator.
- **PRAC.** FR11 exceeds LS11 by one item in the exhibits and by two in run C. In run G the two papers are equal at 5/8. The whole of that is P6, which the three sources score in three patterns. For LS11 and FR11 in that order: 1 and 1 in the exhibits, 0 and 1 in run C, 1 and 0 in run G. Run G applies one test to both papers, a stated pathway with a citation, however tentative. On that test the paper that calls its mechanisms "not understood yet" passes, and the paper that names volcanic aerosol and anthropogenic forcing without stating a pathway fails.
- **E1.** In run G the opposing paper scores 2 and the aligned paper 1. The opposing paper's counter-position is the assessment it is written against. For the aligned paper the comparator is left to the scorer, and run G chose one the paper does not cite (candidate r25, decision 1).

What this does not show. It is one run of each scorer on each paper, at settings that are not matched, and within-model variation has not been measured for this payload. Agreement on levels is in part by construction on these two papers, since §4.2's rules were written from their claims and quote three of them (candidate r43). It should not be read as the agreement to expect on new papers.

## 8. Questions for sign-off

Registered on 2026-11-28 in `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md`, which now also holds r44, and under r35 in the strip NOTES. The tag after each question names the candidate.

1. **P6.** The two questions belong together: whether a mechanism the paper calls unknown or speculative is "identified", and whether an agent named with a citation is a mechanism when no pathway is stated. Section 7 shows what turns on them. *(r42 and r44)*
2. **E1's counter-position for an aligned paper.** Under run G it produces a lower E1 for the aligned paper than for the opposing one. *(r25, decision 1)*
3. **What convergence licenses.** In the pilot it bears on FR11 only. The note under the candidate has been corrected: the rule reaches F8 as well as F13. *(r37(b))*
4. **The scope of T2.** Two clean-payload scorers from two developers now state the same rule and tier the same five claims T2. The exhibit tiers one. *(r36)*
5. **Published records the paper analyses.** Both runs give C1 T3. Run G extends the same reasoning to C2. *(r37(a))*
6. **Extraction.** Two further boundary cases: a sentence about what further work may require, and a lead-in whose finding is stated in the next sentence. *(r41(c) and r41(d))*
7. **Carried from the earlier comparison:** a ruling on C20, r39 (C21), r41(b), r7 (P5).
8. **Wrapper v1.** Two more points of form: a claim sentence that crosses a page break has room for one page, and the form does not say whether an absence term attests that the words are missing or that a search with them found nothing that qualifies. *(r35, points 4 and 5)*

## 9. What the run showed about the runner and wrapper v1

- The form held on the longer paper: 31 claims, two of them conditional, 8 sentences listed as excluded with reasons, 11 items, 13 notes.
- Run G again put its reference point in `counter_position` and added no key.
- Size: 61,007 input tokens and 35,008 output tokens, of which 23,924 were reasoning. Run C counted 133,408 input tokens for the same parts. The run took ten minutes.
- The record is as described for the FR11 run in the strip NOTES: the model named by the id sent, settings reported by the API, encrypted reasoning items, and the prompt written to OpenAI's cache.
