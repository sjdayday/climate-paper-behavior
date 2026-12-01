# Handoff: reorganizing the repository

Written 2026-11-29, at commit `dd10ed5`, for the conversation that will reorganize this repo so that a new collaborator can come up to speed and can see how the project has evolved.

Read `CLAUDE.md` and `HANDOFF.md` first. This note adds what those two leave out for that task. Where it and a file disagree, the file is right.

It is a file of its own because two other conversations were working in the repo when it was written: one adding a path for Google's models, one comparing the grok runs. Both will edit `HANDOFF.md` when they finish.

## 1. Before anything is moved

- **Wait for the other two conversations.** They hold file paths in their context, and their work may sit uncommitted in the working tree. Move or rename nothing until study collaborators say they are done.
- **Propose first.** Start with an inventory and a proposed layout. Move nothing until study collaborators have approved a plan.
- **Do not rewrite history.** No rebase, squash or filter. Documents cite commit ids (`HANDOFF.md`, the strip NOTES, the design rationale). Each run folder records the sha256 of the scripts that made it, and those versions are found through the commits. `origin/main` is public.
- **Move and rewrite in separate commits.** Use `git mv`, with no change of content in the same commit, so that `git log --follow` still traces each file. Much of the record of how the project evolved is the commit history, and its messages are detailed.
- **Keep a table of old and new paths** in the repo. Run records and commit messages will go on citing the old ones.

## 2. Working beside other conversations

`CLAUDE.md`'s conventions were written for one session at a time. When several share this working tree:

- Commit with the paths named: `git commit -- PATHS`. A plain `git commit` takes whatever is staged, another conversation's files included.
- Do not run `scripts/git-stash-stale-locks.sh --now`. It would move a lock that another conversation's git command is holding. The form without a flag is safe.
- Read a shared file from the repo immediately before changing it, and change only the part that needs changing. A whole file written from an earlier copy undoes what another conversation wrote in between.

## 3. What a reorganization can break

### The scorer payload

Six files are what scorers have been sent. The nine runs on record were made from them, and a new run is comparable with those only while the files stay as they are.

| File | sha256 begins |
|---|---|
| `sources/paper-behavior-codebook_v0.2_operational-strip.md` | `f68fe947` |
| `sources/scorer-task-wrapper_v1.txt` | `dc2ab448` |
| `sources/fulltext/fr11_fulltext.txt` | `27b04df2` |
| `sources/fulltext/ls11_fulltext.txt` | `5479128a` |
| `sources/fulltext/fr11_article.pdf` | `1ec6c446` |
| `sources/loehlescafetta1206.5845v1.pdf` | `2b7b17d5` |

- They cannot change by a byte. Moving them changes nothing a scorer sees.
- Each transcript's header names its PDF by file name and gives the PDF's sha256. The header is part of the prompt, so it cannot be brought into line with a renamed file.
- The runner looks a PDF up by the name in that header, beside the transcript or in the folder above it, and nowhere else unless told with `--pdf`. LS11's PDF is found by the second rule. So the two PDFs keep their names, and each stays beside its transcript or one folder above, unless the runner's rule is changed with them.
- The name a scorer is given for the PDF, at OpenAI and at xAI, is the one in the header. It does not come from the file on disk.
- `sources/Foster_2011_Environ._Res._Lett._6_044022.pdf` is not `sources/fulltext/fr11_article.pdf`. The first is the publisher's download. The second was made from it and is the one given to scorers; `sources/fulltext/README.md` says how. Whether the download itself needs to stay in the repo is a question for study collaborators.

### Paths built into the tools

- `scripts/run_scorer.py` takes the repo to be the folder above its own. Its defaults are the strip and the wrapper under `sources/`, and `runs/` for output.
- `tests/run_scorer/` takes the repo to be two folders above its own. `cases.py` names the two transcripts and the FR11 PDF by path, and `expected/` records those paths and every payload hash. After a move, run `run_tests.py --update` and read the diff: paths should change, and no hash should.
- The commands in `sources/fulltext/README.md`, and a comment in `scripts/transcribe_local.sh`, cite paths.
- The harness under `src/fable-vs-opus/`: a search finds no reference in its scripts to anything outside its own folders.
- The three scripts are the most widely cited files in the repo. `extract_fulltext.py` is named in 12 other files, `run_scorer.py` and `audit_scores.py` in 10 each.

### Records

These are records of what was done on a date. A reorganization should not rewrite them.

- **The run folders.** Nothing a run wrote is edited. Each `run.json` holds the repo path and the sha256 of every part sent. After a move, those paths say where the files were.
- **The exhibits and the run comparisons** in `pilot/`. The comparisons cite each exhibit by sha256. Changing an exhibit, even to fix a path inside it, breaks that match.
- **The harness folders**, which are the record of the August probe.
- **The verbatim captures** under `pilot/communications/` and `pilot/connolly-2021/communications/`.
- **The codebook v0.1**, kept because v0.2 is written as changes to it.

Elsewhere the practice has been to correct by a dated note beside what is corrected, not by rewriting. The strip NOTES and the second candidate file have examples.

### Cross-references

- 51 tracked text files cite a path under `sources/`, `pilot/`, `runs/`, `scripts/` or `src/`, not counting the tests' expected output.
- The claude.ai Project holds 14 copies named after their files (`HANDOFF.md`, section 8).
- One file name no longer describes its contents and is cited under that name: `…candidate-amendments_r36-r43.md` holds r36 to r44.

### Blinding

What is written to explain the project to a person will state the hypothesis. It must never be on the payload side. `CLAUDE.md` lists what stays out of a scorer prompt. A layout that puts what a scorer is sent in one place, with nothing else there, would make the rule visible.

## 4. What the two entry files leave out

- **Scope.** `HANDOFF.md` covers the scorer work. It says nothing about Stage 2 (the communications protocol and its pilot), the Connolly exhibit, the lexicons or the register work, and mentions the August harness only as an open item.
- **Reader.** Both are written for a Claude session. There is no README at the root. Ten folders have one of their own.
- **History.** Neither says how the project got here. The sources for that are the codebook's changelog, the two candidate files, the strip NOTES (provenance, status, corrections and record notes), the dates and errata in the exhibits, the run comparisons, and `git log`: 37 commits from 2026-08-28. Take the history from those, not from a conversation.
- **The repo map in `CLAUDE.md`** is incomplete. It names neither `pilot/social-media-scoping/` nor `sources/scorer-validity-explainer_draft1.md`, nor the scripts `cite_verify.py`, `cite_verify_hyland.py` and `transcribe_local.sh`. It does not say how the three files for Exhibit 1 and the two for Exhibit 2 relate; the comparisons cite the `_tier-basis` ones. It does not say what each PDF in `sources/` is. It was left as it is when this note was written, so as not to edit a file another conversation might be editing.

## 5. Observations, not decisions

- The strip NOTES file now carries six kinds of content: the payload's definition, how to run a scorer, provider settings, a status log, the findings about the harnesses, and three candidate amendments. It is the first file to consider splitting.
- The candidates awaiting sign-off are in five places (`HANDOFF.md`, section 4). The NOTES say to consolidate them into one register at freeze.
- A newcomer has no glossary. The codes (LS11, FR11, CAL, PRAC, E1, the P items, the L and T scales, the r-numbers) and the working terms (strip, wrapper, exhibit, arm, run) are defined across the codebook, the strip and the NOTES.
- This note has no copy in the claude.ai Project. Adding one would have changed the Project under the two conversations then running.
