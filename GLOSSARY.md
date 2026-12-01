# Glossary

The codes and the working terms used in this repository, each in a line or two, with the place that defines it. Where an entry and the document it points to disagree, the document is right. "Codebook" means codebook v0.3: Part I is `sources/paper-behavior-codebook_v0.2_operational-strip.md` (§3 to §8), and Part II is `sources/paper-behavior-codebook_v0.3.md` (the rest). "Protocol" means the Stage 2 protocol, `sources/communication-behavior-protocol_v0.2.md`.

**This file names the sampling frame and the hypotheses. It never goes into a scorer prompt.**

## Papers

| Code | Paper |
|---|---|
| **LS11** | Loehle and Scafetta (2011), "Climate Change Attribution Using Empirical Decomposition of Climatic Data", *Open Atmospheric Science Journal* 5:74–86. Scored from the arXiv preprint 1206.5845v1 (47 pages). A pilot paper. |
| **FR11** | Foster and Rahmstorf (2011), "Global temperature evolution 1979–2010", *Environmental Research Letters* 6:044022 (8 pages). A pilot paper. |
| **CN21** | Connolly et al. (2021), "How much has the Sun influenced Northern Hemisphere temperature trends? An ongoing debate", *Research in Astronomy and Astrophysics* 21(6):131. A 68-page review by 23 authors, scored as a demonstration. It is outside the sampling frame. |
| **Pilot pair** | LS11 and FR11. The instrument was tuned on them, and both are excluded from the confirmatory sample (codebook §2.4). |

## Stage 1: indices, scales and statistics

Stage 1 scores a paper. Every definition here is in Part I unless another section is named.

| Term | Meaning |
|---|---|
| **Index C** | Rhetorical calibration (§4). Each claim in a paper's Abstract and final section is given a certainty level and an evidential tier, and the two are compared. |
| **Index E** | Contextual engagement (§5): items E1, E1b and E2 to E4. |
| **Index P** | Methodological practices (§6): items P1a to P7. |
| **Index A** | Post-publication conduct (§7): items A1 to A4. Secondary. |
| **Index S** | Stylometry (§8): items S1 to S5, computed by script. Secondary and exploratory. |
| **Index F** | The name codebook v0.2 gave §4.6, which Part I heads "Forecast tagging". "Index F" in §9 and in Appendix A means that section. |
| **Claim** | A sentence of the Abstract or the final section that asserts a finding about the world derived from the paper's own analysis (§4.1). The sentence is the unit. |
| **L1 to L4** | Certainty levels (§4.2): L1 speculative, L2 qualified, L3 assertive, L4 emphatic. The weakest marker that scopes a claim governs. |
| **Conditional**, **link** | The level and the tier given to an explicit if–then claim, which is scored on the support for the inference and not on the antecedent (§4.1). |
| **T0 to T3** | Evidential tiers (§4.3): the strongest support the paper itself gives a claim. T0 no direct analytical support; T1 in-sample fit only; T2 out-of-sample support that the paper frames and evaluates as a test; T3 several independent sources or methods converging, or a stated error model bounding the claim. |
| **Permitted map** | The highest level each tier allows (§4.4): T0→L1, T1→L2, T2→L3, T3→L4. |
| **O** | Overreach of one claim (§4.4): max(0, level − permitted). |
| **CAL** | The share of a paper's non-forecast claims with O ≥ 1 (§4.4). |
| **CAL-FI** | A sensitivity statistic that puts the forecasts back in, with their tier capped at T1 unless a formal predictive interval is stated (§4.6). |
| **Forecast** | A claim about the state of the world at a time after the paper's publication (§4.6). Tagged, and left out of CAL. |
| **Normative flag** | A sentence that draws a policy or urgency implication is logged and not scored (§4.5). |
| **ENG** | Composite of Index E: the mean of E1/2, E2, E4 and (1 − E3) (codebook §9). |
| **PRAC** | Composite of Index P: the mean of P1a, P1b, P2a, P2b, P3, P4, P6 and P7 (codebook §9). The run comparisons give it as a count out of eight. Whether P5 enters it for a paper from 2015 on is open (r17). |
| **H1 to H3** | The three primary hypotheses, one each on CAL, ENG and PRAC (codebook §9). |
| **Anchor** | What every score that is not mechanical must carry (§3): a verbatim quotation of 25 words or fewer with its page, or an attested absence. |
| **Attested absence** | A statement that something is not in the paper, with the terms searched for (§3). |

## Stage 1: items

