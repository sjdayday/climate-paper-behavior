# Handoff: the scorer runs and the comparisons between them

Written 2026-11-28, after commit `fe09309`. Run stamps are in UTC, so the latest folders are stamped 2026-11-29.

Brought up to date on 2026-11-29, after the grok runs were read and compared. That session's documents and code were committed later on 2026-11-29, in four commits. The run folders and the probe's folders were not committed until 2026-11-30 (section 6, item 2).

Also on 2026-11-29, in another session, the path for Google's models was written (section 5A). Steve made the first live Google runs on 2026-11-30 (sections 2 and 5A). The second was cut off at Google's limit for one request, and on his word the runner now sends Google's further request for such a reply. A third run, LS11 again with a higher cap, took two requests and is complete. The path and the four Google run folders were committed on 2026-11-30 (UTC; the evening of 29 November, Pacific time), on Steve's word. The complete LS11 run was then compared with the exhibit and the five earlier runs (section 3), and candidate r51 was registered.

Later on 2026-11-30 (UTC; still the evening of 29 November, Pacific time), on Steve's word, the four grok run folders and the probe's two folders were committed, in two commits, and the stash of leftover git lock files was emptied. The FR11 Gemini run was then compared claim by claim with the exhibit and the four other runs (section 3). That comparison registered no candidate. It was committed the same evening, on Steve's word, with the notes it adds to the candidate file (section 6, item 24).

Later on 2026-11-29 a probe of xAI's file route was written and tested offline (`scripts/probe_xai_files.py`; section 6, item 12). xAI's documentation was read at first hand for it, and the three statements in the grok comparisons that had rested on a web tool's reading of it were checked: two stood and one was corrected (section 7, the point about web tools).

Steve ran the probe that afternoon (`probes/xai-files_grok-4.7_20261129T214057Z/`). It overturned one conclusion of this note and of the grok comparisons: that the PDF does not account for what separates a paper's two grok runs. xAI puts the PDF's pages into the scorer's context when a file is attached, with no tool call, so both runs with the file had the PDF in view. Section 2, point 7, has what the probe showed. The comparisons, the candidate file and this note are corrected, and each correction says what stood there before. On Steve's word the runner's wording and the strip NOTES were then changed to match, and the day's documents and code were committed (section 6, items 2 and 20).

On 2026-11-30 (Pacific time), in a session on how the repository is organized, three things were written (section 9). Every amendment, r1 to r51, was brought into one register. Codebooks v0.1 and v0.2 were put together as v0.3, which changes no rule. A reorganization was proposed, with a history of the project beside it. Standing references to a collaborator by name were changed to "study collaborators", and dated statements were left as they were. Later that day study collaborators signed v0.3 off, accepted the proposal with every recommendation in it, and adopted a rule for naming the scorer's file. The reorganization was then carried out and committed. What a scorer is sent did not change.

This is a map of the scorer work and a list of what is open. The files it points to are the record: where this note and a file disagree, the file is right. Read `CLAUDE.md` first for the working conventions, and bring this note up to date at the end of a working session.

## 1. What exists

**The payload.** A scorer is sent three parts in one user message and nothing else: the operational strip (`sources/paper-behavior-codebook_v0.2_operational-strip.md`), the paper's mechanical transcript with its PDF (`sources/fulltext/`), and task wrapper v1 (`sources/scorer-task-wrapper_v1.txt`). The strip NOTES define it under "What a scorer prompt contains" and say how to run a scorer.

**The tools.**

- `scripts/run_scorer.py` puts the payload together, sends it and keeps the record of the run. It has four provider paths: Anthropic, OpenAI, xAI and Google. The Google path was written on 2026-11-29 and first run live on 2026-11-30. Since then a Google reply may take more than one request, and one live reply has (section 5A).
- `scripts/audit_scores.py` checks a reply against the transcript and computes the Index C statistics. It does not compute PRAC; the comparisons do (the eight P items, with P5 left out for a paper before 2015).
- `tests/run_scorer/` tests both offline. One command; see its README.
- `scripts/probe_xai_files.py` is not part of a scorer run. It sends throwaway PDFs through xAI's Files route to find out what that route puts in front of a model (section 6, item 12). `tests/probe_xai_files/run_tests.py` tests it offline. Written on 2026-11-29 and run live once that day.

**How the PDF reaches each provider.**

| Provider | The PDF |
|---|---|
| Anthropic, OpenAI, Google | In the message itself. |
| xAI, by default | Not sent. The run needs `--no-pdf` and is text-only. |
| xAI with `--xai-files` | Uploaded and named in the request; xAI adds a search tool. An experiment Steve asked for. It is the one case in which a run has a tool, and no amendment enacts it. In the first two runs the scorer did not use the tool for FR11 and used it 20 times for LS11 (section 2). A probe on 2026-11-29 showed that xAI also puts the PDF's pages into the scorer's context when the file is attached, in its own reading of the rendered pages and with no call (section 2, point 7). |

**The prompt text is the same bytes in every run of a paper,** whatever the provider or arm: sha256 `9aa7b534…` for FR11 and `a9266034…` for LS11 (`prompt_text_sha256` in each `run.json`).

## 2. Runs on record

One run each, in order of time. Folders are under `runs/`.

| Folder | Scorer, effort, cap | PDF | Claims | CAL | PRAC | E1 | P6 | Quotations on the page given | Flags | In git |
|---|---|---|---|---|---|---|---|---|---|---|
| `FR11_claude-fable-5-2_20261128T201232Z_r1` | Claude, high, 64,000 | in the message | 13 | 0.000 | 6/8 | 2 | 1 | 71 of 71 | 1 | yes |
| `LS11_claude-fable-5-2_20261128T203514Z_r1` | Claude, high, 100,000 | in the message | 29 | 0.519 | 4/8 | 2 | 0 | 114 of 114 | 0 | yes |
| `FR11_gpt-6-luna_20261129T001802Z_r1` | luna, high, 10,000 | in the message | cut off at the cap, empty reply | | | | | | | yes |
| `FR11_gpt-6.2-astra_20261129T002120Z_r1` | astra, max, 100,000 | in the message | 14 | 0.167 | 5/8 | 1 | 0 | 80 of 80 | 0 | yes |
| `LS11_gpt-6.2-astra_20261129T005939Z_r1` | astra, max, 128,000 | in the message | 31 | 0.483 | 5/8 | 2 | 1 | 143 of 144 | 1 | yes |
| `FR11_grok-4.7_20261129T030335Z_r1` | grok, xhigh, 128,000 | not sent | 13 | 0.091 | 3/8 | 2 | 0 | 66 of 70 | 5 | yes |
| `FR11_grok-4.7_20261129T041301Z_r1` | grok, xhigh, 128,000 | `--xai-files` | 13 | 0.000 | 4/8 | 1 | 0 | 60 of 60 | 0 | yes |
| `LS11_grok-4.7_20261129T055605Z_r1` | grok, xhigh, 128,000 | not sent | 26 | 0.417 | 5/8 | 2 | 0 | 105 of 110 | 5 | yes |
| `LS11_grok-4.7_20261129T061307Z_r1` | grok, xhigh, 128,000 | `--xai-files` | 27 | 0.520 | 4/8 | 2 | 0 | 104 of 106 | 2 | yes |
| `FR11_Hydrogen_20261130T005429Z_r1` | a model name Google refused | in the message | refused before it reached a model | | | | | | | yes |
| `FR11_gemini-4-neon_20261130T010434Z_r1` | neon, high, 65,536 | in the message | 13 | 0.000 | 6/8 | 1 | 1 | 78 of 78 | 0 | yes |
| `LS11_gemini-4-neon_20261130T012126Z_r1` | neon, high, 65,536 | in the message | cut off at the cap with 27 claims begun, no scores | | | | | | | yes |
| `LS11_gemini-4-neon_20261130T021303Z_r1` | neon, high, 131,072 | in the message | 29 | 0.370 | 6/8 | 2 | 1 | 130 of 130 | 0 | yes |

