# Reorganizing the repository: a proposal

Written 2026-11-30, at commit `bc589d6` with that day's uncommitted work on top, in answer to `HANDOFF-reorganization.md`. **Nothing has been moved or renamed, and nothing is committed.** Where this note and a file disagree, the file is right.

> **Accepted, 2026-11-30.** Study collaborators accepted every recommendation of section 8 and adopted a rule for naming the scorer's file (codebook v0.3, "Names and numbers"). Point 8 had no recommendation, and nothing was asked for on it. The work was carried out the same day in the order of section 6, with the NOTES step before the signposts. Apart from this paragraph the note is as it was written. `HANDOFF.md`, section 9, says what was done.

Sections 1 to 3 say what is in the repo and what makes it hard to read. Section 4 is the layout proposed. Sections 5 and 6 are the checks and the order of work. Section 7 answers whether any pilot run should be made again. Section 8 lists the decisions, each with a recommendation.

## 1. In short

A new collaborator meets five difficulties. Three were dealt with on 2026-11-30 without moving anything. The rest wait on a decision.

| Difficulty | What was done, or is proposed |
|---|---|
| The candidate amendments were in five places, and a later one often changes what an earlier one says. | **Done.** `sources/paper-behavior-codebook_amendment-register.md` holds r1 to r51, carried word for word, with an index, a table by codebook section, and a note under each entry naming the later entries that bear on it. |
| The codebook was two files, one written as changes to the other, with a third (the strip) built from both. | **Drafted, awaiting sign-off.** `sources/paper-behavior-codebook_v0.3.md` is one codebook in two parts. Part I is the strip, byte for byte, now the text of §3 to §8. Part II is everything else. No rule is changed. |
| Nothing says how the project got here. | **Drafted.** `HISTORY.md`. |
| Current files and superseded ones sit side by side, unmarked. | **Proposed.** A `history/` folder for ten superseded files, with a table of old and new paths (section 4). |
| There is no way in for a person: no README, no glossary, no index of runs outside `HANDOFF.md`. | **Proposed.** Seven short signpost files (section 4). |

Standing references to a collaborator by name now read "study collaborators" in the living documents. Dated statements of what was said or done, and all records, are as they were. Section 8, point 9, lists where.

What a scorer is sent has not changed by a byte (section 7).

## 2. What is in the repo now

"Living" means the file is kept up to date. "Record" means it says what was done on a date and is not rewritten. "Superseded" means a later file has taken its place.

**At the root**

| File | What it is | Kind |
|---|---|---|
| `CLAUDE.md` | Working conventions for Claude sessions, and a repo map | living |
| `HANDOFF.md` | The state of the scorer work and the open decisions | living |
| `HISTORY.md` | How the project got here (new) | living |
| `HANDOFF-reorganization.md`, this file | The brief for this reorganization and the answer to it | done with, once section 8 is decided |

There is no README.

**`sources/`: the study's documents, and the scorer payload among them**

| Files | What they are | Kind |
|---|---|---|
| `paper-behavior-codebook_v0.2_operational-strip.md` | The instrument a scorer is sent: Scope, §3 to §8, stubs C.1 to C.3. Part I of v0.3. | **payload** |
| `scorer-task-wrapper_v1.txt` | The task and the form of the reply | **payload** |
| `fulltext/ls11_fulltext.txt`, `fulltext/fr11_fulltext.txt`, `fulltext/fr11_article.pdf`, `loehlescafetta1206.5845v1.pdf` | The two pilot papers as transcripts, with the PDF each was made from | **payload** |
| `fulltext/README.md` | How the paper inputs are made, and where they fall short | living |
| `paper-behavior-codebook_v0.3.md` | Stage 1 codebook, consolidated (new; awaiting sign-off) | living |
| `paper-behavior-codebook_v0.2.md`, `paper-behavior-codebook_v0.1.md` | The codebook of record until v0.3 is signed off | superseded then |
| `paper-behavior-codebook_amendment-register.md` | Every amendment, r1 to r51 (new) | living |
| `paper-behavior-codebook_candidate-amendments_r19-r30.md`, `…_r36-r43.md` | The two candidate files the register was built from | superseded 2026-11-30 |
| `paper-behavior-codebook_v0.2_operational-strip.NOTES.md` | Six things in one file: what the payload is, how to run a scorer, provider settings, a dated status log, findings about the August harnesses, and three candidates | living |
| `design-rationale_feature-families.md` | Why these five feature families (r31); the lexicon question (r33) | living |
| `communication-behavior-protocol_v0.2.md`, `lexicons/` | Stage 2 protocol and its word lists | living |
| `communication-behavior-protocol_v0.1.md` | The protocol's first version. v0.2 is complete without it. | superseded |
| `study-design-explainer_draft1.md`, `scorer-validity-explainer_draft1.md` | Two explainers for readers: the design as of v0.1, and the scorer's trustworthiness as of 2026-11-13 | drafts |
| Five other PDFs | See below | reference |

