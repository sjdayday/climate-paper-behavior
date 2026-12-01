# Notes — operational strip (v0.2)

Provenance and audit notes for `paper-behavior-codebook_v0.2_operational-strip.md`. **This companion file is not part of the scoring payload** — it names the hypothesis and the excluded sections, so it must never be pasted into a scorer prompt. Of the two files, only the strip goes into the payload.

*Note, 2026-11-30: what was moved out of this file.* Until 2026-11-30 this file also held the operator's manual and the dated status paragraphs. They were moved, word for word, into two files beside this one: `running-a-scorer.md` and `scorer-runs-log.md`. Neither is part of the scoring payload. Documents written before that date cite those passages as "the strip NOTES" with a title, and the records among them are not rewritten. The table gives every title this file has had and where it is now.

| Title | Now in |
|---|---|
| "What the strip is" | this file |
| "What a scorer prompt contains" | `running-a-scorer.md` |
| "Running a scorer": the commands, and what a run folder holds | `running-a-scorer.md` |
| "Providers"; "xAI runs are text-only by default"; "The xai exception (`--xai-files`)"; "Google runs"; "A reply in more than one request"; "What the audit does"; "Settings"; "Keeping the context clean" | `running-a-scorer.md` |
| "Status, 2026-11-28"; "Status, 2026-11-29"; "Status, 2026-11-29: the xai runs and the probe"; "Status, 2026-11-30: the first Google runs, and the further request" | `scorer-runs-log.md` |
| "Provenance"; "Why blind (pending r32)"; "Excluded from the strip, with reason"; "One unavoidable structural disclosure"; "Findings: the equivalence harnesses"; "Candidate amendments on record here (pending sign-off)"; "Keeping it in sync" | this file |

A citation of "Running a scorer" with no paragraph title may be to either of the two files. What the first OpenAI runs showed about the record of a run, for one, is in the entry of 2026-11-28 in the log.

*Note, 2026-11-30: files this file names.* `paper-behavior-codebook_v0.1.md`, `paper-behavior-codebook_v0.2.md` and the two candidate-amendments files went to `history/` on the same day, under those names. Every candidate is in `paper-behavior-codebook_amendment-register.md`.

## What the strip is

A self-contained, hypothesis-blind scoring instrument: the operational scoring sections (§3–§8) plus the Scope paragraph and the pinned-instrument stubs those sections require. It is the instrument part of a scorer prompt.

## Provenance

- §3, §4, and the §5–§8 amendments: from `paper-behavior-codebook_v0.2.md` (built at repo HEAD `9dc2fc1`).
- §5–§8 **base** item definitions (E2–E4, P1a–P7, A1–A4, S1–S5): from `paper-behavior-codebook_v0.1.md`, which v0.2 carries by reference ("as v0.1", "unchanged"). The strip resolves those references inline.
- Amendments folded in: r5 (§4.1 extraction conventions), r6 (§5 aligned-paper counter-position), r16a–e (§4.2 level rules / §4.3 T2 test-framing / §4.6 Forecast / §6 P3 "shown"). No new rule; no score changed. This is a repackaging.
- 2026-11-27: the opening line now names the PDF as part of the paper's inputs (candidate r34, below). §3–§8 are unchanged.
- 2026-11-28: the opening line no longer addresses the operator and no longer says "nothing else", because a task wrapper is now sent as well (candidate r35, below). It also allows for a run without the PDF. §3–§8 are unchanged.

## Why blind (pending r32)

The full codebook states the directional hypothesis (§1, §9 H1–H3), names the sampling frame (§2: Petersen CCC/CCS lists, NIPCC robustness frame, pilot pair), and carries the analysis plan, threats, and changelog (§10–§16) — all priming for a scorer that should judge each paper on its own evidence. Candidate amendment **r32** (recorded below, not enacted) proposes defining the payload as exactly these operational sections and scoring hypothesis-blind. This strip is that payload, produced ahead of the r32 decision. It does **not** supersede the codebook.

*Note, 2026-11-30.* Codebook v0.3 was signed off on this date, and the strip is its Part I: it is part of the codebook now, and the text of §3 to §8. r32 is still a candidate, to be decided with r34 and r35.

