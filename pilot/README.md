# pilot/

The pilot's records: the scored exhibits, the comparisons of scorer runs with them, and the Stage 2 pilot.

**Nothing here goes into a scorer prompt.** Every file holds pilot scores or readings of the pilot papers.

**These are records.** An exhibit or a comparison is not rewritten. What was wrong in one is corrected inside it by a dated note or an erratum that says what stood there before. The run comparisons cite each exhibit by its sha256, so a change to an exhibit, even to mend a path, breaks that match.

## Stage 1: the exhibits

| Exhibit | Paper | Current edition | Earlier editions |
|---|---|---|---|
| 1 | LS11 | `pilot-exhibit-1_LS11_tier-basis.md` | `history/pilot-exhibit-1_LS11.md`, as issued on 2026-08-23; `history/pilot-exhibit-1_LS11_v0.2.md`, with the erratum of 2026-08-28 |
| 2 | FR11 | `pilot-exhibit-2_FR11_tier-basis.md` | `history/pilot-exhibit-2_FR11.md`, as issued on 2026-08-23 |
| 3 | CN21 | `connolly-2021/scoring-exhibit-3_Connolly-etal-2021_v0.2.md` | none |

Exhibits 1 and 2 are one run each by Claude in claude.ai, on 2026-08-23. The tier-basis editions of 2026-11-21 carry those scores forward and add a ledger that gives the basis of every tier: the page, a supporting phrase, and why that evidence yields the tier. Exhibit 1's has the erratum of 2026-08-28 folded in. Exhibit 2's has an erratum of its own, of 2026-11-27. These two editions are the ones every run comparison uses.

Exhibit 3 is a demonstration on a paper from outside the sampling frame, scored on 2026-09-17.

## Stage 1: the run comparisons

Eight documents. Each sets one scorer's run of one paper, or its two runs, against the exhibit and against the runs compared before it, claim by claim and item by item. Each is a working comparison: it is not an exhibit and not an equivalence test.

They are named `run-comparison_<paper>_<scorer>_<date>_vs_exhibit-<n>.md`. The date is the UTC date of the run's stamp. The two of 2026-11-28 name no scorer: they are the Claude runs.

| Scorer | FR11, against Exhibit 2 | LS11, against Exhibit 1 |
|---|---|---|
| Claude (`claude-fable-5-2`) | `run-comparison_FR11_2026-11-28_vs_exhibit-2.md` | `run-comparison_LS11_2026-11-28_vs_exhibit-1.md` |
| astra (`gpt-6.2-astra`) | `run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md` | `run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md` |
| grok (`grok-4.7`), two runs a paper | `run-comparison_FR11_grok-4.7_2026-11-29_vs_exhibit-2.md` | `run-comparison_LS11_grok-4.7_2026-11-29_vs_exhibit-1.md` |
| Gemini (`gemini-4-neon`) | `run-comparison_FR11_gemini-4-neon_2026-11-30_vs_exhibit-2.md` | `run-comparison_LS11_gemini-4-neon_2026-11-30_vs_exhibit-1.md` |

The comparisons name the runs by letter.

| Label | Run |
|---|---|
| C | The Claude run. |
| G | The astra run. |
| X | The grok run without the PDF. |
| XF | The grok run with the file (`--xai-files`). |
| N | The complete Gemini run of the paper. |
| N0 | The Gemini run of LS11 that was cut off at the cap. |

The run folders are under `runs/`, and `runs/README.md` has the table of them. `HANDOFF.md`, section 3, sets the six sources' values side by side and says what separates them. Each difference between sources is traced to an open rule, and the candidates that came of them are r36 to r51 in the amendment register (`sources/paper-behavior-codebook_amendment-register.md`, Part E).

A new comparison follows the pattern that `HANDOFF.md` gives in section 5B.

## Stage 2 and the rest

| Folder | What it holds |
|---|---|
| `communications/` | The Stage 2 pilot for LS11 and FR11: the inventory of the authors' public communications, Exhibit 4 and its Addendum 1, the review packet for German sources, and verbatim captures of every page read. See its README. |
| `connolly-2021/` | CN21: Exhibit 3 and the paper's reference list at the top, and in `communications/` the Stage 2 inventory, Exhibit 5 and the captures. See its READMEs. |
| `register/` | Data for the register item (PC-9) and the reply claims, for all three pilot papers. See its README. |
| `social-media-scoping/` | A scoping pass of 2026-09-26 over the pilot authors' accounts on X, for decision D2 of the protocol. Scoping, not data: nothing in it is scored. |

The captures under `communications/sources/` and `connolly-2021/communications/sources/` are verbatim text of pages as they were read. They are not edited.