Settings are not matched: "high", "max" and "xhigh" are each provider's own scale. Each run is a single draw, and variation within a model has not been measured for this payload.

**The grok folders and the probe's folders went into git on 2026-11-30,** on Steve's word: the four run folders in `5ab7edb` and the two folders under `probes/` in `dd56a25`. Until then they were untracked. Steve had said on 2026-11-28 to hold off committing the grok folders while he was still making runs, and on 2026-11-29 he said to commit that day's work and did not say that folders were to go in (section 6, item 2). The replies were read on 2026-11-29 and are set against the exhibits and the Claude and astra runs in two documents (section 3). The audit as it stands was run again on all four replies and reproduces each folder's `audit.md` exactly.

What the records and the replies show about the grok runs:

1. *The first reply was not valid JSON.* The FR11 text-only reply had one comma too many, before a closing brace. The audit of that time could not read it, so its `run.json` says the reply was unreadable. The audit was then changed to drop such a comma and report it (strip NOTES, "What the audit does"). The `audit.md` in that folder was written afterwards by the changed audit, the comma is one of its five flags, and the folder has no `scores.json`. The comparison takes that run's values from the reply as the changed audit reads it.
2. *The two runs with `--xai-files` differ in whether the tool was called.* Both had pages of the PDF in the context from the start (point 7). For FR11, xAI's usage block reports no server-side tool call, the reply holds no tool-call item, and the stream carried no tool event. xAI's response carries a summary of the scorer's reasoning, and in it the scorer says it will work from the transcript. For LS11 the usage block reports 20 calls, and the reply holds 20 `custom_tool_call` items: 19 named `pdf_search`, all keyword searches, and one `pdf_browse` of pp. 29–30, which hold Table 1 and the figure legends. Nine of the search terms are absence terms. The other ten are phrases the transcript holds. No call asked for a figure page (pp. 31–36). What the calls returned is not recorded. xAI accepted both requests with `store: false`, and both uploads were deleted afterwards.
3. *Whether the PDF accounts for what separates a paper's two grok runs is not shown either way.* This point first said that it does not. Its grounds were that FR11's run with the file never opened the PDF, and that LS11's reasoning summary, written before the first tool call, already has the file run's value for six of the eight values that differ. The probe removes both: the PDF's pages were in the context of the runs with the file from the start (point 7). What stands: FR11's two runs differ on three scored values and LS11's on eight, each resting on text the transcript holds, and none on something only the PDF has; and the summaries show a value settled and unsettled several times within one run, at a sampling temperature xAI reports as 0.7. What is missing is a pair of runs on one input, to show how far this scorer varies by itself. The table is section 9 of the LS11 grok comparison, as corrected.
4. *Input and cost.* FR11 with the file took 26,289 input tokens, against 13,516 for the text-only run of the same prompt, with no tool call. The 12,773 extra were billed as ordinary input, and the record does not say what they were. By the definition in xAI's reference they were part of the prompt of the request's one step (`usage.context_details`). The probe shows what they were: the PDF's eight pages as xAI reads them (point 7). LS11 with the file took 535,453 input tokens over its tool turns (425,856 of them read from xAI's cache), against 24,194 text-only, and cost $2.05 by xAI's count against $0.56. The $2.05 is reproduced exactly by twice the token rates of the other three runs plus $0.10 for 20 calls. xAI's pricing page, read at first hand on 2026-11-29, has a long-context price at twice the rates for a request whose prompt reaches 200,000 tokens; no one request reached that, and the input summed over the tool turns did.
5. *What a live tool call looks like.* The call items have the keys the stand-in guessed (`id`, a `call_id` beginning `as_`, `name`, `input`, `status`), and the stream carried them in the events the stand-in guessed. No output of a call is returned: xAI documents that for the Responses API, and says that its own SDK returns them on request (section 6, item 12). Two small things for the runner: xAI gives the count by tool under `server_side_tool_usage_details`, a key the runner does not read, so `by_tool_reported` in `run.json` is null (the whole usage block is kept there); and the response's own `tools` field is an empty list even when calls were made. One thing for the audit: the LS11 reply with the file opens with a sentence of prose before the JSON object, written before the first call. The audit ignores text around the object by design and does not report it.
6. *What xAI's responses hold that the other two providers' do not.* A readable summary of the scorer's reasoning, 55,000 to 126,000 characters a run; in the LS11 run with the file it covers only the reasoning before the first call. The sampling settings the API applied, temperature 0.7 and top_p 0.95. And 1,152 input tokens reported as read from a cache on every request, the first live run's included. The probe explains them: xAI places about 1,240 tokens of its own before any request (point 7).
7. *What the probe of the file route showed* (`probes/xai-files_grok-4.7_20261129T214057Z/`: one run of ten requests with `grok-4.7` at effort high, $0.24; `findings.md` there has the numbers, and section 4A of the FR11 grok comparison the reading). (a) With a file attached, xAI puts the document's pages into the model's context before any tool call. All 20 pages of a probe file were there, and `fr11_article.pdf` attached to a request of one line added 12,773 tokens: the FR11 file run's excess, to the token. (b) The text is made from the page as rendered and is not the text layer the transcript is made from. Words in a picture and words drawn as shapes were read, the second with one character wrong, and text in invisible ink was not: in the context, in a `pdf_browse` result and in `pdf_search`. (c) Each page costs its text and 530 to 545 tokens more, whatever it holds, and a browsed page costs the same again. In the model's own account a browse returns the text and screenshots of the pages. Whether a picture of each page is in view from the start is not shown. (d) xAI places about 1,240 tokens of its own before any request, with or without a file. A probe reply's reasoning summary quotes an instruction from them. (e) Not measured: what attaching LS11's 47-page PDF adds. On the probe's figures all of it would be 43,000 to 45,000 tokens, and the model's account of the tools speaks of files that are truncated.

