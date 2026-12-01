# src/

`fable-vs-opus/` is the record of the scorer-equivalence work of August 2026. **Nothing here is in use, and nothing here is changed.** The tools for scorer runs are in `scripts/`, and the paper texts to use are in `sources/fulltext/`.

The folders hold scored answers for the pilot papers and codebooks that state the hypothesis, so nothing here goes into a scorer prompt.

| Folder | What it is |
|---|---|
| `fable-vs-opus/equivalence-harness/` | **v1, the August probe** (2026-08-27). It asked whether a cheaper model could take the scorer's place: Opus 5 through the API, three runs a paper, with codebook v0.1 as the instrument and the exhibits' claims given as a fixed list, compared with the scores of Pilot Exhibits 1 and 2. It was run. `results.md` and `per_item.csv` have the outcome, `scores/` the six runs' scores and `runs/` the raw responses. |
| `fable-vs-opus/equivalence-harness-v2/` | **v2, the crossed re-test** (2026-08-28) of codebook §13.1, in which both models go through the API on one payload. It has been run in mock mode only. No live run is on record. |
| `fable-vs-opus/` itself | `README.md` and `compare.py`, which are byte for byte v1's; `run_equivalence.py`, a variant of v1's runner; and `equivalence-harness.zip`, an archive of the v1 folder without its results. |

## What to know before reading the harness

- **The standalone runs since 2026-11-28 do not use it.** They are made with `scripts/run_scorer.py`, and the scorer finds the claims itself. The harness gave the scorer a fixed list of claims.
- **The harness's FR11 text is not the published article.** Outside the abstract and the conclusions it is a reconstruction: 28% of its sentences occur in the article. Its LS11 text is faithful and lacks the reference list. `sources/fulltext/README.md` has the details. Use the transcripts in `sources/fulltext/` for anything new.
- **The codebooks in these folders are the harness's own copies,** kept as its inputs: v0.1 in both folders, and in v2 also v0.2 as it stood before r31 was added. The codebook of record is v0.3, in `sources/`.
- **Three findings about the harnesses** are in the strip NOTES (`sources/paper-behavior-codebook_v0.2_operational-strip.NOTES.md`, "Findings: the equivalence harnesses"): v2's instrument is incomplete, the FR11 text is as said above, and v2's settings would not be the ones it asks for.
- **Whether the crossed re-test is rebuilt on the present payload is not decided** (`HANDOFF.md`, section 6, item 8). If it is, these folders can go to `history/`. Until then they stay here, because sixteen files cite them at this path.

`HISTORY.md` says what the August probe found and what followed from it.
