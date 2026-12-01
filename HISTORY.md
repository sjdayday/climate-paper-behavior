# How the project got here

Written 2026-11-30 from the files in this repository and its commit log (49 commits from 2026-08-28). It is a guide to the record and not the record: where this note and a file disagree, the file is right. Dates are the ones the files give. Run folders and most commits are stamped in UTC, so work done on a Pacific evening carries the next day's date.

This note states the hypothesis, so it never goes into a scorer prompt.

## The study in brief

The study asks whether contrarian and mainstream climate-attribution papers differ, as groups, in behaviour that can be scored without judging who is right: how far a paper's claims outrun its own evidence, how it engages the position it opposes, and which methodological practices it reports. The hypothesis is that contrarian papers show features of writing for an educated lay audience and not for expert peers (codebook §1). Scoring is done by AI models against a written instrument. The design rests on every score being checkable against a quoted passage with a page number, and not on the scorer being neutral.

Stage 1 scores papers. Stage 2 scores how authors present their papers in public, and runs only after Stage 1 is scored and frozen. Two pilot papers, LS11 (Loehle and Scafetta 2011) and FR11 (Foster and Rahmstorf 2011), carry nearly all the work so far. Both are excluded from the confirmatory sample, because the instrument was tuned on them.

`sources/study-design-explainer_draft1.md` gives the reasoning for a reader new to the project. It describes the design as it stood at codebook v0.1.

## What happened, in order

**August 2026: the first codebook and the first pilot.**

- Codebook v0.1 was written and the two pilot papers were scored under it on 2026-08-23, by Claude in claude.ai, one run each. These are Pilot Exhibits 1 and 2. Four revisions were made while piloting (r1 to r4), and four more conventions were logged for later (r5 to r8).
- On 2026-08-27 a harness was built to ask whether a cheaper model could take the scorer's place: Opus 5 through the API, three runs a paper, with the exhibits' claims given as a fixed list (`src/fable-vs-opus/equivalence-harness/`). It missed the agreement floor set in advance (84% on LS11, against 90% required). The ordering of the two papers held, and the gap in agreement between them was inside the limit set.
- Reading that probe item by item turned up two errors in Exhibit 1, one harsh to the contrarian paper and one lenient to it. They are logged as an erratum of 2026-08-28.
- Codebook v0.2 followed on 2026-08-28. It wrote r5 and r6 into the rules, sharpened the level and tier rules and one practice item (r16b to r16e), took forecasts out of the main statistic (r16a), and set a crossed design for comparing two scorer models (r14, r15). A second harness was built for that design. It has been run in mock mode only.

**September 2026: a third paper, and Stage 2.**

- On 2026-09-17 a third paper was scored under v0.2 as a demonstration: Connolly et al. (2021), a 68-page review from outside the sampling frame (Scoring Exhibit 3). It raised r17 and r18.
- From 2026-09-18 to 2026-09-27 the second stage was piloted: an inventory of the pilot authors' public communications, Exhibit 4, a review packet for German sources, protocol v0.1 and then v0.2 (with the decisions of 2026-09-26), Exhibit 4's Addendum 1, Exhibit 5 for the Connolly paper, a lexicon and data for dismissive register, and transcripts of recordings. Stage 2 has not moved since.

**Mid-November 2026: can the scorer be trusted?**

- On 2026-11-13 the design was set against the research on AI models coding text. Twelve candidate amendments came of it (r19 to r30), with `sources/scorer-validity-explainer_draft1.md` giving the reasoning. Their core is that a scorer's errors may lean with a paper's stance, that the design names this and does not measure it, and that measuring it takes people coding a sample from scratch.
- On 2026-11-14 a design rationale was written into the codebook (r31). A day later it was moved out again, because the codebook was then the scorer's prompt, and the rationale says which way the hypothesis points. That move raised the question of what a scorer should be sent at all (r32). The lexicon protocol, r33, dates from the same days.
- On 2026-11-21 the two pilot exhibits were reissued with a ledger giving the basis of every tier (the tier-basis editions). These are the editions every later comparison uses.

**27 and 28 November 2026: the payload.**