The strip NOTES were brought up to date on 2026-11-29. The sentences that described the file route as xAI's documentation does are corrected, each saying what stood there before. A status paragraph gives what the four grok runs and the probe showed, the pages of xAI's documentation read at first hand that day, and three things from that reading ("Status, 2026-11-29: the xai runs and the probe"). The runner's own wording was changed at the same time: the paragraph on xai and the PDF at the top of `scripts/run_scorer.py`, the message when a PDF is refused, the `pdf_route` a run records, and the note on a reply that holds no call, which used to say that nothing shows the scorer opened the PDF. What the runner sends did not change: on the stand-ins every request file is byte-identical.

**The Gemini runs** are the first through the Google path. The four Google folders went into git on 2026-11-30, on Steve's word. `FR11_Hydrogen_20261130T005429Z_r1` is the record of an attempt that gave the model's short name where its id belongs: Google refused it with HTTP 400 before it reached a model, and the folder holds a prompt and no reply. The three runs that followed were with `gemini-4-neon` at effort high. The first two had a cap of 65,536, which is the most a single request to that model can use, and the third a cap of 131,072.

1. *FR11 is complete.* It finished in 5 minutes 14 seconds: 25,593 tokens in, 35,384 of thinking and 7,282 of reply, for about $0.72 at Google's listed prices. The reply is one JSON object with nothing around it, all 78 of its quotations are on the page given, and the audit raised no flag. Its item scores are the Claude run's but for E1, which it gives 1 where the Claude run gives 2, and E1b, which it leaves null where the Claude run gives 0. It is compared claim by claim with the exhibit and the other runs in the eighth comparison document (section 3). On Index C it gives the Claude run's level, tier and O for every claim.
2. *The first LS11 run was cut off at the cap.* The scorer's thinking took 57,362 of the 65,536 tokens, and the reply stopped while it was still listing claims, with the 27th begun. There are no scores and no audit. It ran 7 minutes 53 seconds and cost about $1.20.
3. *No Google model has a higher limit,* and the one Google calls its strongest, `gemini-4-carbon`, thinks at greater length under the same limit. Google's way past it is a further request that carries a token from the reply. Steve said on 2026-11-29 (Pacific time) that the runner is to send it, and it does (section 5A).
4. *The second LS11 run is complete, in two requests.* With a cap of 131,072 the first request was all thinking: it used its whole 65,536 tokens and returned no text. The second, sent with Google's token, thought for 585 tokens more and gave the whole reply, 13,451 tokens. The run took 10 minutes 13 seconds. At Google's listed prices it cost about $1.43 if Google billed the input the second request repeated at its cached rate and about $1.82 if not, and the reply does not say which. The reply is one JSON object with nothing around it, all 130 of its quotations are on the page given, and the audit raised no flag and gave 15 items to read. It has 29 claims. Its CAL, 0.370, is the lowest of the six sources for LS11, and its PRAC, 6/8, is the highest. It is compared claim by claim with the exhibit and the other runs in the seventh comparison document (section 3).

What the runs showed about the path is in the strip NOTES, under "Google runs", "A reply in more than one request" and "Status, 2026-11-30".

## 3. Comparisons written so far

Eight documents in `pilot/`, each setting runs against the pilot exhibit claim by claim and item by item:

- `run-comparison_FR11_2026-11-28_vs_exhibit-2.md` and `run-comparison_LS11_2026-11-28_vs_exhibit-1.md`: the Claude runs.
- `run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md` and `run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md`: the astra runs, against the exhibit and the Claude run. They call the Claude run "run C" and the astra run "run G". Section 7 of the LS11 one sets the two papers side by side.
- `run-comparison_FR11_grok-4.7_2026-11-29_vs_exhibit-2.md` and `run-comparison_LS11_grok-4.7_2026-11-29_vs_exhibit-1.md`: the grok runs, a paper's two in one document, against the exhibit and the Claude and astra runs. They call the text-only run "run X" and the run with the file "run XF". Sections 9 and 10 of the LS11 one take the two papers together, and section 9 takes up the question of the PDF. Both were corrected after the probe, and each has a section 4A on it.
- `run-comparison_LS11_gemini-4-neon_2026-11-30_vs_exhibit-1.md`: the complete Gemini run of LS11, against the exhibit and the Claude, astra and grok runs. It calls that run "run N", and the earlier run of the same scorer that was cut off "run N0". Its tables group the six sources by the value they give. Section 6 sets runs N and N0 side by side.
- `run-comparison_FR11_gemini-4-neon_2026-11-30_vs_exhibit-2.md`: the Gemini run of FR11, against the exhibit and the Claude, astra and grok runs, in the same form. It calls that run "run N" as well. Section 8 sets it beside the same scorer's run of LS11.

| | Exhibit | Claude | astra | grok, text-only | grok, file | Gemini |
|---|---|---|---|---|---|---|
| LS11 CAL | 0.577 | 0.519 | 0.483 | 0.417 | 0.520 | 0.370 |
| LS11 PRAC | 5/8 | 4/8 | 5/8 | 5/8 | 4/8 | 6/8 |
| LS11 E1 | 2 | 2 | 2 | 2 | 2 | 2 |
| LS11 P6 | 1 | 0 | 1 | 0 | 0 | 1 |
| FR11 CAL | 0.000 | 0.000 | 0.167 | 0.091 | 0.000 | 0.000 |
| FR11 PRAC | 6/8 | 6/8 | 5/8 | 3/8 | 4/8 | 6/8 |
| FR11 E1 | 2 | 2 | 1 | 2 | 1 | 1 |
| FR11 P6 | 1 | 1 | 0 | 0 | 0 | 1 |

Both papers' values in the Gemini column are now from a comparison. For FR11 they are the ones its audit gave.

The Claude and astra runs share 42 claims across the two papers. They agree on 42 of 42 levels, 40 of 42 tiers and 41 of 42 O values, and on 18 of 22 items. What separates them is concentrated in three rules that are open:

- what convergence licenses at T3 (candidate r37(b)), which moves two FR11 claims to T1 in the astra run;
- E1's comparator for a paper aligned with the assessment (candidate r25, decision 1);
- P6 (candidates r42 and r44).

A paper's two grok runs share the model, the settings and the prompt text, and the run with the file had the PDF's pages in its context besides (section 2, point 7). Across both papers they share 39 claims and agree on 39 of 39 levels, 33 of 39 tiers and 35 of 39 O values, and on 17 of 22 items. On tiers they differ from each other more than the Claude and astra runs do. Whether the PDF is the cause cannot be told from these runs (section 2, point 3). What sets the grok runs apart from the other sources:

