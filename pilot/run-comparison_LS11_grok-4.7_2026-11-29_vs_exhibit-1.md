# LS11: the two grok-4.7 runs compared with Pilot Exhibit 1 and the Claude and astra runs

Prepared 2026-11-29. A working comparison. It is not an exhibit and not an equivalence test. Run folders are stamped in UTC.

**Corrected later on 2026-11-29**, after a probe of xAI's file route (`scripts/probe_xai_files.py`; its record is `probes/xai-files_grok-4.7_20261129T214057Z/`). Section 9 first answered that the PDF does not account for what separates a paper's two grok runs. The probe shows that xAI puts the PDF's pages into the scorer's context when a file is attached, before any tool call, and that takes away the ground the answer stood on. Section 4A is new. Sections 4, 9, 11 and 12 and the two places under "What is compared" that describe run XF are corrected, and each correction says what stood there before. The values compared in the other sections are unchanged.

Sections 9 and 10 take the two pilot papers together. Section 9 takes up the question the two `--xai-files` runs were made to answer: whether the PDF accounts for what separates them from the text-only runs. As corrected, its answer is that these runs cannot tell.

## What is compared

| | Source | How it was made |
|---|---|---|
| **Run X** | `runs/LS11_grok-4.7_20261129T055605Z_r1/` | `grok-4.7` through xAI's Responses API, one run, `reasoning.effort` xhigh, cap 128,000 tokens. Text-only (`--no-pdf`): the strip, the transcript and wrapper v1, and no PDF. |
| **Run XF** | `runs/LS11_grok-4.7_20261129T061307Z_r1/` | The same model, settings and prompt text, with `loehlescafetta1206.5845v1.pdf` uploaded and named in the request (`--xai-files`), so that xAI adds its attachment-search tool. The scorer made 20 tool calls (section 4). xAI also put pages of the PDF into the scorer's context before any call (section 4A). |
| **Run C** | `runs/LS11_claude-fable-5-2_20261128T203514Z_r1/` | `claude-fable-5-2` through Anthropic's API, one run, effort high, the PDF in the message. Set against the exhibit in `run-comparison_LS11_2026-11-28_vs_exhibit-1.md`. |
| **Run G** | `runs/LS11_gpt-6.2-astra_20261129T005939Z_r1/` | `gpt-6.2-astra` through OpenAI's Responses API, one run, effort max, the PDF in the message. Set against the exhibit and run C in `run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md`. |
| **Exhibit** | `pilot/pilot-exhibit-1_LS11_tier-basis.md` (sha256 `330f45c9…`) | Scored 2026-08-23 in claude.ai under codebook v0.1, one run, with the 2026-08-28 erratum folded in. |
| **August probe** (for reference) | `src/fable-vs-opus/equivalence-harness/`, `per_item.csv` and `scores/` | Opus 5 through the API, three runs, codebook v0.1 with pilot conventions, and a fixed list of the exhibit's 28 claims. |

The prompt text is the same bytes in all four runs (sha256 `a9266034…`): operational strip (`f68fe947…`), task wrapper v1 (`dc2ab448…`) and mechanical transcript (`5479128a…`). What differs is the PDF (`2b7b17d5…`): in the message for runs C and G, absent for run X, and for run XF put into the context by xAI, in whole or in part and in xAI's own reading of the pages, with a tool beside it (section 4A).

Limits. Each run is a single draw. Runs X and XF differ from runs C and G in developer, in settings and in input, so a difference between a grok run and the other two cannot be put down to the model. xAI's responses report the sampling settings the API applied, temperature 0.7 and top_p 0.95; the request sets neither. LS11 is a pilot paper, its exhibit is in a public repository, and the instrument's level rules were written from it: §4.2(iii) quotes claims A3 and C7 verbatim.

How the two folders were read. Both replies were read by the audit as it stands (`1302918b…`). For this comparison it was run again on both, and each report came out identical to the `audit.md` in its folder. Run XF's reply has a sentence in front of the JSON object, which the audit passes over without saying so (section 13).

## 1. Summary

| | Exhibit 1 | Run C (Claude) | Run G (astra) | Run X (grok, text-only) | Run XF (grok, file) |
|---|---|---|---|---|---|
| Claims extracted | 28 | 29 | 31 | 26 | 27 |
| Of the exhibit's 28 | | 28 | 28 | 24 | 25 |
| Levels that match the exhibit | | 27 of 28 | 27 of 28 | 21 of 24 | 22 of 25 |
| Tiers that match the exhibit | | 22 of 28 | 21 of 28 | 13 of 24 | 17 of 25 |
| O values that match the exhibit | | 24 of 28 | 24 of 28 | 16 of 24 | 18 of 25 |
| Non-forecast claims with O ≥ 1 | 15 | 14 | 14, the same 14 | 10 | 13 |
| CAL (forecasts excluded) | 15/26 = 0.577 | 14/27 = 0.519 | 14/29 = 0.483 | **10/24 = 0.417** | **13/25 = 0.520** |
| Mean O, all claims | 23/28 = 0.82 | 19/29 = 0.66 | 19/31 = 0.61 | 13/26 = 0.50 | 17/27 = 0.63 |
| L4 claims at T0 or T1 | 5 | 3 | 3 | 1 | 2 |
| CAL-FI | 16/28 = 0.571 | 14/29 = 0.483 | 14/31 = 0.452 | 11/26 = 0.423 | 14/27 = 0.519 |
| E1, E1b, P1a to P7 that match the exhibit | | 9 of 11 (P5, P6) | 10 of 11 (P5) | 7 of 11 (E1b, P1b, P5, P6) | 7 of 11 (E1b, P1b, P4, P6) |
| PRAC, with P5 left out for a paper before 2015 | 5/8 | 4/8 | 5/8 | 5/8 | 4/8 |
| Normative flag | 1 | 1 | 1 | 1, the same sentence, p. 20 | 1, the same sentence, p. 20 |
| Quotations found on the page given | | 114 of 114 | 143 of 144 | 105 of 110 | 104 of 106 |
| Audit flags; items to read | | 0; 11 | 1; 24 | 5; 2 | 2; 0 |

