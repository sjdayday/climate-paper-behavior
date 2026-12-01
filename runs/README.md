# runs/

One folder for each scorer run, as `scripts/run_scorer.py` wrote it. The folders are records: nothing a run wrote is edited afterwards. Like the exhibits, nothing here ever goes into a scorer prompt.

This page is the one file here that is not a record. A row is added to its table when a run folder is committed.

## Before touching anything here

- **A folder with a `prompt.txt` and no `run.json` is a run in progress.** Leave it alone.
- **Run folders are committed only on study collaborators' word,** added by path, and searched first for strings that look like API keys. The repository is public.
- **One file was added after its run.** `FR11_grok-4.7_20261129T030335Z_r1/audit.md` was written afterwards by a later version of the audit, from the reply as stored. The report names the version of the audit that wrote it. That folder has no `scores.json`.

## What a folder holds

A folder is named `<paper>_<model>_<stamp>_r<n>`. The stamp is in UTC, so a run made on a Pacific evening carries the next day's date.

| File | What it is |
|---|---|
| `prompt.txt` | The text block exactly as sent. For one paper it is the same bytes in every run, whatever the provider: sha256 `9aa7b534…` for FR11 and `a9266034…` for LS11. |
| `response.json` | The API's reply object, as returned. Where a Google reply took more than one request, the replies to the later ones are `response_2.json` and so on. |
| `reply.txt` | The text of the reply, as the scorer returned it. |
| `scores.json` | The reply parsed as JSON. Absent if the reply could not be parsed. |
| `audit.md` | The report of `scripts/audit_scores.py`: quotations and pages checked against the transcript, O recomputed, the Index C statistics. |
| `run.json` | The record of the run: provider, model, settings, the request as sent, the sha256 of every part sent and of the code, token usage and the reason the reply stopped. |
| `stream_events.jsonl` | In a run with `--xai-files` and in a streamed Google run: the events of the stream. A further Google request has `stream_events_2.jsonl`. |

`scripts/run_scorer.py` describes each file at its head, and `sources/running-a-scorer.md` says how a run is made.

## The runs on record

This table was in `HANDOFF.md`, section 2, until 2026-11-30. One run each, in order of time.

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

Three of the thirteen folders are not scoring runs. `FR11_gpt-6-luna_20261129T001802Z_r1` is a first check that was cut off with an empty reply. `FR11_Hydrogen_20261130T005429Z_r1` is the record of a request that Google refused over the model name: it holds a prompt and no reply. `LS11_gemini-4-neon_20261130T012126Z_r1` was cut off at the cap and has no scores. The complete Gemini run of LS11 is `LS11_gemini-4-neon_20261130T021303Z_r1`, whose reply came in two requests.

The columns: CAL, PRAC, E1 and P6 are defined in `GLOSSARY.md`. "Quotations on the page given" and "Flags" are from each run's `audit.md`. PRAC is worked out in the run comparisons, because the audit does not compute it.

## Where to read about the runs

- What each run showed, and what is open: `HANDOFF.md`, sections 2, 3 and 6.
- Each run set against the pilot exhibit and the other runs: the eight `run-comparison_…` documents in `pilot/`.
- The dated account of how the runner came to be and of each day's runs: `sources/scorer-runs-log.md`.
- The records of the probe of xAI's file route are not here. They are under `probes/`, and they are not scorer runs.
