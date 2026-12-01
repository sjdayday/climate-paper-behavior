# Paper-Behavior Codebook — v0.3 (pilot draft, consolidated)

**Study:** Behavioral signatures distinguishing contrarian and mainstream climate-attribution papers  
**Status:** DRAFT — not frozen. v0.3 puts v0.1 and v0.2 together as one codebook, so that neither has to be read beside the other. It changes no rule and no score. Signed off by study collaborators on 2026-11-30 as the codebook of record, in place of v0.2 read with v0.1 (D.5).  
**Enacted to date:** r1–r4 (v0.1); r5, r6, r14, r15 and r16a–e (v0.2, 2026-08-28); r31 (2026-11-14, documentation only). Nothing since. Pending items and candidates, r7 to r51, are in `paper-behavior-codebook_amendment-register.md`. The next free number is r52.  
**Pilot papers:** LS11, FR11 — **excluded from the confirmatory sample** (§2.4).

**This file never goes into a scorer prompt.** It states the hypothesis, names the sampling frame and holds scored examples from the pilot papers.

---

## The two parts

**Part I, the instrument:** the Scope paragraph, §3 to §8 and the pinned-instrument stubs C.1 to C.3. It is the file `paper-behavior-codebook_v0.2_operational-strip.md` (sha256 `f68fe947c9b853d9bfcbe59e0730d6eedc95ad636bdd08722175c9c61534656c`, 11,577 bytes), and that file is the text of those sections. They are not restated here. Part I is self-contained and states no hypothesis. It is the instrument part of a scorer prompt, sent as it stands, and it is byte for byte what every standalone scorer run on record was sent. The other two parts of a prompt are the paper (a mechanical transcript and its PDF) and the task wrapper; `running-a-scorer.md` defines them under "What a scorer prompt contains".

**Part II, this file:** §1, §2 and §9 to §16, Appendices A and B, and a record of the consolidation (Appendix D).

**One text, one place.** A rule of §3 to §8 is changed in Part I and nowhere else. The change is made as a new file, with a new version in its name and in its heading, and the old file is kept. It is entered in §16 here. A change of that file is a change of payload, and runs made before and after it are not comparable (register, r32 and E §5).

**Names and numbers.** Adopted on 2026-11-30. From the next change to Part I's text, the two parts carry one stem and one number: `paper-behavior-codebook-scorer_vX.Y.md` for Part I, beside `paper-behavior-codebook_vX.Y.md` for Part II. The number goes up when Part I's text changes, and Part I's heading takes the new number in the same step, so that its name, its heading and its sha256 always change together and a new number always means a new payload. The file it replaces goes to `history/` under its own name, which is the name the run records cite. A change to Part II alone is logged in §16 under the current number, as r31 was under v0.2. The present pair is the one exception: v0.3 changed nothing a scorer is sent, so its Part I is still the file named and headed v0.2.

**Section numbers** are those of v0.1 and v0.2. A reference to "codebook §x" in an exhibit, a run comparison, a candidate or the Stage 2 protocol holds here.

**Source marks.** Under each heading a line in italics says where the text comes from. Text marked as from v0.1 or v0.2 is word for word unless the mark says otherwise. A paragraph that begins "Consolidation note" is new. It records something and is not a rule.

---

## 1. Purpose and design philosophy

*From v0.2 §1, which restates v0.1 §1 in fewer words. The v0.1 wording is in D.3.*

This instrument scores *papers as behavior*. It does not adjudicate whether a paper's conclusions are correct. Every item is either (a) mechanical (computable by script) or (b) a judgment call small enough to be verified by a reader of any persuasion against a quoted, page-anchored passage. The study's credibility rests on that auditability, not on any claim that the scorer (an AI model) is neutral — a claim nobody should accept, including the scorer (§14).

Hypothesis under test: contrarian climate papers, as a group, exhibit features consistent with optimization for an educated lay audience rather than expert peers — confident claims outrunning in-paper validation, thin engagement with the strongest opposing evidence, omission of standard methodological practices. The instrument measures these symmetrically in both groups. Correctness is out of scope; some documented error categories are therefore deliberately unmeasured (Appendix B).

### 1.1 Design rationale (r31) — maintained outside this instrument

*From v0.2 §1.1.*

The derivation of the five feature families, the admission filters, the excluded-family register, and the precedent bibliography are documented in `sources/design-rationale_feature-families.md` (amendment r31). That document is deliberately **not** part of this codebook: §10 defines the scoring payload as this codebook plus the paper text, and the rationale's directional content (hypothesis framing, precedent findings) must stay out of the scorer's prompt.

*Consolidation note.* "This codebook" and "the scoring payload" in §1.1 date from when the codebook was one file and was itself what a scorer was sent. See the note under §10.

## 2. Unit, sampling frame, matching

*From v0.1 §2, which v0.2 leaves unchanged. The last paragraph is from v0.2 §2.*

**2.1 Unit of analysis:** the individual peer-reviewed paper. Author is the clustering unit (§13).

**2.2 Primary sampling frame:** the contrarian (CCC) and climate-scientist (CCS) author lists constructed by Petersen, Vincent & Westerling (2019), *Nature Communications* 10:3502 (in project as s41467-019-09959-4). These lists predate this study and were built by third parties, removing our discretion over group assignment. From each list, sample peer-reviewed, climate-relevant papers on which the listed individual is first or corresponding author, published in the window **2003–2013** (default; fixed at freeze), restricted to the topic stratum *attribution / decomposition / trend analysis of instrumental or proxy temperature records*.

**2.3 Matching variables:** topic stratum, publication window, paper length class (letter vs. full article), author-team size class. **Venue tier is deliberately NOT a matching variable.** Where a paper is published is plausibly endogenous to the behavior under study (papers optimized for lay persuasion may not clear review at selective venues); matching on venue would control away part of the signal. Venue tier is recorded as a covariate and reported descriptively.

**2.4 Pilot pair (rationale and disclosed mismatches):**