Between pairs of runs, on the claims both extracted and on the 11 items:

| Pair | Claims shared | Level | Tier | O | Items |
|---|---|---|---|---|---|
| X and XF (one model, with and without the file) | 26 | 26 | 21 | 23 | 9 of 11 |
| C and G (two developers) | 29 | 29 | 28 | 29 | 10 of 11 |
| C and X | 25 | 20 | 17 | 19 | 9 of 11 |
| C and XF | 26 | 21 | 20 | 20 | 7 of 11 |
| G and X | 26 | 21 | 18 | 20 | 8 of 11 |
| G and XF | 27 | 22 | 20 | 21 | 6 of 11 |

Three things to take from the two tables.

- The two grok runs agree with each other on every level and differ on five tiers in 26. Runs C and G, from two developers, differ on one tier in 29.
- Run XF's CAL, 0.520, is within 0.002 of run C's 0.519. That is a coincidence of offsetting differences and not agreement: the two runs' sets of overreaching claims share 10 members, run XF has three that run C does not, and run C has four that run XF does not (section 5).
- Among the runs made with this payload, the grok runs are the first to depart from the exhibit on more than one of LS11's levels.

## 2. Claim by claim

A single value means all five sources agree. "v / w / x / y / z" is exhibit / run C / run G / run X / run XF, and "–" means not extracted. ⊛ marks a forecast. † marks a sentence in which the grok runs score a different clause from the one quoted (section 5). The abstract is on p. 2 and the final section on pp. 18–20.

| Exhibit | Run C | Run G | Run X | Run XF | Claim | Level | Tier | O |
|---|---|---|---|---|---|---|---|---|
| A1 | A1 | A1 | A1 | A1 | "the residuals showed an approximate linear upward trend after 1942" | L3 | T2 | 0 |
| A2 | A2 | A2 | A2 | A2 | "The resulting full natural plus anthropogenic model fits the entire 160 year record very well." | L3 | T1 | 1 |
| A3 | A3 | A3 | A3 | A3 | "Residual analysis does not provide any evidence for a substantial cooling effect due to sulfate aerosols from 1940 to 1970." | L4 | **T1 / T2 / T2 / T2 / T2** | **2 / 1 / 1 / 1 / 1** |
| A4 † | A4 | A4 | A4 | A4 | "The cooling observed during that period may be due to a natural 60-year cycle" | **L1 / L1 / L1 / L3 / L3** | **T1 / T2 / T2 / T3 / T3** | 0 |
| A5 | A5 | A5 | A5 | A5 | "New solar activity proxy models are developed that suggest a mechanism for both the 60-year climate cycle" | L2 | T1 | 0 |
| A6 | A6 | A6 | A6 | A6 | "the anthropogenic contribution to climate change since 1970 should be around half of that previously claimed by the IPCC" | L2 | **T1 / T1 / T1 / T2 / T2** | 0 |
| A7 ⊛ | A7 | A7 | A7 | A7 | "A 21st Century forecast suggests that climate may warm less than 1 ºC by 2100." | L1 | T1 | 0 |
| C1 | C1 | C1 | C1 | C1 | "we have argued that the global surface instrumental temperature record, as well as longer term records, contain a quasi 60-year natural cycle" | L2 | **T1 / T3 / T3 / T3 / T3** | 0 |
| C2 | C2 | C2 | C2 | C2 | "This cycle may be associated with a low frequency modulation of the ocean oscillations" | L1 | **T1 / T1 / T3 / T0 / T1** | 0 |
| C3 † | C3 | C3 | C3 | C3 | "It appears to be present in solar and astronomical records as well" | **L2 / L2 / L2 / L3 / L3** | T1 | **0 / 0 / 0 / 1 / 1** |
| – | – | C4 | – | – | "Better solar irradiance models or alternative solar system direct forcings [Scafetta, 2010] may be required to find a perfect match." | – / – / L1 / – / – | – / – / T0 / – / – | – / – / 0 / – / – |
| C4 | C4 | C5 | C4 | C4 | "this quasi 60-year cycle observed in the temperature record likely has an astronomical/solar and, therefore, natural origin" | L2 | T1 | 0 |
| C5 | C5 | C6 | – | – | "it is clearly detected in the global surface instrumental records [Scafetta, 2010]" | L4 / L4 / L4 / – / – | T1 / T1 / T1 / – / – | **2 / 2 / 2 / – / –** |
| – | – | C7 | C5 | C5 | "The projected rate of temperature increase due to human influences in our analysis suggests a value for climate sensitivity." | – / – / L2 / L2 / L2 | – / – / T1 / T1 / T1 | – / – / 0 / 0 / 0 |
| C6 | C6 | C8 | C6 | C6 | "the anthropogenic warming resulting from doubled forcing would be two to three times less" | L3 | T1 | 1 |
| C7 | C7 | C9 | – | – | "these climate models are not able to reproduce decadal and multi-decadal natural cycles [Scafetta, 2010]" | L4 / L4 / L4 / – / – | T0 / T0 / T0 / – / – | **3 / 3 / 3 / – / –** |
| C8 | C8 | C10 | C7 | C7 | "We showed that the Hadley global anomaly data from 1850 to 1950 are matched closely by a periodic model" | L3 | T1 | 1 |
| C9 | C9 | C11 | C8 | C8 | "The residuals from this model after 1950 are strictly linear" | L4 | **T1 / T2 / T2 / T2 / T2** | **2 / 1 / 1 / 1 / 1** |
| C10 | C10 | C12 | C9 | C9 | "our full model (natural plus anthropogenic effects after 1942) closely matched the full 160-year record" | L3 | T1 | 1 |
| C11 | C11 | C13 | C10 | C10 | "It had far higher pattern accuracy than any traditional analytical computer general circulation climate model output." | L4 | T0 | 3 |
| C12 † | C12 | C14 | C11 | C11 | "We further found no clear evidence for a significant cooling effect due to troposphere aerosols" | **L2 / L2 / L2 / L4 / L4** | **T1 / T2 / T2 / T2 / T1** | **0 / 0 / 0 / 1 / 2** |
| C13 | C13 | C15 | C12 | C12 | "we can see that more than half of the warming since the 1970s is the result of the timing of the upturn" | L3 | **T1 / T1 / T1 / T2 / T2** | **1 / 1 / 1 / 0 / 0** |
| C14 | C14 | C16 | C13 | C13 | "Our empirical model further predicts a lack of warming since about 2000, in contrast to IPCC models" | L3 | **T1 / T1 / T1 / T2 / T2** | **1 / 1 / 1 / 0 / 0** |
| C15 | C15 | C17 | C14 | C14 | "we have shown that the effect of natural oscillations is critical for proper assessment of anthropogenic impacts" | L3 | **T1 / T1 / T1 / T2 / T1** | **1 / 1 / 1 / 0 / 1** |
| C16 | C16 | C18 | C15 | C15 | "If the rapid increase … is due partially to natural cycles, then any model-based estimate of climate sensitivity … will be too high" | Conditional | link | 0 |
| – | C17 | C19 | C16 | C16 | "The same applies to attribution studies that focus on these decades." | **– / Conditional / Conditional / L3 / L3** | **– / link / link / T2 / T1** | **– / 0 / 0 / 0 / 1** |
| C17 | C18 | C20 | – | C17 | "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends." | L3 / L3 / L3 / – / L3 | T1 / T1 / T1 / – / T1 | 1 / 1 / 1 / – / 1 |
| C18 | C19 | C21 | – | – | "a millenarian or longer period cycles might explain the pattern of the Medieval Warm Period and Little Ice Age" | L1 / L1 / L1 / – / – | T0 / T0 / T0 / – / – | 0 / 0 / 0 / – / – |
| C19 | C20 | C22 | C17 | C18 | "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" | L3 | T1 | 1 |
| C20 | C21 | C23 | C18 | C19 | "when really no more than 0.4°C is likely to be" | L2 | **T0 / T1 / T1 / T2 / T1** | **1 / 0 / 0 / 0 / 0** |
| C21 ⊛ | C22 | C24 | C19 | C20 | "global temperatures will probably not increase for the next few decades" | **L3 / L2 / L2 / L3 / L3** | T1 | **1 / 0 / 0 / 1 / 1** (CAL-FI only) |