- which clause of a sentence is scored (candidate r39, read more widely than drafted), which moves three LS11 levels;
- whether a finding stated with a citation is a claim or a restatement (r45), which removes three LS11 claims, two of them overreaching;
- how far the out-of-sample test reaches (r36, a third breadth), which also makes LS11's P1b 1;
- P7's null-model clause (r46), P2b (r47), P4 (r48), what "engaged" asks of E1 (r49) and E1b's passage (r50).

The Gemini run of LS11 (run N) extracts the Claude run's 29 claims, sentence for sentence, and differs from it on four levels. What sets it apart is its tiers: T2 for eleven claims and T3 for six, where the exhibit has one and none. It matches the exhibit on 11 tiers of 28, the fewest of any run. Its CAL is the lowest of the six sources and its PRAC the highest. The readings behind that:

- how far the out-of-sample test reaches (r36, the third breadth): with the grok runs on three claims and on P1b, and beyond them on two more claims. Five of the Claude run's fourteen overreaching claims leave the count;
- what counts as sources converging (r37): T3 for three claims about the cycle's solar origin, which no other source gives. No O value changes;
- a clause attached to a hedged main clause (r39): with the grok runs on two sentences and against them on a third;
- a figure reached from the fit by a step the paper does not show (r51, new): one claim at T0. It is the question behind the exhibit's one borderline call;
- "would be" levelled L2 (r40), E1b = 0 on a third set of citations (r50), and P6 = 1 with the exhibit and the astra run (r42).

A run of the same scorer on the same input, made about 50 minutes earlier and cut off after 26 claims (run N0), agrees with run N on all 26 levels, on 21 tiers and on 25 O values. The five tiers that differ are four of the T3s and one T2. It is the first pair of runs on record with one model and one input. The cap differed, and one of the two is incomplete.

The Gemini run of FR11 gives the Claude run's level, tier and O on every one of its 13 claims. No other pair of runs agrees on all three for every claim of a paper, and the two scorers are from different developers. Among the items it differs from the Claude run on E1 alone, with E1b following. It stands alone on no value: where the six sources differ on FR11, its value is one an earlier source gave.

- F11 and F14, levels: with all four earlier API runs. On both the exhibit now stands alone against five API runs from four developers (r43 and a ruling on F11; r40);
- F5 at L4 (r38), P5 = 1 (r7) and P6 = 1 (r44): on each the six sources are three to three;
- F13 at T3 (r37(b)): with the exhibit, the Claude run and the grok run with the file. It is what keeps this run's CAL at zero, and the same scorer reads the rule the same way in its LS11 run;
- E1 = 1 (r49), with the counter-position the exhibit used: three sources give 2 and three give 1, and the split follows what "engaged" is taken to ask. The three API runs that give FR11 a 1 give LS11 a 2;
- P7 = 1 (r46), with no word on the null-model clause that the grok runs applied.

The same two scorers that agree on every claim of FR11 differ on 4 levels, 13 tiers and 7 O values of 29 in LS11. FR11 gives the open rules that separate them there little to act on. The comparison records two questions that are not registered as candidates: what §4.1's "score the strongest" does to a weaker claim in the same sentence (section 6, item 23), and what makes records "independent" for T3 (section 6, item 5).

LS11's CAL in the grok run with the file, 0.520, is within 0.002 of the Claude run's. That is cancellation: the two runs' overreaching claims share 10 members of 13 and 14. The Gemini run and the grok text-only run both have ten overreaching claims and share eight. PRAC's ordering of the two papers is not stable across the six sources: FR11 leads by one or two in the exhibits and the Claude run, the papers are level in the astra run, the grok run with the file and the Gemini runs, and LS11 leads by two in the grok text-only run.

## 4. Candidate amendments

Nothing has been enacted since r31. Since 2026-11-30 every amendment is in one file, `sources/paper-behavior-codebook_amendment-register.md`, and that file is the place of record: a new candidate is entered there. It carries the text of the five places below word for word. Those places keep their text, are not updated, and each points to the register.

| Candidates | Where they were | In the register |
|---|---|---|
| r17, r18 | the codebook's changelog | Part B |
| r19 to r30 | `sources/paper-behavior-codebook_candidate-amendments_r19-r30.md` | Part C |
| r32, r34, r35 | the strip NOTES | Part D |
| r33 | `sources/design-rationale_feature-families.md` | Part D |
| r36 to r51 | `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md` (the file keeps its name; r45 to r50 are in its section 4A and r51 in 4B) | Part E |

The register keeps each source's own section numbers: "§6 of the candidate file", here and in the comparisons, is E §6 there. It also holds the enacted amendments (Part A) and the pending items r7 to r13 (Part B), and under each entry a note of the later entries that bear on it.

The next free number is **r52**. The FR11 Gemini comparison registered none. It added notes under r37(b), r38, r39, r44, r46 and r49, and a fourth table in §6 of the candidate file.

## 5. What comes next

Steve's plan, 2026-11-28: go on adding scorers from other developers (OpenAI, xAI, Google), and go into the details of the differences between the model runs. These are two pieces of work, and each is enough for one conversation.

### A. The path for Google's models: run live, the further request too, and committed

Written on 2026-11-29 from Google's documentation as read that day. Steve made three live runs on 2026-11-30 (section 2). FR11 came back complete. LS11 was cut off at 65,536 tokens, which is the most one request to a Gemini 4 model can use. He then said the runner is to send the further request that Google provides for a longer reply, and it now does. LS11 run again with a cap of 131,072 took two requests and came back complete. The details are in three places: "Google runs" (with "A reply in more than one request"), "Settings" and the status paragraphs of 2026-11-29 and 2026-11-30 in the strip NOTES; the comment above `google_url` in the runner; and the header of `tests/run_scorer/standin_google.py`, which lists what is still a guess and what the live replies showed. The twelve questions this section used to put to the documentation are answered in the first of the three.

In short: a `gemini-…` id goes to `generateContent` in Google's Gemini API, with the PDF in the message itself. The request holds the one message, the cap, the thinking level (`--effort`) and `store: false`. A streamed reply is put together from its chunks, and the chunks are kept in `stream_events.jsonl`. With a cap above 65,536, a reply that Google ends with a call for a further request is taken further: the same request is sent again with Google's continuation token and nothing else changed, the pieces are joined, and every request's reply is kept.

Four things changed in the runner's shared code, outside the Google functions.

- `--timeout` now defaults to the provider's own wait: 900 seconds for the first three, as before, and 1260 for Google.
- A reply that ends unfinished at a time limit the provider documents is not asked for again. Only Google documents one: 20 minutes for a streamed reply, 10 for an unstreamed call.
- The message that the script "cannot call yet" a `gemini-…` id is gone.
- After a reply, a provider's row in the `PROVIDERS` table may call for a further request (`further`). Only Google's does. For the other three the path is the one it was.

