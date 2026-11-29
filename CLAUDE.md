# Notes for Claude sessions in this repo

## Git housekeeping on Steve's computer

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
  60 seconds, so it won't disturb a git command Steve is running himself), then retry.
- Check the stash at the start of each session that uses git
  (`scripts/git-stash-stale-locks.sh --report`) and after each git write.
  When it reports CLEANUP SUGGESTED (over 100 files or 20 MB), offer Steve
  a cleanup. He can empty `.git/_stale-locks/` himself, or approve deletion
  for that session.

## Repo map

- `sources/paper-behavior-codebook_v0.2.md`: Stage 1 instrument (papers). v0.1 kept for history. v0.2 is written as changes to v0.1, so it is not self-contained.
- `sources/paper-behavior-codebook_v0.2_operational-strip.md`: the scorer payload's instrument part (§3–§8, self-contained, states no hypothesis). Its `.NOTES.md` companion names the hypothesis and must never go into a scorer prompt; it also says how to run a scorer.
- `sources/scorer-task-wrapper_v1.txt`: the scorer payload's task part: which items to score and the form of the reply. The whole file is sent, so it holds nothing but what the scorer reads.
- `sources/paper-behavior-codebook_candidate-amendments_r19-r30.md` and `_r36-r43.md`: candidate amendments awaiting sign-off. The second also holds r44. Other candidates are in the codebook changelog (r17, r18), the design-rationale document (r33) and the strip NOTES (r32, r34, r35).
- `sources/fulltext/`: the scorer payload's paper part. Mechanical transcripts and the PDFs given to scorers; see its README. Use these, not the harness's own `*_fulltext.txt` (kept only as the August probe's inputs; the FR11 one is not the published text).
- `sources/communication-behavior-protocol_v0.2.md`: Stage 2 protocol (public communications about the papers). v0.1 kept for history. Stage 2 runs only after Stage 1 is scored and frozen (protocol §2).
- `sources/lexicons/`: per-language certainty-marker lexicons (English in the codebook; German starter list) and the register lexicon (`register_dismissive_v0.1.*`).
- `sources/study-design-explainer_draft1.md`: study-design explainer draft. Paper PDFs are also in `sources/`.
- `pilot/`: Stage 1 pilot exhibits for LS11 and FR11 at the top level, with `run-comparison_*` files that set standalone scorer runs against them.
  - `pilot/communications/`: Stage 2 pilot for LS11 and FR11 (inventory, Exhibit 4 and Addendum 1, German review packet, verbatim captures including `sources/threads/`). See its README.
  - `pilot/connolly-2021/`: Connolly et al. 2021. Stage 1 (Exhibit 3) at the top; Stage 2 (inventory, Exhibit 5, captures) in `communications/`.
  - `pilot/register/`: register (PC-9) and reply-claim data for all pilot papers.
- `src/fable-vs-opus/`: scorer-model equivalence harness (v2 is the reference implementation).
- `scripts/`: repo housekeeping (`git-stash-stale-locks.sh`), analysis helpers (`register_count.py`), and the payload tools `extract_fulltext.py` (PDF to transcript), `check_quotes.py` (find a quotation's page in a transcript), `run_scorer.py` (put instrument, paper and wrapper together, send them to a scorer model through Anthropic's, OpenAI's or xAI's API, keep the record) and `audit_scores.py` (check a scorer's reply against the transcript).
- `runs/`: one folder per scorer run, written by `scripts/run_scorer.py`. Records only; like the exhibits, never part of a scorer prompt.