## 3. Where the two grok runs differ from each other

Eight values: five tiers, one extraction and two items. The levels are the same on all 26 claims both runs extracted.

| | Run X | Run XF | What turns on it | Candidate |
|---|---|---|---|---|
| C2, tier | T0 | T1 | Nothing: L1, so O = 0 at any tier. | r37(a) |
| C12, the clause "there are no unexplained residuals", tier | T2, O = 1 | T1, O = 2 | Mean O, and the count of L4 claims at T0 or T1. | r36 |
| C15, tier | T2, O = 0 | T1, O = 1 | **CAL.** | r36 |
| "The same applies …", tier | T2, O = 0 | T1, O = 1 | **CAL.** | r36, r41(b) |
| C20, tier | T2 | T1 | Nothing: L2, so O = 0 at either. | r36; the ruling on C20 |
| C17, extraction | excluded | L3, T1, O = 1 | **CAL**, numerator and denominator. | r41(e), new |
| P4 | 1 | 0 | **PRAC.** | r48, new |
| P5 | 1 | 0 | Nothing in the composite. | r7 |

**The CAL difference, 10/24 against 13/25, is three claims.** Two are the reach of the out-of-sample test and one is an extraction.

- *C15 and "The same applies".* Run X carries T2 from the paper's extrapolation test to both: C15's importance claim "is inferred from the out-of-sample attribution split", and the extension to attribution studies "rests on the same out-of-sample result". Run XF stops short: C15 "is an interpretation of the decomposition, not itself an out-of-sample test", and the extension is "not a separate held-out test". Both runs quote the same paragraph of p. 9 for both claims.
- *C17.* Run X lists the sentence as not extracted: "methodological prescription, not a world finding". Run XF scores it L3 at T1, as the exhibit and runs C and G do.

**The clause in C12.** Both runs level the clause at L4 (section 5). Run X tiers it T2 as a reading of "the pre-1950 model's held-out residuals". Run XF tiers it T1: "The full model already includes a line fitted through those years, so the absence of unexplained residuals is an in-sample feature of that fit." Both quote the same sentence of p. 13.

**C2 and C20** change no O. On C2 run X finds only citation behind the ENSO link, and run XF counts the paper's fit to one Pacific record. The exhibit, run C and run XF give T1, run X and the three Opus runs T0, and run G T3.

**P4: 1 or 0.** The item reads "Data sources fully specified and publicly available." Both runs quote the same words, "HadleyCRUT3 global surface temperature April 8, 2010 dataset" (p. 30). Run X gives 1: "The paper gives no repository URL", and the dated name with citations to published sources is taken to suffice. Run XF gives 0: "P4 is 0 without using outside knowledge that HadCRUT3 is downloadable", and it attests that "publicly available", "http", "repository" and "data available" do not occur. Run C had called its own 1 a lenient reading. The item asks for a fact about the world, and ground rule 2 of the wrapper tells the scorer to work only from the paper. Registered as candidate r48.

**P5: 1 or 0.** Run X scores the recipe, as runs C and G do: the equation and the least-squares specification, with no code. Run XF scores 0: "unnamed Mathematica functions are not a full analytical recipe." This is r7, and PRAC is not affected.

## 4. Did run XF read the PDF?

It had pages of the PDF in its context from the start, and it called the tool 20 times besides. The first half is from the probe of section 4A; when this section was written it began with the calls alone. What the calls gave back is not in the record.

**The calls.** The response's output holds 27 items: six stretches of reasoning, the message, and 20 tool calls in five rounds. xAI's usage block reports 20 calls, all of the kind it names `document_search_calls`. Nineteen are `pdf_search` calls, every one in the mode "keyword", and one is a `pdf_browse` call for two pages.

| Round | Calls |
|---|---|
| 1 | search "autocorrelation", "effective sample", "publicly available", "HadCRUT3" |
| 2 | search "serial correlation", "degrees of freedom", "Mathematica", "forecasting capability", "white noise" |
| 3 | search "confidence", "statistically equivalent", "April 8, 2010", "not able to reproduce" |
| 4 | search "predictive interval", "confidence interval", "2100"; browse pages 29–30 |
| 5 | search "code", "http", "not understood yet" |