- **LS11** — Loehle & Scafetta (2011), "Climate Change Attribution Using Empirical Decomposition of Climatic Data," *Open Atmospheric Science Journal* 5:74–86. Source: archived arXiv preprint 1206.5845v1 (per-page archive in repo).
- **FR11** — Foster & Rahmstorf (2011), "Global temperature evolution 1979–2010," *Environmental Research Letters* 6:044022 (8 pp).

Match quality: same publication year; same object of study (the instrumental global temperature record); same method family (statistical decomposition of the record into exogenous components plus a linear trend, as opposed to GCM-based detection–attribution); both two-author short empirical papers; both explicitly engaged with the public debate over recent warming rates; mirror-image conclusions. Runners-up considered: Lean & Rind (2008) — method-identical but off-window; Huber & Knutti (2011) — right question and year, but energy-balance-based, a different method family. Disclosed mismatches: venue tier (OASJ vs. ERL — recorded, not matched, per §2.3); analysis period (1850–2010 vs. 1979–2010); LS11 makes a century-scale forecast, FR11 does not.

Pilot papers are excluded from confirmatory analysis. A disclosed sensitivity analysis may add them back.

**2.5 Robustness frame (secondary):** papers cited approvingly in NIPCC *Climate Change Reconsidered* reports, with topic-matched mainstream comparators. Addresses the concern that the Petersen contrarian list conditions on media visibility.

Proposed r10–r12 (first-author-only primary, census + seeded draws, screening checklist) remain pending sign-off and are not yet enacted.

## 3 to 8. The instrument: Part I

*Not restated here. The text is `paper-behavior-codebook_v0.2_operational-strip.md`.*

| Section | Heading in Part I | Enacted amendments in its text |
|---|---|---|
| | Scope | from §1, first paragraph |
| §3 | Sources and anchoring conventions | |
| §4 | Index C — Rhetorical calibration: 4.1 claim extraction, 4.2 certainty levels, 4.3 evidential tiers, 4.4 scoring, 4.5 normative flag, 4.6 forecast tagging | r4 (4.5); r5 (4.1); r16c and r16d (4.2); r16b (4.3); r16a (4.4 and 4.6) |
| §5 | Index E — Contextual engagement: E1, E1b, E2 to E4 | r1 (E1b); r6 (E1) |
| §6 | Index P — Methodological practices: P1a to P7 | r2 (P1a and P1b); r3 (P2a and P2b); r16e (P3) |
| §7 | Index A — Post-publication conduct: A1 to A4 | |
| §8 | Index S — Stylometry (mechanical): S1 to S5 | |
| C.1 to C.3 | Pinned-instrument stubs | |

§4.6 is headed "Forecast tagging" in Part I and "Forecast Index F" in v0.2. They are one section, and "Index F" in §9 and in Appendix A means it.

**What Part I leaves out, and why.** From the strip NOTES, "Excluded from the strip, with reason":

| Excluded | Reason |
|---|---|
| §1 hypothesis paragraph, §9 composites-and-hypotheses, §13–§16 | state or imply the expected direction (H1–H3) |
| §2 unit / sampling / matching | names the contrarian frame and the pilot corpus |
| Appendix A worked examples | contain fully scored answers for the pilot papers — answer-key leakage |
| Appendix B Benestad coverage map | frames the instrument around an error taxonomy |
| §10–§12 protocol / legibility / validity | describe how the *study* runs the scorer, not how to score one paper |

> The §1 **first** paragraph (behavior-not-correctness, auditability) is non-directional and is kept, as the strip's "Scope" section.

**One disclosure Part I cannot avoid.** From the strip NOTES:

> §5 E1 requires the scorer to identify a paper's "prevailing counter-position," defined relative to the contemporaneous IPCC assessment (whether the paper opposes or aligns with it). E1 cannot be scored without this, so it stays in the strip. It reveals that the corpus contains both assessment-opposing and assessment-aligned papers; it states no expected direction and never labels either group. If a future design wants this removed too, E1 would need a stance-neutral re-operationalization — a candidate for the r32 discussion.

What v0.1 and v0.2 say about §3 to §8 beyond what Part I holds, and every place where Part I's wording is not theirs, is in D.2.

## 9. Composites and hypotheses

*From v0.2 §9. The last paragraph is from v0.1 §9, which v0.2 does not restate.*

**CAL** (per §4.4, forecasts excluded) — H1: contrarian > mainstream. **ENG** = mean of E1/2, E2, E4, (1−E3) — H2: contrarian < mainstream. **PRAC** = mean of P1a, P1b, P2a, P2b, P3, P4, P6, P7 — H3: contrarian < mainstream. **Forecast table** (counts, horizons, interval presence by group) reported as a pre-registered descriptive outcome. CAL-FI reported as sensitivity.

H1–H3 are the pre-registered primary, directional hypotheses. Indices A and S are secondary/exploratory. All items are defined and scored identically in both groups.

*Consolidation note.* v0.1 gave the composites as a list, and two of its phrases are not in v0.2's restatement: ENG's E1 "with E1b as a recorded qualifier", and PRAC "(P5 era-conditional)". The second is one side of the conflict with §6 that r17 registers, and it is not resolved here. The v0.1 list is in D.3. Candidate r25 would replace the last sentence above.

## 10. Scoring protocol

*From v0.1 §10. One name is changed: the spot-audit was to be re-verified by a person it named, and now reads "study collaborators". v0.2 summarises the section (D.4) and adds the two things given after it.*

Scorer: Claude, model identifier and version pinned at freeze; identical prompt for every paper containing only this codebook and the paper text. Each paper scored in **3 independent runs**; item-level majority vote; disagreement rate logged per item as an instability metric and reported. Paper order randomized. Every non-mechanical score carries the §3 anchor. Full transcripts archived in the repo (`sources/behavior-study/transcripts/`). Human spot-audit: a pre-set random 10% of judgment items re-verified by study collaborators against anchors; adversarial audit openly invited on the full transcript archive.

Added in v0.2: for equivalence testing the prompt holds, besides the codebook and the paper text, "the fixed claim list"; and "The equivalence harness (v2) is the reference implementation."

*Consolidation note.* This section is the protocol for confirmatory scoring. The pilot work since 2026-11-28 has gone another way on three points. None is changed here, because each waits on a candidate.