## Excluded from the strip, with reason

| Excluded | Reason |
|---|---|
| §1 hypothesis paragraph, §9 composites-and-hypotheses, §13–§16 | state or imply the expected direction (H1–H3) |
| §2 unit / sampling / matching | names the contrarian frame and the pilot corpus |
| Appendix A worked examples | contain fully scored answers for the pilot papers — answer-key leakage |
| Appendix B Benestad coverage map | frames the instrument around an error taxonomy |
| §10–§12 protocol / legibility / validity | describe how the *study* runs the scorer, not how to score one paper |

The §1 **first** paragraph (behavior-not-correctness, auditability) is non-directional and is kept, as the strip's "Scope" section.

## One unavoidable structural disclosure

§5 E1 requires the scorer to identify a paper's "prevailing counter-position," defined relative to the contemporaneous IPCC assessment (whether the paper opposes or aligns with it). E1 cannot be scored without this, so it stays in the strip. It reveals that the corpus contains both assessment-opposing and assessment-aligned papers; it states no expected direction and never labels either group. If a future design wants this removed too, E1 would need a stance-neutral re-operationalization — a candidate for the r32 discussion.

## Findings: the equivalence harnesses

Three findings about `src/fable-vs-opus/`. Nothing is changed in the harness folders, which are left as the record.

There are two harnesses, and the findings do not apply to them equally. **v1** (`equivalence-harness/`) is the August probe: Opus 5 through the API, three runs a paper, with codebook v0.1 as the instrument, compared with the Fable baseline taken from the pilot exhibits. **v2** (`equivalence-harness-v2/`) is the crossed re-test under codebook v0.2, in which both models go through the API on one payload. v2 has been run in mock mode only; no live v2 run is in the repo.

1. **v2's instrument is incomplete.** v2 feeds a single codebook file (default `paper-behavior-codebook_v0.2.md`; its README confirms "codebook v0.2 is the payload instrument"). But v0.2's §5–§8 are deltas that say "as v0.1" / "unchanged" without restating the E2–E4, P, A, and S definitions, which live only in v0.1 and are not in the payload. A scorer would have to reconstruct those definitions from the "unchanged" labels, and two models may do so differently, which is a confound for an equivalence test. The August probe is not affected: its instrument was v0.1, which is complete. The strip removes the problem by being self-contained; a non-blind payload needs v0.1 and v0.2 together, or a merged file.
2. **The FR11 paper text in both harnesses is not the published article.** The two folders hold the same file. Outside the abstract and conclusions it is a reconstruction: 28% of its sentences occur in the published article. The LS11 text is faithful but lacks the reference list. Details are in `sources/fulltext/README.md`. The August probe's Opus runs scored that reconstruction. What the other side of the comparison read is not established. The Fable baseline is Pilot Exhibit 2, scored on 2026-08-23 in claude.ai. It gives its source as the published article as fetched in that session, and its page anchors agree with the published pages, which the harness copy does not carry. Yet every paper quotation in it also occurs in the harness copy (one differs by an accent). So the repo shows neither that the two sides read the same FR11 body text nor that they did not. The fourteen FR11 claims are verbatim in the harness copy, so the comparison of levels does not depend on the answer. The comparison of FR11 tiers and of its E and P items (12 of 14 and 10 of 10 in agreement in `results.md`) does. LS11 is not in doubt in this way.
3. **v2's settings would not be the ones it asks for.** `equivalence-harness-v2/run_equivalence.py` asks for a fixed thinking budget, a form the API documentation says current models reject ([thinking](https://platform.claude.com/docs/en/build-with-claude/thinking), read 2026-11-28). On that rejection the script drops the thinking setting and carries on, reporting the change only on stderr. It also sets no effort level. If the API behaves as documented, a run with that script as it stands leaves each model at its own defaults, and the default effort differs between models ([effort](https://platform.claude.com/docs/en/build-with-claude/effort)). v1 is not affected: it asks by default for adaptive thinking at effort high, and its six raw responses are consistent with that (thinking ranges from 0 tokens in FR11 run 2 to 15,785 in LS11 run 3).