- The scoring sections of the codebook, §3 to §8, were put into one self-contained file that states no hypothesis: the operational strip.
- The paper text used by the August harness for FR11 turned out not to be the published article: 28% of its sentences occur there. Transcripts are since made mechanically from the PDF, and the PDF goes to the scorer with them (r34). Nine phrases in Exhibit 2's ledger had come from the old text and were replaced (erratum of 2026-11-27).
- A task wrapper was fixed as a file (r35), and a runner and an audit were written: `scripts/run_scorer.py` and `scripts/audit_scores.py`. A scorer is sent the strip, the transcript with its PDF, and the wrapper, and nothing else.
- On 2026-11-28 the first standalone runs were made, with a Claude model. Unlike the August runs, the scorer finds the claims itself. Each run was set against its exhibit claim by claim, and eight candidates came of the differences (r36 to r43).

**28 to 30 November 2026: scorers from four developers.**

- The runner was given paths for OpenAI's, xAI's and Google's models. Thirteen run folders are on record: ten complete scoring runs, two that were cut off at a token cap, and one request that was refused. `runs/README.md` lists them.
- Eight comparison documents set the runs against the exhibits and each other. Eight more candidates came of them (r44 to r51).
- A probe of xAI's file route overturned a conclusion that had been written into two comparisons and the handoff. Each was corrected by a dated note that says what stood there before.
- Offline tests were written for the runner and the audit (`tests/`).

**30 November 2026: consolidation.** The amendments were brought into one register, codebooks v0.1 and v0.2 were put together as v0.3, which was signed off the same day with no rule changed, and a reorganization of the repository was proposed, accepted and carried out (`history/REORGANIZATION-PROPOSAL.md`). Ten superseded files went to `history/`. The operator's manual and the log of runs were taken out of the strip NOTES into files of their own. `README.md`, `GLOSSARY.md` and a README for each main folder were written.

## What changed in how the study works

1. **Behaviour, not correctness.** The design scores what a paper does and leaves aside whether it is right, so that a reader of either persuasion can check a score. This is the premise of v0.1 and has not changed.
2. **The scorer errs, and in both directions.** The August probe showed it on two items of one exhibit. The equivalence protocol (r14, r15) and later the calibration substudy (r19) follow from it.
3. **Whatever is in the prompt is read.** The hypothesis, the sampling frame and the worked examples were in the codebook, and the codebook was the prompt. Since 2026-11-28 a scorer is sent the scoring sections and none of the rest. This is r32, which is in use and not yet enacted.
4. **The paper has to be the paper.** After the FR11 finding, the scorer's text is a mechanical transcript whose every quotation a script can find on its page.
5. **From one scorer to several, and from a fixed claim list to the scorer's own.** The comparisons that followed show where careful readings of one text differ. Most of the difference is in the tiers, and each difference is written up as a question about the instrument's wording, with its options (r36 to r51).
6. **Correction by dated note.** A record is not rewritten. What was wrong is corrected beside it, with the date and what stood there before.

## Where it stands

- Nothing has been enacted since r31. Forty-one numbers are open: nine pending items from before r19 and thirty-two candidates. All are in `sources/paper-behavior-codebook_amendment-register.md`.
- No confirmatory paper has been sampled or scored. The codebook is frozen as v1.0 before that happens (§15).
- Not yet done: the crossed re-test of two scorer models, repeated runs of one scorer on one input, the pinning of the lexicon and of the benchmark corpus.
- `HANDOFF.md` has the state of the scorer work and the open decisions in detail.

## Versions at a glance

| What | Versions, oldest first | In use |
|---|---|---|
| Stage 1 codebook | v0.1 (August 2026); v0.2 (2026-08-28, with r31 on 2026-11-14); v0.3 (2026-11-30, a consolidation with no rule changed) | v0.3 |
| The instrument a scorer is sent | the operational strip, one version (sha256 `f68fe947…`) | that one, as Part I of codebook v0.3 |
| Task wrapper | v1 | v1 |
| Stage 2 protocol | v0.1 (2026-09-25); v0.2 (2026-09-26) | v0.2 |
| Pilot Exhibit 1, LS11 | as issued 2026-08-23; with the erratum of 2026-08-28 (the file named `_v0.2`); tier-basis edition of 2026-11-21 | tier-basis |
| Pilot Exhibit 2, FR11 | as issued 2026-08-23; tier-basis edition of 2026-11-21, with an erratum of 2026-11-27 | tier-basis |
| Equivalence harness | v1, the August probe, run; v2, the crossed re-test, not run | neither: standalone runs use `scripts/run_scorer.py` |

Superseded versions are in `history/`, each under the name it always had. `history/README.md` has the table of old and new paths.
