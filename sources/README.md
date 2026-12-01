# sources/

The study's documents in their current versions, and the papers. Superseded versions are in `history/`.

## What a scorer is sent (the payload)

A scorer is sent three parts in one message and nothing else. `scripts/run_scorer.py` puts them together.

| Part | File | sha256 begins |
|---|---|---|
| The instrument | `paper-behavior-codebook_v0.2_operational-strip.md` | `f68fe947` |
| The task wrapper | `scorer-task-wrapper_v1.txt` | `dc2ab448` |
| The paper, LS11 | `fulltext/ls11_fulltext.txt` | `5479128a` |
| | `loehlescafetta1206.5845v1.pdf` | `2b7b17d5` |
| The paper, FR11 | `fulltext/fr11_fulltext.txt` | `27b04df2` |
| | `fulltext/fr11_article.pdf` | `1ec6c446` |

**These six files cannot change by a byte.** Every run on record was made from them, and each `run.json` records their sha256. A new run is comparable with those only while the files stay as they are.

They are not renamed or moved either. A transcript's header names its PDF, and the header is part of the prompt. The runner looks for the PDF beside the transcript or one folder above it. Its defaults, the tests' expectations and every run record name these paths.

A change to the instrument's text is made as a new file with a new number, and the present file then goes to `history/` (codebook v0.3, "Names and numbers").

**Nothing else in this folder goes into a scorer prompt.** Part II of the codebook, the register, the NOTES, the design rationale and the explainers state the hypothesis or hold pilot scores. The manual and the log describe the pilot runs.

## The files

### Stage 1: the codebook and what goes with it

| File | What it is |
|---|---|
| `paper-behavior-codebook_v0.2_operational-strip.md` | **Payload.** The instrument: the Scope paragraph, §3 to §8 and the stubs C.1 to C.3. It is Part I of codebook v0.3, known as the strip. Self-contained, and it states no hypothesis. Its name and its heading say v0.2 because both are part of every prompt on record. |
| `paper-behavior-codebook_v0.3.md` | Part II of the codebook of record: §1, §2, §9 to §16 and the appendices. It states the hypothesis and names the sampling frame. Appendix D sets Part I beside codebooks v0.1 and v0.2. |
| `scorer-task-wrapper_v1.txt` | **Payload.** The task: which items to score and the form of the reply. The whole file is sent, so it holds nothing but what the scorer reads. |
| `paper-behavior-codebook_amendment-register.md` | Every amendment, r1 to r51: enacted, pending and candidate, each with a note of the later entries that bear on it. The place of record for candidates. A new candidate is entered here. |
| `paper-behavior-codebook_v0.2_operational-strip.NOTES.md` | Notes on the strip: its provenance, why it is blind, what it leaves out and why, the findings on the equivalence harnesses, and candidates r32, r34 and r35 as first recorded. It names the hypothesis. |
| `design-rationale_feature-families.md` | Amendment r31: how the five feature families were derived, the precedents in the literature, and the lexicon protocol (candidate r33). It says which way the hypothesis points. |

### Running scorers

| File | What it is |
|---|---|
| `running-a-scorer.md` | The operator's manual: what a scorer prompt contains, the commands, the four providers, what the audit does, and the settings. A provider's documentation pages and the date they were read are recorded here, under "Settings". |
| `scorer-runs-log.md` | The dated log of what was built, tested and run. A new entry goes at the end. |
| `fulltext/` | **Payload:** the two transcripts and FR11's PDF. Its README says how a transcript is made from a PDF and where the transcripts fall short. The README itself is not sent. |

### Stage 2

| File | What it is |
|---|---|
| `communication-behavior-protocol_v0.2.md` | The Stage 2 protocol: how authors' public communications about their papers are retrieved and scored. Stage 2 runs only after Stage 1 is scored and frozen. |
| `lexicons/` | The marker lexicons for certainty levels in languages other than English (a German starter list), and the lexicon for the register item, PC-9. See its README. |

### Explainers

| File | What it is |
|---|---|
| `study-design-explainer_draft1.md` | The reasoning behind the design, for a reader new to the project. It describes the design as it stood at codebook v0.1. |
| `scorer-validity-explainer_draft1.md` | What research on AI models coding text implies for the design (2026-11-13). The reasoning behind candidates r19 to r30. |

### The papers (PDF)

| File | What it is |
|---|---|
| `loehlescafetta1206.5845v1.pdf` | **Payload.** LS11: Loehle and Scafetta (2011), the arXiv preprint, 47 pages. Given to scorers as it is. |
| `Foster_2011_Environ._Res._Lett._6_044022.pdf` | FR11: Foster and Rahmstorf (2011) as downloaded from the publisher, 9 pages. **Not given to scorers.** Its first page is a cover sheet that names the downloader's IP address. `fulltext/fr11_article.pdf` is this file without that page. |
| `connolly-et-al-2021.pdf` | CN21: Connolly et al. (2021), the demonstration paper of Exhibit 3. Its first page is a cover sheet of the same kind, and it also names an IP address. |
| `s41467019099594.pdf` | Petersen, Vincent and Westerling (2019), *Nature Communications* 10:3502: the source of the two author lists that make the sampling frame (codebook §2.2). |
| `Learningfrommistakesinclimateresearchs0070401515975.pdf` | Benestad et al., "Learning from mistakes in climate research", *Theoretical and Applied Climatology* 126:699–703. Its catalogue of errors is the one mapped in the codebook's Appendix B. |
| `benestadetalnccSM2014.pdf` | Supporting material by the same authors, headed "Learning through replication in climate research", 81 pages. |

Do not copy either IP address anywhere. Quote a paper in 25 words or fewer, with the page.