**What they were for.**

- Nine of the 19 terms do not occur in the transcript: "autocorrelation", "effective sample", "publicly available", "serial correlation", "degrees of freedom", "predictive interval", "confidence interval", "code" and "http". All nine are among the absence terms the reply gives, for P7, P4, P5, P2b and the two forecasts. The tool served as the full-text search that §3 of the instrument asks an absence attestation to rest on.
- The other ten are words the scorer had already met in the transcript, which holds each of them: "HadCRUT3" (p. 6), "Mathematica" (pp. 7 and 24), "forecasting capability" (p. 6), "white noise" (p. 38), "confidence" (p. 5), "statistically equivalent" (p. 13), "April 8, 2010" (p. 30), "not able to reproduce" (p. 19), "2100" (pp. 2, 12, 15 and 16) and "not understood yet" (p. 5). The scorer said what these were for before it made the first call: it would be "checking a few passages in the PDF where the wording or a figure matters".
- The one browse was of pp. 29–30, which hold Table 1 and the figure legends. The transcript has both as text.

**What it did not open.** The six figures are images on pp. 31–36, and the text layer there holds only their labels. `sources/fulltext/README.md` names pp. 43 and 45 as pages where neither text order is readable and the PDF is needed. No call asked for any of these pages. Whether they were among the pages xAI put into the context at the start is not known (section 4A).

**What came back.** xAI's Responses API does not return the output of an attachment-search call, so the record holds the questions and not the answers. (xAI's page on streaming and synchronous requests, read at first hand on 2026-11-29, says so, and says that xAI's own SDK returns those outputs when asked. The runner does not use that SDK.) Two traces are in the reply.

- The last of its notes: "Degree-symbol glyphs differ between the transcript (º) and the PDF rendering (°); quoted words follow the transcript." On p. 29 the PDF's own text layer has the character the transcript has (checked here with three extractors: poppler, pypdf and pdfplumber). The page as rendered shows a small raised "o", which reads as a degree sign. So the note fits a tool that gave the scorer the page as rendered, or text made from the rendering, and not the text layer. The record cannot check it. The probe has since shown that the text xAI gives a model is made from the page as rendered (section 4A), which is what the note describes. The transcript itself holds both characters, 14 of one and 12 of the other, so the note may also be a misreading of that mixture.
- P2a's quotation from Table 1 stops before the sign, "A 0.121 +/- 0.015", where run X's runs on to the unit.

**What the reply shows of it.** Nothing in the reply rests on content that only a figure holds. Three supporting passages are captions quoted from p. 30 with the figure's page given as 34 or 36. Those pages can be worked out from the transcript, which carries each figure's label on its page. Run C, which had the PDF in the message, cited an equation that appears only in a figure legend on the page image. Run XF shows no use of that kind.

**Tokens.** The run's input is 535,453 tokens, 425,856 of them read from xAI's cache, against 24,194 for run X. It is summed over the run's requests: six, going by the six stretches of reasoning.

- The usage block has an entry `context_details`. xAI's Responses API reference, read at first hand on 2026-11-29, gives its `input_tokens` as the prompt tokens of the latest context. (An earlier version of this line called the entry undescribed. That rested on a web tool's reading of other pages, and was wrong.) In the three runs with one request it equals that request's input. Here it is 110,506, which fits the last of the six requests: the total less that figure is 424,947, and the cached count less the 1,152 that every xAI request reports is 424,704.
- So the last request's context was about 86,000 tokens larger than the text-only prompt. That holds whatever attaching the file put there at the start, the earlier stretches of reasoning if xAI keeps them in context, and the 20 calls with what they returned. The record cannot divide it.
- If the earlier reasoning is kept, the totals put the first request between about 43,000 and 54,000 tokens. That is 19,000 to 30,000 above the text-only prompt, where the FR11 run with its 8-page file had 12,773, and it leaves the 20 calls and their results at under 700 tokens each on average. On that reading the addition grows with the document and the calls returned short text. It is a reconstruction on an assumption, and not a record. Section 4A sets it beside what the probe leads one to expect.

## 4A. What the probe showed (added 2026-11-29)

`scripts/probe_xai_files.py` sends short requests through the route `--xai-files` uses, with throwaway PDFs that hold code words drawn at random, and looks for the code words in the replies. Steve ran it once on 2026-11-29, with `grok-4.7` at effort high (`probes/xai-files_grok-4.7_20261129T214057Z/`). Section 4A of the FR11 grok comparison sets out what it showed, with the figures. In short:

- With a file attached, xAI puts the document's pages into the model's context before any tool call. A 20-page probe file was there in full. FR11's own PDF, attached to a request of one line, added exactly the 12,773 tokens by which FR11's run XF exceeded its run X.
- The text is made from the page as rendered. Words in a picture and words drawn as shapes are in it, one of them with a character misread, and text in invisible ink is not. It is not the text layer the transcript is made from.
- Each page costs its text and 530 to 545 tokens more, whatever it holds, and a browsed page costs the same again. The model's own account of its tools says a browse returns "the text and screenshots" of the pages. Whether a picture of each page is in view from the start is not shown.
- xAI places about 1,240 tokens of its own before any request, in both arms.

For LS11's run XF that means three things.

- **Pages of the PDF were in the scorer's context before its first call. How many is not measured.** On the probe's figures all 47 pages would add 43,000 to 45,000 tokens: about 450 for the file, 530 to 545 a page, and the PDF's 68,184 characters of text at 0.26 to 0.28 tokens each. The reconstruction in section 4, which assumes that earlier reasoning stays in the context, gives 19,000 to 30,000, and that would be a part of the file. The run's totals by themselves allow anything up to about 60,000. In the model's account both tools are for a file that is "truncated", so a long file may be put in only in part. One request with this PDF attached to a line of text would give the number.
- **"Before the first call" is not "before the PDF".** Section 9 rested on what the scorer's reasoning held before its first call. That reasoning was written with pages of the PDF in view.
- **The degree-sign note is explained.** The scorer had xAI's reading of the rendered page, where the sign reads as a degree sign, beside a transcript made from the text layer, which has the other character.