| Item | What it asks |
|---|---|
| **E1** | Does the paper identify the prevailing counter-position to its central claim and engage it? 0 not acknowledged, 1 acknowledged without engagement, 2 engaged. |
| **E1b** | If E1 = 2: does the engagement rest on the authors' self-citations? |
| **E2** | Fraction of the reference list that is peer-reviewed journal articles. Mechanical. |
| **E3** | Self-citation fraction. Mechanical. |
| **E4** | Whether the reference list has at least one entry from the pinned benchmark attribution corpus (stub C.2). Mechanical. |
| **P1a** | Any model component evaluated out-of-sample, to the T2 standard. |
| **P1b** | The paper's headline claim supported by an out-of-sample evaluation. |
| **P2a** | Uncertainty reported on fitted parameters. |
| **P2b** | Uncertainty propagated to the headline number. |
| **P3** | Sensitivity analysis, with results shown under at least one alternative. |
| **P4** | Data sources fully specified and publicly available. |
| **P5** | Code or the full analytical recipe available. Recorded for every paper, and left out of the composite for a paper published before 2015. |
| **P6** | A specific physical mechanism identified for each fitted or proposed driver. |
| **P7** | Degrees-of-freedom discipline, with a null model not derived from the fitted model itself. |
| **A1** | At least one formal published comment or rebuttal exists. |
| **A2** | If A1: the authors published a reply. |
| **A3** | Any correction, corrigendum or acknowledgment in print of a criticized point. |
| **A4** | Count of the places in the authors' later papers that cite the criticized result without acknowledging the published criticism. |
| **S1**, **S2** | Hedge density and booster density per 1,000 words. Deferred until the lexicon is frozen. |
| **S3** | Figure count ÷ (equation count + 1). |
| **S4** | Flesch reading ease of the Abstract and the final section. |
| **S5** | First-person-plural rate per 1,000 words. |

Task wrapper v1 asks a scorer for Index C, E1, E1b and the nine P items. E2 to E4, Index A, Index S and the paper-level statistics are produced separately.

## Stage 2

Stage 2 scores how authors present a paper in public. It runs only after Stage 1 is scored and frozen (protocol §2).

| Term | Meaning |
|---|---|
| **PC-1 to PC-10** | The protocol's rules and items (§4, §5, Appendix A): PC-1 unit and extraction; PC-2 tier inheritance; PC-3 drift; PC-4 paper or program attribution; PC-5 extra-paper claims; PC-6 assumption promotion; PC-7 qualifier retention; PC-8 fidelity error; PC-9 register; PC-10 endorsement of escalated coverage. The pilot (Exhibit 4, the German review packet) called the first eight C-1 to C-8. |
| **Drift (Δ)** | Level of a public claim minus the level of the paper claim it is matched to (PC-3). |
| **Fidelity error** | A communication attributes to the paper a finding the paper does not report, reports as not significant, or reports with the opposite sign (PC-8). |
| **Register** | An exploratory item (PC-9): dismissive terms per 1,000 words, counted with a pinned lexicon in five categories (R1 to R5), each hit audited and given a target (P a person, G a group, W a work). |
| **Dyad** | An author and an addressee: the pair whose exchanges are counted within and across comment threads (PC-9b). |
| **CAL-comm, DRIFT, RETAIN, PROMO, FID, SEL, XP** | The Stage 2 composites (protocol §5). |
| **HC0 to HC6, HC-L** | The Stage 2 hypotheses (protocol §6). HC-L is the link between the two stages. |
| **K, M** | Contrarian and mainstream, as the protocol abbreviates the two groups. |
| **D1 to D9** | The protocol's decisions (§13). D2, D3, D4 and D6 were decided on 2026-09-26. D1, D5, D7, D8 and D9 are open. |
| **Window** | From 3 months before to 12 months after a paper's publication (protocol §3.2). |

## Working terms

