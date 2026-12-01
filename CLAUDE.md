# Notes for Claude sessions in this repo

Start with `HANDOFF.md`: where the work stands, what is waiting on study collaborators, and what comes next. `README.md` says what the study is and what is where. Where a summary, a memory or an earlier conversation disagrees with a file in this repo, the file is right.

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
- The folders under `probes/` are records of the same kind. They too are committed only on study collaborators' word.

**What never goes into a scorer prompt:** the NOTES files, the operator's manual and the log of runs that were split from them (`sources/running-a-scorer.md`, `sources/scorer-runs-log.md`), the design rationale, the amendment register, codebook v0.3 (its Part II; Part I is the strip), the explainers, the exhibits and run comparisons in `pilot/`, anything under `runs/`, `probes/`, `tests/`, `src/` or `history/`, this file, `HANDOFF.md`, `HISTORY.md`, `README.md`, `GLOSSARY.md` and the folders' READMEs. A scorer gets the strip, the transcript (with the PDF where the provider takes one) and the task wrapper, and nothing else.

**The equivalence harness** under `src/fable-vs-opus/` is left as it is. It is the record of the August probe.

**Papers.** Quote a paper in 25 words or fewer, with the page, as the instrument asks of a scorer. Do not copy longer passages. Two PDFs have a publisher's cover sheet that carries an IP address: the FR11 download (`sources/Foster_2011_Environ._Res._Lett._6_044022.pdf`) and the Connolly paper (`sources/connolly-et-al-2021.pdf`). Do not copy either address anywhere.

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

## Where things are

`README.md` has the map of the repository: what the study is, what is where, and what a scorer is sent. `sources/`, `pilot/`, `runs/`, `src/` and `history/` each have a README of their own. `GLOSSARY.md` has the codes and the working terms, and `HISTORY.md` says how the project got here. Until 2026-11-30 the map was in this file.

Three things from the map that a session needs most often:

- **The payload** is six files under `sources/`, listed with their sha256 in `sources/README.md`. They are never edited, renamed or moved.
- **Paper texts.** Use the transcripts in `sources/fulltext/`, not the harness's own `*_fulltext.txt` under `src/fable-vs-opus/`. Those are kept only as the August probe's inputs, and the FR11 one is not the published text.
- **Superseded files** are in `history/`, under the names they always had. Records written before 2026-11-30 cite them at their old paths, and `history/README.md` has the table of old and new.
