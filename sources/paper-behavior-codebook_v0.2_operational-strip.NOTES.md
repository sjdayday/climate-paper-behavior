# Notes — operational strip (v0.2)

Provenance and audit notes for `paper-behavior-codebook_v0.2_operational-strip.md`. **This companion file is not part of the scoring payload** — it names the hypothesis and the excluded sections, so it must never be pasted into a scorer prompt. Of the two files, only the strip goes into the payload.

## What the strip is

A self-contained, hypothesis-blind scoring instrument: the operational scoring sections (§3–§8) plus the Scope paragraph and the pinned-instrument stubs those sections require. It is the instrument part of a scorer prompt.

## What a scorer prompt contains

Three parts. Each is text or a PDF; the scorer is never given a script.

1. **The instrument:** the strip.
2. **The paper:** its transcript and the PDF the transcript was extracted from. The transcripts are in `sources/fulltext/`; the README there names the PDF that goes with each and gives the rule for making them. The transcript's header tells the scorer how the two are used.
3. **The task wrapper:** `sources/scorer-task-wrapper_v1.txt`. It says which items to score in this pass and what form the reply takes. The whole file is sent as it stands, with the instrument, the transcript and a paper label put in at its three markers. It states no hypothesis and adds no scoring rule (candidate r35, below).

Nothing else goes in: no system prompt, no tools, no earlier turns, and none of this repo's exhibits, notes or run folders. There is one exception, an experiment that has to be asked for by option: `--xai-files`, described under "Running a scorer".

`scripts/run_scorer.py` puts the three parts together and sends them. It is the operator's tool, and the scorer sees none of it. The equivalence harness (`src/fable-vs-opus/`) is a separate kind of run: its wrapper is written inside `run_equivalence.py`, which also supplies a fixed claim list.

## Running a scorer

```
python3 scripts/run_scorer.py --dry-run sources/fulltext/ls11_fulltext.txt       # write the prompt, call nothing
export ANTHROPIC_API_KEY=...
python3 scripts/run_scorer.py --model claude-fable-5-2 sources/fulltext/ls11_fulltext.txt
export OPENAI_API_KEY=...
python3 scripts/run_scorer.py --model gpt-6.2-astra sources/fulltext/ls11_fulltext.txt
export XAI_API_KEY=...
python3 scripts/run_scorer.py --model grok-4.7 --no-pdf sources/fulltext/ls11_fulltext.txt       # xai: text only
python3 scripts/run_scorer.py --model grok-4.7 --xai-files sources/fulltext/ls11_fulltext.txt    # xai exception: PDF through xAI's Files feature
python3 scripts/audit_scores.py REPLY_FILE sources/fulltext/ls11_fulltext.txt    # audit a reply obtained by hand
```

The runner finds the PDF named in the transcript's header and stops if the file's sha256 is not the one recorded there, so a transcript cannot go out with the wrong PDF. `--no-pdf` gives the text-only arm with the same wording. Each run gets a folder under `runs/` holding the prompt as sent, the API's response, the reply, the parsed scores, the audit report and `run.json`, the record of the run: model, settings, the sha256 of every part sent and of the code, token usage and stop reason. Run folders are records. Like the exhibits, they never go into a scorer prompt.