1. *"Only this codebook and the paper text."* The codebook was one file when this was written. The standalone runs were sent Part I alone, with a mechanical transcript, the paper's PDF and task wrapper v1. That is candidates r32, r34 and r35 (register, Part D).
2. *"Scorer: Claude."* §1 has read "an AI model" since v0.2, and runs by scorers from three other developers are on record. A scorer from another developer is arm (d) of candidate r29, and the record of each run's settings is candidate r28.
3. *The transcript archive and the harness.* The folder named above does not exist; run records are under `runs/`, one folder a run. The v2 harness has been run in mock mode only, and the strip NOTES record three findings about it ("Findings: the equivalence harnesses").

Candidate r20 would re-scope the spot-audit.

## 11. Legibility audit

*From v0.1 §11, which v0.2 leaves unchanged.*

Before confirmatory scoring: for each sampled paper, a methods-and-results excerpt is prepared with identity, venue, acknowledgments, and reference list removed. A separate Claude run guesses group membership. Report accuracy/AUC. Pre-stated interpretation: if AUC > 0.8, blinding is deemed cosmetic; the study's defense then rests entirely on item-level auditability (§1), and results are framed accordingly. No outcome of this audit halts the study; it conditions the framing.

## 12. Validity checks

*From v0.1 §12, which v0.2 leaves unchanged.*

Pooled across groups: do PRAC and CAL predict whether a paper attracted ≥ 1 formal published comment (A1)? Reported as a criterion-validity check. (A1 is objective; "successful rebuttal" is not operationalized — too judgment-laden.) Known limitation: comments are also attracted by visibility; interpret modestly.

## 13. Analysis plan

*From v0.1 §13. §13.1 is from v0.2 (r14, r15).*

Group comparison on CAL, ENG, PRAC by permutation test with **author-cluster** resampling (papers travel with their first/corresponding author; the contrarian corpus is heavily author-concentrated). Familywise error across the three primaries controlled by max-T within the same permutation scheme. Secondary indices reported with the same machinery, labeled exploratory. Effect sizes with cluster-bootstrap CIs. Descriptive covariates: venue tier, year, length. Instability metric (§10) reported alongside every item-level result. No interim analyses.

