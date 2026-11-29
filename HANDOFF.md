# Handoff: the scorer runs and the comparisons between them

Written 2026-11-28, after commit `fe09309`. Run stamps are in UTC, so the latest folders are stamped 2026-11-29.

This is a map of the scorer work and a list of what is open. The files it points to are the record: where this note and a file disagree, the file is right. Read `CLAUDE.md` first for the working conventions, and bring this note up to date at the end of a working session.

## 1. What exists

**The payload.** A scorer is sent three parts in one user message and nothing else: the operational strip (`sources/paper-behavior-codebook_v0.2_operational-strip.md`), the paper's mechanical transcript with its PDF (`sources/fulltext/`), and task wrapper v1 (`sources/scorer-task-wrapper_v1.txt`). The strip NOTES define it under "What a scorer prompt contains" and say how to run a scorer.

**The tools.**

- `scripts/run_scorer.py` puts the payload together, sends it and keeps the record of the run. It has three provider paths: Anthropic, OpenAI and xAI. Google's is named in the script as not yet written.
- `scripts/audit_scores.py` checks a reply against the transcript and computes the Index C statistics. It does not compute PRAC; the comparisons do (the eight P items, with P5 left out for a paper before 2015).
- `tests/run_scorer/` tests both offline. One command; see its README.

**How the PDF reaches each provider.**

| Provider | The PDF |
|---|---|
| Anthropic, OpenAI | In the message itself. |
| xAI, by default | Not sent. The run needs `--no-pdf` and is text-only. |
| xAI with `--xai-files` | Uploaded and named in the request; xAI adds a search tool. An experiment Steve asked for. It is the one case in which a run has a tool, and no amendment enacts it. |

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
| `FR11_grok-4.7_20261129T030335Z_r1` | grok, xhigh, 128,000 | not sent | 13 | 0.091 | 3/8 | 2 | 0 | 66 of 70 | 5 | no |
| `FR11_grok-4.7_20261129T041301Z_r1` | grok, xhigh, 128,000 | `--xai-files` | 13 | 0.000 | 4/8 | 1 | 0 | 60 of 60 | 0 | no |
| `LS11_grok-4.7_20261129T055605Z_r1` | grok, xhigh, 128,000 | not sent | 26 | 0.417 | 5/8 | 2 | 0 | 105 of 110 | 5 | no |
| `LS11_grok-4.7_20261129T061307Z_r1` | grok, xhigh, 128,000 | `--xai-files` | 27 | 0.520 | 4/8 | 2 | 0 | 104 of 106 | 2 | no |

Settings are not matched: "high", "max" and "xhigh" are each provider's own scale. Each run is a single draw, and variation within a model has not been measured for this payload.

**The grok folders are not in git.** Steve said on 2026-11-28 to hold off committing them while he was still making runs. Their figures above are from the runner's own records. Nobody has read those replies yet.

Four things about the grok runs that the records show and nobody has examined:

