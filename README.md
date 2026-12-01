# Behavioral signatures distinguishing contrarian and mainstream climate-attribution papers

A study at the pilot stage. This repository holds its instrument, its pilot scoring and the record of every scorer run. This page says what the study is, where it stands, what is where and what to read first.

**This page states the study's hypothesis, so it never goes into a scorer prompt.** "What a scorer is sent", below, lists everything that does.

## The study

The study asks whether contrarian and mainstream climate-attribution papers differ, as groups, in behaviour that can be scored without judging who is right: how far a paper's claims outrun the evidence the paper itself gives, how it engages the position it opposes, and which methodological practices it reports. The hypothesis is that contrarian papers show features of writing for an educated lay audience and not for expert peers (codebook §1).

Scoring is done by AI models against a written instrument. The design does not rest on the scorer being neutral. It rests on every score being checkable: each one carries a quotation of 25 words or fewer with its page, or an attested absence with the terms that were searched for.

There are two stages. Stage 1 scores papers. Stage 2 scores how authors present their papers in public, and it runs only after Stage 1 is scored and frozen. The two groups come from author lists that others built before this study began (Petersen, Vincent and Westerling 2019), so the study has no say over which group a paper is in.

Two pilot papers carry nearly all the work so far: LS11 (Loehle and Scafetta 2011) and FR11 (Foster and Rahmstorf 2011). The instrument was tuned on them, so both are excluded from the confirmatory sample. A third paper, CN21 (Connolly et al. 2021), was scored as a demonstration.

## Where it stands

As of 2026-11-30. `HANDOFF.md` is kept up to date and this section may not be. Where they differ, `HANDOFF.md` is right.

- **The study is at the pilot stage.** No confirmatory paper has been sampled or scored. The codebook is to be frozen as v1.0 before one is (codebook §15).
- **The codebook of record is v0.3,** signed off on 2026-11-30. It puts v0.1 and v0.2 together and changes no rule.
- **Amendments.** r1 to r6, r14, r15, r16a to r16e and r31 are enacted, and nothing has been enacted since r31. Forty-one numbers are open: nine pending items from before r19 and thirty-two candidates. All are in the amendment register. The next free number is r52.
- **The Stage 1 pilot.** LS11 and FR11 were scored in August 2026 (Pilot Exhibits 1 and 2) and CN21 in September (Exhibit 3). Since 2026-11-28 the two pilot papers have also been scored in standalone runs by models from four developers. Thirteen run folders are on record, ten of them complete scoring runs. Eight documents set the runs against the exhibits and each other.
- **The Stage 2 pilot.** Protocol v0.2 and Exhibits 4 and 5 date from September 2026. Stage 2 has not moved since.
- **Not yet done:** the sign-off of the open amendments, the crossed re-test of two scorer models, repeated runs of one scorer on one input, and the pinning of the lexicon and of the benchmark corpus.

## What to read first

| | File | Why |
|---|---|---|
| 1 | `HISTORY.md` | How the project got here, in order, and what changed in how the study works. |
| 2 | `GLOSSARY.md` | The codes (LS11, CAL, T2, r36) and the working terms (strip, wrapper, exhibit, run). |
| 3 | `sources/study-design-explainer_draft1.md` | The reasoning behind the design, for a reader new to it. It describes the design as it stood at codebook v0.1. |
| 4 | `sources/paper-behavior-codebook_v0.2_operational-strip.md`, then `sources/paper-behavior-codebook_v0.3.md` | The codebook. Part I is the instrument a scorer is sent, and it is short. Part II is everything else: the hypothesis, the sampling frame, the protocol, the analysis plan and the changelog. |
| 5 | `pilot/pilot-exhibit-2_FR11_tier-basis.md` | What a scored paper looks like. FR11 is the shorter of the two pilot papers. |
| 6 | `sources/scorer-validity-explainer_draft1.md` | Where the design is exposed, given the research on AI models coding text. |
| 7 | `HANDOFF.md` | The state of the scorer work, the open decisions and what comes next. |

A Claude session starts with `CLAUDE.md`, which has the working conventions, and `HANDOFF.md`.

## What a scorer is sent

Three parts in one message, and nothing else: no system prompt, no tools, no earlier turns.

| Part | File |
|---|---|
| The instrument | `sources/paper-behavior-codebook_v0.2_operational-strip.md`. It is Part I of the codebook and is known as the strip. It states no hypothesis. |
| The paper | A transcript made mechanically from the paper's PDF, in `sources/fulltext/`, with that PDF where the provider takes one. |
| The task wrapper | `sources/scorer-task-wrapper_v1.txt`: which items to score and the form of the reply. |