The PDFs in `sources/`:

| File | What it is |
|---|---|
| `loehlescafetta1206.5845v1.pdf` | LS11, the arXiv preprint, 47 pages. Payload. |
| `Foster_2011_Environ._Res._Lett._6_044022.pdf` | FR11, the publisher's download, 9 pages. `fulltext/fr11_article.pdf` is this file without its cover sheet. |
| `connolly-et-al-2021.pdf` | Connolly et al. (2021), the paper of Exhibit 3, 69 pages with its cover sheet |
| `Learningfrommistakesinclimateresearchs0070401515975.pdf` | Benestad et al. (2016), the error taxonomy that Appendix B maps |
| `benestadetalnccSM2014.pdf` | Its supporting material, 81 pages |
| `s41467019099594.pdf` | Petersen, Vincent and Westerling (2019), the source of the sampling frame (§2.2) |

**`pilot/`: records of the pilot**

| Files | What they are |
|---|---|
| `pilot-exhibit-1_LS11_tier-basis.md`, `pilot-exhibit-2_FR11_tier-basis.md` | Pilot Exhibits 1 and 2 in the edition every comparison uses and cites by sha256 |
| `pilot-exhibit-1_LS11.md`, `pilot-exhibit-1_LS11_v0.2.md`, `pilot-exhibit-2_FR11.md` | Earlier editions: Exhibit 1 as issued; Exhibit 1 with its erratum of 2026-08-28 (the name says v0.2, and the scoring is under v0.1); Exhibit 2 as issued |
| Eight `run-comparison_*` files | Each sets a scorer's run against an exhibit and the earlier runs |
| `connolly-2021/` | Exhibit 3 at the top; its Stage 2 pilot (Exhibit 5) in `communications/` |
| `communications/`, `register/`, `social-media-scoping/` | Stage 2 pilot for LS11 and FR11 (Exhibit 4, Addendum 1, a German review packet, captures); register data; a scoping pass on X |

**The rest**

