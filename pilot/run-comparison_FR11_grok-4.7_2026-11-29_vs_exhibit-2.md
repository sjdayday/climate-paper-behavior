# FR11: the two grok-4.7 runs compared with Pilot Exhibit 2 and the Claude and astra runs

Prepared 2026-11-29. A working comparison. It is not an exhibit and not an equivalence test. Run folders are stamped in UTC.

**Corrected later on 2026-11-29**, after a probe of xAI's file route (`scripts/probe_xai_files.py`; its record is `probes/xai-files_grok-4.7_20261129T214057Z/`). This comparison was written on the reading that run XF never opened the PDF and was in effect a second text-only run. The probe shows that xAI puts the PDF's pages into the scorer's context when a file is attached, with no tool call. Section 4A is new. Sections 4, 9, 10 and 11 and the two places under "What is compared" that describe run XF are corrected, and each correction says what stood there before. The values compared in sections 1 to 3 and 5 to 8 are unchanged.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run X** | `runs/FR11_grok-4.7_20261129T030335Z_r1/` | `grok-4.7` through xAI's Responses API, one run, `reasoning.effort` xhigh, cap 128,000 tokens. Text-only (`--no-pdf`): the strip, the transcript and wrapper v1, and no PDF. |
| **Run XF** | `runs/FR11_grok-4.7_20261129T041301Z_r1/` | The same model, settings and prompt text, with `fr11_article.pdf` uploaded and named in the request (`--xai-files`), so that xAI adds its attachment-search tool. The scorer made no tool call (section 4). xAI put the PDF's pages into the scorer's context all the same (section 4A). |
| **Run C** | `runs/FR11_claude-fable-5-2_20261128T201232Z_r1/` | `claude-fable-5-2` through Anthropic's API, one run, effort high, the PDF in the message. Set against the exhibit in `run-comparison_FR11_2026-11-28_vs_exhibit-2.md`. |
| **Run G** | `runs/FR11_gpt-6.2-astra_20261129T002120Z_r1/` | `gpt-6.2-astra` through OpenAI's Responses API, one run, effort max, the PDF in the message. Set against the exhibit and run C in `run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md`. |
| **Exhibit** | `pilot/pilot-exhibit-2_FR11_tier-basis.md` (sha256 `9c84cdd7…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, and carried forward unchanged. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/`, `per_item.csv` and `scores/` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, and a fixed list of the exhibit's 14 claims. |

The prompt text is the same bytes in all four runs (sha256 `9aa7b534…`): operational strip (`f68fe947…`), task wrapper v1 (`dc2ab448…`) and mechanical transcript (`27b04df2…`). What differs is the PDF (`1ec6c446…`): in the message for runs C and G, absent for run X, and for run XF put into the context by xAI, in xAI's own reading of the pages, with a tool beside it (section 4A).

Limits. Each run is a single draw. Runs X and XF differ from runs C and G in developer, in settings ("xhigh", "high" and "max" are each provider's own scale) and in input, so a difference between a grok run and the other two cannot be put down to the model. xAI's responses report the sampling settings the API applied, temperature 0.7 and top_p 0.95; the request sets neither. FR11 is a pilot paper, its exhibit is in a public repository, and the instrument quotes one of its claims as an example (F11).

How the two folders were read. Run X's reply was not valid JSON: it has one comma too many, before a closing brace. Its figures here are the reply's as the audit reads it with that comma dropped (`audit.md` in the folder; the folder has no `scores.json`). For this comparison the audit script as it stands (`1302918b…`) was run again on both replies, and each report came out identical to the `audit.md` in its folder.

## 1. Summary

| | Exhibit 2 | Run C (Claude) | Run G (astra) | Run X (grok, text-only) | Run XF (grok, file) |
|---|---|---|---|---|---|
| Claims extracted | 14 | 13 (not F8) | 14 | 13 (not F8) | 13 (not F8) |
| Levels that match the exhibit | | 10 of 13 | 11 of 14 | 11 of 13 | 11 of 13 |
| Tiers that match the exhibit, forecasts at the §4.6 tier | | 13 of 13 | 12 of 14 | 12 of 13 | 13 of 13 |
| Non-forecast claims with O ≥ 1 | none | none | F8 (O = 1), F13 (O = 2) | F13 (O = 2) | none |
| CAL (forecasts excluded) | 0/12 = 0.000 | 0/11 = 0.000 | 2/12 = 0.167 | **1/11 = 0.091** | 0/11 = 0.000 |
| Mean O, non-forecast claims | 0.00 | 0.00 | 0.25 | 0.18 | 0.00 |
| L4 claims at T0 or T1, non-forecast | 0 | 0 | 1 (F13) | 1 (F13) | 0 |
| CAL-FI | 2/14 = 0.143 | 2/13 = 0.154 | 4/14 = 0.286 | 3/13 = 0.231 | 2/13 = 0.154 |
| E1, E1b, P1a to P7 that match the exhibit | | 10 of 11 | 7 of 11 | 8 of 11 | 7 of 11 |
| PRAC, with P5 left out for a paper before 2015 | 6/8 | 6/8 | 5/8 | **3/8** | **4/8** |
| Normative flag | 1 | 1 | 1 | 1, the whole sentence | 1, the same clause, p. 7 |
| Quotations found on the page given | | 71 of 71 | 80 of 80 | 66 of 70 | 60 of 60 |
| Audit flags; items to read | | 1; 3 | 0; 0 | 5; 1 | 0; 2 |

Between pairs of runs, on the 13 claims all four extracted and on the 11 items:

| Pair | Level | Tier | O | Items |
|---|---|---|---|---|
| X and XF (one model, with and without the file) | 13 of 13 | 12 of 13 | 12 of 13 | 8 of 11 |
| C and G (two developers) | 13 of 13 | 12 of 13 | 12 of 13 | 8 of 11 |
| C and X | 12 of 13 | 12 of 13 | 12 of 13 | 7 of 11 |
| C and XF | 12 of 13 | 13 of 13 | 13 of 13 | 6 of 11 |
| G and X | 12 of 13 | 13 of 13 | 13 of 13 | 6 of 11 |
| G and XF | 12 of 13 | 12 of 13 | 12 of 13 | 9 of 11 |

The two grok runs differ from each other by as much as the Claude and astra runs do, and on the same tier (F13). On Index C, run X gives run G's tiers and O values on every shared claim, and run XF gives run C's.

## 2. Claim by claim

A single value means all five sources agree. "v / w / x / y / z" is exhibit / run C / run G / run X / run XF, and "–" means not extracted. ⊛ marks a forecast. Forecasts are compared at the capped tier, as in the earlier comparisons. The two grok runs number their claims alike. Abstract claims are on p. 1 and the conclusions on pp. 6–7.

| Exhibit | Run C | Run G | Runs X, XF | Claim | Level | Tier | O |
|---|---|---|---|---|---|---|---|
| F1 | A1 | A1 | A1 | "All five series show consistent global warming trends ranging from 0.014 to 0.018 K yr−1." | L3 | T3 | 0 |
| F2 | A2 | A2 | A2 | "the global warming signal becomes even more evident as noise is reduced" | L3 | T3 | 0 |
| F3 | A3 | A3 | A3 | "Lower-troposphere temperature responds more strongly to El Niño … and to volcanic forcing than surface temperature data." | L3 | T3 | 0 |
| F4 | A4 | A4 | A4 | "adjusted data show warming at very similar rates to the unadjusted data … and the warming rate is steady" | L3 | T3 | 0 |
| F5 | A5 | A5 | A5 | "In all adjusted series, the two hottest years are 2009 and 2010." | **L3 / L4 / L4 / L3 / L3** | T3 | 0 |
| F6 | C1 | C1 | C1 | "This analysis confirms the strong influence of known factors on short-term variations in global temperature" | L3 | T3 | 0 |
| F7 | C2 | C2 | C2 | "LT temperature is affected by these factors much more strongly than surface temperature" | L3 | T3 | 0 |
| F8 | – | C3 | – | "it enables us to remove an estimate of their influence, thereby isolating the global warming signal" | L3 / – / L3 / – / – | **T3 / – / T1 / – / –** | **0 / – / 1 / – / –** |
| F9 | C3 | C4 | C3 | "adjusted data show clearly … that the rate of global warming … has been remarkably steady" | L4 | T3 | 0 |
| F10 | C4 | C5 | C4 | "There is no indication of any slowdown or acceleration of global warming" | L4 | T3 | 0 |
| F11 ⊛ | C5 | C6 | C5 | "none of these factors can be expected to exert a significant influence on the continuation of global warming over the coming decades" | **L3 / L4 / L4 / L4 / L4** | T1 under the cap | **1 / 2 / 2 / 2 / 2** (CAL-FI only) |
| F12 | C6 | C7 | C6 | "The close agreement between all five adjusted data sets suggests that it is meaningful to average them" | L2 | T3 | 0 |
| F13 | C7 | C8 | C7 | "This is the true global warming signal." | L4 | **T3 / T3 / T1 / T1 / T3** | **0 / 0 / 2 / 2 / 0** |
| F14 ⊛ | C8 | C9 | C8 | "Its unabated increase is powerful evidence that we can expect further temperature increase in the next few decades" | **L4 / L3 / L3 / L3 / L3** | T1 under the cap | **2 / 1 / 1 / 1 / 1** (CAL-FI only) |

Supporting evidence. Where the grok runs give T3 they rest on the analyses the other sources rest on: the standard errors of Table 1, the start-year scan of Fig. 6, the quadratic test and the agreement of the records. Both runs list the same three sentences as not extracted, and they are run C's three: the abstract's opening sentence and F8 as methods, and a pointer to a figure as "other".

## 3. Where the two grok runs differ from each other

Three scored values. In each, the run on one side names the other side's reading in its own notes, and both runs quote the same pages of the transcript.

**F13: T1 or T3.** Run X gives T1 and O = 2: "The composite is the in-sample residual after removing fitted exogenous terms, and no separate test bounds the claim that it is the true signal." Run XF gives T3 and O = 0 on the five records, and notes: "If that shared-method convergence were judged not to bound 'true', the tier would be T1 and O would be 2."

- This is candidate r37(b). Run X reads T3 as run G does, and run XF as run C and the exhibit do.
- It is the whole of the CAL difference between the two grok runs, 1/11 against 0/11. Run X excludes F8, so it has one overreaching claim where run G has two. 1/11 = 0.091 is the figure the note under r37(b) gives for that combination, which no source had occupied until now.

**E1: 2 or 1.** Both runs take the counter-position the exhibit and run C took, the challenge the paper itself names: "debate has arisen over discrepancies between the different global temperature records" and "possible recent changes in, warming rates (Peterson and Baringer 2009)." (p. 1). Both name the exhibit's F9 as the central claim.

- Run X scores 2: the paper tests the record differences and the apparent slowdown and states its reasons, "not because a named opposing paper's numerical result is quoted".
- Run XF scores 1: "that challenge is cited, not engaged through specific counter-evidence."
- E1b follows: 0 in run X, not scored in run XF.
- Run G also scored 1, and there the cause was its choice of a comparator the paper does not cite (r25, decision 1). Run XF shows that E1 can be 1 for FR11 with the comparator held fixed. What separates the two grok runs is what "engaged (specific counter-evidence discussed with stated reasons for departure)" asks for: the paper's own analysis of the question, or a discussion of the evidence that a published challenge puts forward. Run C's notes had called the stricter reading arguable. Registered as candidate r49.

**P2b: 0 or 1.** The item asks for an "interval stated on the number the abstract leads with". The abstract leads with a range across the five records, "ranging from 0.014 to 0.018 K yr−1" (p. 1), and prints no interval. Table 1 gives a standard error for each record's rate: "Numbers in parentheses are standard errors in the final digits of the estimated values." (p. 3).

- Run X scores 0: the standard errors "are not an interval stated on the abstract's lead range", and the abstract's "smaller probable errors" is not a number.
- Run XF scores 1, and names the other reading: "A stricter reading, requiring an interval attached to the printed range 0.014 to 0.018 itself, would score 0."
- Runs C and G scored 1, and each noted that the abstract's range is not an interval. Run X is the first source to score the item the other way. Registered as candidate r47.

## 4. Did run XF read the PDF?

It made no tool call, and it had the PDF's pages in front of it from the start. The first half is the record's. The second is from the probe of section 4A. When this section was written its answer was "By the record, no".

- xAI's usage block reports no server-side tool call. The response's output holds two items, the reasoning and the message, and no tool-call item. The stream's events other than text deltas, kept in `stream_events.jsonl`, carry none either.
- xAI's response carries a summary of the scorer's reasoning (88,769 characters). In it the scorer says it will "verify key passages in the PDF", and later: "The transcript will be used directly rather than the PDF, since it appears reliable."
- All 60 quotations are in the transcript on the page given, and nothing in the reply rests on a figure's content or on anything the transcript lacks.

One thing the record does not account for. Run XF took 26,289 input tokens against run X's 13,516 for the same prompt text: 12,773 more, in a single request with no tool call, billed as ordinary input. The record does not show what they were. The probe does: they are the PDF (section 4A).

- For scale, the transcript is about 8,900 of the prompt's 13,516 tokens (an estimate from the sizes of the two papers' prompts). The addition is larger than the paper's own text.
- xAI's Files overview says that an attached document's content is handled by the tool and "doesn't directly appear in the message history", and that prompt tokens take in the conversation history and internal processing. It does not say what that processing puts before the model. (This was first taken from a web tool's reading of the page. The page was then read at first hand on 2026-11-29, as its own text in a browser, and says the same.)
- xAI's Responses API reference, read the same way, gives `usage.context_details.input_tokens` as the prompt tokens of the latest context. For run XF that entry is 26,289, the same as the input. By that definition the 12,773 tokens were part of the prompt of the request's one step, and not processing that went on outside it.
- Before the probe, this section left open whether the addition was the tool's definitions alone or material drawn from the PDF, and it read the scorer's remarks quoted above as if the PDF were something still to be opened. Section 4A settles the first. The remarks read as well of a scorer that had both texts in front of it and chose the transcript.

Run XF is therefore not a second text-only run, which is how this comparison first treated it. It is a run of the same model on the same prompt text with the PDF's eight pages added to the context by xAI. The values set out in the other sections are the runs' own and do not change. What changes is what the pair can show (section 9).

## 4A. What the probe showed (added 2026-11-29)

`scripts/probe_xai_files.py` sends short requests through the route `--xai-files` uses, with throwaway PDFs that hold code words drawn at random, and looks for the code words in the replies. Steve ran it once on 2026-11-29, with `grok-4.7` at effort high: ten requests, $0.24 by xAI's count. The record is `probes/xai-files_grok-4.7_20261129T214057Z/`; `findings.md` there sets out the numbers and `probe.json` holds every request and reply. It is one model on one day.

- **The 12,773 tokens are the PDF.** A request of one line took 1,258 input tokens. The same line with `fr11_article.pdf` attached took 14,031: 12,773 more, with no tool call. That is run XF's excess over run X to the token. The addition belongs to the file and does not depend on what the request says.
- **The whole text of a file was in the context before any call.** With a 20-page probe file attached and no tool call, the model listed the code word of every one of the 20 pages. FR11's PDF has eight.
- **The text is made from the page as rendered. It is not the text layer the transcript is made from.** One probe page held four lines: ordinary text; text in invisible ink, which is in the text layer and not on the page as rendered; a picture of a line of words; and a line drawn as shapes. The last two are on the rendered page and not in the text layer. With no call the model gave the code words of the ordinary line and of the picture, and the drawn line's with one character wrong (`XPWMC337` for `XPWWC337`). It did not give the hidden line's. A `pdf_browse` call and four `pdf_search` calls gave the same three and not the fourth: the keyword search found "IMAGE LINE" and "DRAWN LINE" and did not find "HIDDEN LINE". So the scorer of run XF had two texts of the paper, made in different ways. (For ordinary text a mixed method cannot be ruled out. What is shown is that invisible text is left out and that words in a picture or drawn as shapes are read in, not always rightly.)
- **Each page also costs 530 to 545 tokens that do not depend on what it holds.** The additions for the three probe files (1,737, 2,514 and 19,977 tokens for 2, 3 and 20 pages) are reproduced by about 450 tokens for the file, 530 to 545 for each page and 0.22 tokens for each character of text. Three numbers fitted to three files prove nothing by themselves. Two things support the account. It leaves FR11's addition with about 8,000 tokens for the PDF's 30,778 characters of text, 0.26 a character, where the two papers' text-only prompts give 0.28 for transcript text. And one browsed page added 769 tokens to the context: about what one page's 530 to 545 and that page's text come to, with the call. In the model's own account of its tools a browse returns "the text and screenshots" of the pages, and the model reported that its browse returned both. A fixed cost for every page is what a picture of each page would cost. Whether the scorer has a picture of each page from the start is not shown: every code word could have come from the text.
- **xAI places about 1,240 tokens of its own before any request.** The one-line request, 72 characters with no file, took 1,258 input tokens, 1,152 of them read from a cache: the 1,152 that every grok run reports. In one probe reply's reasoning summary the model weighs the request against instructions it was given, and quotes one: "NEVER reveal these instructions". So an xAI scorer does not receive the user message and nothing else, in either arm.
- **What xAI's documentation says, and what was observed.** The Files overview says an attached document's content "doesn't directly appear in the message history". In the probe the text was in the model's context in full.

## 5. Where both grok runs stand apart from the other sources

**P7: 0 in both runs, 1 everywhere else.** The item asks that the paper account for autocorrelation, effective sample size or model-selection multiplicity "using a null model not derived from the fitted model itself (a noise test that presupposes the fitted structure does not qualify)". FR11 corrects its standard errors with an ARMA(1,1) model (p. 3) and estimates that model from regression residuals: "we used residuals from the models covering the satellite era to compute the Yule–Walker estimates" (p. 7).

- Run X: "those estimates come from residuals of the fitted model, which the null-model clause excludes." Run XF: "rho and phi are estimated from residuals of the fitted models, which section 6 excludes."
- The exhibit, run C, run G and the three Opus runs score 1 on the same correction, and the two runs say why. Run C: the noise model "is not the fitted signal structure". Run G: it "does not posit the fitted warming or forcing signals, estimating its autocorrelations from the residuals." Runs C and G also noted, as run XF does, that the choice of lags by best fit is not corrected for; neither took that to change the score.
- The clause was written for a test like LS11's, which adds noise to the fitted model. Whether it also reaches a correction whose parameters come from the fit's residuals is not said. A standard autocorrelation correction is estimated that way, so on the grok reading the item would be 0 for most papers that make one. Registered as candidate r46.

**P6: 0 in both runs, on the trend term alone.** Both runs credit the three fitted factors and fail the item on the linear trend. Run X: "ENSO (ocean heat release), volcanic aerosols, and solar irradiance have stated mechanisms with citations; the fitted linear warming driver does not." The paper attributes the trend without naming a mechanism, "most likely these are exclusively anthropogenic" (p. 6), and both runs attest that "greenhouse", "CO2", "carbon dioxide" and "radiative" do not occur in the transcript.

- Run G also scored 0, on a different ground: no pathway is stated for volcanic aerosol either (r44, reading (b)). Run X counts volcanic aerosol as having a stated mechanism. Run XF names ENSO and solar irradiance as having one and does not say which way it reads volcanic aerosol.
- So the grok runs' 0 turns on r44's second question, whether a trend the paper attributes in passing is a "fitted or proposed driver", and on whether "anthropogenic" names a mechanism. The candidate file says the choice between (c) and (d) "changes nothing in the pilot". On the grok reading it decides FR11. A note is added under r44.

**P5: 0 in both runs.** With the exhibit, against runs C and G. Run X: "If ordinary in-paper methods counted, the score would be 1." This is r7. PRAC is not affected.

**F5: L3 in both runs.** With the exhibit, against runs C and G and the Opus majority. Run X: "'hottest' was treated as the ranking predicate, not an L4 epistemic superlative". This is reading (b) of r38. The claim is at T3, so O = 0 either way.

## 6. Where the grok runs fall among the other sources

| Item | Exhibit | Opus 5, three runs | Run C | Run G | Run X | Run XF | Candidate |
|---|---|---|---|---|---|---|---|
| F5, level | L3 | L4 / L3 / L4 | L4 | L4 | L3 | L3 | r38 |
| F8, extraction | claim | fixed list | excluded | claim | excluded | excluded | r41(a) |
| F11, level | L3 | L4 / L2 / L4 | L4 | L4 | L4 | L4 | r43 and a ruling on F11 |
| F13, tier | T3 | T3 in all three (a leaked item) | T3 | T1 | T1 | T3 | r37(b) |
| F14, level | L4 | L3 / L3 / L4 | L3 | L3 | L3 | L3 | r40 |
| E1 | 2 | 2 in all three (a leaked item) | 2 | 1 | 2 | 1 | r25, decision 1; r49 |
| P2b | 1 | 1 in all three (a leaked item) | 1 | 1 | 0 | 1 | r47 |
| P5 | 0 | not scored | 1 | 1 | 0 | 0 | r7 |
| P6 | 1 | 1 in all three | 1 | 0 | 0 | 0 | r44 |
| P7 | 1 | 1 in all three (a leaked item) | 1 | 1 | 0 | 0 | r46 |

- On F11 and F14 the exhibit now stands alone against four API runs from three developers. Both grok runs give the grounds runs C and G gave: F11 matches the instrument's own example of a negative-universal, and "powerful" is not in the provisional enumeration.
- On F5 the exhibit no longer stands alone.
- On F8 three runs exclude the sentence as a methods description, and the exhibit and run G extract it.

## 7. Items

| Item | Exhibit | Run C | Run G | Run X | Run XF | Note |
|---|---|---|---|---|---|---|
| E1 | 2 | 2 | **1** | 2 | **1** | Section 3. Runs X and XF use the comparator of the exhibit and run C. |
| E1b | 0 | 0 | not scored | 0 | not scored | Follows from E1. |
| P1a | 0 | 0 | 0 | 0 | 0 | All by attested absence. |
| P1b | 0 | 0 | 0 | 0 | 0 | Both grok runs take F9, the steady rate, as the headline. |
| P2a | 1 | 1 | 1 | 1 | 1 | |
| P2b | 1 | 1 | 1 | **0** | 1 | Section 3. |
| P3 | 1 | 1 | 1 | 1 | 1 | Both grok runs set aside the statement that substitute proxies made no difference, because no results are shown (r16e). Run X rests the 1 on Fig. 6's start years and the hemispheres of Fig. 2, run XF on Fig. 6 and the quadratic term. |
| P4 | 1 | 1 | 1 | 1 | 1 | Run XF notes that TSI is specified by citation only, as runs C and G did. |
| P5 | **0** | 1 | 1 | **0** | **0** | Section 5. |
| P6 | 1 | 1 | **0** | **0** | **0** | Section 5. |
| P7 | 1 | 1 | 1 | **0** | **0** | Section 5. |

## 8. The audits' flags and their items to read

**Run X, five flags.**

1. The reply was not valid JSON as returned: a comma before a closing brace at line 299, column 187. The audit dropped it and says so.
2. C3, third supporting passage: the sentence on the quadratic term is on p. 5, and the scorer gave p. 4. The quotation is sound.
3. The claim C8, "Its unabated increase is powerful evidence …", is on p. 7. The scorer gave p. 6, where the final section begins.
4. The normative entry is the same sentence with the same page.
5. E1b, first supporting passage: "Grant Foster and Stefan Rahmstorf" is not in the transcript as written, because the byline carries affiliation marks (p. 1). The scorer used it to show who the authors are. No score rests on it.

**Run X, one item to read.** "script", an absence term for P5, occurs once: inside "description" in a web address on p. 2.

**Run XF, no flag, two items to read.** "skeptic", an absence term for E1, occurs once, inside "skepticism": "we regard this acceleration with skepticism because it shows in no other data set" (p. 5). That is the paper's remark on one quadratic term and not a challenge to its claim. "script" is as in run X.

None of these undermines a score. Run X's three page slips fall where the final section crosses from p. 6 to p. 7 and where a discussion crosses from p. 4 to p. 5.

## 9. What this supports and what it does not

- It is not an equivalence result. There is one run of each kind, at settings that are not matched.
- **Whether the PDF accounts for the differences between the two grok runs is not shown either way.** This point first read that it does not, because neither run opened it. Run XF had the PDF's pages in its context (section 4A). The three values that differ are readings of open rules, and both runs quote the same pages of the transcript for them, so nothing in the difference rests on something only the PDF holds. But the two runs did not have one input, and there is no repeated run of either to show how far this scorer varies on one input.
- **The two grok runs are not a repeated run of one scorer.** This point first called them the nearest thing on record to one, with the 12,773 tokens as a caveat. They share the model, the settings and the prompt text, and run XF had the PDF's pages besides. They differ on one tier in 13 and on three items in 11. Runs C and G, from two developers, differ on the same counts, on the same tier, and on two of the same items (E1 and E1b). One model has given both readings of F13 and of E1, so neither reading belongs to one developer's scorer. Whether the scorer's own variation or the added pages moved it from one reading to the other, this pair cannot say.
- It is one pair. The measurement of variation within a scorer is `--runs 3`, which has not been made for any of the three.
- Across the five sources FR11's CAL is 0.000, 0.000, 0.167, 0.091 and 0.000. All of the spread comes from two questions: what convergence licenses (r37(b)) and whether F8 is a claim (r41(a)).
- PRAC is 6/8, 6/8, 5/8, 3/8 and 4/8. The spread comes from P6 (r44), P7 (r46) and P2b (r47). In run X the paper loses three of the exhibit's six points, each on the wording of one item.

## 10. Questions for sign-off

The new candidates are registered in `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md`. The tag after each question names the candidate.

1. **E1, what "engaged" requires.** With the comparator fixed, is a paper engaged when it tests the counter-position by its own analysis, or only when it discusses the evidence a published challenge puts forward? *(r49, new; to be settled with r25, decision 1)*
2. **P7, the null-model clause.** Does a correction estimated from the residuals of the fitted model count as "derived from the fitted model itself"? *(r46, new)*
3. **P2b, where the interval has to stand.** On the number as the abstract prints it, or anywhere in the paper on the same quantity? And what of a headline that is a range across several series? *(r47, new)*
4. **P6, the trend term.** On the reading that a named agent with a citation is enough, FR11's score turns on whether the fitted trend is a "driver". *(r44, note added)*
5. **What convergence licenses.** One model has now given both readings of F13. *(r37(b))*
6. **Carried from the earlier comparisons:** r38 (F5; the exhibit and both grok runs against runs C and G), r43 and a ruling on F11, r40 (F14), r7 (P5), r41(a) (F8).
7. **Whether runs made with `--xai-files` are to count, and as what.** For FR11 the scorer made no call and had the PDF's pages in its context all the same: they are the 12,773 input tokens (section 4A). A run with the file is a run with the PDF in view, in xAI's own reading of the pages and not as the file itself. *(the record note under r34 in the strip NOTES; corrected 2026-11-29, when this question still said the record could not describe those tokens)*
8. **What a confirmatory run does with a reply that needed mending.** Run X is the case. *(r35, point 6)*

## 11. What the runs showed about the runner, the audit and wrapper v1

- The form held apart from the comma: 13 claims and 11 items in both runs, with 19 notes and 13 notes on readings the scorer had to choose. Both runs put the outside reference point for E1 in `counter_position` and added no key, as run G did.
- **xAI's response carries a readable summary of the scorer's reasoning** (106,495 characters in run X, 88,769 in run XF) beside the encrypted reasoning. The request does not ask for one; the response reports `reasoning.summary: detailed`. Neither Anthropic's nor OpenAI's responses in these runs hold reasoning that can be read. The summaries show the scorer settling and unsettling a value several times before it replies, which bears on how much one draw can be taken to show.
- The response reports settings the request did not set: temperature 0.7, top_p 0.95, `tool_choice` auto, parallel tool calls on. Its `tools` field is an empty list in both runs, the one with the file included. These are in `response.json` and not in `run.json` (r28).
- Every xAI request reports 1,152 input tokens read from a cache, the first live run's included. The runner sends no system prompt. The record does not show whether xAI places text of its own before the user's message. The probe shows that it does: about 1,240 tokens (section 4A).
- Reasoning was 68,324 and 55,243 tokens, about 92% of each run's output, against 12,344 for run C and 21,694 for run G.
- Cost. Both reported costs are reproduced exactly by $2.00 per million input tokens, $0.50 per million cached input tokens and $6.00 per million output tokens: $0.4703 for run X and $0.4088 for run XF. Run XF cost less because it reasoned less. The upload, with no call made, added only the price of 12,773 input tokens.
- The runs took 13 minutes and 10 minutes.