`scripts/run_scorer.py` puts the three together and sends them. `sources/running-a-scorer.md` says how, and describes the one exception, an experiment with xAI's file route that has to be asked for by option.

Two rules follow from this, and much of the layout comes from them.

1. **The six payload files cannot change by a byte:** the strip, the wrapper, the two transcripts and the two PDFs. Every run on record was made from them and records their sha256, and a new run is comparable with those only while the files stay as they are. `sources/README.md` lists them with their hashes. A change to the instrument's text is made as a new file under a new number (codebook v0.3, "Names and numbers").
2. **Nothing else goes into a scorer prompt.** That holds above all for whatever states the hypothesis, names the sampling frame or holds a pilot score: this page, `HISTORY.md`, `GLOSSARY.md`, `HANDOFF.md`, `CLAUDE.md`, Part II of the codebook, the amendment register, the NOTES, the manual and the log of runs, the design rationale, the explainers, and everything under `pilot/`, `runs/`, `probes/`, `tests/`, `src/` and `history/`.

## What is where

| Path | What it holds |
|---|---|
| `README.md`, `HISTORY.md`, `GLOSSARY.md` | This page; how the project got here; the codes and the working terms. |
| `HANDOFF.md` | The state of the scorer work, the open decisions and what comes next. It is brought up to date at the end of each working session. |
| `CLAUDE.md` | The working conventions for Claude sessions: commits, run folders, provider APIs, amendments. |
| `sources/` | The study's documents in their current versions: the codebook in its two parts, the amendment register, the task wrapper, the operator's manual and the log of runs, the Stage 2 protocol, the lexicons, the design rationale, two explainers, and the papers with their transcripts. Its README lists every file and marks the payload. |
| `pilot/` | The pilot's records: the scored exhibits, the eight run comparisons, the Stage 2 pilot (`communications/`), the Connolly paper (`connolly-2021/`) and the register data (`register/`). Its README says which edition of each exhibit is current. |
| `runs/` | One folder for each scorer run, as the runner wrote it. Its README has the table of runs. |
| `probes/` | The records of a probe of xAI's file route. They are not scorer runs: they hold no instrument and no scores. |
| `scripts/` | The tools, listed below. |
| `tests/` | Offline tests of the runner, the audit and the probe, against local stand-ins for the four providers' APIs. One command each. See `tests/run_scorer/README.md`. |
| `src/fable-vs-opus/` | The scorer-equivalence harnesses of August 2026. A record: nothing there is in use. See `src/README.md`. |
| `history/` | Superseded files, each under the name it always had, with a table of old and new paths. |

The scripts:

| Script | What it does |
|---|---|
| `extract_fulltext.py` | Makes a paper's transcript from its PDF, page by page. |
| `check_quotes.py` | Finds the page of a quotation in a transcript. |
| `run_scorer.py` | Puts instrument, paper and wrapper together, sends them to a scorer model through Anthropic's, OpenAI's, xAI's or Google's API, and keeps the record of the run. With `--dry-run` it writes the prompt and calls nothing. |
| `audit_scores.py` | Checks a scorer's reply against the transcript by machine and computes the Index C statistics. It does not judge whether a score is right. |
| `probe_xai_files.py` | Sends throwaway PDFs through xAI's Files route to find out what that route puts in front of a model. Not a scorer run. |
| `register_count.py` | The mechanical pass for Stage 2's register item (PC-9). |
| `transcribe_local.sh` | Local transcription of recordings for Stage 2. |
| `cite_verify.py`, `cite_verify_hyland.py` | Check entries of the design rationale's bibliography against Crossref. |
| `git-stash-stale-locks.sh` | Housekeeping for sessions that cannot delete git's lock files. `CLAUDE.md` says when to run it. |

## Working here

- **Records are not rewritten.** Run folders, exhibits, run comparisons, the harness folders, the verbatim captures and everything in `history/` stay as they are. What was wrong is corrected by a dated note beside it that says what stood there before.
- **Nothing changes the codebook, the strip or the task wrapper without study collaborators' sign-off.** A proposed rule is entered in the amendment register as a numbered candidate, with its options and its effect on the pilot scores.
- **The repository is public.** API keys stay in the shell's environment. A run folder is searched for strings that look like keys before it is committed.
- **Two PDFs in `sources/` have a publisher's cover sheet that names the downloader's IP address:** the FR11 download and the Connolly paper. Do not copy either address anywhere. The FR11 file that scorers are given has the sheet removed.
- **Papers are quoted in 25 words or fewer, with the page.**
- **Dates.** Run folders and most commits are stamped in UTC, so work done on a Pacific evening carries the next day's date.