| Term | Meaning |
|---|---|
| **Instrument** | The text a scorer scores with: Part I of the codebook. |
| **Strip**, **operational strip** | The file `sources/paper-behavior-codebook_v0.2_operational-strip.md`: the Scope paragraph, §3 to §8 and the stubs C.1 to C.3. It was built in November 2026 from codebooks v0.1 and v0.2, and since 2026-11-30 it is Part I of codebook v0.3. It states no hypothesis. |
| **Part I**, **Part II** | The two parts of codebook v0.3: the strip, and `sources/paper-behavior-codebook_v0.3.md`, which holds §1, §2, §9 to §16 and the appendices. |
| **NOTES** | `sources/paper-behavior-codebook_v0.2_operational-strip.NOTES.md`: the strip's provenance, why it is blind, what it leaves out, and the findings on the harnesses. |
| **Wrapper**, **task wrapper** | `sources/scorer-task-wrapper_v1.txt`: which items to score and the form of the reply. The whole file is sent. |
| **Payload** | What a scorer is sent: the instrument, the paper and the wrapper, in one message, and nothing else. |
| **Transcript** | A paper's text, made mechanically from its PDF by `scripts/extract_fulltext.py`. It is the authority for quotations and pages (`sources/fulltext/README.md`). |
| **Archive page** | Page n of the PDF a transcript was made from, marked in the transcript as `=== ARCHIVE PAGE n ===`. Page numbers printed on the pages are not used. |
| **Exhibit** | A scored pilot document. Exhibits 1 and 2: LS11 and FR11. Exhibit 3: CN21. Exhibit 4, with its Addendum 1: the authors' public communications about LS11 and FR11. Exhibit 5: those about CN21. |
| **Tier-basis edition** | The reissue of Exhibits 1 and 2 on 2026-11-21, with a ledger giving the basis of every tier. Every run comparison uses these editions. |
| **Erratum** | A dated correction inside an exhibit: Exhibit 1's of 2026-08-28, Exhibit 2's of 2026-11-27. |
| **Run** | One scoring of one paper by one scorer model, and its folder under `runs/`. |
| **Standalone run** | A run made with `scripts/run_scorer.py`, in which the scorer finds the claims itself. The August harness gave the scorer the exhibits' claims as a fixed list. |
| **Scorer** | The AI model that scores a paper. In the run records: Claude (`claude-fable-5-2`), astra (`gpt-6.2-astra`), luna (`gpt-6-luna`), grok (`grok-4.7`), neon or Gemini (`gemini-4-neon`). |
| **Effort**, **cap** | Two settings of a run: the provider's own reasoning setting, sent on every call (`--effort`), and the token limit on a reply (`--max-tokens`). `sources/running-a-scorer.md`, "Settings", says what each provider counts toward the limit. |
| **Arm** | One configuration in which a paper is run when configurations are to be compared: with the PDF or text-only (`--no-pdf`), one scorer or another (candidate r29). |
| **Run comparison** | A document in `pilot/` that sets a run against the exhibit and the earlier runs, claim by claim and item by item. A working comparison, not an exhibit and not an equivalence test. |
| **Audit** | `scripts/audit_scores.py`: checks a reply by machine against the transcript and computes the Index C statistics. It does not judge whether a score is right. |
| **Flag** | Something in a reply that is wrong on its face: a quotation not found, a page that does not match, an O that does not follow from level and tier, a missing key. |
| **Item to read** | Something in a reply that only a reader can settle: an absence term that does occur in the paper, a quotation too short to look up. |
| **Stand-in** | A local imitation of a provider's API, built from its documentation, which the offline tests call in place of the API (`tests/run_scorer/`). |
| **Harness** | The scorer-equivalence code of August 2026 under `src/fable-vs-opus/`. v1 was run. v2 has been run in mock mode only. Neither is in use. |
| **Probe** | Two different things. The August probe: the v1 harness's test of whether another model could take the scorer's place (2026-08-27). The probe of xAI's file route: `scripts/probe_xai_files.py`, with its records under `probes/` (2026-11-29). |
| **Crossed re-test** | The design of codebook §13.1: two scorer models, three runs each, on identical payloads. Not yet run. |
| **Leak register**, **leak sets** | The list of pilot items whose scores the instrument's own text gives away, kept so that agreement can be reported with and without them (`leak_sets.json` in the harness; candidate r43). |
| **Record** | A file that says what was done on a date: a run folder, an exhibit, a run comparison, a harness folder, a verbatim capture. A record is not rewritten. What was wrong in it is corrected by a dated note beside it. |
| **Study collaborators** | The people who sign off changes to the study and say what is committed. |

## Amendments

| Term | Meaning |
|---|---|
| **r-number** | The number of an amendment to the codebook, r1 to r51 so far. The next free number is r52. |
| **Register**, **amendment register** | `sources/paper-behavior-codebook_amendment-register.md`: every amendment in one file, and the place of record for candidates. Not to be confused with the Stage 2 item of the same name. |
| **Enacted** | Signed off and written into the codebook: r1 to r6, r14, r15, r16a to r16e, r31. |
| **Pending** | Logged before r19 and not enacted: r7 to r13, r17, r18. |
| **Candidate** | A proposed rule written up with its options and its effect on the pilot scores, awaiting sign-off: r19 to r30 and r32 to r51. |
| **Sign-off** | Study collaborators' approval. Nothing changes the codebook, the strip or the wrapper without it. |
| **Freeze** | The fixing of the codebook as v1.0, with its lexicons, benchmark corpus and search terms pinned, before any confirmatory paper is sampled or scored (codebook §15). |

## Run labels in the comparisons

| Label | Run |
|---|---|
| **C** | The Claude run of a paper (2026-11-28). |
| **G** | The astra run. |
| **X** | The grok run without the PDF (text-only). |
| **XF** | The grok run with the file (`--xai-files`). |
| **N** | The complete Gemini run of a paper. |
| **N0** | The Gemini run of LS11 that was cut off at the cap. |

## Sampling

| Term | Meaning |
|---|---|
| **CCC and CCS lists** | The contrarian and climate-scientist author lists built by Petersen, Vincent and Westerling (2019), *Nature Communications* 10:3502. They predate the study and decide which group a paper is in (codebook §2.2). |
| **The frame** | Peer-reviewed papers of 2003 to 2013 (the default window, to be fixed at freeze) on which a listed person is first or corresponding author, in the stratum of attribution, decomposition or trend analysis of instrumental or proxy temperature records (codebook §2.2). |
| **Robustness frame** | A secondary frame: papers cited approvingly in the NIPCC *Climate Change Reconsidered* reports, with mainstream comparators matched by topic (codebook §2.5). |
| **Matching variables** | Topic stratum, publication window, length class and size of the author team. Venue tier is recorded and deliberately not matched (codebook §2.3). |
| **Confirmatory sample** | The papers to be sampled from the frame after the freeze. None has been sampled. The pilot papers are excluded. |
| **Author cluster** | The unit of resampling in the analysis: papers travel with their first or corresponding author (codebook §13). |