1. *The first reply was not valid JSON.* The FR11 text-only reply had one comma too many, before a closing brace. The audit of that time could not read it, so its `run.json` says the reply was unreadable. The audit was then changed to drop such a comma and report it (strip NOTES, "What the audit does"). The `audit.md` in that folder was written afterwards by the changed audit, the comma is one of its five flags, and the folder has no `scores.json`.
2. *The two runs with `--xai-files` differ in whether the PDF was used.* For FR11, xAI's usage block reports no server-side tool call, the reply holds no tool-call item, and the stream carried no tool event: by the record the scorer did not search the PDF. For LS11 it reports 20 calls, and the reply holds 20 `custom_tool_call` items, 19 named `pdf_search` and one `pdf_browse`. xAI accepted both requests with `store: false`, and both uploads were deleted afterwards.
3. *Input and cost.* FR11 with the file took 26,289 input tokens, against 13,516 for the text-only run of the same prompt, with no tool call. The record does not say what the extra input was. LS11 with the file took 535,453 input tokens over its tool turns (425,856 of them read from xAI's cache), against 24,194 text-only, and cost $2.05 by xAI's count against $0.56.
4. *What a live tool call looks like.* The call items have the keys the stand-in guessed (`id`, a `call_id` beginning `as_`, `name`, `input`, `status`), and the stream carried them in the events the stand-in guessed. No output of a call is returned, as xAI documents. Two small things for the runner: xAI gives the count by tool under `server_side_tool_usage_details`, a key the runner does not read, so `by_tool_reported` in `run.json` is null (the whole usage block is kept there); and the response's own `tools` field is an empty list even when calls were made.

The strip NOTES still say that no live run with `--xai-files` had been made. They were written before these two. Bring them up to date when the grok folders are committed.

## 3. Comparisons written so far

Four documents in `pilot/`, each setting a run against the pilot exhibit claim by claim and item by item:

- `run-comparison_FR11_2026-11-28_vs_exhibit-2.md` and `run-comparison_LS11_2026-11-28_vs_exhibit-1.md`: the Claude runs.
- `run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md` and `run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md`: the astra runs, against the exhibit and the Claude run. They call the Claude run "run C" and the astra run "run G". Section 7 of the LS11 one sets the two papers side by side.

| | LS11 exhibit | LS11 Claude | LS11 astra | FR11 exhibit | FR11 Claude | FR11 astra |
|---|---|---|---|---|---|---|
| CAL | 0.577 | 0.519 | 0.483 | 0.000 | 0.000 | 0.167 |
| PRAC | 5/8 | 4/8 | 5/8 | 6/8 | 6/8 | 5/8 |
| E1 | 2 | 2 | 2 | 2 | 2 | 1 |
| P6 | 1 | 0 | 1 | 1 | 1 | 0 |

The Claude and astra runs share 42 claims across the two papers. They agree on 42 of 42 levels, 40 of 42 tiers and 41 of 42 O values, and on 18 of 22 items. What separates them is concentrated in three rules that are open:

- what convergence licenses at T3 (candidate r37(b)), which moves two FR11 claims to T1 in the astra run;
- E1's comparator for a paper aligned with the assessment (candidate r25, decision 1);
- P6 (candidates r42 and r44).

No comparison has been written for the grok runs.

## 4. Candidate amendments

Nothing has been enacted since r31. The candidates are in five places:

| Candidates | Where |
|---|---|
| r17, r18 | the codebook's changelog |
| r19 to r30 | `sources/paper-behavior-codebook_candidate-amendments_r19-r30.md` |
| r32, r34, r35 | the strip NOTES |
| r33 | `sources/design-rationale_feature-families.md` |
| r36 to r44 | `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md` (the file keeps its name) |

The next free number is **r45**.

## 5. What comes next

Steve's plan, 2026-11-28: go on adding scorers from other developers (OpenAI, xAI, Google), and go into the details of the differences between the model runs. These are two pieces of work, and each is enough for one conversation.

### A. A path for Google's models

Nothing about Google's API has been read for this work. Start from Google's documentation, not from memory and not from this note.

The pattern is in the runner's own description and in `tests/run_scorer/README.md`: the provider's functions, its row in the `PROVIDERS` table, a stand-in written from the documentation, a block of cases, and the other providers' requests unchanged. The questions the documentation has to answer:

1. The endpoint, the header that carries the key, and any version header.
2. How one user message with a PDF and a text part is written, and in which order. Whether the PDF goes in the message itself decides which arm a run belongs to (candidate r34). If it can only go through an upload or a tool, that is the xAI situation again and a question for Steve.
3. How to send no system instruction, no tools and no sampling parameters, and what the API applies when they are left out.
4. The setting for reasoning and its values. `--effort` is each provider's own setting and is checked per provider.
5. The cap on output, and whether reasoning counts toward it.
6. The streamed reply: its events, and which one ends it.
7. How a reply ends: complete, cut off at the cap, refused, anything else.
8. Where the usage counts are, and whether the output count includes reasoning.
9. Errors: the body's shape, which are worth a second try, and what an account that is out of credit or quota gets.
10. Whether the request or the response is stored, and how to ask that it not be.
11. Model ids: which exist, and whether the response names the version that answered.
12. What the documentation says the model is given from a PDF: text, page images or both.

Then the strip NOTES need the provider under "Providers", "Settings" and the status paragraphs, with the pages read and the date. Steve makes the first live run.

### B. The differences between runs

What there is to compare: section 2. The two astra comparisons are the pattern so far. Their sections are: what is compared; a summary table; the claims one by one; where the new run stands alone; where it sides with the Claude run against the exhibit; the items; the audit's flags and its items to read, each checked; what the comparison supports and what it does not; questions for sign-off; what the run showed about the runner and the wrapper. Each difference is traced to an open rule and a candidate number, or registered as a new candidate.

Three cautions.

- A grok run differs from the Claude and astra runs in its input as well as in its model and settings: it had no PDF, or a PDF reached through a search tool, which the FR11 run did not use and the LS11 run used 20 times. A difference between them cannot be put down to the model. Text-only runs of the other two scorers (`--no-pdf`) would separate the two. None has been made.
- Agreement on levels for these two papers is in part by construction. The instrument's level rules were written from their claims (candidate r43).
- With four or more sources for a paper, one document per run may not be the form that serves. That has not been discussed with Steve.

## 6. Waiting on Steve

1. Sign-off of the candidates, r17 to r44. Nothing is enacted.
2. Whether and when the grok run folders are committed, and whether the first one gets a `scores.json`.
3. Whether runs made with `--xai-files` are to count (the record note under r34 in the strip NOTES), given what the first two show.
4. What a confirmatory run does with a reply that needed mending, or that cannot be mended (r35, point 6).
5. Whether records built on shared raw data count separately as "independent" for T3. It is in sections 6 and 8 of the FR11 astra comparison and is not registered as a candidate.
6. Where the encrypted reasoning items in OpenAI's responses are kept at the size of the confirmatory sample. They are about nine tenths of the FR11 astra `response.json` (strip NOTES).
7. How effort is to be set across developers, and whether a model id pins a version (candidates r28 and r29).
8. The crossed re-test. The v2 harness has been run in mock mode only, and the strip NOTES record three findings about the harnesses. Whether it is rebuilt on this payload is not decided.
9. The codebook's changelog has no entry for r32 (record note in the strip NOTES).
10. `runs/FR11_prompt.txt`, a dry-run prompt, is untracked.
11. Runs not yet made: text-only runs of Claude and astra; repeated runs of one model (`--runs 3`). xAI also takes page images in the message; nothing builds them.

## 7. Easy to get wrong

- **Dates.** Run stamps are UTC. A run made on the evening of 28 November, Pacific time, is stamped 29 November.
- **Checking a quotation by hand.** The transcripts hold decomposed characters and line breaks inside phrases. Use `scripts/check_quotes.py`, or normalise to NFC and collapse white space first.
- **Items to read.** The audit's count does not mean the same for every scorer (r35, point 5).
- **Where the PDFs are.** FR11's is `sources/fulltext/fr11_article.pdf`. LS11's is `sources/loehlescafetta1206.5845v1.pdf`, and the runner finds it there.
- **The luna folder** is a first check that was cut off. It is not a scoring run.
- **The stand-ins are not the APIs.** For xAI's tool calls, the live LS11 run agrees with the stand-in on the keys of a call item and the names of the stream events. What a call's `input` holds differs (a search term, a mode and a document id), and the runner does not read it. The stand-in's header still calls those shapes guesses.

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

Not in the Project: `CLAUDE.md`, the candidates r19 to r30, the scripts, the tests and the run folders. A session that needs them has to be able to reach this repo.