Any new run, the crossed re-test included, should use the transcripts in `sources/fulltext/`, a complete instrument, and settings that are sent explicitly and recorded.

*Correction, 2026-11-28.* As issued on 2026-11-27 this section was headed "the August harness payload". It attributed finding 1 to the August runs, and it said that the probe's agreement figures "stand as a comparison of two models on identical inputs". The first was wrong: finding 1 concerns v2, which has not been run. The second was an assumption that the repo does not establish (finding 2).

## Candidate amendments on record here (pending sign-off)

*Note, 2026-11-30.* Every amendment is now in one file, `paper-behavior-codebook_amendment-register.md`, which is the place of record for candidates from that date. r32, r34 and r35 are carried there word for word (Part D). The text below is kept as it stood and is not updated. The register that this section's last paragraph calls for is that file.

**r32 — payload scope (the instrument part).** Define the scoring payload by section instead of as the whole codebook file: the scorer receives the operational sections §3–§8 (this strip) and does not see the hypothesis (§1, §9), the sampling frame (§2) or §10–§16. Interacts with r22 (counterfactual stance tests), r23 (recognition probe), r28 (configuration record) and r30 (single-pass versus item-isolated scoring). Any change of payload means re-running the incumbent baseline under the new payload.

*Record note.* r32 was first described on 2026-11-15, when the design rationale was moved out of the codebook, and was reported then as entered in the codebook changelog (§16). That changelog entry was never written; the codebook file is unchanged since commit `fe29d32` and holds neither r32 nor a line recording the move, which is documented only in its §1.1. This file is r32's place of record.

**r34 — paper inputs (the paper part).** For every paper the scorer receives a transcript made mechanically from the paper's PDF, and that PDF. The transcript is the authority for quotations and page anchors; the PDF is a reference copy for figures, typeset equations, tables and symbols. One addition to codebook §3: graphical evidence is anchored by quoting the figure's caption and citing the figure's page. Full specification: `sources/fulltext/README.md`. Interacts with r32 and r35 (the three together define the payload), r28 and r29 (input modality is part of the configuration; text-only against text-plus-PDF is an arm), r30, and §13.1 (identical payloads across models).

*Record note, 2026-11-28.* The runner now has an option, `--xai-files`, that gives an xai scorer the PDF through a server-side search tool ("Running a scorer", above). It was added as an experiment at Steve's request. Neither r34 as worded nor the sentence in this file that a scorer prompt has no tools allows for it. If runs of that kind are ever to count, r34 has to say so, and what it says about the PDF as a reference copy has to be checked against what the tool gives the model.

**r35 — task wrapper (the task part).** The scorer's task and the form of its reply are fixed in a versioned file that is sent whole: `sources/scorer-task-wrapper_v1.txt`. A change to it is a change of payload, made as a new file with a new version number, the old one kept. Its sha256 is recorded with every run (r28). The wrapper may not state a hypothesis or add a scoring rule; a rule that turns out to be needed goes into the instrument. Interacts with r32 and r34, r28, and r30: v1 is a single pass over all its items, and item-isolated scoring would need wrappers of its own.

What v1 asks for: Index C with the scorer's own §4.1 extraction; E1 and E1b; P1a to P7. Outside this pass: E2 to E4 (mechanical; E4's corpus is not yet pinned), Index A (needs sources outside the paper) and Index S (computed by script).

Choices v1 makes where the instrument is silent. Each is a matter of form or scope, and each needs sign-off with r35:

1. Every sentence of the Abstract and the final section is accounted for: extracted as a claim, or listed as excluded with a reason (one of the five exclusions in §4.1, or "other").
2. Claims are numbered A1, A2, ... in the Abstract and C1, C2, ... in the final section.
3. A claim sentence longer than 25 words is quoted in part, with cuts marked and its governing marker kept in.
4. At most three supporting passages for a claim or an item.
5. §4.5 normative logging covers the Abstract and the final section only.
6. A forecast is reported with the tier §4.6 gives it (capped at T1 without a formal interval) and the O that follows from it. The v2 equivalence harness does the same. Pilot Exhibit 2 tabled the uncapped tier and gave the capped O separately.
7. For E1 the scorer states the counter-position it used, because the fixed rule for identifying it is not yet frozen. This is the one place the scorer must draw on something outside the paper.
8. P5 is scored for every paper. Whether it enters a composite is left to the analysis.
9. The scorer reports no paper-level statistic. `scripts/audit_scores.py` computes them.

