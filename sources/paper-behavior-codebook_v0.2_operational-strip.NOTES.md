# Notes — operational strip (v0.2)

Provenance and audit notes for `paper-behavior-codebook_v0.2_operational-strip.md`. **This companion file is not part of the scoring payload** — it names the hypothesis and the excluded sections, so it must never be pasted into a scorer prompt. Keep only the strip itself in the payload.

## What the strip is

A self-contained, hypothesis-blind scoring instrument: the operational scoring sections (§3–§8) plus the Scope paragraph and the pinned-instrument stubs those sections require. It is the instrument half of a scorer prompt.

## What a scorer prompt contains

1. **The instrument:** the strip.
2. **The paper:** its transcript and the PDF the transcript was extracted from. Both are in `sources/fulltext/`, and the README there gives the rule for making them. The transcript's header tells the scorer how the two are used.
3. **The operator's task wrapper:** what to emit for each item, as `src/fable-vs-opus/run_equivalence.py` does. For an equivalence test, the fixed claim list as well.

Nothing else goes in.

## Provenance

- §3, §4, and the §5–§8 amendments: from `paper-behavior-codebook_v0.2.md` (built at repo HEAD `9dc2fc1`).
- §5–§8 **base** item definitions (E2–E4, P1a–P7, A1–A4, S1–S5): from `paper-behavior-codebook_v0.1.md`, which v0.2 carries by reference ("as v0.1", "unchanged"). The strip resolves those references inline.
- Amendments folded in: r5 (§4.1 extraction conventions), r6 (§5 aligned-paper counter-position), r16a–e (§4.2 level rules / §4.3 T2 test-framing / §4.6 Forecast / §6 P3 "shown"). No new rule; no score changed. This is a repackaging.
- 2026-11-27: the opening line now names the PDF as part of the paper's inputs (candidate r34, below). §3–§8 are unchanged.

## Why blind (pending r32)

The full codebook states the directional hypothesis (§1, §9 H1–H3), names the sampling frame (§2: Petersen CCC/CCS lists, NIPCC robustness frame, pilot pair), and carries the analysis plan, threats, and changelog (§10–§16) — all priming for a scorer that should judge each paper on its own evidence. Candidate amendment **r32** (recorded below, not enacted) proposes defining the payload as exactly these operational sections and scoring hypothesis-blind. This strip is that payload, produced ahead of the r32 decision. It does **not** supersede the codebook.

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

**r32 — payload scope (the instrument half).** Define the scoring payload by section instead of as the whole codebook file: the scorer receives the operational sections §3–§8 (this strip) and does not see the hypothesis (§1, §9), the sampling frame (§2) or §10–§16. Interacts with r22 (counterfactual stance tests), r23 (recognition probe), r28 (configuration record) and r30 (single-pass versus item-isolated scoring). Any change of payload means re-running the incumbent baseline under the new payload.

*Record note.* r32 was first described on 2026-11-15, when the design rationale was moved out of the codebook, and was reported then as entered in the codebook changelog (§16). That changelog entry was never written; the codebook file is unchanged since commit `fe29d32` and holds neither r32 nor a line recording the move, which is documented only in its §1.1. This file is r32's place of record.

**r34 — paper inputs (the paper half).** For every paper the scorer receives a transcript made mechanically from the paper's PDF, and that PDF. The transcript is the authority for quotations and page anchors; the PDF is a reference copy for figures, typeset equations, tables and symbols. One addition to codebook §3: graphical evidence is anchored by quoting the figure's caption and citing the figure's page. Full specification: `sources/fulltext/README.md`. Interacts with r32 (the two together define the payload), r28 and r29 (input modality is part of the configuration; text-only against text-plus-PDF is an arm), r30, and §13.1 (identical payloads across models).

The pending queue spans four places: the codebook changelog (r17, r18), the candidate-amendments file (r19–r30), the design-rationale document (r33 and its §2.7 proposals), and this file (r32, r34). Consolidate into one register at freeze.

## Keeping it in sync

The strip is derived, not canonical. Regenerate it whenever `paper-behavior-codebook_v0.1.md` or `_v0.2.md` changes. The canonical instrument remains the codebook; this is a payload build of it. The transcripts are likewise derived from the PDFs and are rebuilt with the commands in `sources/fulltext/README.md`.