The tests pass with the new expectations, under Python 3.9, 3.10, 3.11, 3.12 and 3.13: 149 provider cases, 66 of them Google's. The request files of the other three providers did not change.

The path was committed on 2026-11-30 (UTC; the evening of 29 November, Pacific time), when Steve said to commit it and to include the run folders. There are two commits. The first has `scripts/run_scorer.py`; in `tests/run_scorer/`, `standin_google.py` (new), `cases.py`, `run_tests.py`, `README.md` and, under `expected/`, `providers.txt`, `providers.requests_google.jsonl` (new), `xai_files.txt` and `audit.txt`; the strip NOTES; two phrases of the repo map in `CLAUDE.md`; and this note. The second has the four Google folders under `runs/`. The runner as committed is the code that made the LS11 run in two requests: its `run.json` gives the same sha256. After that run the stand-in was changed to follow what the run showed, and the runner was not.

For a further Google run:

- `--model` takes Google's id for the model, such as `gemini-4-neon`, and not the model's short name. With a `gemini-…` id, `--provider` is not needed.
- Leave streaming on. A cap of 65,536 or less keeps a run to one request. A cap above it allows more than one, and is then the cap on the whole reply, thinking included (section 7).
- Use a key from a project with billing: on unpaid quota Google's terms let it use what is sent. Three of the four Gemini 4 models are offered on paid quota alone. `gemini-4-hydrogen` is also offered free of charge, so for that one a key from a project without billing would be accepted.
- `v1beta` or `v1` is still to settle (section 6, item 17). All three runs were on `v1beta`.

What is left.

1. *The comparison of the FR11 Gemini run* is written, as the LS11 one is (section 3). Nothing is left under this point.
2. *Whether FR11 is run again with the cap LS11 had,* so that the two papers have one setting: `python3 scripts/run_scorer.py --model gemini-4-neon --max-tokens 131072 sources/fulltext/fr11_fulltext.txt`. The FR11 run of 2026-11-30 used 42,666 of its 65,536, so its cap did not bind. Google's guide says a higher cap may let a model think longer. The LS11 scorer thought for 66,121 tokens under the higher cap against 57,362 under the lower, and one pair of runs does not show that the cap was the cause. The two `run.json` files were set side by side on 2026-11-30: the cap is the only setting that differs between the FR11 run and the complete LS11 run, and the functions that build the request are the same in the two versions of the runner that made them. Steve took the FR11 run as complete as it stands, and the comparison was made on that footing.
3. *What is still not known about a reply in more than one request.* The list is at the end of "A reply in more than one request" in the NOTES. First on it: the live reply's text all came in the second request, so no live run has yet joined text across two requests. The stand-in tests that join.

### B. The differences between runs

What there is to compare: section 2. Every run on record is now compared. The two astra comparisons are the pattern, and the grok comparisons follow it with a section added on whether the PDF was read. The pattern's sections are: what is compared; a summary table; the claims one by one; where the new run stands alone; where it sides with the Claude run against the exhibit; the items; the audit's flags and its items to read, each checked; what the comparison supports and what it does not; questions for sign-off; what the run showed about the runner and the wrapper. Each difference is traced to an open rule and a candidate number, or registered as a new candidate.

Four cautions.

- A grok run differs from the Claude and astra runs in its input as well as in its model and settings: it had no PDF, or the PDF in xAI's own reading of its pages, which xAI puts into the context when the file is attached, with a search tool beside it (section 2, point 7). A difference between them cannot be put down to the model. Text-only runs of the other two scorers (`--no-pdf`) would separate the two. None has been made. The grok comparisons found no sign in either run with the file that the scorer used a figure: no call asked for a figure page, and nothing in the replies rests on one. Whether the scorer could see the figures is not known. The probe shows a cost for each page that a picture of the page would explain, and no more than that.
- Agreement on levels for these two papers is in part by construction. The instrument's level rules were written from their claims (candidate r43).
- With four or more sources for a paper, one document per run may not be the form that serves. The grok comparison puts a paper's two grok runs in one document against the three earlier sources, and its tables carry five values to a cell. That form was chosen in the session of 2026-11-29 and has not been discussed with study collaborators. A sixth source will not fit it. The Gemini comparison of LS11 is the first with six sources. In each cell it groups the sources by the value they give, which fits any number of them, and it names claims by the exhibit's ids. Whether to keep that form is still for study collaborators (section 6, item 14). The FR11 Gemini comparison keeps it.
- A paper's two grok runs differ from each other about as much as scorers from different developers do. Until repeated runs are made, a difference between two single runs cannot be put down to the scorer, the developer or the input. The two Gemini runs of LS11 are the first pair on one input: on 26 claims they have the same levels and are five tiers and one O value apart, with the cap changed and one run cut off.

## 6. Waiting on study collaborators