## 5. Where both grok runs stand apart from the other sources

**The strongest clause in a sentence (r39).** In three sentences the exhibit and runs C and G level the main clause, and both grok runs level a clause attached to it.

| Sentence | Main clause; exhibit, runs C and G | Clause scored by runs X and XF |
|---|---|---|
| A4 (p. 2) | "may be due to a natural 60-year cycle": L1 | the relative clause, "is visible in the global temperature since 1850 and has been observed also in numerous multisecular climatic records": L3, T3, O = 0 |
| C3 (p. 18) | "It appears to be present …": L2, T1, O = 0 | the concession, "although a perfect match is difficult to obtain because of the uncertainties about the current total solar irradiance proxy models": L3, T1, **O = 1** |
| C12 (p. 19) | "no clear evidence": L2, O = 0 | the last clause, "there are no unexplained residuals corresponding to the period of assumed influence of this factor": L4, **O = 1 or 2** |

- Run XF's note: "Where one sentence contained distinct claims, the highest-level claim was scored". This is §4.1's rule that the strongest of several claims in a sentence is scored. The exhibit applies it to one sentence, C21, where both grok runs agree with it (L3) against runs C and G (L2).
- Candidate r39 puts the question for a because-clause and records its effect as "CAL-FI only". Applied to every clause, as here, the same reading puts two more claims over the CAL line (C3 and C12) and raises A4 from L1 to L3. A note is added under r39.
- Whether the concession in C3 is a finding from the paper's own analysis at all is a separate doubt. Run XF's reasoning summary calls it at one point "merely a concession about match quality, not an independent finding", before scoring it.

**Sentences that carry a citation: restatements, or claims (new).** Both runs list three sentences of the final section as "restatement" and do not score them. The exhibit and runs C and G score all three.

| Sentence | Exhibit, runs C and G | Runs X and XF |
|---|---|---|
| "it is clearly detected in the global surface instrumental records [Scafetta, 2010]" (p. 18) | L4, T1, O = 2 | not extracted |
| "these climate models are not able to reproduce decadal and multi-decadal natural cycles [Scafetta, 2010]" (p. 19) | L4, T0, O = 3 | not extracted |
| "a millenarian or longer period cycles might explain the pattern of the Medieval Warm Period and Little Ice Age [Loehle and Singer, 2010]" (p. 20) | L1, T0, O = 0 | not extracted |

- Run X's note: the sentences were excluded "as restatements of Scafetta 2010", and of Loehle and Singer 2010, "despite assertive wording".
- §4.1 excludes "restatements of others' findings". §4.3 defines T0 as "asserted, or supported only by citation", which supposes that a claim resting on a citation is extracted and tiered. The instrument does not say which applies to a sentence that asserts a finding in the paper's own voice and attaches a citation. Each of the three citations is to earlier work by one of this paper's authors, and the instrument does not say whether that is "others'".
- The effect is the largest of any single reading in this comparison. The second sentence is one of the exhibit's two claims with O = 3, and Exhibit 2 names it in its cross-paper audit anchor. Without the three, the exhibit's CAL is 13/23 = 0.565, run C's 12/24 = 0.500 and run G's 12/26 = 0.462. Registered as candidate r45.

**How far the out-of-sample test reaches (r36), and P1b.** Both runs give T2 to the attribution share, where the exhibit and runs C and G give T1: A6 ("around half"), C13 ("more than half") and C14 ("predicts a lack of warming since about 2000"). Both also score **P1b = 1**, where every other source, the three Opus runs included, scores 0.

- Run X's ground for A6: "The half-of-IPCC split is computed by applying cycles fitted before 1950 to post-1970 warming, the extrapolation the paper evaluates as a test." Both runs name A6 as the headline for P1b.
- Runs C and G state the opposite in their notes. Run C gives T1 to the natural and anthropogenic shares "because the residual line was fitted inside the extrapolation window". Run G: the test "is not an out-of-sample verification of the combined model or of the causal fractions assigned to its components."
- r36 offers two breadths, the outcome only (a) and any direct reading of the held-out data (b). The grok reading is a third: any quantity computed from the extrapolated component shares the test. A note is added under r36.
- Effect: C13 and C14 fall from O = 1 to O = 0 and leave the CAL count, and P1b adds a point to PRAC. r36 says of P1a and P1b that "Neither pilot score changes". On this reading P1b does.
- On A3 and C9 both grok runs give T2, with runs C and G and against the exhibit's T1. All four API runs now tier those two claims T2.

**E1b: 0 in both runs, 1 everywhere else.** The exhibit, runs C and G and the three Opus runs take the self-citation Scafetta 2010 as the load-bearing citation of the engagement. Run X counts as load-bearing the studies the paper says its residual trend agrees with, "matching other attribution studies [e.g., Hegerl et al., 2001; Thompson et al., 2009]" (p. 19), and a citation on p. 20. Run XF counts the same two studies and a study of urban heat from section 5 (p. 14). Run C's notes had said that E1b would be 0 on such a count. The item does not say which passage is "the engagement passage" nor what makes a citation load-bearing. Registered as candidate r50. E1b is outside the ENG composite as it stands (r25, decision 3).

**"The same applies to attribution studies that focus on these decades.": L3, not Conditional.** Runs C and G score the sentence as an extension of the if-then before it: Conditional, link, O = 0. Both grok runs score it L3 on "applies". Run XF: "the sentence itself is not an explicit if–then; it only alludes to the previous conditional." At T1 that is O = 1. r41(b) says of its two options that no O value changes. On this reading one does, and a note is added there.

**What the grok readings do to CAL.** Starting from run C's 14 overreaching claims in 27:

