# Notes for Claude sessions in this repo

Start with `HANDOFF.md`: where the work stands, what is waiting on study collaborators, and what comes next. Where a summary, a memory or an earlier conversation disagrees with a file in this repo, the file is right.

## Working conventions

**The record is in the files.** The codebook and the strip, the NOTES, the operator's manual and the log of runs (`sources/running-a-scorer.md`, `sources/scorer-runs-log.md`), the amendment register, the run folders and `HANDOFF.md` hold the state of the work. Read the file before stating a figure, a hash or what a document says. Bring `HANDOFF.md` up to date at the end of a working session.

**Commits.**

- Commit only when study collaborators ask, and only what they asked for. Never push: they do that.
- Add files by path. Never `git add -A` or `git add .`: a scorer run may be writing a folder under `runs/` at that moment, and run folders are committed only on study collaborators' word.
- Commits are made in the name of the study collaborator who asked for them, with the session's attribution trailers. A cloud session's git has no identity of its own, so give that collaborator's name and e-mail address from this repo's own history in the environment of that one command (for the commits made so far, `git log -1 --format=%an a735a5c`, and `%ae`). Do not print the address.
- The repo is public. Before committing a run folder, search it for strings that look like API keys.

**Writing files into the repo from a cloud session.**

- After every write, compare the file's sha256 on the collaborator's machine with the one you meant to write. Files sent within a few seconds of being staged have arrived as the version before.
- Scripts are tracked as executable. After writing one, restore the bit (`chmod 755`) and check that `git diff --summary` shows no change of mode.
- `git commit` has once written its commit object and then failed to read it back ("loose object ... is corrupt"). The object was intact. If it happens, check that the object hashes to its own id and that its tree is the staged tree, then point the branch at it with `git update-ref`. Delete nothing.

**Scorer runs.**

- Study collaborators make the live runs. A session has no API key and does not ask for one: keys stay in their shell's environment and out of the chat.
- A folder under `runs/` with a `prompt.txt` and no `run.json` is a run in progress. Leave it alone.
- Nothing a run wrote is edited afterwards. One folder, the first grok run of FR11, has an `audit.md` that was added after the run; the report names the version of the audit that wrote it.

**What never goes into a scorer prompt:** the NOTES files, the operator's manual and the log of runs that were split from them (`sources/running-a-scorer.md`, `sources/scorer-runs-log.md`), the design rationale, the amendment register and the candidate files it was built from, codebook v0.3 (its Part II; Part I is the strip), the exhibits and run comparisons in `pilot/`, anything under `runs/` or `tests/`, this file, `HANDOFF.md` and `HISTORY.md`. A scorer gets the strip, the transcript (with the PDF where the provider takes one) and the task wrapper.

**The equivalence harness** under `src/fable-vs-opus/` is left as it is. It is the record of the August probe.

**Papers.** Quote a paper in 25 words or fewer, with the page, as the instrument asks of a scorer. Do not copy longer passages. The cover sheet of the FR11 PDF carries an IP address; do not copy it anywhere.

**Provider APIs.** Check request and reply shapes against the provider's own documentation on the day, and record the pages and the date in `sources/running-a-scorer.md` under "Settings". What another model says about an API is a lead to check. A change to the runner or the audit is tested with `tests/run_scorer/` (see its README) before it is offered for commit.

**Amendments.** Nothing changes the codebook, the strip or the task wrapper without study collaborators' sign-off. A proposed rule is written up as a numbered candidate in the amendment register, with its options and its effect on the pilot scores. The register and `HANDOFF.md` give the next free number. The strip itself is never edited: a change to its text is made as a new file, named and numbered by the rule in codebook v0.3 ("Names and numbers").

**The claude.ai Project** holds copies of some of these files under `claude/`. After a commit that changes one of them, bring the copy into line. `HANDOFF.md` lists them.

## Git housekeeping on a study collaborator's computer

Claude sessions here cannot delete files without a per-session approval, so git
may leave lock files (`.git/*.lock`, `.git/objects/maintenance.lock`) and
`tmp_obj_*` files behind after a commit, checkout or merge. Leftover locks make
the next git command fail.

- Do not request delete permission for these. Instead, in the same shell call as
  any git command that writes (commit, checkout, merge, rebase, branch, tag), run
  `scripts/git-stash-stale-locks.sh --now` right after it. This moves leftovers
  into `.git/_stale-locks/` (inside `.git`, so never tracked).