1. Sign-off of the candidates, r17 to r51. Nothing is enacted.
2. The grok run folders and the probe's folders. Settled on 2026-11-29 (Pacific time): Steve said to commit the untracked folders, and they went in on 2026-11-30 (UTC), the four `runs/*grok-4.7*` folders in `5ab7edb` and `probes/xai-files_grok-4.7_20261129T214057Z/` with the dry run beside it in `dd56a25`. Still open: whether the first grok folder gets a `scores.json`. Before that: on 2026-11-29 Steve said to commit that day's work. He did not say that folders were to go in, so none did. The comparisons, the candidate file, the NOTES and this note cite them. None holds an API key. A search of the six found one string in the shape of a key, and it is a chance run of characters inside an encrypted reasoning item, in the `response.json` of LS11's run with the file. What was committed that day, in four commits: the probe and its test; the two grok comparisons and the additions to the candidate file; the runner's wording, with the two files of test expectations it changes; and the NOTES, the repo map in `CLAUDE.md` and this note. The Project's copies of this note, the candidate file and the NOTES were then replaced (section 8). Still to say: whether the two grok comparisons go into the Project.
3. Whether runs made with `--xai-files` are to count, and as what (the record note under r34 in the strip NOTES). The probe changes the question. Such a run is not a text-only run with a tool beside it: the scorer has the PDF's pages in its context, in xAI's reading of them. That is nearer to the other three providers' runs, where the PDF is in the message, than the record suggested. How near depends on whether the scorer has pictures of the pages and on what happens to a long file (item 12). What the two runs and the probe show is in the grok comparisons: sections 4 and 4A of each, and section 9 of the LS11 one.
4. What a confirmatory run does with a reply that needed mending, or that cannot be mended (r35, point 6). A reply cut off at the cap is of the second kind. The Gemini comparison of LS11 uses the 26 complete claims of one, as a second reading by the same scorer and as nothing more.
5. Whether records built on shared raw data count separately as "independent" for T3. It is in sections 6 and 8 of the FR11 astra comparison and is not registered as a candidate. The FR11 Gemini comparison (section 6) adds a third API run that grounds independence on the two measurement systems, surface and satellite, and not on the five records.
6. Where the encrypted reasoning items in OpenAI's responses are kept at the size of the confirmatory sample. They are about nine tenths of the FR11 astra `response.json` (strip NOTES). A Google reply carries a string of the same kind, its thought signature: 207,988 characters in the FR11 run, 88% of that `response.json`. A reply that reaches Google's limit for one request carries a continuation token as well, 349,708 characters in the first LS11 run. In the LS11 run in two requests the token is 348,952 characters and the signature 670,592, and the two response files come to 1,069,490 bytes.
7. How effort is to be set across developers, and whether a model id pins a version (candidates r28 and r29). A Google reply names a `modelVersion`. In the first live run it held the id that was sent, `gemini-4-neon`, so it pins nothing beyond the id.
8. The crossed re-test. The v2 harness has been run in mock mode only, and the strip NOTES record three findings about the harnesses. Whether it is rebuilt on this payload is not decided.
9. The codebook's changelog has no entry for r32 (record note in the strip NOTES).
10. `runs/FR11_prompt.txt`, a dry-run prompt. Settled on 2026-11-29 (Pacific time): it was left out of that evening's commits, because Steve had said folders, and Steve then deleted it. Nothing is lost with it. It was byte for byte the `prompt.txt` in every FR11 run folder (sha256 `9aa7b534…`).
11. Runs not yet made: text-only runs of Claude and astra; repeated runs of one model (`--runs 3`). xAI also takes page images in the message; nothing builds them. The repeated runs are the more pressing of the two. A paper's two grok runs differ from each other about as much as the Claude and astra runs do, and they did not have one input (section 2, point 7). The one pair of runs on one input is the two Gemini runs of LS11, and the first of those was cut off after 26 claims and had another cap (section 3). So how far one scorer varies on one input is still not measured. `--runs 3 --no-pdf` with `grok-4.7` on FR11 is the cheapest such measurement.
12. The probe of xAI's file route (`scripts/probe_xai_files.py`; `python3 tests/probe_xai_files/run_tests.py` tests it offline, 105 checks). Steve ran it on 2026-11-29, and section 2, point 7, has what it showed. The script and its test are committed. The two folders under `probes/` were committed on 2026-11-30 (item 2): the run, and a dry run made before it. The run's record names the code it ran by sha256: the script as it stood that afternoon (`26140156…`) and the runner of the working tree (`27c3e443…`, which has the Google path). The script as committed differs from the first in one line. The default of `--timeout` no longer needs a key that only the Google path gives the runner's table of providers, so the probe also runs on the runner as committed. Three things are open. (a) What LS11's own PDF adds. One more request gives it: `python3 scripts/probe_xai_files.py --model grok-4.7 --only baseline --only attach-loehlescafetta1206.5845v1 --pdf sources/loehlescafetta1206.5845v1.pdf`. (b) Whether a picture of each page is in the scorer's view from the start, and what such a picture can carry. That needs a probe page with something only a picture holds, a coloured shape or a curve. Nothing is built for it. (c) Where a long file is cut off, if it is. That needs a probe file of more than 20 pages; the script builds 20. A second route to what a call returns is on record and not built: xAI documents that its own SDK returns the results of attachment-search calls when asked (`include=["attachment_search_call_output"]`), which its Responses API does not. That would need the `xai-sdk` package.
13. Whether the audit should report text that stands around the JSON object. It ignores it by design, and the LS11 reply with the file has a sentence there (r35, a seventh point of form, not yet written into the strip NOTES).
14. The form of the comparisons when there are five or more sources (section 5B). The Gemini comparison of LS11 tries one: the sources grouped by value in each cell. The FR11 Gemini comparison keeps it.
15. The Google path: the review and the commit (section 5A). Settled on 2026-11-29 (Pacific time): Steve said to commit the path and to include the run folders. Both are in git, the folders being the FR11 run, the two LS11 runs and the record of the attempt Google refused.
16. Google's two APIs. The path is on `generateContent`, which Google's documentation now calls legacy and says remains fully supported; the API it recommends for new projects is another one, the Interactions API. Steve said on 2026-11-29 to go ahead on `generateContent`. Nothing is to be decided now. If Google sets an end date, the path has to be written again for the other API, with a new stand-in.
17. `v1beta` or `v1` for Google. The path calls `v1beta`, as the REST examples in Google's guides do. Google calls `v1` its stable version, its client libraries have called `v1` by default since their November 2026 releases, and the `v1` reference lists every field the runner sends. `GEMINI_BASE_URL` switches between them with no change of code. Which one the study's runs use is a setting to fix with the others (r28), before the first run that is to count. The three live runs were on `v1beta`.
18. A Google reply longer than one request allows. Decided on 2026-11-29 (Pacific time), after the LS11 run: the runner sends the further request that Google's "long decode" expects (section 5A; strip NOTES, "A reply in more than one request"). It is tested against the stand-in, and it was run live on 2026-11-30: LS11 with a cap of 131,072 took two requests (section 2). Still to settle with the other settings (r28): the cap for the study's Google runs, which above 65,536 is the cap on a whole reply, and whether both papers are run with it. The FR11 run of 2026-11-30 had 65,536 and used 42,666. Steve took it as complete as it stands (section 5A).
19. Whether the chunks of a streamed Google reply (`stream_events.jsonl`) are kept at the size of the confirmatory sample, or only until a live run has shown the shape of the stream. The first live run has shown it: 295 chunks in the shape the stand-in had guessed, in a file of 152,052 bytes. With a cap above 65,536 the stream came in a few large chunks instead: two and five for the two requests of the LS11 run, in files of 1,098 and 3,111 bytes.
20. The files the Google path shares with the changes of 2026-11-29. The runner's wording on xAI's file route, the NOTES and the repo map were changed that day (the end of section 2), in files that also hold the Google session's uncommitted work: `scripts/run_scorer.py`, the strip NOTES, `CLAUDE.md`, and `expected/providers.txt` and `expected/xai_files.txt` under `tests/run_scorer/`. Steve said to leave the Google path uncommitted. So each of the five was committed as the last commit's version with that day's changes alone, and the working tree's version of each differs from the commit by the Google path alone. The committed tree was checked by itself: exported to a folder outside the repo, it passes `tests/run_scorer/` and `tests/probe_xai_files/`. Committing the Google path later needs nothing special, because the working tree holds both. It was committed on 2026-11-30 (item 15), which settles this item.
21. Google runs not yet made: FR11 with the cap LS11's second run had (section 5A), repeated runs, and text-only runs (`--no-pdf`), which are open for Claude and astra as well (item 11). A text-only Google run would also show whether Google's count of text tokens includes the text it takes from the PDF (strip NOTES, "Google runs").
22. The Project's copies of the strip NOTES and of the candidate file are behind the repo (section 8). A session could not replace them on 2026-11-30, because each is too long for it to read in one call. A study collaborator can replace the two in the Project by hand. Otherwise a session has to send each file's text inline, which is some 19,000 tokens for each. The notes that the FR11 Gemini comparison adds to the candidate file, and its one sentence in the NOTES, widen the gap.
23. A weaker claim in one sentence with a stronger one. §4.1 scores one claim to a sentence, the strongest. FR11's F9 holds a second statement in a parenthesis, that the warming is "most likely" of anthropogenic origin (p. 6). All five API runs note it and score the main clause, so the paper's one statement of attribution in its scored sections is not scored. As a sentence of its own it would be L2, with O = 1 at T0 and O = 0 at T1. No reading differs, so it is not registered as a candidate. Whether the rule is meant to work so is for study collaborators (the FR11 Gemini comparison, sections 6 and 10; a note under r39).
24. The FR11 Gemini comparison and what goes with it. Settled on 2026-11-29 (Pacific time): Steve asked for the comparison, and when it was written he said to commit its four files. They went in on 2026-11-30 (UTC), in one commit: `pilot/run-comparison_FR11_gemini-4-neon_2026-11-30_vs_exhibit-2.md` (new), the candidate file (notes and a table), the strip NOTES (one sentence of the status paragraph of 2026-11-30) and this note. The Project's copy of this note was replaced with the committed version (section 8). Still to say: whether the comparison goes into the Project, as for the other three that are not there.
25. The consolidation of 2026-11-30 and the reorganization proposed with it (section 9). Settled on 2026-11-30: study collaborators accepted every recommendation of the proposal's section 8 and adopted a rule for naming the scorer's file. Still open from it: r32, which is to be decided with r34 and r35; and the two PDFs whose cover sheets name an IP address, on which nothing was asked for.

