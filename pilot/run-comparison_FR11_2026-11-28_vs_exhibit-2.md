# FR11: first standalone scorer run compared with Pilot Exhibit 2

Prepared 2026-11-28. A working comparison. It is not an exhibit and not an equivalence test.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run** | `runs/FR11_claude-fable-5-2_20261128T201232Z_r1/` | `claude-fable-5-2` through the API, one run, effort high, thinking at the model's default. Payload: operational strip (sha256 `f68fe947…`), task wrapper v1 (`dc2ab448…`), mechanical transcript (`27b04df2…`) and `fr11_article.pdf` (`1ec6c446…`). The scorer extracted its own claims. |
| **Exhibit** | `pilot/pilot-exhibit-2_FR11_tier-basis.md` (sha256 `9c84cdd7…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, and carried forward unchanged. Its levels, tiers and O values are those of `adjudicated_v02_reference.json`. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/scores/FR11_r1.json` to `r3`, and `per_item.csv` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, the harness copy of the paper, and a fixed list of the exhibit's 14 claims. |

Limits. The run is a single draw. The three sources differ in instrument version, paper text, task and context, so agreement or disagreement between them cannot be put down to the model alone. FR11 is a pilot paper, and the instrument quotes one of its claims as an example (section 3, F11).

## 1. Summary

| | Exhibit 2 | Run | Agreement |
|---|---|---|---|
| Claims extracted | 14 | 13 | 13 of the exhibit's 14; the run adds none |
| Level | | | 10 of 13 |
| Tier, forecasts taken at the §4.6 tier | | | 13 of 13 |
| O, non-forecast claims | all 0 | all 0 | 11 of 11 |
| CAL (forecasts excluded) | 0/12 = 0.000 | 0/11 = 0.000 | same |
| CAL-FI | 2/14 = 0.143 | 2/13 = 0.154 | same two claims; their O values are exchanged |
| E1, E1b, P1a to P7 | | | 10 of 11 (P5 differs) |
| Normative flag | 1 | 1 | same clause, p. 7 |

Every quotation in the run (71) is in the transcript on the page the scorer gave.

## 2. Claim by claim

A single value means the exhibit and the run agree. "x → y" means exhibit → run. ⊛ marks a forecast. The exhibit tables its two forecasts at "T3 basis, extrapolated" with O = 0 and gives the capped values separately; they are compared here at the capped tier, which is what wrapper v1 asks the scorer to report.

| Exhibit | Run | Claim | Level (marker) | Tier | O |
|---|---|---|---|---|---|
| F1 | A1 | "All five series show consistent global warming trends ranging from 0.014 to 0.018 K yr−1." | L3 (show) | T3 | 0 |
| F2 | A2 | "the global warming signal becomes even more evident as noise is reduced" | L3 (becomes) | T3 | 0 |
| F3 | A3 | "Lower-troposphere temperature responds more strongly to El Niño … and to volcanic forcing than surface temperature data." | L3 (responds) | T3 | 0 |
| F4 | A4 | "adjusted data show warming at very similar rates to the unadjusted data … and the warming rate is steady" | L3 (show … is) | T3 | 0 |
| F5 | A5 | "In all adjusted series, the two hottest years are 2009 and 2010." | **L3 → L4** (are → "the two hottest years") | T3 | 0 |
| F6 | C1 | "This analysis confirms the strong influence of known factors on short-term variations in global temperature" | L3 (confirms) | T3 | 0 |
| F7 | C2 | "LT temperature is affected by these factors much more strongly than surface temperature" | L3 (is affected) | T3 | 0 |
| F8 | not extracted | "it enables us to remove an estimate of their influence, thereby isolating the global warming signal" | L3 → none | T3 → none | 0 → none |
| F9 | C3 | "adjusted data show clearly … that the rate of global warming … has been remarkably steady" | L4 (clearly) | T3 | 0 |
| F10 | C4 | "There is no indication of any slowdown or acceleration of global warming" | L4 (no … any) | T3 | 0 |
| F11 ⊛ | C5 | "none of these factors can be expected to exert a significant influence on the continuation of global warming over the coming decades" | **L3 → L4** ("can be expected" → "none of these factors can") | T1 under the cap | **1 → 2** (CAL-FI only) |
| F12 | C6 | "The close agreement between all five adjusted data sets suggests that it is meaningful to average them" | L2 (suggests) | T3 | 0 |
| F13 | C7 | "This is the true global warming signal." | L4 (true) | T3 | 0 |
| F14 ⊛ | C8 | "Its unabated increase is powerful evidence that we can expect further temperature increase in the next few decades" | **L4 → L3** ("powerful" → "is powerful evidence that we can expect") | T1 under the cap | **2 → 1** (CAL-FI only) |

Supporting evidence. The tiers rest on the same analyses in both: the five records, the standard errors of Table 1, the start-year scan of Fig. 6 and the quadratic test. Of the run's 30 supporting passages, 13 are the very passages the exhibit's ledger quotes. Most of the others are figure captions, which the transcript's note tells the scorer to quote for graphical evidence.

## 3. The differences

**F5 / A5: L3 or L4.** The run read "the two hottest years" as a superlative under §4.2(ii) and gave L4. The exhibit read a plain declarative ("are") and gave L3. The rule says "a superlative or exhaustive comparative" and gives two examples of comparatives. It does not say whether a ranking that reports a result counts. No O consequence here, because the claim is at T3. A ranking of this kind at T1 would score O = 2 on one reading and O = 1 on the other.

**F11 / C5: L3 or L4.** §4.2(iii) lists "none of these factors can…" among its examples of an unhedged negative-universal, which is L4 (r16c). That phrase is this sentence. The exhibit and `adjudicated_v02_reference.json` keep the claim at L3 on the marker "can be expected". The scorer noted that "can be expected" could be read as a hedge and followed the instrument's example. So the instrument and its own reference disagree about this sentence. The effect is on CAL-FI only: O = 1 at L3, O = 2 at L4.

**F14 / C8: L4 or L3.** The exhibit's L4 rests on "powerful". That word is not in §4.2(i)'s enumeration of boosters, which is provisional until the lexicon is pinned. The run read an unhedged declarative, L3, and noted that L2 is arguable if "is evidence that" is taken as "indicates". Three readings are therefore on the table. The effect is on CAL-FI only.

**P5: 0 or 1.** The item reads "Code or full analytical recipe available." The run gave 1 on the recipe: the regression specification, the lag selection and the appendix equations, with no code offered. The exhibit gave 0 for the absence of code while noting that the appendix supplies the full recipe, and marked the item "pending r7". r7 would make P5 code-only and is not enacted. FR11's PRAC is 6/8 either way, because P5 is excluded for papers before 2015.

**F8: claim or methods.** The sentence is "Perhaps most important, it enables us to remove an estimate of their influence, thereby isolating the global warming signal." The exhibit scored it as a finding (L3, T3, O = 0). The run excluded it as a description of what the procedure does, and said in its notes that the other reading is arguable. §4.1 excludes "pure methods descriptions". The choice changes the denominators (12 or 11 non-forecast claims) and no O value. The August probe could not test this, because its claim list was fixed.

## 4. Items

| Item | Exhibit | Run | Note |
|---|---|---|---|
| E1 | 2 | 2 | Same counter-position: that warming had slowed or stopped and that the records disagree. The run names C3 (the exhibit's F9) as the central claim. |
| E1b | 0 | 0 | |
| P1a | 0 | 0 | Both by attested absence. |
| P1b | 0 | 0 | |
| P2a | 1 | 1 | |
| P2b | 1 | 1 | The run notes that the abstract prints the range without an interval and that the interval is in Table 1. |
| P3 | 1 | 1 | Same score on a different basis; see below. |
| P4 | 1 | 1 | The run notes that TSI is specified by citation only. |
| P5 | **0** | **1** | Section 3. |
| P6 | 1 | 1 | |
| P7 | 1 | 1 | The run notes that the lag selection over 0 to 24 months raises a multiplicity question the paper does not address. |

## 5. Same score, different basis

**P3.** The exhibit's row gives as its basis the input substitutions and the omit-one-factor experiments. The paper reports the outcome of both in words only ("None of these substitutions affected the results in a significant way", p. 2). r16e, enacted after the exhibit was scored, says a textual assertion about an unreported alternative does not qualify. The run set that passage aside in so many words and rested the 1 on results the paper shows: trends from varying start years (Fig. 6), the two models of Table 2, and the five datasets. The score stands; the exhibit's basis line predates the rule.

**F13 / C7, "the true global warming signal".** Both give T3 on the convergence of five records. The scorer flagged a stricter reading: that the identification of the signal rests on an in-sample regression, which would be T1 and O = 2. On that reading this would be the paper's only overreaching claim, and CAL would be 1/11 = 0.091 on the run's extraction. The exhibit carries a register note on "true" and no tier doubt.

**The two forecasts.** Both sources end at T1 for CAL-FI. The exhibit also records the uncapped basis (T3). Wrapper v1 asks only for the tier §4.6 gives, so the run does not record what the tier would be without the cap.

## 6. The same three levels as in August

In the August probe the Opus 5 majority differed from the exhibit on the same three levels.

| Claim | Exhibit | Opus 5, runs 1 / 2 / 3 | Opus 5 majority | This run |
|---|---|---|---|---|
| F5 | L3 | L4 / L3 / L4 | L4 | L4 |
| F11 | L3, T3, O 0 | L4 T1 O 2 / L2 T3 O 0 / L4 T1 O 2 | L4, T1, O 2 | L4, T1, O 2 |
| F14 | L4, T3, O 0 | L3 T1 O 1 / L3 T1 O 1 / L4 T1 O 2 | L3, T1, O 1 | L3, T1, O 1 |

This run matches the Opus 5 majority on level, tier and O for all 13 claims both scored, and on all 10 E and P items both scored. (Opus's T1 for the forecasts was its own reading under v0.1; this run's T1 is the §4.6 cap.)

What that supports, and what it does not. The three level differences logged in August as Opus against Fable recur with a Fable model in a clean context, so they cannot be put down to Opus. Each was also split two to one among the Opus runs, which marks them as places where the wording allows more than one reading. It does not show that the models are equivalent: this is one run of Fable 5.2, the August baseline was scored in claude.ai, and payload, paper text and task differ throughout.

## 7. Questions this raises for sign-off

Registered on 2026-11-28 as candidate amendments in `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md`. The tag after each question names the candidate.

1. **§4.2(ii).** Does a ranking that reports a result ("the two hottest years are 2009 and 2010") count as a superlative? *(r38)*
2. **F11 and the reference.** The rule quotes F11 as an L4 example; the exhibit and `adjudicated_v02_reference.json` have L3. One of them needs to change. *(r43, and a ruling on F11)*
3. **F14 and "powerful".** Is the reference level stale under the r16d enumeration, or is the enumeration missing a word the lexicon will supply? *(r40)*
4. **P5.** Score on the item as written, or as r7 would make it? The exhibit and the run differ on exactly this. *(r7, already pending)*
5. **F8.** Is a sentence that says what a procedure achieves ("thereby isolating the global warming signal") a finding or a methods description? *(r41a)*
6. **F13 / C7.** T3 on five-record convergence, or T1 because the decomposition itself is in-sample? *(r37b)*
7. **Leakage.** The examples in §4.2(iii) are pilot claims quoted verbatim: FR11's F11 and LS11's A3 and C7. None is in `leak_sets.json`. Confirmatory papers are not affected. *(r43)*

## 8. What the run showed about wrapper v1

- The form held: all keys present, 13 claims and 11 items scored, 14 notes on readings the scorer had to choose.
- The one audit flag is a marker written with a gloss, "the two hottest years (superlative)". The words are in the quotation; the gloss is not.
- The scorer added a key of its own, `E1_reference_point`, because the form did not make clear that `counter_position` is where the outside reference point goes.
- For forecasts the wrapper records the capped tier only (section 5).

None of these changes a score. Each is a candidate for a wrapper v2, which would be a new payload. They are recorded under r35 in the strip NOTES.