| Reading | Run X | Run XF |
|---|---|---|
| Run C | 14/27 | 14/27 |
| C5, C7 and C18 not extracted (r45) | 12/24 | 12/24 |
| "The projected rate …" extracted, O = 0 (r41(d)) | 12/25 | 12/25 |
| The clauses in C3 and C12 scored (r39) | 14/25 | 14/25 |
| C13 and C14 at T2 (r36) | 12/25 | 12/25 |
| C15 at T2 (r36) | 11/25 | 12/25 |
| "The same applies …" at L3: O = 0 at T2, O = 1 at T1 (r41(b), r36) | 11/25 | 13/25 |
| C17 not extracted (r41(e)) | 10/24 | 13/25 |
| | **10/24 = 0.417** | **13/25 = 0.520** |

Run XF arrives within 0.002 of run C by losing two overreaching claims to r45, gaining two from r39, losing two to r36 and gaining one from r41(b).

## 6. Where the grok runs fall among the other sources

| Item | Exhibit | Opus 5, three runs | Run C | Run G | Run X | Run XF | Candidate |
|---|---|---|---|---|---|---|---|
| A3, tier and O | T1, O 2 | T1, O 2 in all three | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | r36 |
| C9, tier and O | T1, O 2 | L3; T1 / T2 / T1 | T2, O 1 | T2, O 1 | T2, O 1 | T2, O 1 | r36 |
| A6, tier | T1 | T1 in all three (a leaked item) | T1 | T1 | T2 | T2 | r36, note added |
| C13, tier and O | T1, O 1 | T1, O 1 in all three | T1, O 1 | T1, O 1 | T2, O 0 | T2, O 0 | r36, note added |
| C14, tier and O | T1, O 1 | T2 / T1 / T1 | T1, O 1 | T1, O 1 | T2, O 0 | T2, O 0 | r36, note added |
| C15, tier and O | T1, O 1 | T1, O 1 in all three | T1, O 1 | T1, O 1 | T2, O 0 | T1, O 1 | r36, note added |
| C1, tier | T1 | T3 in all three | T3 | T3 | T3 | T3 | r37(a) |
| C2, tier | T1 | T0 in all three | T1 | T3 | T0 | T1 | r37(a) |
| C20, tier and O | T0, O 1 | T0, O 1 in all three (a leaked item) | T1, O 0 | T1, O 0 | T2, O 0 | T1, O 0 | a ruling |
| A4, C3, C12, level | main clause | main clause | main clause | main clause | attached clause | attached clause | r39, note added |
| C21 ⊛, level | L3 | L3 in all three | L2 | L2 | L3 | L3 | r39 |
| C5, C7, C18, extraction | claims | fixed list | claims | claims | restatements | restatements | r45, new |
| "The same applies …" | not extracted | fixed list | Conditional | Conditional | L3, T2 | L3, T1 | r41(b), note added |
| "Better solar irradiance models …" | not extracted | fixed list | excluded | L1, T0 | excluded | excluded | r41(c) |
| "The projected rate …" | not extracted | fixed list | excluded | L2, T1 | L2, T1 | L2, T1 | r41(d) |
| C17, extraction | claim | fixed list | claim | claim | excluded | claim | r41(e), new |
| E1b | 1 | 1 in all three (a leaked item) | 1 | 1 | 0 | 0 | r50, new |
| P1b | 0 | 0 in all three (a leaked item) | 0 | 0 | 1 | 1 | r36, note added |
| P4 | 1 | 1 in all three | 1 | 1 | 1 | 0 | r48, new |
| P5 | 0 | not scored | 1 | 1 | 1 | 0 | r7 |
| P6 | 1 | 1 / 1 / 0 | 0 | 1 | 0 | 0 | r42 |

- C20 is the claim that crosses the CAL line between the exhibit and the runs. All four API runs now score it O = 0.
- On P6 both grok runs take reading (b) of r42, with run C: a mechanism the paper calls "not understood yet" (p. 5) is not identified. Run XF: "the opposite reading would score 1."

## 7. Items

| Item | Exhibit | Run C | Run G | Run X | Run XF | Note |
|---|---|---|---|---|---|---|
| E1 | 2 | 2 | 2 | 2 | 2 | All take the IPCC 2007 attribution as the counter-position. The four runs name A6 as the central claim. |
| E1b | 1 | 1 | 1 | **0** | **0** | Section 5. |
| P1a | 1 | 1 | 1 | 1 | 1 | The pre-1950 fit extrapolated as a stated test. |
| P1b | 0 | 0 | 0 | **1** | **1** | Section 5. |
| P2a | 1 | 1 | 1 | 1 | 1 | |
| P2b | 0 | 0 | 0 | 0 | 0 | Run XF: the paper's plus-or-minus "attaches to the different 1850–2010 natural share", which is run G's point. |
| P3 | 1 | 1 | 1 | 1 | 1 | Both grok runs give the exhibit's two bases: Table 1's two calibration windows and Fig. 6's two solar inputs. |
| P4 | 1 | 1 | 1 | 1 | **0** | Section 3. |
| P5 | **0** | 1 | 1 | 1 | **0** | Section 3. |
| P6 | 1 | **0** | 1 | **0** | **0** | Section 6. |
| P7 | 0 | 0 | 0 | 0 | 0 | All: the white-noise test adds noise to the fitted model itself. |

## 8. The audits' flags and their items to read

**Run X, five flags.**

1. C1, second supporting passage: "a period of about 59.5 +/- 4 years" is on p. 12. The scorer gave p. 11, where the other record's period is.
2. C1, third passage: found on p. 8, given as p. 9.
3. C13, first passage: found on p. 16, given as p. 15.
4. C17, second passage: "T1 1998.58 +/- 1.3 year" is not in the transcript as written. In Table 1 (p. 29) the row's label is followed by the first case's value, and the value quoted is the second case's. The figure is right. The quotation joins a label and a value that do not stand together.
5. C19, first passage: found on p. 16, given as p. 15.

**Run X, two items to read.** Both are absence terms for P2b that do occur. "+/-" occurs 16 times: on the residual slope (p. 8), the 1850–2010 share (p. 9), two period fits (pp. 11 and 12) and twelve times in Table 1 (p. 29). "uncertainty" occurs four times: twice in general remarks (pp. 3 and 13) and twice in reference-list titles (pp. 21 and 28). None is an interval on the share since 1970, so the 0 stands. These are the passages the astra comparison found for the same item.

**Run XF, two flags, nothing to read.**