**Providers.** The runner can send the same message to more than one developer's API. It tells the provider from the model id (`claude-…` goes to Anthropic's Messages API, `gpt-…` to OpenAI's Responses API, `grok-…` to xAI's Responses API) or takes it from `--provider`. The prompt text is the same bytes for every provider, and so is the PDF for the two providers that can be sent it. What differs is the envelope each API requires. One detail of it may reach the scorer: OpenAI's file part carries a file name, for which the runner gives the PDF's own, and Anthropic's document block carries none. The name is the one the transcript's header already gives. Nothing is added for any provider: no system prompt (OpenAI's `instructions` field is not sent), no tools, no sampling parameters and no request for an output format. The one exception is the `--xai-files` option described below. The OpenAI request also sets `store: false`, which asks OpenAI not to keep the response for later retrieval and does not change what the model is given. `run.json` names the provider and holds the request as sent, with the prompt and the PDF shown as length and sha256, and the model identifier the API reported back. That is the record candidate r28 asks for. Gemini (Google) is not built in yet. A scorer from another developer is the optional arm (d) of candidate r29, which is not enacted. This is the tooling for it and decides nothing about it.

**xAI runs are text-only by default.** xAI's documentation gives two ways to pass a file, by upload or by public URL, and says that attaching one "implicitly adds the `attachment_search` server-side tool to your request", with the document's content kept out of the message history. That is a tool, and the model searches the document instead of being given it. The runner sends no tools, so by default it refuses to send a PDF to an xai model and asks for `--no-pdf`. The scorer then has the transcript and no PDF: no figures, typeset equations or table layout. The transcript's header already allows for that ("The PDF, when attached, …"). A text-only xai run is therefore a different input from an Anthropic or OpenAI run of the same paper, and a difference between them cannot be put down to the model alone. Candidate r34 names text-only against text-plus-PDF as an arm. xAI does take images in the message itself, so page images are a possible further input; nothing here builds them.

**The xai exception (`--xai-files`).** On 2026-11-28 Steve asked for a way to give an xai scorer the PDF through that Files feature, as an experiment, so that a run with the PDF can be set beside the text-only runs. `--xai-files` does it. It is the one case in which a scorer run has a tool. It has to be asked for, no amendment enacts it, and a run made with it is a third kind of input: the text, plus a PDF that the model can search and page through by tool calls. It is not the arrangement at Anthropic and OpenAI, where the PDF is in the message.

The option does three things, in this order.

1. It uploads the PDF, after the same sha256 check, to the xAI team's file store (`POST /v1/files`), with an expiry of 24 hours as a safety net.
2. It sends the request of a text-only run with one part added after the text, which names the upload by its file id. No `tools` field is sent: xAI adds the tool itself. The prompt text is the same bytes as in every other arm.
3. It deletes the upload (`DELETE /v1/files/{id}`) when the runs of that invocation end, whether they finished, failed or were interrupted. If the deletion is not confirmed, it says so and gives the file id.

During the runs the PDF is held at xAI, which the other two providers' routes do not involve.

`run.json` records the exception. Under `requested` it says that xAI adds the tool and how the PDF went (`tools`, `pdf_route`). `xai_files` holds xAI's reply to the upload and whether the deletion was confirmed. `response.server_side_tools` gives the number of tool calls xAI's usage block reports and the calls found in the reply. xAI documents an attachment-search call as a `custom_tool_call` item whose `call_id` begins `as_`, with the function name `pdf_search` or `pdf_browse`, and says that the outputs of server-side tool calls "are not returned in the API response". So the record can show how often the scorer went to the PDF and with what arguments. It cannot show what the scorer was given back. `stream_events.jsonl` keeps the events of the streamed reply other than text deltas. The runner reports it when the reply holds no call at all, because a scorer that never opens the PDF has in effect made a text-only run. It raises a flag when the reply holds a call to any other tool.

Several things are not known until a live run. xAI's documentation does not say whether `store: false` is accepted together with a file. It does not say whether the tool gives the model the PDF's figures and page images or its extracted text alone. It does not say how many calls a scorer will make; each is billed on top of tokens (xAI's pricing page gave $5 per 1,000 calls on 2026-11-28). And it says that a cap on tool turns applies when `max_turns` is not sent, without giving the number; the runner does not send it. Nor does it say whether an upload can be used at once, though its examples do so. The documentation does say that a file needs a model that can call server-side tools, and names `grok-4.20`, `grok-4.5`, `grok-4.6` and `grok-4.7`.

**What the audit does.** `audit_scores.py` looks up every quotation in the transcript and compares the page given with the page found; counts each absence term in the transcript; recomputes O from level and tier; checks a forecast's tier against the §4.6 cap; checks the form of the reply; and computes the §4.4 and §4.6 statistics (CAL, mean O, L4 claims at T0 or T1, CAL-FI). It does not judge whether a level, tier or score is right. Its statistics describe one reply; they are not adjudicated scores.

One defect of form is mended so that a reply can be checked at all: a comma left before a closing brace or bracket is dropped. The report says that this was done and gives the line and column, the comma counts as a flag, and `run.json` lists it under `audit.repairs`. Nothing else is mended, and `reply.txt` stays as the scorer returned it. A reply that is not valid JSON for any other reason is recorded as unreadable, as before. Each report also names the version of the audit script that wrote it, by sha256, because a reply can be audited again after its run.

**Settings.** The API behaviour described here is from the providers' documentation as read on 2026-11-28: Anthropic's ([thinking](https://platform.claude.com/docs/en/build-with-claude/thinking), [effort](https://platform.claude.com/docs/en/build-with-claude/effort), [PDF support](https://platform.claude.com/docs/en/build-with-claude/pdf-support), [streaming](https://platform.claude.com/docs/en/build-with-claude/streaming)) OpenAI's ([file inputs](https://developers.openai.com/api/docs/guides/file-inputs), [reasoning](https://developers.openai.com/api/docs/guides/reasoning), [streaming events](https://developers.openai.com/api/reference/resources/responses/streaming-events/), [error codes](https://developers.openai.com/api/docs/guides/error-codes), [models](https://developers.openai.com/api/docs/models), [latest model](https://developers.openai.com/api/docs/guides/latest-model)) and xAI's ([Responses API](https://docs.x.ai/developers/rest-api-reference/inference/responses), [streaming](https://docs.x.ai/docs/guides/streaming-response), [reasoning](https://docs.x.ai/docs/guides/reasoning), [files](https://docs.x.ai/docs/guides/files), [debugging](https://docs.x.ai/developers/debugging), [rate limits](https://docs.x.ai/docs/key-information/consumption-and-rate-limits), [cost tracking](https://docs.x.ai/developers/cost-tracking), [models](https://docs.x.ai/developers/models), and for the exception [managing files](https://docs.x.ai/developers/files/managing-files), [file upload](https://docs.x.ai/developers/rest-api-reference/files/upload), [chat with files](https://docs.x.ai/developers/model-capabilities/files/chat-with-files), [tool usage details](https://docs.x.ai/developers/tools/tool-usage-details)).

- Effort is sent on every call (`--effort`, default `high`). The default differs by model: at Anthropic, medium on Opus 5.5 and Haiku 5.5 and high on the others; at OpenAI, medium on the current models; at xAI, high on `grok-4.7`, `grok-4.6` and `grok-4.5` and low on `grok-4.3`. Leaving it out would compare models at different settings.
- Effort is each provider's own setting: Anthropic's `output_config.effort`, OpenAI's and xAI's `reasoning.effort`. Sending `high` to each gives every API the same word. It does not make the amount of reasoning equal, and nothing here measures whether it is. The values also differ. OpenAI has `none` and `minimal` on some models, and `gpt-6.2-astra` and `gpt-6.2-sol` reject `none`. xAI's documented scale stops at `xhigh` (on `grok-4.6` and later), lists no `max` or `minimal`, and accepts `none` on `grok-4.3` only.
- The thinking field is Anthropic's alone, and it is not sent unless asked for. Current models think adaptively by default, and several accept no other setting.
- Sampling parameters (temperature, top_p, top_k) are never sent. Anthropic's current models reject any value but the default, and OpenAI's documentation says to leave them out for its current models. xAI's API accepts them, and the runner still sends none, so each model samples at its provider's default. Run-to-run variation cannot be removed by a setting. It is measured with repeated runs (`--runs`).
- `--max-tokens` is sent as Anthropic's `max_tokens` or as OpenAI's and xAI's `max_output_tokens`. The first two cap thinking or reasoning together with the reply. xAI's documentation does not say whether reasoning counts toward its cap, or whether its output count includes reasoning; the runner works the second out from each reply's totals and records it.
- Anthropic's and OpenAI's APIs take the PDF itself, and each provider's documentation says the model is given the text extracted from it and an image of each page. xAI's does not take it in that way (see above). How each provider does that is not under this repo's control. The page anchors refer to the transcript, which is the same for all.
- If the API refuses a request, the runner stops and records the refusal. It never retries with different settings, so `run.json` always states what was sent.
- Overload, rate-limit and dropped-connection errors are retried with the same request, up to four attempts. An OpenAI error saying the account is out of credit or at a spending limit is not retried. xAI's documentation does not say what its API returns to an account without credit, so the runner cannot tell that case from a rate limit: it retries, then stops and records the API's message.
- xAI's documentation shows no error event in a stream and no body for an HTTP error. The runner records whatever arrives and stops. It also notes in `run.json` if xAI's usage block reports a server-side tool call or a search source, since the request lists no tools. In a `--xai-files` run tool calls are expected, and the note summarises them instead.
- If the API accepts a request and then sends nothing for `--timeout` seconds (default 900), the runner stops and records that. It does not send the request again: the model may still be working and billing, and the same wait would follow.

Never retrying with different settings is a difference from the v2 equivalence script, which changes its own settings when the API objects (finding 3 under "Findings: the equivalence harnesses").

**Keeping the context clean.** The API call is the clean route: the scorer gets the one message and nothing else. A run by hand is clean only in a chat with no project attached and with web search, memory and reference to past chats turned off. Otherwise the scorer may be shown what earlier chats said about this study. `--dry-run` writes the prompt for that use.

**Status, 2026-11-28.** The runner was first exercised against a local stand-in for the API built from the documentation above: request shape, streaming, retries, cut-off replies and refused requests. It was then run live the same day on both pilot papers with `claude-fable-5-2`: `runs/FR11_claude-fable-5-2_20261128T201232Z_r1/` and `runs/LS11_claude-fable-5-2_20261128T203514Z_r1/`. Both replies were complete and in the form asked for. Every quotation was found on the page given (71 and 114), and the audit raised one flag between them. The runs are set against the pilot exhibits in `pilot/run-comparison_FR11_2026-11-28_vs_exhibit-2.md` and `pilot/run-comparison_LS11_2026-11-28_vs_exhibit-1.md`. Each run is a single draw.

Later on 2026-11-28 the runner was made to work with more than one provider. On the stand-in, the Anthropic path sends what the committed version sent: for the 20 requests of the test cases the request bodies are byte-identical, with the same headers and path. The OpenAI path was first exercised against a second stand-in built from OpenAI's documentation: request shape, streaming, retries, out-of-credit errors, cut-off and refused replies. It was then run live with two OpenAI models, on FR11 and then on LS11. The folders are stamped 2026-11-29 because the stamp is in UTC.

- `runs/FR11_gpt-6-luna_20261129T001802Z_r1/`: a first check at effort `high` with a 10,000-token cap. The model spent the whole cap on reasoning, so the reply is empty. The run is recorded as cut off, with the API's reason.
- `runs/FR11_gpt-6.2-astra_20261129T002120Z_r1/`: effort `max`, cap 100,000. The reply was complete and in the form asked for. All 80 quotations were found on the page given, and the audit raised no flag. The run is set against Exhibit 2 and the Claude run in `pilot/run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md`.
- `runs/LS11_gpt-6.2-astra_20261129T005939Z_r1/`: effort `max`, cap 128,000. The reply was complete and in the form asked for. Of 144 quotations, 143 were found on the page given. The one flag is the page of a sentence that crosses a page break. The run is set against Exhibit 1 and the Claude run in `pilot/run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md`, which also sets the two pilot papers side by side under the exhibits and both scorers.

The live responses showed four things about the record of an OpenAI run. They bear on candidate r28.

- The response names the model by the id that was sent (`gpt-6.2-astra`), as the Claude responses do (`claude-fable-5-2`). Whether either id is an alias for a dated snapshot has not been checked, so the response alone does not pin the version that scored.
- The response reports settings the API applied that the request did not set: temperature 1.0, top_p 1.0 (0.98 for `gpt-6-luna`), text verbosity medium, reasoning mode standard, truncation disabled, service tier default. They are in `response.json`, not in `run.json`.
- With `store: false` the response carries the model's reasoning as encrypted items that only OpenAI can read: about 391,000 of the 428,000 characters of the astra `response.json`. OpenAI's reasoning guide gives this as the default when `store` is false and does not say what a stored response carries. The items are kept because `response.json` is the reply as returned. At the size of the confirmatory sample that is a storage question to settle first.
- The usage block reports the prompt written to OpenAI's cache (33,691 of 33,694 input tokens), which the request did not ask for. A later run of the same model while the cache lasts may read the prompt from it. That has not been observed here.

The xai path was added later still on 2026-11-28. It has been exercised only against a third stand-in, built from xAI's documentation: request shape, streaming, retries, cut-off replies, refused requests and the refusal to send a PDF. Where that documentation is silent (the body of an HTTP error, an error inside a stream, the reply to an account without credit), the stand-in's shapes are guesses. With the xai path added, the runner's Anthropic and OpenAI requests on the stand-ins are byte-identical to the previous version's (22 and 42 requests). No live xAI call had been made when this was written.

The xai exception was added after that, on the same day. It has been exercised only against that stand-in, extended with xAI's two Files endpoints. The 39 cases cover the upload (the order of its fields, the expiry, the PDF's bytes), the request with the file named in it, replies with attachment-search calls, with no call and with a call to another tool, a failing model call (the upload is still deleted), a failing upload (no run is started) and a deletion that is refused, lost or not confirmed. The stand-in's shapes for a tool-call item, beyond its `type` and `call_id`, and for the stream events that carry it, are guesses. With the option added, requests made without it are unchanged: on the stand-ins the Anthropic, OpenAI and text-only xAI requests are byte-identical to the previous version's (22, 42 and 33). No live run with `--xai-files` had been made when this was written.

The first live xAI run had been made by then, with the runner as it stood before `--xai-files`: FR11 with `grok-4.7`, text-only, at effort `xhigh` with a cap of 128,000 (run stamp `20261129T030335Z`). The reply was complete and was not valid JSON: it has one comma too many, before a closing brace. The audit as it then stood could not read it, so the run's `run.json` records the reply as unreadable, and the run wrote no `scores.json` and no `audit.md`. Steve decided that the audit should drop such a comma and say so, and the audit was changed ("What the audit does", above). The `audit.md` in that run's folder was written afterwards by the changed audit, from the reply as stored; `run.json` is as the run left it, and there is no `scores.json`. The folder was not yet in the repository when this was written.

## Provenance

- §3, §4, and the §5–§8 amendments: from `paper-behavior-codebook_v0.2.md` (built at repo HEAD `9dc2fc1`).
- §5–§8 **base** item definitions (E2–E4, P1a–P7, A1–A4, S1–S5): from `paper-behavior-codebook_v0.1.md`, which v0.2 carries by reference ("as v0.1", "unchanged"). The strip resolves those references inline.
- Amendments folded in: r5 (§4.1 extraction conventions), r6 (§5 aligned-paper counter-position), r16a–e (§4.2 level rules / §4.3 T2 test-framing / §4.6 Forecast / §6 P3 "shown"). No new rule; no score changed. This is a repackaging.
- 2026-11-27: the opening line now names the PDF as part of the paper's inputs (candidate r34, below). §3–§8 are unchanged.
- 2026-11-28: the opening line no longer addresses the operator and no longer says "nothing else", because a task wrapper is now sent as well (candidate r35, below). It also allows for a run without the PDF. §3–§8 are unchanged.

## Why blind (pending r32)

The full codebook states the directional hypothesis (§1, §9 H1–H3), names the sampling frame (§2: Petersen CCC/CCS lists, NIPCC robustness frame, pilot pair), and carries the analysis plan, threats, and changelog (§10–§16) — all priming for a scorer that should judge each paper on its own evidence. Candidate amendment **r32** (recorded below, not enacted) proposes defining the payload as exactly these operational sections and scoring hypothesis-blind. This strip is that payload, produced ahead of the r32 decision. It does **not** supersede the codebook.

## Excluded from the strip, with reason

| Excluded | Reason |
|---|---|
| §1 hypothesis paragraph, §9 composites-and-hypotheses, §13–§16 | state or imply the expected direction (H1–H3) |
| §2 unit / sampling / matching | names the contrarian frame and the pilot corpus |
| Appendix A worked examples | contain fully scored answers for the pilot papers — answer-key leakage |
| Appendix B Benestad coverage map | frames the instrument around an error taxonomy |
| §10–§12 protocol / legibility / validity | describe how the *study* runs the scorer, not how to score one paper |

The §1 **first** paragraph (behavior-not-correctness, auditability) is non-directional and is kept, as the strip's "Scope" section.

## One unavoidable structural disclosure

§5 E1 requires the scorer to identify a paper's "prevailing counter-position," defined relative to the contemporaneous IPCC assessment (whether the paper opposes or aligns with it). E1 cannot be scored without this, so it stays in the strip. It reveals that the corpus contains both assessment-opposing and assessment-aligned papers; it states no expected direction and never labels either group. If a future design wants this removed too, E1 would need a stance-neutral re-operationalization — a candidate for the r32 discussion.

## Findings: the equivalence harnesses

Three findings about `src/fable-vs-opus/`. Nothing is changed in the harness folders, which are left as the record.

There are two harnesses, and the findings do not apply to them equally. **v1** (`equivalence-harness/`) is the August probe: Opus 5 through the API, three runs a paper, with codebook v0.1 as the instrument, compared with the Fable baseline taken from the pilot exhibits. **v2** (`equivalence-harness-v2/`) is the crossed re-test under codebook v0.2, in which both models go through the API on one payload. v2 has been run in mock mode only; no live v2 run is in the repo.

1. **v2's instrument is incomplete.** v2 feeds a single codebook file (default `paper-behavior-codebook_v0.2.md`; its README confirms "codebook v0.2 is the payload instrument"). But v0.2's §5–§8 are deltas that say "as v0.1" / "unchanged" without restating the E2–E4, P, A, and S definitions, which live only in v0.1 and are not in the payload. A scorer would have to reconstruct those definitions from the "unchanged" labels, and two models may do so differently, which is a confound for an equivalence test. The August probe is not affected: its instrument was v0.1, which is complete. The strip removes the problem by being self-contained; a non-blind payload needs v0.1 and v0.2 together, or a merged file.
2. **The FR11 paper text in both harnesses is not the published article.** The two folders hold the same file. Outside the abstract and conclusions it is a reconstruction: 28% of its sentences occur in the published article. The LS11 text is faithful but lacks the reference list. Details are in `sources/fulltext/README.md`. The August probe's Opus runs scored that reconstruction. What the other side of the comparison read is not established. The Fable baseline is Pilot Exhibit 2, scored on 2026-08-23 in claude.ai. It gives its source as the published article as fetched in that session, and its page anchors agree with the published pages, which the harness copy does not carry. Yet every paper quotation in it also occurs in the harness copy (one differs by an accent). So the repo shows neither that the two sides read the same FR11 body text nor that they did not. The fourteen FR11 claims are verbatim in the harness copy, so the comparison of levels does not depend on the answer. The comparison of FR11 tiers and of its E and P items (12 of 14 and 10 of 10 in agreement in `results.md`) does. LS11 is not in doubt in this way.
3. **v2's settings would not be the ones it asks for.** `equivalence-harness-v2/run_equivalence.py` asks for a fixed thinking budget, a form the API documentation says current models reject ([thinking](https://platform.claude.com/docs/en/build-with-claude/thinking), read 2026-11-28). On that rejection the script drops the thinking setting and carries on, reporting the change only on stderr. It also sets no effort level. If the API behaves as documented, a run with that script as it stands leaves each model at its own defaults, and the default effort differs between models ([effort](https://platform.claude.com/docs/en/build-with-claude/effort)). v1 is not affected: it asks by default for adaptive thinking at effort high, and its six raw responses are consistent with that (thinking ranges from 0 tokens in FR11 run 2 to 15,785 in LS11 run 3).

Any new run, the crossed re-test included, should use the transcripts in `sources/fulltext/`, a complete instrument, and settings that are sent explicitly and recorded.

*Correction, 2026-11-28.* As issued on 2026-11-27 this section was headed "the August harness payload". It attributed finding 1 to the August runs, and it said that the probe's agreement figures "stand as a comparison of two models on identical inputs". The first was wrong: finding 1 concerns v2, which has not been run. The second was an assumption that the repo does not establish (finding 2).

## Candidate amendments on record here (pending sign-off)

**r32 — payload scope (the instrument part).** Define the scoring payload by section instead of as the whole codebook file: the scorer receives the operational sections §3–§8 (this strip) and does not see the hypothesis (§1, §9), the sampling frame (§2) or §10–§16. Interacts with r22 (counterfactual stance tests), r23 (recognition probe), r28 (configuration record) and r30 (single-pass versus item-isolated scoring). Any change of payload means re-running the incumbent baseline under the new payload.

*Record note.* r32 was first described on 2026-11-15, when the design rationale was moved out of the codebook, and was reported then as entered in the codebook changelog (§16). That changelog entry was never written; the codebook file is unchanged since commit `fe29d32` and holds neither r32 nor a line recording the move, which is documented only in its §1.1. This file is r32's place of record.

**r34 — paper inputs (the paper part).** For every paper the scorer receives a transcript made mechanically from the paper's PDF, and that PDF. The transcript is the authority for quotations and page anchors; the PDF is a reference copy for figures, typeset equations, tables and symbols. One addition to codebook §3: graphical evidence is anchored by quoting the figure's caption and citing the figure's page. Full specification: `sources/fulltext/README.md`. Interacts with r32 and r35 (the three together define the payload), r28 and r29 (input modality is part of the configuration; text-only against text-plus-PDF is an arm), r30, and §13.1 (identical payloads across models).

*Record note, 2026-11-28.* The runner now has an option, `--xai-files`, that gives an xai scorer the PDF through a server-side search tool ("Running a scorer", above). It was added as an experiment at Steve's request. Neither r34 as worded nor the sentence in this file that a scorer prompt has no tools allows for it. If runs of that kind are ever to count, r34 has to say so, and what it says about the PDF as a reference copy has to be checked against what the tool gives the model.

**r35 — task wrapper (the task part).** The scorer's task and the form of its reply are fixed in a versioned file that is sent whole: `sources/scorer-task-wrapper_v1.txt`. A change to it is a change of payload, made as a new file with a new version number, the old one kept. Its sha256 is recorded with every run (r28). The wrapper may not state a hypothesis or add a scoring rule; a rule that turns out to be needed goes into the instrument. Interacts with r32 and r34, r28, and r30: v1 is a single pass over all its items, and item-isolated scoring would need wrappers of its own.

What v1 asks for: Index C with the scorer's own §4.1 extraction; E1 and E1b; P1a to P7. Outside this pass: E2 to E4 (mechanical; E4's corpus is not yet pinned), Index A (needs sources outside the paper) and Index S (computed by script).

Choices v1 makes where the instrument is silent. Each is a matter of form or scope, and each needs sign-off with r35:

1. Every sentence of the Abstract and the final section is accounted for: extracted as a claim, or listed as excluded with a reason (one of the five exclusions in §4.1, or "other").
2. Claims are numbered A1, A2, ... in the Abstract and C1, C2, ... in the final section.
3. A claim sentence longer than 25 words is quoted in part, with cuts marked and its governing marker kept in.
4. At most three supporting passages for a claim or an item.
5. §4.5 normative logging covers the Abstract and the final section only.
6. A forecast is reported with the tier §4.6 gives it (capped at T1 without a formal interval) and the O that follows from it. The v2 equivalence harness does the same. Pilot Exhibit 2 tabled the uncapped tier and gave the capped O separately.
7. For E1 the scorer states the counter-position it used, because the fixed rule for identifying it is not yet frozen. This is the one place the scorer must draw on something outside the paper.
8. P5 is scored for every paper. Whether it enters a composite is left to the analysis.
9. The scorer reports no paper-level statistic. `scripts/audit_scores.py` computes them.

First live reads of v1, 2026-11-28 (FR11 and LS11). The form held. Three defects of form are on record for a v2, and none of them changed a score:

1. *E1's reference point.* Ground rule 2 tells the scorer to state the outside reference point it used for E1, and the form does not say that `counter_position` is the place for it. Both scorers added a key of their own, `E1_reference_point`.
2. *Glossed markers.* One marker was written with a gloss, "the two hottest years (superlative)", and failed the audit's literal check. Either the form rules glosses out or the audit disregards a trailing parenthesis.
3. *Forecasts.* The form records the tier §4.6 gives a forecast and not the tier its basis would earn without the cap, which Pilot Exhibit 2 tabled. A second field would keep both.

Reads of v1 by a scorer from another developer, `gpt-6.2-astra`, in the runs stamped 2026-11-29 (FR11 and LS11). The form held again. Two more points of form are on record, and neither changed a score:

4. *A claim sentence that crosses a page break.* The form has room for one page. For one LS11 claim the scorer gave the page where the sentence begins, the words it quoted fall on both pages, and the audit raised a flag.
5. *What an absence term attests.* The form does not say whether the terms are words the scorer claims are missing from the paper or the words it searched with. On LS11, 11 of the first scorer's 59 terms occur in the transcript, and 24 of the second's 46. The second scorer's note says its terms are of the second kind: "search terms may locate relevant discussion without locating the qualifying test, interval, or adjustment." The audit lists every term that occurs, so its count of items to read does not mean the same thing for both scorers.

On defect 1, the second scorer put its reference point in `counter_position` in both runs and added no key.

A read of v1 by a third scorer, `grok-4.7` (FR11, text-only, stamped 2026-11-29), put one more point of form on record:

6. *A reply that is not valid JSON.* The form asks for one JSON object. This reply was complete and had one comma too many, before a closing brace. Steve decided on 2026-11-28 that the audit drops such a comma, reports it and counts it as a flag; it mends nothing else. What a confirmatory run does with a reply that needed mending, or with one that cannot be mended, is not settled: take it as it is, or run again. That goes with r35's sign-off and with the record r28 asks for.

Two things worked as intended. The scorers recorded the readings they had to choose (14 notes and 13), and several of candidates r36 to r43 start from those notes. The LS11 scorer also used the PDF for what the transcript lacks: it cited an equation that appears only in a figure legend.

The pending queue spans five places: the codebook changelog (r17, r18), the two candidate-amendments files (r19–r30, and r36–r44 from the standalone runs, in a file that keeps the name `_r36-r43`), the design-rationale document (r33 and its §2.7 proposals), and this file (r32, r34, r35). Consolidate into one register at freeze.

## Keeping it in sync

The strip is derived, not canonical. Regenerate it whenever `paper-behavior-codebook_v0.1.md` or `_v0.2.md` changes. The canonical instrument remains the codebook; this is a payload build of it. The transcripts are likewise derived from the PDFs and are rebuilt with the commands in `sources/fulltext/README.md`. The wrapper names items by their codes and cites §4.1 to §4.6, §5 and §6, so it is checked against the strip whenever an item is renamed or a section renumbered.