- If a git command fails with "Unable to create ... .lock: File exists", run
  `scripts/git-stash-stale-locks.sh` (no flag; it only moves files older than
  60 seconds, so it won't disturb a git command a collaborator is running at that moment), then retry.
- Check the stash at the start of each session that uses git
  (`scripts/git-stash-stale-locks.sh --report`) and after each git write.
  When it reports CLEANUP SUGGESTED (over 100 files or 20 MB), offer study collaborators
  a cleanup. A collaborator can empty `.git/_stale-locks/` by hand, or approve deletion
  for that session.

## Repo map

- `HANDOFF.md`: the state of the scorer work, the open decisions and the next steps. Read it first.
- `HISTORY.md`: how the project got here, for a reader new to it. It states the hypothesis and never goes into a scorer prompt.
- `REORGANIZATION-PROPOSAL.md`: a layout proposed on 2026-11-30 and the decisions it waits on. `HANDOFF-reorganization.md` is the brief it answers. Nothing has been moved.
- `sources/paper-behavior-codebook_v0.2.md`: Stage 1 instrument (papers). v0.1 kept for history. v0.2 is written as changes to v0.1, so it is not self-contained.
- `sources/paper-behavior-codebook_v0.3.md`: the two put together as one codebook, with no rule changed. Signed off on 2026-11-30 as the codebook of record. It is in two parts: Part I is the strip, which it takes as the text of §3–§8, and Part II is the v0.3 file itself, which states the hypothesis and never goes into a scorer prompt.
- `sources/paper-behavior-codebook_v0.2_operational-strip.md`: the scorer payload's instrument part (§3–§8, self-contained, states no hypothesis). Its `.NOTES.md` companion names the hypothesis and must never go into a scorer prompt. Until 2026-11-30 it also said how to run a scorer; that is now `sources/running-a-scorer.md`, and the dated account of the runs is `sources/scorer-runs-log.md`. Neither goes into a scorer prompt.
- `sources/scorer-task-wrapper_v1.txt`: the scorer payload's task part: which items to score and the form of the reply. The whole file is sent, so it holds nothing but what the scorer reads.
- `sources/paper-behavior-codebook_amendment-register.md`: every amendment, r1 to r51, in one file: enacted, pending and candidate, each with a note of the later entries that bear on it. It is the place of record for candidates since 2026-11-30. `sources/paper-behavior-codebook_candidate-amendments_r19-r30.md` and `_r36-r43.md` are the files it was built from, kept as they stood and not updated.
- `sources/fulltext/`: the scorer payload's paper part. Mechanical transcripts and the PDFs given to scorers; see its README. Use these, not the harness's own `*_fulltext.txt` (kept only as the August probe's inputs; the FR11 one is not the published text).
- `sources/communication-behavior-protocol_v0.2.md`: Stage 2 protocol (public communications about the papers). v0.1 kept for history. Stage 2 runs only after Stage 1 is scored and frozen (protocol §2).
- `sources/lexicons/`: per-language certainty-marker lexicons (English in the codebook; German starter list) and the register lexicon (`register_dismissive_v0.1.*`).
- `sources/study-design-explainer_draft1.md`: study-design explainer draft. Paper PDFs are also in `sources/`.
- `pilot/`: Stage 1 pilot exhibits for LS11 and FR11 at the top level, with `run-comparison_*` files that set standalone scorer runs against them.
  - `pilot/communications/`: Stage 2 pilot for LS11 and FR11 (inventory, Exhibit 4 and Addendum 1, German review packet, verbatim captures including `sources/threads/`). See its README.
  - `pilot/connolly-2021/`: Connolly et al. 2021. Stage 1 (Exhibit 3) at the top; Stage 2 (inventory, Exhibit 5, captures) in `communications/`.
  - `pilot/register/`: register (PC-9) and reply-claim data for all pilot papers.
- `src/fable-vs-opus/`: scorer-model equivalence harness (v2 is the reference implementation).
- `scripts/`: repo housekeeping (`git-stash-stale-locks.sh`), analysis helpers (`register_count.py`), and the payload tools `extract_fulltext.py` (PDF to transcript), `check_quotes.py` (find a quotation's page in a transcript), `run_scorer.py` (put instrument, paper and wrapper together, send them to a scorer model through Anthropic's, OpenAI's, xAI's or Google's API, keep the record) and `audit_scores.py` (check a scorer's reply against the transcript).
- `runs/`: one folder per scorer run, written by `scripts/run_scorer.py`. Records only; like the exhibits, never part of a scorer prompt.
- `probes/`: one folder per run of `scripts/probe_xai_files.py`, which sends throwaway PDFs through xAI's Files route to find out what that route gives a model. Not scorer runs: they hold no instrument and no scores. Like run folders, they are committed only on study collaborators' word.
- `tests/run_scorer/`: offline tests of `run_scorer.py` and `audit_scores.py` against local stand-ins for the four APIs. One command; see its README. Its fixtures and expected output hold FR11 scores from Exhibit 2, so they too stay out of scorer prompts.
- `tests/probe_xai_files/`: offline test of `scripts/probe_xai_files.py` against the xAI stand-in in `tests/run_scorer/`. One command.