## 7. Easy to get wrong

- **Dates.** Run stamps are UTC. A run made on the evening of 28 November, Pacific time, is stamped 29 November.
- **Checking a quotation by hand.** The transcripts hold decomposed characters and line breaks inside phrases. Use `scripts/check_quotes.py`, or normalise to NFC and collapse white space first.
- **Items to read.** The audit's count does not mean the same for every scorer (r35, point 5).
- **Where the PDFs are.** FR11's is `sources/fulltext/fr11_article.pdf`. LS11's is `sources/loehlescafetta1206.5845v1.pdf`, and the runner finds it there.
- **The luna folder** is a first check that was cut off. It is not a scoring run.
- **The two LS11 Gemini folders.** `LS11_gemini-4-neon_20261130T012126Z_r1` was cut off at the cap and has no scores. `LS11_gemini-4-neon_20261130T021303Z_r1` is the complete run. Its reply came in two requests, so the folder has `response_2.json` and `stream_events_2.jsonl` beside the usual files, and `response.json` alone holds none of the reply's text.
- **The Hydrogen folder** is the record of a request Google refused over the model name. It holds a prompt and no reply, and it is not a run. A Google model id has the form `gemini-4-neon`; the short name, Neon or Hydrogen, is not an id.
- **Google's token counts.** `tokens.output` in a Google `run.json` leaves thinking out. Anthropic's and OpenAI's include it, and for xAI the runner works out which from each reply's totals. `tokens.output_includes_reasoning` says which. For a Google reply in more than one request, `tokens.input` adds every request's input, in which the prompt is counted once for each, and `tokens.prompt` is the prompt's own size.
- **Google's caps.** One request to a Gemini 4 model can use 65,536 tokens, thinking and reply together. With a cap at or under that a run is one request, and a reply that needs more is cut off, as LS11's was. With a cap above it a reply may take more than one request, and the cap is then for the whole reply. With `--no-stream`, `gemini-4-carbon` and `gemini-4-argon` refuse a cap above 32,768, and the default cap is 64,000.
- **The stand-ins are not the APIs.** For xAI's tool calls, the live LS11 run agrees with the stand-in on the keys of a call item and the names of the stream events. What a call's `input` holds differs (a search term, a mode and a document id), and the runner does not read it. The stand-in's header still calls those shapes guesses. For Google, the first live reply agrees with the stand-in on everything the runner reads from a stream. The one live reply in two requests differed from what the stand-in had guessed in ways the runner already allowed for (a count left out, tokens before the end of a stream), and the stand-in was changed to follow it. Its header says what each live reply showed. The bytes around the chunks are still a guess: the documentation does not describe them, and the runner does not keep them. A request that stops for a further one in the middle of the reply's text has not been seen live.
- **Run labels.** The astra comparisons call the Claude run C and the astra run G. The grok comparisons add X for the grok run without the PDF and XF for the one with the file. The Gemini comparison adds N for the complete Gemini run of LS11 and N0 for the run that was cut off. The FR11 Gemini comparison calls the Gemini run of FR11 run N as well.
- **The LS11 grok reply with the file** does not begin with the JSON object. `reply.txt` is as returned; `scores.json` holds the object.
- **xAI's reasoning summaries** are in the grok `response.json` files. They are xAI's summary of the scorer's reasoning, and they number sentences by the scorer's working ids, which are not the ids of the reply. Like everything under `runs/`, they never go into a scorer prompt.
- **What a web tool reports of a documentation page** is a model's reading of the page, and a lead to check. The grok comparisons first took three statements about xAI's documentation that way. The pages were read at first hand later on 2026-11-29. Two statements stood: what the Files overview says of a document's content, and the long-context price. One was wrong: `usage.context_details` is described, in the Responses API reference, as the prompt tokens of the latest context. The comparisons now say what the pages say.
- **xAI's cap.** The strip NOTES say that xAI's documentation does not say whether reasoning counts toward `max_output_tokens`, and the runner's message on a reply cut off at the cap says it may. The Responses API reference, read at first hand on 2026-11-29, says the cap "Only applies to visible output tokens", and not to tokens used for reasoning. The NOTES record it in their status paragraph of 2026-11-29. Their Settings bullet and the runner's message are as they were.
- **A run with the file and no tool call is not a text-only run.** Until 2026-11-29 the runner said of such a run that nothing shows the scorer opened the PDF. The `run.json` of FR11's run with the file carries that note, and so does the probe's own record. The probe shows the PDF's pages are in the context all the same (section 2, point 7), and the runner's note now says so.
- **Where a candidate goes.** Into the amendment register, and not into either of the two candidate files, which are superseded and kept as they stood. In the register "§6 of the candidate file" is E §6.
- **Which codebook is of record.** v0.3, signed off on 2026-11-30. It changed no rule and kept every section number, so a reference to a section of v0.2 or v0.1 holds for it.
- **The strip's heading says v0.2 and stays so.** It is Part I of v0.3, and its heading is part of every prompt on record. Changing it is a change of payload. The file is renamed only when its text next changes, by the rule in v0.3 ("Names and numbers"): it then becomes `paper-behavior-codebook-scorer_vX.Y.md`, and the present file goes to `history/` under the name the run records cite.
- **A probe folder is not a run folder.** `probes/` holds what `scripts/probe_xai_files.py` writes. There are no scores in it and no paper; of a PDF given with `--pdf` it keeps the name and the sha256.