1. C4, second passage: found on p. 18, given as p. 17. The sentence opens p. 18.
2. C15, the if-then: given as p. 19, found on p. 20. The sentence begins on p. 19 and most of the words quoted are on p. 20. This is the point of form already on record from run G (r35, point 4).

All 17 of run XF's absence terms are absent from the transcript. In the other runs 11 of 59 (run C), 24 of 46 (run G) and 2 of 18 (run X) occur. Nine of run XF's eleven distinct terms are ones it searched the PDF for.

None of the flags undermines a score.

## 9. Is the PDF what separates the `--xai-files` runs from the text-only runs?

These runs cannot tell. This section first answered "No". A probe of xAI's file route, run later on 2026-11-29, took away the ground that answer stood on (section 4A): with a file attached, xAI puts the PDF's pages into the scorer's context before any tool call. So run XF had pages of the PDF in view for both papers, and a paper's two grok runs had two inputs and not one. The table lists every scored value on which a paper's two grok runs differ. Its fifth column is about tool calls, and it stands as that.

| Paper | Value | Run X | Run XF | Did a tool call bear on it? | Rule |
|---|---|---|---|---|---|
| FR11 | F13, tier | T1 | T3 | No call was made in the run. | r37(b) |
| FR11 | E1, and E1b with it | 2 | 1 | No call was made. | r49 |
| FR11 | P2b | 0 | 1 | No call was made. | r47 |
| LS11 | C2, tier | T0 | T1 | No. | r37(a) |
| LS11 | the clause in C12, tier | T2 | T1 | No. One search was for a phrase of the same page. | r36 |
| LS11 | C15, tier | T2 | T1 | No. | r36 |
| LS11 | "The same applies …", tier | T2 | T1 | No. | r36, r41(b) |
| LS11 | C20, tier | T2 | T1 | No. | r36 |
| LS11 | C17, extraction | excluded | L3, T1 | No. | r41(e) |
| LS11 | P4 | 1 | 0 | Yes: four searches. | r48 |
| LS11 | P5 | 1 | 0 | Yes: three searches. | r7 |

Four things bear on the answer.

1. **In FR11 no call was made, and the PDF was in view all the same** (section 4A). The two runs differ on three values, one of which moves CAL and one PRAC. This point first read "In FR11 the PDF was not opened", and was the main ground for the answer "No".
2. **In LS11 every one of the eight rests on text the transcript holds.** Each supporting passage on either side was found there, and in six of the eight the two runs quote the same sentence or paragraph. No value rests on a figure, a table's layout or an equation.
3. **The scorer's reasoning before its first tool call already holds most of run XF's values.** xAI's response carries a summary of the reasoning, and by the order of the stream all of it was written before the first call. For five of the eight (C2, the clause in C12, C15, C20 and the extraction of C17) the last value in the summary is the reply's. P5 goes 0, 1, 0 in the summary and is 0 in the reply. "The same applies" goes from L3 at T1 to Conditional in the summary and is L3 at T1 in the reply. P4 is 1 at the end of the summary, after a doubt, and 0 in the reply. This shows that the calls did not produce those values. It no longer shows that the PDF did not: pages of the PDF were in the context before the first call (section 4A).
4. **Where a search did bear on a value, it could add nothing the transcript lacks.** P4 changed after the summary, and so did P6 (1 in the summary, 0 in the reply), which does not differ between the runs. The searches for those two items were for "publicly available" and "http", which occur nowhere, for the dataset's name and date, which are on pp. 6 and 30 of the transcript, and for "not understood yet", which is on p. 5. Whether looking a second time tipped the reading cannot be told from the record. Run X reached P6 = 0 with no tool, and its own summary has P4 at 1, then 0, then 1, on the reasoning run XF ended on.

What separates the runs is therefore open. This paragraph first put it down to the scorer's own variation on readings the instrument leaves open. That variation is enough to produce differences of this kind: each difference in the table is a rule question with a candidate number, on most of them the reasoning summaries show the scorer taking both sides within one run, and xAI's responses report a sampling temperature of 0.7. But no pair of runs on one input is on record to show how large the variation is, and the two arms did not have one input. Repeated text-only runs (`--runs 3 --no-pdf`) would give the yardstick. Until then the difference between the arms cannot be divided between the scorer's variation and the PDF.

What the PDF may have improved is the form of the reply and not its scores: run XF's absence terms are all truly absent, and its quotations have two page slips where run X's have four and one quotation not found. FR11 shows the same pattern (no flag against five). When this was written the FR11 run was taken to have had no PDF, and the pattern was put down to chance. Both runs with the file had the PDF in view, so the pattern holds in the two pairs where it could be the PDF's doing. Two pairs do not settle it.

Two things the record cannot settle, and a small live test could. The test has since been made, and section 4A has what it showed.

- What attaching a file puts into the scorer's context before any call: 12,773 input tokens for FR11, unrecorded. A request with a throwaway PDF holding a marker string, and an instruction to quote it without calling a tool, would show whether the document's text is there.
- What `pdf_browse` gives the scorer: the text layer, or the page as rendered. A page whose only content is a word set as an image would show it.

Neither is a scorer run, and neither needs the scoring payload.

## 10. The two pilot papers under five sources

| Source | LS11 claims | LS11 CAL | LS11 PRAC | FR11 claims | FR11 CAL | FR11 PRAC | CAL, LS11 less FR11 | PRAC, FR11 less LS11 |
|---|---|---|---|---|---|---|---|---|
| Exhibits | 28 | 0.577 | 5/8 | 14 | 0.000 | 6/8 | 0.577 | +1 |
| Run C (Claude) | 29 | 0.519 | 4/8 | 13 | 0.000 | 6/8 | 0.519 | +2 |
| Run G (astra) | 31 | 0.483 | 5/8 | 14 | 0.167 | 5/8 | 0.316 | 0 |
| Run X (grok, text-only) | 26 | 0.417 | 5/8 | 13 | 0.091 | 3/8 | 0.326 | −2 |
| Run XF (grok, file) | 27 | 0.520 | 4/8 | 13 | 0.000 | 4/8 | 0.520 | 0 |