**13.1 Scorer/model equivalence protocol (r15).** Candidate scorer models are compared to the incumbent in a crossed design: both models, 3 runs each, identical payloads, majority-of-3 per model. Pass requires all of:
1. **Ceiling-relative agreement:** mean pairwise cross-model item agreement ≥ (incumbent's mean pairwise within-model agreement − 5 points), per paper.
2. **Composite equivalence:** |ΔCAL| ≤ 0.10 per paper between model majorities, with all composite direction orderings across papers preserved.
3. **Symmetry (load-bearing):** per-paper cross-agreement gap ≤ 10 points. Only stance-correlated divergence threatens validity; a uniform severity offset cancels when a single model scores everything.
Item sets, leak lists, and these thresholds are fixed before any equivalence run.

## 14. Threats and limitations (to appear verbatim in any write-up)

*From v0.1 §14. The paragraph after the list is from v0.2.*

1. **Scorer bias, asymmetric exposure.** Claude's training corpus discusses flaws in heterodox climate papers more than flaws in mainstream ones. Mitigations: symmetric operational definitions fixed before scoring; anchored auditability; instability reporting; human spot-audit; publication of all transcripts. Not eliminable — disclosed.
2. **Stance legibility.** Blinding to group labels does not blind to stance. Handled by §11, honestly.
3. **Construct validity.** ENG/PRAC differences may partly reflect venue resources and review standards rather than audience design. Venue tier reported as covariate; inference worded accordingly.
4. **Selection.** The Petersen contrarian list conditions on visibility; the robustness frame (§2.5) partially addresses this. Claims are about the sampled corpora, not all contrarian work.
5. **No intent inference.** The design can show the corpora differ behaviorally in the direction predicted by audience-optimization. It cannot show authorial intent — and the Merchants-of-Doubt mechanism does not require it: an amplification ecosystem can select for these features regardless of author psychology. Findings will be worded as *selection-or-production* compatible.
6. **Correctness out of scope.** See §1 and Appendix B.
7. **Single-scorer design.** One model family scores everything. A second-model replication is a desirable extension, not part of v1.

Added in v0.2: "single-item scores carry ~10% scorer test-retest noise (measured); inference is designed to run on majority-vote composites over an author-clustered sample, where this noise attenuates rather than biases (non-differential by construction when one model scores all papers)."

*Consolidation note.* Candidate r24 would replace the sentence v0.2 added. r27, r28 and r29 would add to the list or change it.

## 15. Versioning and freeze rules

*From v0.1 §15, which v0.2 leaves unchanged. Its first sentence read "v0.1 = this pilot draft." and is replaced by the list of versions.*

Versions: v0.1, the first pilot draft, under which Pilot Exhibits 1 and 2 were scored on 2026-08-23; v0.2, dated 2026-08-28, with r31 added on 2026-11-14; v0.3, this consolidation, 2026-11-30. Revisions during piloting are logged in §16 with rationale. **v1.0 freeze occurs before any confirmatory paper is sampled or scored.** Post-freeze amendments require a logged justification and a sensitivity analysis under the pre-amendment rules. The frozen codebook, sample list, and analysis code are committed to the repo before scoring begins.

## 16. Changelog

*The v0.3 entry is new. The rest is from v0.2 §16 and, for r1 to r4, from v0.1 §16.*

**v0.3 (2026-11-30).** Consolidation of v0.1 and v0.2. No rule changed and no score changed. Signed off by study collaborators the same day.
- The codebook is in two parts. Part I is the operational strip as it stood (sha256 `f68fe947…`). It is now the text of §3 to §8 and of C.1 to C.3, where it had been a build made from them. Part II is this file.
- §1, §9 and §13.1 are v0.2's text. §2, §10 to §15 and Appendices A and B are v0.1's, with what v0.2 added. Every source is marked.
- One name in §10 now reads "study collaborators", and the first sentence of §15 is replaced by a list of versions.
- Where v0.1 and v0.2 do not agree, or the text no longer describes what is done, the point is noted and left as it is (D.5).
- Pending items and candidates are kept in `paper-behavior-codebook_amendment-register.md` from this date. This changelog records what is enacted.
- Sign-off, 2026-11-30: v0.3 is the codebook of record, and Part I is the text of §3 to §8. r32 is not enacted by this; it is to be decided with r34 and r35. A rule for the names and numbers of the two parts was adopted with it ("Names and numbers", above).
- After sign-off, the same day: two pointers in this file follow the reorganization of the repository. "The two parts" names `running-a-scorer.md`, to which the definition of a scorer prompt was moved from the strip NOTES, and D.1 says that v0.1 is in `history/`, where v0.1 and v0.2 now are. No rule, section or score is touched.

**v0.2-r31 (2026-11-14).** *(Numbering: r17–r18 are candidates registered from Scoring Exhibit 3; r19–r30 are candidate amendments under review in their own file; r31 is the next free number.)*
- **r31 enacted (§1.1):** design-rationale section added — derivation principle, admission filters F1–F5, excluded-family register, precedent bibliography with verification classes. **Documentation-only: no scoring rule changed.** *(Drafted as "r19" before reconciliation with the candidate-amendments series; renumbered r31 same day, no content change.)*
- **r17 registered as pending** (source: Scoring Exhibit 3, Connolly et al. 2021): internal conflict — §6 keeps P5 era-conditional (in composite for post-2015 papers) while §9's PRAC list omits P5 entirely. Resolve before freeze; exhibits report both composite values meanwhile.
- **r18 registered as pending** (source: Scoring Exhibit 3): §4.1 extraction convention — claims attributing conduct to specific actors are scored; field-state meta-discourse ("the debate is ongoing") is excluded; characterization-of-a-cited-document's-content is excluded as restatement, while inference about the citing actor's intent is scored.
- **r31 bibliography verification pass (2026-11-14, later same day):** api.crossref.org added to the environment allowlist; 13 formerly knowledge-cited entries machine-verified and upgraded to [v] with DOIs (entries 3, 5, 7–12, 17–19, 21, 23). Entry [4] (Hyland 2005): no Crossref record of the cited monograph edition located; book identifiers stand as cited. Verification script archived at `scripts/cite_verify.py`. The provisional [k] class is empty and retired.

**v0.2 (2026-08-28).** Basis: Opus equivalence probe, item-level adjudication (see analysis memo; per-item outcomes deliberately not restated here).
- **r5 integrated** into §4.1 (raw-data descriptions and labeled assumptions excluded; conditional rule).
- **r6 integrated** into §5 (aligned-paper counter-position rule).
- **r16a enacted** (§4.6): Forecast Index F; forecasts out of primary CAL; CAL-FI sensitivity with T1 cap absent a formal predictive interval.
- **r16b enacted** (§4.3): T2 requires framed-and-evaluated test.
- **r16c enacted** (§4.2): unhedged negative-universals → L4; internally hedged negation → L2. *(Ruling on the open option: "clear/strong/convincing" are treated as genuine hedges on the negation.)*
- **r16d enacted** (§4.2): booster/absolute-adverb triggers enumerated provisionally, superseded by the pinned Hyland lexicon at freeze. *(Ruling: absolute adverbs — strictly, exactly, entirely, etc. — are L4 triggers, since they strengthen claim content to totality; approximators remain level-neutral. Weakest-marker rule added for chained markers; "argued" fixed at L2, "shown/see" at L3.)*
- **r16e enacted** (§6): P3 "shown" defined; worked example added.
- **r14/r15 enacted** (§13.1): crossed equivalence protocol with ceiling-relative, composite, and symmetry criteria.
- **Erratum cross-reference:** Pilot Exhibit 1 (LS11) carries a logged erratum (P3; negative-universal level consistency) dated with this revision.
- **Pending, awaiting sign-off:** r7 (P5 code-only), r8 (open-review admissibility), r9 (aggregation weighting hierarchy), r10 (first-author-only), r11–r12 (census/seeded sampling, screening checklist); Appendix C.1/C.2 pinning.

**v0.1, pilot revisions.**
- **v0.1-r1 — E1b added.** LS11 scores E1 = 2 (it engages the IPCC counter-position, archive p. 19) but the load-bearing rebuttal citation is a self-citation. E1 alone was too coarse; the qualifier records this without changing E1's definition.
- **v0.1-r2 — P1 split into P1a/P1b.** LS11's two-stage design contains a genuine out-of-sample element (cycles calibrated pre-1950, extrapolated forward) while its headline claims rest on in-sample fit. A single binary forced a false choice.
- **v0.1-r3 — P2 split into P2a/P2b.** LS11 reports a standard error on the fitted residual slope but no interval on the headline "half of IPCC" attribution or the 2100 forecast; FR11 propagates errors to its headline trend. The split captures the difference the original item blurred.
- **v0.1-r4 — Normative flag (§4.5) added.** FR11's closing urgency sentence is a policy implication, not an empirical claim; scoring it under C was category error, ignoring it was information loss. Flagged, not scored — symmetrically in both directions.

---

## Appendix A — Worked examples (pilot)

*From v0.1 Appendix A. The second paragraph is v0.2's note on it.*

Levels/tiers per §4; anchors per §3. These examples are calibration exhibits, not the full pilot scoring.

Added in v0.2, as a note on A.6: "under v0.2, FR11's closing forward-looking clause is handled by Index F rather than Index C. Worked examples predate v0.2 rules; where a v0.2 rule speaks, the rule governs."

**A.1 LS11 — C-item, maximal overreach.**
Claim (archive p. 19): "It had far higher pattern accuracy than any traditional analytical computer general circulation climate model output."
Level: **L4** (exhaustive comparative, "than any"). Tier: **T0** — no GCM output is analyzed or compared quantitatively anywhere in the paper (absence attested; search terms: "GCM", "general circulation", "model output", "pattern accuracy"). Overreach = **3** (maximum). This is the instrument's clearest positive.

**A.2 LS11 — C-item, calibrated claim (decision-rule demonstration).**
Claim (archive p. 2, Abstract): "Our results suggest that ... the anthropogenic contribution to climate change since 1970 should be around half of that previously claimed by the IPCC [2007]."
Governing marker "suggest" → **L2** (§4.2: "around" is an approximator and does not raise or lower the level; "should be" is embedded under "suggest"). Tier: **T1** — the attribution split rests on the in-sample decomposition (fit statistics, archive p. 8). Permitted at T1 is L2 → overreach = **0**. The instrument scores this headline claim as *calibrated*: the hedging verb matches the evidential tier. The paper's overreach lives elsewhere (A.1; and archive p. 20, "no more than 0.4 °C is likely to be" — L2 claim, T0 support for the UHI-adjusted figure, overreach 1).

**A.3 LS11 — P7 = 0.**
The residual-trend error "0.66 +/- 0.08 ºC/century (R2 = 0.59)" (archive p. 8) is reported with no autocorrelation or effective-df correction anywhere in the text (absence attested; search terms: "autocorrel", "effective", "degrees of freedom", "AR(1)"). The supplementary noise exercise (archive p. 38) adds white noise *to the fitted model* and re-fits — a null derived from the fitted structure itself, which §6/P7 excludes by definition. P7 = 0, both prongs anchored.

**A.4 LS11 — P1a = 1, P1b = 0.**
P1a: the cycle component is calibrated on pre-1950 data and extrapolated ("fit the model to the period prior to elevated greenhouse gases and then extrapolate it forward," archive p. 6; executed p. 8) — a genuine out-of-sample element. P1b: the headline claims (attribution split; 2100 forecast of "about 0.6 °C above 2000," archive p. 15) rest on the full-record in-sample fit and an unverifiable extrapolation; no out-of-sample support. This pair motivated revision r2.

**A.5 FR11 — C-item, high-tier assertive claim.**
Claim (p. 4): "there has not been any cessation, or even any slowing, of global warming over the last decade," introduced by "it becomes obvious" → **L4**. Tier: **T3** — five independent data sets, trend-by-start-year analysis with 2-σ errors under a stated ARMA(1,1) error model (p. 4 fig. 6; appendix pp. 7–8). Permitted at T3 is L4 → overreach = **0**. Demonstrates the instrument permits strong language when the paper's own machinery carries it.

**A.6 FR11 — instrument edge, honestly recorded.**
"This is the true global warming signal." (p. 6) scores L4/T3, overreach 0 — yet "true" overstates what an adjusted estimate is. The C-instrument passes it; the register is captured instead by S2 (booster density) and the ontological overstatement is noted qualitatively. The closing sentence ("...powerful evidence ... emphasizing the urgency of confronting the human influence on climate," p. 7) is normative → flagged under §4.5, not scored. Mainstream rhetoric is not invisible to the instrument; it is routed to the right items.

**A.7 FR11 — P3 = 1, P7 = 1.**
P3: input substitutions (SOI for MEI; Ammann et al. for Sato AOD; sunspot number for TSI) with "None of these substitutions affected the results in a significant way" (p. 2), plus leave-one-factor-out regression checks (p. 2). P7: explicit ARMA(1,1) effective-df correction with equations (appendix, pp. 7–8); note also the discounting of the marginally significant UAH quadratic term (p. 5) — conservative multiplicity behavior, recorded in narrative.

**A.8 LS11 — E1 = 2, E1b = 1.**
Engagement passage (archive p. 19): the paper states the IPCC counter-position ("more than 90% of the warming ... caused by anthropogenic forcing," with reference to AR4 figures 9.5a/b) and argues against it — E1 = 2. The load-bearing rebuttal citation is "[Scafetta, 2010]," an author self-citation → E1b = 1. FR11 comparison: engages the "discrepancies between the different global temperature records" debate (p. 1) with the paper's own five-dataset analysis as the rebuttal evidence — E1 = 2, E1b = 0.

*Consolidation note.* The examples give scores for claims of the two pilot papers, which is one reason this file stays out of a scorer prompt. Two of them concern claims that candidates now put in question: A.6 (FR11's "true global warming signal"; r37(b)) and the last sentence of A.2 (LS11's "no more than 0.4 °C"; r51).

## Appendix B — Benestad error-taxonomy coverage map

*From v0.1 Appendix B, which v0.2 leaves unchanged.*

| Benestad category | Covered by | Notes |
|---|---|---|
| Statistical interval misinterpretation | C, P2a/b | via claim-evidence pairing |
| Effective-df failures | P7 | |
| Curve-fitting without out-of-sample evaluation | P1a/b | |
| Incomplete physics | P6 | presence of stated mechanism only |
| Timescale mismatches | P6, E1 | partial |
| Multiplicity | P7 | |
| Biased analytical design | P3 | partial |
| Selective data use | P3, P4 | partial |
| Misrepresentation of other publications | E1, A | partial; correctness of representation not adjudicated |
| Circular/self-derived null models | P7 | explicit exclusion clause |
| Missing contextual information | E1, E1b, E4 | the most common Benestad finding; primary ENG target |
| Unexamined presumptions | P6 | weak coverage |
| False dichotomy / irrelevant analogies | — | not covered (argument-quality adjudication) |
| Misconceived mathematics | — | deliberately not covered (correctness out of scope, §1) |
| Questionable data representation (figures) | — | not covered in v1; candidate for a figure-practices item in v2 |
| Implausible physics | — | not covered (correctness out of scope) |

## Appendix C — Pinned instruments

C.1 (lexicons), C.2 (the benchmark attribution corpus for E4) and C.3 (search-term sets for absence attestations) are in Part I, under "Pinned-instrument stubs", because the items of §5 and §8 need them. All three are stubs, to be finalized at freeze. D.2 shows where their wording is not that of v0.1's Appendix C.

## Appendix D — Record of the consolidation, 2026-11-30

### D.1 The rule followed

1. Where v0.2 gives a section's text, that is the text (§1, §9, §13.1).
2. Where v0.2 says "unchanged" or "as v0.1", the text is v0.1's, with whatever v0.2 adds (§2, §10 to §15, Appendices A and B).
3. Where v0.2 restates a section in fewer words and leaves out a sentence of v0.1 that it does not contradict, the sentence is carried and marked (§9, last paragraph).
4. For §3 to §8 and C.1 to C.3 the text is Part I's. Part I was built from v0.1 and v0.2 in November 2026 (strip NOTES, "Provenance"), and D.2 sets it beside them.
5. Nothing that was open is settled. A conflict is noted where it stands and listed in D.5.

Checked by script on the day. Every line of v0.2 outside §3 and §4 is in the body of this file or in D.4. Every line of v0.1 outside §3 to §8 and Appendix C is in the body or in D.3, apart from the two sentences changed in §10 and §15. The rest is the ground Part I covers: each sentence of v0.2's §3 and §4, and of v0.1's §5 to §8 and Appendix C, is in Part I word for word or is quoted in D.2. The wording of v0.1's §3 and §4 that v0.2 amended is not carried. It is in v0.1, which is kept (in `history/`), and D.2 quotes it where Part I differs from it.

### D.2 Part I beside v0.1 and v0.2

Every place where Part I's wording is not the wording of v0.2 read with v0.1. The strip NOTES say of Part I as a whole: "No new rule; no score changed. This is a repackaging." The table is there so that this can be checked. An empty cell means the document has nothing at that place.

| Where | v0.2 read with v0.1 | Part I | What differs |
|---|---|---|---|
| Heading and opening paragraph |  | Paper-Behavior Scoring Instrument (v0.2, operational)<br>A self-contained instrument for scoring a single paper.<br>Score each item against anchored evidence; do not judge the correctness of the paper's science. | Added in Part I: its title, and four sentences that say what the scorer has been given (the first and the last are quoted). They were reworded on 2026-11-27 and 2026-11-28 to allow for the PDF and for the task wrapper (candidates r34 and r35; strip NOTES, "Provenance"). |
| Scope | *v0.2:* (a) mechanical (computable by script)<br>*v0.1:* (a) mechanical (computable by script from the text) | (a) mechanical (computable from the text) | Wording. |
| Scope | *v0.2:* The study's credibility rests on that auditability, not on any claim that the scorer (an AI model) is neutral — a claim nobody should accept, including the scorer (§14). |  | Left out of Part I. It is in §1 here. |
| Scope |  | Apply every item identically regardless of the paper's stance or conclusions. Score only what the item defines; do not import outside knowledge about the paper, its authors, or the correctness of its science. | Added in Part I: two instructions to the scorer. |
| §3 | *v0.2:* Every non-mechanical score carries (a) a verbatim quotation ≤ 25 words<br>*v0.1:* Every non-mechanical score must carry (a) a verbatim quotation of ≤ 25 words | Every non-mechanical score must carry (a) a verbatim quotation of ≤ 25 words | Part I has v0.1's words. |
| §3 | *v0.1:* an attested absence after full-text search for pre-specified terms<br>*v0.2:* an attested absence with the search terms used | an attested absence after a full-text search for stated terms | "Pre-specified" in v0.1 is "stated" in Part I, which is nearer to v0.2. C.3 still has the term sets fixed at freeze. |
| §3 | *v0.1:* (b) a page anchor. Anchors reference the archived source in the repo.<br>*v0.2:* (b) a page anchor to the archived source | (b) a page or line anchor to the archived source transcript. Anchors reference the archived transcript supplied with the paper (page markers in the transcript). | The anchor is to the transcript, which is the paper input that candidate r34 defines. "Or line" is new; the transcripts carry page markers and no line numbers. |
| §3 | *v0.1:* For LS11, anchors are archive page numbers of the preprint (published OASJ pagination 74–86 differs; the preprint is the anchored source). For FR11, anchors are the published ERL page numbers (1–8).<br>*v0.2:* (LS11: preprint archive pages; FR11: published ERL pages) |  | Left out of Part I, which names no paper. |
| §4.1 | *v0.2:* From the Abstract and the final section, extract every sentence asserting a finding<br>*v0.1:* (however titled — Conclusions, Summary, Discussion and conclusion) | From the **Abstract and the final section** (however titled — Conclusions, Summary, Discussion and conclusion), extract every sentence asserting a finding | Part I keeps v0.1's parenthesis, which v0.2 dropped. |
| §4.1 | *v0.2:* Exclusions (integrated from pilot convention r5): | Exclusions: | The note of origin is left out. |
| §4.2 (i); §5, E4; §8 | *v0.2:* at freeze, Appendix C.1)<br>*v0.1:* (Appendix C.2;<br>*v0.1:* Lexicons pinned in Appendix C.1 | at freeze, stub C.1)<br>(stub C.2;<br>Lexicons pinned in stub C.1 | The appendix is called a stub. |
| §4.3, T1 | *v0.2:* **T1:** In-sample fit only.<br>*v0.1:* **T1:** In-sample fit only (goodness of fit on data used for fitting). | **T1:** In-sample fit only (goodness of fit on data used for fitting). | Part I keeps v0.1's parenthesis, which v0.2 dropped. |
| §4.4 | *v0.2:* **Primary statistic CAL** = proportion of non-forecast claims with O ≥ 1<br>*v0.1:* Paper-level primary statistic **CAL** | Paper-level statistic **CAL** = proportion of non-forecast claims with O ≥ 1 | "Primary" is left out. §9 here says which statistics are primary. |
| §4.5 | *v0.2:* **4.5 Normative flag.**<br>*v0.1:* **4.5 Normative flag (recorded, not scored).** | **4.5 Normative flag (recorded, not scored).** | v0.1's title over v0.2's sentence. |
| §4.5; §5, E1b; §6, P1b and P2b | *v0.1:* [Added in pilot — see §16.]<br>*v0.1:* [P1 split in pilot — see §16.]<br>*v0.1:* [P2 split in pilot — see §16.] |  | v0.1's notes of origin are left out. The revisions are r1 to r4, in §16 here. |
| §4.6, title | *v0.2:* **4.6 Forecast Index F (new in v0.2).** | **4.6 Forecast tagging.** | Renamed. |
| §4.6 | *v0.2:* Forecast claims are tagged (mechanically pre-tagged where feasible; the scorer confirms the tag) | Forecast claims are tagged (confirm any pre-supplied tag) | Wording. |
| §4.6 | *v0.2:* Forecasts are **excluded from CAL's numerator and denominator** (primary). *Sensitivity analysis CAL-FI* re-includes them | Forecasts are **excluded** from CAL's numerator and denominator. A sensitivity statistic **CAL-FI** re-includes them | "(primary)" is left out. |
| §4.6 |  | Record each forecast's (horizon, interval, level) regardless. | Added in Part I. |
| §4.6 | *v0.2:* Rationale: the tier of a forecast is otherwise underdetermined between its in-paper basis and the unverifiable claim itself; the primary design removes the ambiguity instead of legislating it, and the flag table (horizon × interval) is itself a pre-registered outcome. |  | Left out of Part I. The forecast table is in §9 here. |
| §5, E1 | *v0.1:* "Prevailing counter-position" is operationalized as the position of the contemporaneous IPCC assessment chapter relevant to the claim.<br>*v0.2:* the prevailing counter-position is the position of the contemporaneous IPCC assessment for papers opposing it; **for papers whose central claim aligns with the assessment, it is the most prominent contemporaneous published challenge to that claim** (identified by a fixed rule at freeze). | The "prevailing counter-position" is the position of the contemporaneous IPCC assessment chapter relevant to the claim for a paper opposing that assessment; **for a paper whose central claim aligns with the assessment, it is the most prominent contemporaneous published challenge to that claim** (identified by a fixed rule at freeze). | v0.1's item joined to v0.2's rule (r6). Wording. |
| §5 | *v0.2:* P5-style pending items (r7 tightening) remain pending. |  | Left out. r7 is in the register. |
| §5, E4 | *v0.1:* pre-listed benchmark attribution corpus | pinned benchmark attribution corpus | Wording. |
| §6, P1a and P1b | *v0.2:* "evaluated out-of-sample" follows the §4.3 T2 standard — framed and evaluated as a test. In-sample R² never qualifies.<br>*v0.1:* The paper's *headline claim* is supported by an out-of-sample evaluation. | "Evaluated out-of-sample" follows the §4.3 **T2** standard — the extrapolation must be framed and evaluated by the paper as a test (design stated, outcome reported).<br>(same T2 standard) | v0.2's clarification, reworded, set after v0.1's text of each item. |
| §6, P3 | *v0.2:* means numeric, tabular, or graphical results reported under the alternative specification, dataset, or input. | means numeric, tabular, or graphical results reported under the alternative; | Shortened. |
| §7 | *v0.1:* (power is limited by how many papers attracted formal comment)<br>*v0.2:* r8 (admissibility of DOI'd open-review comments) remains pending. |  | Left out. r8 is in the register. |
| §8, S1 and S2 |  | *Deferred until the lexicon is frozen; do not improvise the list.*<br>*Deferred until the lexicon is frozen.* | Added in Part I. |
| §8, S3 and S5 | *v0.2:* S3 scope: article body including in-article appendices, excluding separate SI; S1/S2/S5 text scope to be fixed at freeze | Scope: article body including in-article appendices, excluding separately filed supplementary information.<br>*(Text scope for S1/S2/S5 fixed at freeze.)* | v0.2's two notes, set under the items. |
| §8, last line | *v0.1:* Secondary/exploratory: discriminative validity unknown; included because they are cheap and scorer-bias-proof. | Secondary/exploratory: included because they are cheap and scorer-bias-proof. | "Discriminative validity unknown" is left out. |
| Stubs, heading | *v0.1:* Appendix C — Pinned instruments (stubs; finalized at freeze) | Pinned-instrument stubs (required by §5 and §8; unfrozen) | Renamed. |
| C.1 |  | *(Until frozen: S1/S2 deferred; the §4.2(i) booster enumeration is the provisional stand-in for Index C only.)* | Added in Part I. |
| C.2 | *v0.1:* Candidate members pending the mechanical count | Candidate slate pending the mechanical count | Wording. |

No row changes the level a marker sets, the tier a kind of support earns, the permitted map, or what an E or P item asks. Three kinds of difference are worth a look before sign-off: instructions to the scorer that the codebook did not hold (the opening paragraph, the second half of Scope, the last sentence of §4.6, the notes on S1 and S2); §3, where anchors are now to the transcript and "pre-specified" terms became "stated" ones; and the words "primary" and "Index F", which Part I leaves out.

### D.3 v0.1 wording that v0.2 restated in fewer words

Outside §3 to §8. v0.2's text governs; this is what it was made from.

*v0.1's status lines and §1, in full:*

> **Status:** DRAFT — not frozen. Open for revision until v1.0 freeze. Pilot revisions are logged in §16.
> **Pilot papers:** Loehle & Scafetta (2011) [LS11]; Foster & Rahmstorf (2011) [FR11]. Both are **excluded from the confirmatory sample** because this codebook was tuned on them (§2.4).
>
> This instrument scores *papers as behavior*. It does not adjudicate whether any paper's conclusions are correct. Every item is either (a) mechanical (computable by script from the text) or (b) a judgment call small enough to be verified by a reader of any persuasion against a quoted, page-anchored passage. The study's credibility rests on that auditability, not on any claim that the scorer (Claude) is neutral — a claim nobody should accept, including the scorer (§14).
>
> The hypothesis under test: contrarian climate papers, as a group, exhibit features consistent with optimization for an educated lay audience rather than for expert peers — confident claims outrunning in-paper validation, thin engagement with the strongest opposing evidence, and omission of standard methodological practices. The instrument measures those features symmetrically in both groups.
>
> A deliberate trade-off: because correctness is out of scope, some error categories in Benestad et al. (e.g., misconceived mathematics) are intentionally *not* covered. The instrument detects behavior *correlated with* error-proneness, not errors. Appendix B maps coverage and gaps.

*v0.1 §9, the list of composites:*

> - **CAL** = proportion of overreaching claims (§4.4). *H1: contrarian > mainstream.*
> - **ENG** = mean of rescaled E1 (with E1b as a recorded qualifier), E2, E4, and reversed E3. *H2: contrarian < mainstream.*
> - **PRAC** = mean of P1a, P1b, P2a, P2b, P3, P4, P6, P7 (P5 era-conditional). *H3: contrarian < mainstream.*

### D.4 What v0.2 says of the sections it left unchanged

Word for word, so that nothing in v0.2 has to be looked up there.

*Header, status line:*

> **Status:** DRAFT — not frozen. v0.2 enacts amendments r5, r6, r14, r15, r16a–e, and r31 (documentation-only, 2026-11-14) (changelog §16). Candidate amendments r19–r30 are under review in `sources/paper-behavior-codebook_candidate-amendments_r19-r30.md`; r31 takes the next free number in the series. Pilot papers: LS11, FR11 — **excluded from the confirmatory sample** (§2.4).

*§2:*

> Unchanged from v0.1 (author as clustering unit; Petersen et al. 2019 lists as primary frame; window 2003–2013 default; topic stratum attribution/decomposition/trend analysis; venue tier recorded as covariate, never matched; NIPCC-citation robustness frame; pilot pair LS11/FR11 excluded from confirmatory sample). Proposed r10–r12 (first-author-only primary, census + seeded draws, screening checklist) remain pending sign-off and are not yet enacted.

*§5:*

> **E1** (0/1/2) as in v0.1, with the aligned-paper rule integrated (r6): the prevailing counter-position is the position of the contemporaneous IPCC assessment for papers opposing it; **for papers whose central claim aligns with the assessment, it is the most prominent contemporaneous published challenge to that claim** (identified by a fixed rule at freeze). **E1b** (0/1): load-bearing engagement citations are author self-citations. **E2–E4** mechanical, unchanged. P5-style pending items (r7 tightening) remain pending.

*§6:*

> As v0.1, with two clarifications:
>
> - **P1a/P1b (out-of-sample):** "evaluated out-of-sample" follows the §4.3 T2 standard — framed and evaluated as a test. In-sample R² never qualifies.
> - **P3 (sensitivity analysis):** "results **shown**" means numeric, tabular, or graphical results reported under the alternative specification, dataset, or input. A textual assertion that an unreported alternative gave similar results does not qualify. Worked example: coefficients reported for two calibration windows in a table, or a result plotted under two alternative input reconstructions, each qualifies.
> - P2a, P2b, P4, P5 (era-conditional), P6, P7 unchanged (P7's exclusion of self-derived nulls unchanged).

*§7:*

> Unchanged from v0.1 (window +8 years; indexed sources; A1–A4; conditional analysis). r8 (admissibility of DOI'd open-review comments) remains pending.

*§8:*

> Unchanged (S1–S5; Hyland lexicons pinned at freeze; S3 scope: article body including in-article appendices, excluding separate SI; S1/S2/S5 text scope to be fixed at freeze).

*§10:*

> As v0.1: pinned model and version; identical prompt containing only this codebook and the paper text (plus, for equivalence testing, the fixed claim list); 3 independent runs per paper; item-level majority; disagreement rate logged as the instability metric; page anchors mandatory; transcripts archived; 10% human spot-audit; adversarial audit invited. The equivalence harness (v2) is the reference implementation.

*§11 and §12, headings:*

> `## 11. Legibility audit — unchanged.`
>
> `## 12. Validity checks — unchanged.`

*§13, first paragraph:*

> As v0.1 (author-cluster permutation; max-T across the three primaries; cluster-bootstrap effect sizes; instability reported), plus:

*§14, heading:*

> `## 14. Threats and limitations — as v0.1, plus: single-item scores carry ~10% scorer test-retest noise (measured); inference is designed to run on majority-vote composites over an author-clustered sample, where this noise attenuates rather than biases (non-differential by construction when one model scores all papers).`

*§15, heading:*

> `## 15. Versioning and freeze rules — unchanged (v1.0 freeze before confirmatory sampling; post-freeze amendments logged with sensitivity analysis).`

*§16, last line:*

> **v0.1-r1 … r4** — as logged in v0.1 (E1b; P1a/b split; P2a/b split; normative flag).

*Appendices A–C:*

> As v0.1 (worked examples; Benestad coverage map; pinned-instrument stubs), with one note on A.6: under v0.2, FR11's closing forward-looking clause is handled by Index F rather than Index C. Worked examples predate v0.2 rules; where a v0.2 rule speaks, the rule governs.

### D.5 For sign-off

*Outcome, 2026-11-30.* Study collaborators accepted the points as set out. v0.3 is the codebook of record (point 1). Part I is the text of §3 to §8 and is changed directly, under the rule in "Names and numbers"; r32 is not enacted with it and is to be decided with r34 and r35 (point 2). Part I's heading stays (point 3), and the differences of D.2 stand (point 4). Points 5 to 8 say what is open, and each is left open.

1. **v0.3 as the codebook of record.** Whether this file with Part I takes the place of v0.2 read with v0.1. If it does, the status line changes and v0.1 and v0.2 become history.
2. **Part I as the text of §3 to §8.** The strip NOTES say "The strip is derived, not canonical. Regenerate it whenever `paper-behavior-codebook_v0.1.md` or `_v0.2.md` changes." v0.3 turns that round: Part I is the text, and it is changed directly, as a new versioned file ("One text, one place", above). That is the layout candidate r32 proposes. It does not by itself enact r32, which is a rule about what a scorer is sent and stands in §10 as it did. Whether to enact r32 with v0.3 is a separate decision.
3. **Part I's heading.** It still reads "(v0.2, operational)". It is left so because the heading is part of every prompt on record, and changing it is a change of payload. It can change with the next change to a rule.
4. **The differences in D.2.** Each stands as Part I has it, since that is what scorers were sent. Restoring the codebook's wording at any of them is a change of payload.
5. **P5 and PRAC (r17).** §6 and §9 still disagree. Not resolved.
6. **§10.** Three of its statements do not describe the pilot work since 2026-11-28 (r28, r29, r32, r34, r35). Not changed.
7. **The spot-audit in §10.** It named one person and now names study collaborators. r20 would re-scope it.
8. **§9's last sentence and §14's added sentence.** r25 and r24 would replace them. Not changed.