First live reads of v1, 2026-11-28 (FR11 and LS11). The form held. Three defects of form are on record for a v2, and none of them changed a score:

1. *E1's reference point.* Ground rule 2 tells the scorer to state the outside reference point it used for E1, and the form does not say that `counter_position` is the place for it. Both scorers added a key of their own, `E1_reference_point`.
2. *Glossed markers.* One marker was written with a gloss, "the two hottest years (superlative)", and failed the audit's literal check. Either the form rules glosses out or the audit disregards a trailing parenthesis.
3. *Forecasts.* The form records the tier §4.6 gives a forecast and not the tier its basis would earn without the cap, which Pilot Exhibit 2 tabled. A second field would keep both.

Reads of v1 by a scorer from another developer, `gpt-6.2-astra`, in the runs stamped 2026-11-29 (FR11 and LS11). The form held again. Two more points of form are on record, and neither changed a score:

4. *A claim sentence that crosses a page break.* The form has room for one page. For one LS11 claim the scorer gave the page where the sentence begins, the words it quoted fall on both pages, and the audit raised a flag.
5. *What an absence term attests.* The form does not say whether the terms are words the scorer claims are missing from the paper or the words it searched with. On LS11, 11 of the first scorer's 59 terms occur in the transcript, and 24 of the second's 46. The second scorer's note says its terms are of the second kind: "search terms may locate relevant discussion without locating the qualifying test, interval, or adjustment." The audit lists every term that occurs, so its count of items to read does not mean the same thing for both scorers.

On defect 1, the second scorer put its reference point in `counter_position` in both runs and added no key.

A read of v1 by a third scorer, `grok-4.7` (FR11, text-only, stamped 2026-11-29), put one more point of form on record:

6. *A reply that is not valid JSON.* The form asks for one JSON object. This reply was complete and had one comma too many, before a closing brace. Steve decided on 2026-11-28 that the audit drops such a comma, reports it and counts it as a flag; it mends nothing else. What a confirmatory run does with a reply that needed mending, or with one that cannot be mended, is not settled: take it as it is, or run again. That goes with r35's sign-off and with the record r28 asks for.

Two things worked as intended. The scorers recorded the readings they had to choose (14 notes and 13), and several of candidates r36 to r43 start from those notes. The LS11 scorer also used the PDF for what the transcript lacks: it cited an equation that appears only in a figure legend.

The pending queue spans five places: the codebook changelog (r17, r18), the two candidate-amendments files (r19–r30, and r36–r44 from the standalone runs, in a file that keeps the name `_r36-r43`), the design-rationale document (r33 and its §2.7 proposals), and this file (r32, r34, r35). Consolidate into one register at freeze.

## Keeping it in sync

*Note, 2026-11-30.* Codebook v0.3 has been drafted (`paper-behavior-codebook_v0.3.md`) and awaits sign-off. It takes the strip as its Part I: the text of §3 to §8, changed directly as a new versioned file, and no longer built from v0.1 and v0.2. If v0.3 is signed off, the first three sentences below no longer hold. Until then they do.

*Note, later on 2026-11-30.* v0.3 was signed off. The first three sentences below no longer hold. A change to the strip's text is made as a new file, named and numbered by the rule in v0.3 ("Names and numbers").

The strip is derived, not canonical. Regenerate it whenever `paper-behavior-codebook_v0.1.md` or `_v0.2.md` changes. The canonical instrument remains the codebook; this is a payload build of it. The transcripts are likewise derived from the PDFs and are rebuilt with the commands in `sources/fulltext/README.md`. The wrapper names items by their codes and cites §4.1 to §4.6, §5 and §6, so it is checked against the strip whenever an item is renamed or a section renumbered.
