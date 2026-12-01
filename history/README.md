# history/

Superseded files. Each is kept under the name it always had and as it stood when it was moved, so that a citation by file name still finds it and `git log --follow` still traces it. Nothing here is in use, and nothing here is brought up to date.

**Nothing here goes into a scorer prompt.** The codebooks state the hypothesis, and the exhibits and the candidate files hold pilot scores.

All ten files were moved here on 2026-11-30 (Pacific time), in commit `de1c743`, which changed no content. That commit is stamped 2026-12-01, in UTC.

## What is here, and what took its place

| File | What it is | Its place was taken by | On |
|---|---|---|---|
| `paper-behavior-codebook_v0.1.md` | The first codebook, of August 2026. Pilot Exhibits 1 and 2 were first scored under it. | Codebook v0.3: `sources/paper-behavior-codebook_v0.3.md` (Part II) with `sources/paper-behavior-codebook_v0.2_operational-strip.md` (Part I) | 2026-11-30 |
| `paper-behavior-codebook_v0.2.md` | The codebook of 2026-08-28, written as changes to v0.1, with r31 added on 2026-11-14. It is not self-contained. | The same | 2026-11-30 |
| `paper-behavior-codebook_candidate-amendments_r19-r30.md` | The twelve candidates of 2026-11-13, on whether the scorer can be trusted. | The amendment register, Part C: `sources/paper-behavior-codebook_amendment-register.md` | 2026-11-30 |
| `paper-behavior-codebook_candidate-amendments_r36-r43.md` | The candidates raised by the scorer runs. It kept this name as it grew, and holds r36 to r51. | The amendment register, Part E | 2026-11-30 |
| `communication-behavior-protocol_v0.1.md` | The Stage 2 protocol as first written, 2026-09-25. | `sources/communication-behavior-protocol_v0.2.md` | 2026-09-26 |
| `pilot-exhibit-1_LS11.md` | Pilot Exhibit 1 as issued on 2026-08-23. | `pilot/pilot-exhibit-1_LS11_tier-basis.md` | 2026-11-21 |
| `pilot-exhibit-1_LS11_v0.2.md` | Pilot Exhibit 1 with the erratum of 2026-08-28. The tier-basis edition was derived from it. | The same | 2026-11-21 |
| `pilot-exhibit-2_FR11.md` | Pilot Exhibit 2 as issued on 2026-08-23. The tier-basis edition was derived from it. | `pilot/pilot-exhibit-2_FR11_tier-basis.md` | 2026-11-21 |
| `HANDOFF-reorganization.md` | The brief for reorganizing the repository, 2026-11-29. | The reorganization itself: `HANDOFF.md`, section 9 | 2026-11-30 |
| `REORGANIZATION-PROPOSAL.md` | The proposal that answered the brief, with a note at its head saying what was accepted. | The same | 2026-11-30 |

Three of the files were touched on 2026-11-30, before the move. Each of the two candidate files was given a note at its head that points to the register. In `HANDOFF-reorganization.md` three standing references to a collaborator by name were changed to "study collaborators". The proposal's note is in the table above. Otherwise the files are as they last stood in use.

## Old and new paths

Run records, exhibits, run comparisons and commit messages written before 2026-11-30 cite the old paths, and they are not rewritten.

| Old path | New path |
|---|---|
| `sources/paper-behavior-codebook_v0.1.md` | `history/paper-behavior-codebook_v0.1.md` |
| `sources/paper-behavior-codebook_v0.2.md` | `history/paper-behavior-codebook_v0.2.md` |
| `sources/paper-behavior-codebook_candidate-amendments_r19-r30.md` | `history/paper-behavior-codebook_candidate-amendments_r19-r30.md` |
| `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md` | `history/paper-behavior-codebook_candidate-amendments_r36-r43.md` |
| `sources/communication-behavior-protocol_v0.1.md` | `history/communication-behavior-protocol_v0.1.md` |
| `pilot/pilot-exhibit-1_LS11.md` | `history/pilot-exhibit-1_LS11.md` |
| `pilot/pilot-exhibit-1_LS11_v0.2.md` | `history/pilot-exhibit-1_LS11_v0.2.md` |
| `pilot/pilot-exhibit-2_FR11.md` | `history/pilot-exhibit-2_FR11.md` |
| `HANDOFF-reorganization.md` | `history/HANDOFF-reorganization.md` |
| `REORGANIZATION-PROPOSAL.md` | `history/REORGANIZATION-PROPOSAL.md` |

## Text that moved without its file

Four passages that older documents cite are no longer where the citation says. Each was moved on 2026-11-30.

| Cited as | Now in |
|---|---|
| The strip NOTES, "What a scorer prompt contains", and "Running a scorer" as far as "Keeping the context clean" | `sources/running-a-scorer.md`, word for word |
| The strip NOTES, the "Status, …" paragraphs | `sources/scorer-runs-log.md`, word for word |
| `HANDOFF.md`, section 2, the table of runs | `runs/README.md` |
| `CLAUDE.md`, the repo map | `README.md`, "What is where", and the READMEs of the folders |

The NOTES file has a table at its head that gives every title it has had and where the title is now.

## What is not here

- **The equivalence harnesses** of August 2026 are history too, and they stay under `src/fable-vs-opus/`, because sixteen files cite them there (`src/README.md`). They hold their own copies of the codebooks as the harness was given them: v0.1, which is byte for byte the file here, and v0.2 as it stood before r31 was added.
- **The scorer payload** does not move while it is in use. When the instrument's text next changes, the present strip comes here under its own name (codebook v0.3, "Names and numbers").
- **Earlier states of a living file** such as `HANDOFF.md` are in the commit history. `HISTORY.md` tells the story in order.