## 8. Copies in the claude.ai Project

The Project holds these under `claude/`. After a commit that changes one, replace the copy.

| Project document | File here |
|---|---|
| `HANDOFF.md` | `HANDOFF.md` |
| `paper-behavior-codebook_v0.2.md` | `sources/paper-behavior-codebook_v0.2.md` |
| `paper-behavior-codebook_v0.2_operational-strip.md`, `….NOTES.md` | the same names in `sources/` |
| `scorer-task-wrapper_v1.txt` | `sources/scorer-task-wrapper_v1.txt` |
| `paper-inputs-README.md` | `sources/fulltext/README.md` |
| `design-rationale_feature-families.md` | `sources/design-rationale_feature-families.md` |
| `paper-behavior-codebook_candidate-amendments_r36-r43.md` | the same name in `sources/` |
| `pilot-exhibit-1_LS11_tier-basis.md`, `pilot-exhibit-2_FR11_tier-basis.md` | the same names in `pilot/` |
| the four `run-comparison_…` documents | the same names in `pilot/` |

Not in the Project: `CLAUDE.md`, the candidates r19 to r30, the scripts, the tests and the run folders. A session that needs them has to be able to reach this repo. Not yet in the Project either: the two grok comparisons of 2026-11-29 and the two Gemini comparisons of 2026-11-30. The Project's copies of this note, of the candidate file and of the strip NOTES were replaced on 2026-11-29 with the versions committed that day. The copy of this note was replaced again on 2026-11-30, after the Google path and the Gemini comparison of LS11 were committed, and once more later that day, with the version committed with the FR11 Gemini comparison. The copies of the strip NOTES and of the candidate file were not, and they are behind the repo: the NOTES by everything about the Google runs that was written after 2026-11-29, and the candidate file by r51 and the notes of 2026-11-30. The tool that writes a Project document from a file takes the file only when the session has read it whole in one call. One call returned about 57,000 characters at the most, and each of the two files is longer (section 6, item 22).

The work of 2026-11-30 that section 9 describes changes this note, the strip NOTES and the design rationale, and adds documents the Project does not have. The copies are brought into line once that day's commits are made, and section 9 says which were.

## 9. The consolidation of 2026-11-30, and the reorganization proposed

A session on how the repository is organized, asked for by a study collaborator on 2026-11-30 (Pacific time). Its first part moved and renamed nothing, and is commit `7ff5624`. `REORGANIZATION-PROPOSAL.md` is the full account of what was proposed, and its section 8 lists the decisions.

**Decided the same day.** Every recommendation of section 8 was accepted. v0.3 is the codebook of record, with the strip as the text of §3 to §8. r32 was left a candidate, to be decided with r34 and r35. A rule for naming the scorer's file was adopted and is in v0.3 under "Names and numbers": the strip keeps its name until its text next changes.

**New files.**

- `sources/paper-behavior-codebook_amendment-register.md`. Every amendment, r1 to r51: the enacted ones from the two changelogs (Part A), the pending items r7 to r13, r17 and r18 with what the repository holds on each (Part B), and the candidates carried word for word from the two candidate files, the strip NOTES and the design rationale (Parts C, D and E). An index, a table by codebook section, a sign-off table for the entries that had none, and under each entry a note of the later entries that bear on it. Both candidate files can be recovered from it line for line by undoing three declared changes: heading levels, four names, and the notes.
- `sources/paper-behavior-codebook_v0.3.md`. v0.1 and v0.2 as one codebook in two parts, with no rule changed. Part I is the strip as it stands (sha256 `f68fe947…`), taken as the text of §3 to §8. Part II is the new file: §1, §2, §9 to §16 and Appendices A and B, each marked with its source. Its Appendix D sets the strip beside v0.1 and v0.2 in 32 rows, one for every place where the wording differs, and lists eight points for sign-off. It was signed off the same day.
- `HISTORY.md`. How the project got here, from the files and the commit log.
- `REORGANIZATION-PROPOSAL.md`. An inventory, a layout that moves ten superseded files into `history/` and adds seven signpost files, the checks, the order of commits, and whether any run should be made again.

**Changed files.**

- A note that points to the register: at the head of each of the two candidate files, in the candidates section of the strip NOTES, and after the registration note in the design rationale.
- A note in the strip NOTES under "Keeping it in sync", saying what v0.3 would change there if it is signed off.
- Names. Standing references to a collaborator by name now read "study collaborators": in `CLAUDE.md`, this note (five places), `HANDOFF-reorganization.md`, the strip NOTES (one place), the scorer-validity explainer, protocol v0.2, `tests/run_scorer/README.md`, a docstring in `tests/probe_xai_files/run_tests.py` and a comment in `scripts/transcribe_local.sh`. Dated statements were left, and so were all records, codebook v0.1, protocol v0.1 and the runner. One sentence of `CLAUDE.md` needed more than a change of name, the one on whose name a commit is made in; the proposal quotes it (section 8, point 9).
- `CLAUDE.md`: the repo map names the four new files, and the list of what never goes into a scorer prompt names the register, v0.3 and `HISTORY.md`.

**Checked.** The six payload files have the sha256 values of the table in `HANDOFF-reorganization.md`. Dry-run prompts built from the working tree hash to `9aa7b534…` for FR11 and `a9266034…` for LS11, as in every run on record. `tests/run_scorer/run_tests.py` and `tests/probe_xai_files/run_tests.py` both end `RESULT: all as expected`, with no change to the expectations. No file's mode changed.

**No run needs to be made again** for any of this: what a scorer is sent is the same bytes. A change to the strip's text, its heading included, would be a new payload (section 7).

**Found on the way.**

- `sources/connolly-et-al-2021.pdf` has a publisher's cover sheet whose first page names an IP address, as the FR11 download does. `CLAUDE.md` names only the second. Both files are in the public history (proposal, section 8, point 8).
- No file in the repository, at any commit, holds the text of r9 to r13. The codebook has their labels and no more (register, Part B).
- The strip's wording differs from that of v0.2 read with v0.1 in more places than its provenance note lists. v0.3's Appendix D.2 has all of them. None changes a level, a tier, the permitted map or what an E or P item asks; four add an instruction to the scorer.

**Next.** The commits in the order the proposal gives (its section 6), with the NOTES step before the signposts: the moves alone, the NOTES, the signposts and the references in the living documents, then the Project's copies.