| Folder | What it is | Kind |
|---|---|---|
| `runs/` | Thirteen folders, one a scorer run | records |
| `probes/` | Two folders from the probe of xAI's file route | records |
| `scripts/` | Ten tools: the runner, the audit, the transcript maker, the quotation checker, the probe, and five helpers | tools |
| `tests/` | Offline tests of the runner, the audit and the probe | tools |
| `src/fable-vs-opus/` | The August equivalence probe: harness v1 (run), harness v2 (never run live), a zip, and three loose files at the top (two identical to v1's, the third a variant of its runner) | record |

## 3. What makes it hard to read

1. **No way in for a person.** The two entry files are written for a Claude session that already knows the vocabulary.
2. **Current and superseded, side by side.** Codebook v0.1, v0.2 and the strip. Two protocol versions. Three files for Exhibit 1 and two for Exhibit 2. Two harnesses and a zip. Nothing in a file name or a folder says which one to read.
3. **`sources/` holds eight kinds of thing.** The six payload files sit among documents that must never reach a scorer, and only `CLAUDE.md` says which are which.
4. **Names that mislead.** The candidate file named `_r36-r43` held r36 to r51. `pilot-exhibit-1_LS11_v0.2.md` is not a scoring under v0.2. "The strip" is the instrument. `src/` holds no tool in use, and the tools are in `scripts/`.
5. **One question, several places.** Amendments were in five (now one). The codebook was in two and a build (v0.3 is drafted). The run table is only in `HANDOFF.md`.
6. **The NOTES file does six jobs** and is the most cited document after the runner.
7. **No glossary.** LS11, FR11, CAL, PRAC, E1, the P items, the L and T scales, the r-numbers, strip, wrapper, exhibit, arm, run, and the run labels C, G, X, XF, N and N0 are defined across four documents.

## 4. The layout proposed

Four rules shape it.

- **Move little.** Records cite paths and cannot be edited, so every move leaves old paths behind in them. A signpost costs nothing of that kind.
- **The payload stays where every run record says it is.** The six files do not move until the payload next changes. The new version's files can then be made in a folder of their own, with nothing else in it.
- **A superseded file goes to `history/` under its own name,** so that a citation by file name still finds it and `git log --follow` still traces it.
- **Whatever states the hypothesis says so at its head,** and whatever a scorer is sent is marked as payload wherever it is listed.

```
README.md                  new     what the study is, where it stands, what is where, what to read first
HISTORY.md                 new     how the project got here (drafted)
GLOSSARY.md                new     the codes and the working terms
HANDOFF.md                         the state of the work
CLAUDE.md                          conventions for Claude sessions; its repo map gives way to the README's
sources/                           the study's documents, current versions only
    README.md              new     one line a file; payload marked; what never goes into a scorer prompt
pilot/
    README.md              new     which edition of each exhibit is current; how comparisons are named; the run labels
runs/
    README.md              new     the table of runs, moved from HANDOFF.md section 2
src/
    README.md              new     "the August probe; nothing here is in use; the tools are in scripts/"
history/                   new
    README.md              new     what is here, what took its place and when; the table of old and new paths
    (the ten files below)
```

The moves, all into `history/`, names unchanged:

| From | Superseded by | Cited by path in |
|---|---|---|
| `sources/paper-behavior-codebook_v0.1.md` | v0.3 (once signed off) | 2 living files |
| `sources/paper-behavior-codebook_v0.2.md` | v0.3 (once signed off) | 5 living files |
| `sources/paper-behavior-codebook_candidate-amendments_r19-r30.md` | the register | 4 living files |
| `sources/paper-behavior-codebook_candidate-amendments_r36-r43.md` | the register | 3 living files; 7 records |
| `sources/communication-behavior-protocol_v0.1.md` | protocol v0.2 | none |
| `pilot/pilot-exhibit-1_LS11.md` | the tier-basis edition | none |
| `pilot/pilot-exhibit-1_LS11_v0.2.md` | the tier-basis edition | 1 record, by name |
| `pilot/pilot-exhibit-2_FR11.md` | the tier-basis edition | 1 living file; 2 records, by name |
| `HANDOFF-reorganization.md` | this work | 2 living files |
| `REORGANIZATION-PROPOSAL.md` | this work | 3 living files |

Nothing else moves. In particular:

- **The payload, `scripts/`, `tests/`, `runs/` and `probes/` stay.** The runner's defaults, the tests' expectations and all thirteen `run.json` files name those paths.
- **`src/fable-vs-opus/` stays, with a README above it.** Sixteen files cite it, nine of them records. Whether the crossed re-test is rebuilt on the present payload is still open (`HANDOFF.md`, section 6, item 8). If it is, the old harness becomes history and can move then.
- **The run comparisons stay in `pilot/`.** They cite each other by bare name.
- **The NOTES file keeps its name.** Its sections are cited by title in the comparisons, the tests' README and the stand-ins. Proposed: move the operator's manual ("What a scorer prompt contains" to "Keeping the context clean") into `sources/running-a-scorer.md` and the dated status paragraphs into `sources/scorer-runs-log.md`, and leave the NOTES as a short file that lists each old section title and where it now is. This is the one step that rewrites a heavily cited file, so it has a decision of its own (section 8, point 5).

## 5. What each step can break, and the check for it

| Risk | Why it does not arise, or the check |
|---|---|
| A payload file changes | None is touched. Check: the six sha256 values in `HANDOFF-reorganization.md`; `--dry-run` prompts that hash to `9aa7b534…` (FR11) and `a9266034…` (LS11). |
| The runner or a test loses a path | No path they use moves. Check: both test suites end `RESULT: all as expected` with no `--update`. |
| A transcript no longer finds its PDF | Neither moves. |
| A record's citation goes stale | Three records cite a moved exhibit by bare name, and seven comparisons cite the second candidate file by its path. Every name is unchanged, and `history/README.md` carries the table of old and new paths. |
| A comparison's sha256 of an exhibit no longer matches | The comparisons cite the tier-basis editions, which do not move. A move changes no byte in any case. |
| `git log --follow` loses a file | Moves are made with `git mv`, in a commit that changes no content. |
| A hypothesis-bearing file ends up beside the payload | No file is added to a payload folder. v0.3, the register, `HISTORY.md` and this note each say at their head that they are not for a scorer, and `CLAUDE.md` lists the first two. |
| The Project's copies fall behind | They follow commits. Section 6 lists them. |

## 6. The order of work

Each line is one commit, made only when study collaborators ask for it, with its paths named (`git commit -- PATHS`).

1. **Content: the work of 2026-11-30.** The register and the notes that point to it; v0.3; the names; `HISTORY.md`; this note; `HANDOFF.md`.
2. **Content: sign-offs.** v0.3's status line and changelog entry, if it is adopted.
3. **Moves only.** `git mv` of the approved files into `history/`. Then the checks of section 5.
4. **Content: signposts and references.** `history/README.md` with the path table, `README.md`, `GLOSSARY.md` and the four folder READMEs. The paths in the living documents that cite a moved file: `CLAUDE.md`, `HANDOFF.md`, the NOTES, `sources/fulltext/README.md`, protocol v0.2, `sources/lexicons/README.md`, the two explainers, the design rationale, and the heads of the register and of v0.3. Records are left as they are.
5. **Content: the NOTES**, if point 5 of section 8 is taken.
6. **The Project.** Replace `HANDOFF.md`, the NOTES and the design rationale. Add the register, v0.3 and `HISTORY.md`. The copies of the second candidate file and of codebook v0.2 can go once the register and v0.3 are there. The register is 164 KB, which is past what a session has been able to send in one read (`HANDOFF.md`, section 6, item 22), so it may have to be added by hand.

## 7. Should any pilot run be made again?

**No. Nothing done or proposed here changes what a scorer is sent.**

- The six payload files have the sha256 values they had: `f68fe947…` (strip), `dc2ab448…` (wrapper), `27b04df2…` and `5479128a…` (transcripts), `1ec6c446…` and `2b7b17d5…` (PDFs).
- All thirteen `run.json` files name those same hashes for the parts they sent.
- Dry-run prompts built from the working tree on 2026-11-30 hash to `9aa7b534…` for FR11 and `a9266034…` for LS11, the values every run on record gives.
- Both offline test suites pass with their expectations unchanged, and those expectations hold every payload hash.
- v0.3 changes no rule, and its Part I is the strip itself. The register, the names and the moves are all outside the payload.

**What would call for new runs.** Any change of a byte in Part I, the wrapper, a transcript or a PDF is a new payload, and runs made before and after it are not comparable (register, r32 and E §5). That includes the strip's own heading, which still reads "(v0.2, operational)". It is why v0.3 leaves the heading alone: relabelling it would cost a full set of runs and settle nothing. The heading can change with the first candidate that is enacted with new text, since that changes Part I and calls for new runs anyway. Appendix D.2 of v0.3 lists every place where Part I's wording is not the codebook's. Restoring the codebook's wording at any of them is a change of the same kind.

**What is worth running before the payload changes.** This does not follow from the consolidation, but the consolidation makes it timely. Every run on record is a single draw, and how far one scorer varies on one input has not been measured, so a difference between two runs cannot yet be put down to a rule, a scorer or chance. When the payload does change, the effect of a rule will only be readable against a measure of that variation under the present payload. The repeated runs already listed in `HANDOFF.md` (section 6, items 11 and 21) are that measure, and they are best made while the present payload is the one in use and the present models can still be called (r28).

## 8. Decisions

Each has a recommendation. A word against any of them is enough.

1. **Adopt v0.3 as the codebook of record?** Recommended: yes. Its Appendix D.5 lists eight points that go with it. Two matter most: that Part I becomes the text of §3 to §8 and is changed directly from now on, and that this does not by itself enact r32.
2. **Enact r32 with it?** r32 is the rule that a scorer is sent §3 to §8 and not the hypothesis. Every standalone run has followed it. Recommended: decide it with r34 and r35, which define the rest of the payload, and not as a side effect of v0.3.
3. **The register as the place of record for candidates?** It has been written as such, and the old places point to it. Recommended: yes.
4. **The ten moves of section 4?** Recommended: yes, once points 1 and 3 are settled. The alternative for the three earlier exhibit editions is to leave them in `pilot/` and let `pilot/README.md` say which is current.
5. **The NOTES: move two of its six jobs into files of their own, and leave an index?** Recommended: yes, as a step of its own after the moves. The lighter alternative is a list of contents at its head and nothing else.
6. **`src/fable-vs-opus/`: leave it, with a README above it?** Recommended: leave it until the crossed re-test is decided.
7. **The signposts: `README.md`, `GLOSSARY.md` and the folder READMEs?** Recommended: yes. None has been written, because the README describes the layout and the layout is not yet approved.
8. **Two PDFs carry a downloader's IP address on a cover sheet.** `CLAUDE.md` names the FR11 download. `sources/connolly-et-al-2021.pdf` has a cover sheet of the same kind, and its first page also names an IP address. Both files are in the public history (commits `a735a5c` and `c9356cf`), and removing them from the tree would not take them out of it. Whether they stay in the tree, and whether anything more is wanted, is for study collaborators. `HANDOFF-reorganization.md` asks that history not be rewritten.
9. **The names.** "Study collaborators" now stands where one collaborator was named, in standing references in `CLAUDE.md` (11), `HANDOFF.md` (5), `HANDOFF-reorganization.md` (3), the NOTES (1), the scorer-validity explainer (2), protocol v0.2 (1), the tests' README (1), a docstring in `tests/probe_xai_files/run_tests.py` (1), a comment in `scripts/transcribe_local.sh` (1), and in the register (4) and v0.3 (1) where they carry older text. Three things to confirm:
   - *One sentence needed more than a change of name.* `CLAUDE.md` said in whose name commits are made, with the name and address taken from commit `a735a5c`. It now says they are made in the name of the collaborator who asked for them, and gives that commit as the source "for the commits made so far".
   - *Left as they were, as historical:* dated statements ("Steve said on 2026-11-29 …", "on Steve's word", "Steve's plan, 2026-11-28"), all records (exhibits, comparisons, run folders, harness folders, captures), codebook v0.1 and protocol v0.1, the two superseded candidate files, a dated comment in `scripts/run_scorer.py` and one in `tests/run_scorer/standin_google.py`. The runner was not touched for a second reason: each run records its sha256.
   - *Not the same person:* "Steve L" in three files under `pilot/` is a commenter in a captured thread.

## Appendix. Terms for the glossary

Papers: LS11, FR11, CN21. Indices and statistics: C, E, P, A, S, F; CAL, CAL-FI, ENG, PRAC; O. Scales: L1 to L4, Conditional; T0 to T3, link. Items: E1, E1b, E2 to E4; P1a to P7; A1 to A4; S1 to S5. Stage 2: PC-1 to PC-9, D1 to D7, drift, fidelity error, register. Working terms: instrument, strip, Part I and Part II, wrapper, payload, transcript, archive page, exhibit, tier-basis edition, run, arm, probe, harness, stand-in, audit, flag, item to read, leak register. Amendments: r-number, enacted, pending, candidate, freeze. Run labels: C, G, X, XF, N, N0. Sampling: CCC and CCS lists, the frame, the robustness frame, confirmatory sample.