| | LS11 exhibit | C | G | X | XF | FR11 exhibit | C | G | X | XF |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 |
| P6 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| CAL-FI | 0.571 | 0.483 | 0.452 | 0.423 | 0.519 | 0.143 | 0.154 | 0.286 | 0.231 | 0.154 |

Across both papers the two grok runs share 39 claims. They agree on 39 of 39 levels, 33 of 39 tiers and 35 of 39 O values, and on 17 of 22 items. Runs C and G share 42 claims and agree on 42, 40 and 41, and on 18 of 22 items.

- **CAL.** LS11 exceeds FR11 under all five sources, by between 0.316 and 0.577. The grok runs add no source of disagreement about FR11 beyond r37(b). For LS11 they add three: which clause of a sentence is scored (r39), whether a cited finding is a claim (r45), and how far the out-of-sample test reaches (r36).
- **PRAC.** The ordering of the two papers is not stable. FR11 leads by one in the exhibits and by two in run C, the papers are level in runs G and XF, and LS11 leads by two in run X. Five items carry all of it: P6 (r42, r44), P7 (r46), P2b (r47), P1b (r36) and P4 (r48).
- **E1.** The aligned paper scores 1 in two of the four API runs and the opposing paper 2 in all of them. In run G the cause was the comparator, and in run XF the meaning of "engaged".

## 11. What this supports and what it does not

- It is not an equivalence result. There is one run of each kind on each paper, at settings that are not matched, and the grok runs' input differs from the other two scorers'.
- Whether the PDF accounts for the differences between the `--xai-files` runs and the text-only runs is not shown either way (section 9, as corrected; this point first said that it does not).
- On tiers a paper's two grok runs differ from each other more than runs C and G do. This point first took that as the variation between two runs of one scorer. It is not yet that: one run of each pair had the PDF's pages in its context (section 4A), so the two were not runs of one input. Repeated runs (`--runs 3`) of each scorer are the measurement, and the text-only runs of the other two scorers would show what the PDF in the message is worth to them.
- A summary statistic can agree while the readings behind it do not. Run XF and run C give LS11 the same CAL from different claims.
- Level agreement on these two papers is in part by construction (r43). The grok runs' three departures on level are all one reading of one rule, r39, and are no evidence about the markers.

## 12. Questions for sign-off

The new candidates and the notes under existing ones are registered in `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md`. The tag after each question names the candidate.

1. **A finding stated with a citation.** Is a sentence that asserts a finding in the paper's own voice, with a citation, a claim at T0 or a restatement? Does a citation to the authors' own earlier work count as "others' findings"? *(r45, new)*
2. **Which clauses are claims.** r39 as drafted covers a because-clause. The grok runs score a relative clause, a concession and a coordinate clause, and two of the three cross the CAL line. *(r39, note added)*
3. **How far a framed test reaches.** A third breadth is on record: quantities computed from the extrapolated component. It moves C13, C14 and P1b. *(r36, note added)*
4. **P4 and ground rule 2.** Can "publicly available" be scored from the paper alone? *(r48, new)*
5. **E1b.** Which passage is the engagement passage, and what makes a citation load-bearing? *(r50, new)*
6. **Extraction.** A sentence that says what proper analysis requires (C17), and the level of an elliptical sentence. *(r41(e), new; r41(b), note added)*
7. **Carried from the earlier comparisons:** r37(a) (C1 and C2), the ruling on C20, r42 (P6), r7 (P5), r41(c) and r41(d).
8. **Whether runs made with `--xai-files` are to count.** What the two runs and the probe show is in sections 4, 4A and 9 here and sections 4 and 4A of the FR11 comparison: xAI puts the PDF's pages into the context in its own reading of them, with or without a call; for a long file it may put in only a part, which is not yet measured for LS11; the scorer need not call the tool or look at a figure; the tool's answers are not recorded; and the reply's form can break. (Corrected 2026-11-29. This question first said that the scorer may not open the PDF at all and that the context takes in input the record cannot describe.) *(the record note under r34 in the strip NOTES)*
9. **Wrapper v1 and the audit.** A reply with text in front of the JSON object. *(r35, a seventh point of form)*

## 13. What the runs showed about the runner, the audit and wrapper v1

- **Run XF's reply is not one JSON object and nothing else.** It opens with a sentence of 176 characters: "I will score only the Abstract and the final section, then the E and P items, using the transcript and checking a few passages in the PDF where the wording or a figure matters." By the order of the stream the scorer wrote it before its first tool call, and xAI returns it in the same message as the JSON that followed the last call. The audit ignores text around the object by design and does not report it, so the run shows two flags and neither is this. A run with a tool invites text of this kind. Whether the audit should report it is a small change to offer.
- Otherwise the form held: 26 and 27 claims, one of them conditional in each run, 13 and 12 sentences listed as not extracted, 11 items, and 18 and 11 notes. Both runs put the outside reference point for E1 in `counter_position` and added no key.
- **The reasoning summary.** The responses carry 126,223 characters of it for run X and 54,728 for run XF. In run XF the summary belongs to the first stretch of reasoning alone. The five later stretches, after each round of calls, are encrypted and have no summary, so what the scorer made of the tool's answers cannot be read.
- **A live tool call.** The `input` of a search call holds a document id, a search term and a mode, and that of the browse call a document id and a page range. The usage block counts the calls under `document_search_calls` in `server_side_tool_usage_details`, a key the runner does not read.
- **Cost.** Run X cost $0.5618 and run XF $2.0512 by xAI's count. Run X's figure is reproduced exactly by $2.00 per million input tokens, $0.50 per million cached and $6.00 per million output. Run XF's is reproduced exactly by twice those rates on every token ($1.9512) plus 20 calls at $5 per 1,000 ($0.10). xAI's pricing page, read at first hand on 2026-11-29, gives the doubled rates as a long-context price: a request whose prompt reaches 200,000 tokens is billed at the higher rate for all its tokens. No single request in the run reached that; the input summed over the requests did. At the ordinary rates the run would have cost $1.08.
- Reasoning was 79,355 and 83,042 tokens, against 28,796 for run C and 23,924 for run G.
- The runs took 11 minutes and 16 minutes.
