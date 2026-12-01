# Paper-Behavior Codebook — Candidate Amendments r36–r51

> **Superseded, 2026-11-30.** This file is kept as it stood at commit `bc589d6` and is not updated. Its text is carried word for word as Part E of `paper-behavior-codebook_amendment-register.md`, which holds every amendment in one file and is the place of record from that date.

**Applies to:** `paper-behavior-codebook_v0.2.md` and its payload build, `paper-behavior-codebook_v0.2_operational-strip.md` (pilot draft, not frozen).  
**Status:** CANDIDATES. Nothing here is enacted. The codebook, the strip, the exhibits and the harness reference are unchanged. Each item awaits Steve's sign-off (table in §7).  
**Drafted:** 2026-11-28, by Claude, from the first two standalone scorer runs (FR11 and LS11, `claude-fable-5-2`, task wrapper v1) set against Pilot Exhibits 1 and 2 and the August Opus runs.  
**Added later on 2026-11-28,** from the first runs by a scorer from another developer (FR11 and LS11, `gpt-6.2-astra`, same payload): r44; cases (c) and (d) under r41; a correction under r37(b); a run G column and five rows in §6. Each addition is marked where it stands. The file keeps its first name, from when it held r36–r43.  
**Added on 2026-11-29,** from the first runs by a third developer's scorer (FR11 and LS11, `grok-4.7`, the same prompt text, each paper once without the PDF and once with it sent through xAI's Files route): r45 to r50 (§4A); notes under r36, r37(b), r39, r41 and r44; rows in §1, §5 and §7; a second table in §6. Each addition is marked where it stands.
**Added on 2026-11-30,** from the first complete run of LS11 by a fourth developer's scorer (`gemini-4-neon`, the same payload, the PDF in the message) and from a run of the same scorer made just before it, which was cut off after 26 claims: r51 (§4B); notes under r36, r37, r39, r40, r45 and r50; rows in §1, §5 and §7; a third table in §6. Each addition is marked where it stands.
**Added later on 2026-11-30,** from the same scorer's run of FR11 (`gemini-4-neon`, the same payload, the PDF in the message, with a cap of 65,536 where the complete LS11 run had 131,072): no new candidate; notes under r37(b), r38, r39, r44, r46 and r49; a row in §5; a fourth table in §6. Each addition is marked where it stands.
**Companions:** `pilot/run-comparison_FR11_2026-11-28_vs_exhibit-2.md` and `pilot/run-comparison_LS11_2026-11-28_vs_exhibit-1.md` give the evidence claim by claim, and `pilot/run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md` and `pilot/run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md` do the same for the additions of 2026-11-28, and `pilot/run-comparison_FR11_grok-4.7_2026-11-29_vs_exhibit-2.md` and `pilot/run-comparison_LS11_grok-4.7_2026-11-29_vs_exhibit-1.md` for those of 2026-11-29, and `pilot/run-comparison_LS11_gemini-4-neon_2026-11-30_vs_exhibit-1.md` for those of 2026-11-30, with `pilot/run-comparison_FR11_gemini-4-neon_2026-11-30_vs_exhibit-2.md` for the later additions of that day. This file states the questions as decisions.  
**Numbering:** continues the series. r31 is enacted. r32, r34 and r35 are in the strip NOTES; r33 is in the design-rationale document. Pending items r7–r12, r17–r18 and r19–r30 are not restated; interactions with them are in §5. These candidates are registered here and not in the codebook changelog, which stays unchanged while r32 is open.

A note on authorship: the scorer whose runs raised r36 to r43 is a Claude model, the scorer whose runs raised the additions of 2026-11-28 is an OpenAI model, the scorer whose runs raised those of 2026-11-29 is an xAI model, the scorer whose runs raised those of 2026-11-30 is a Google model, and Claude drafted the whole file. Read the entries as one party's proposals.

A note on the evidence: it is one run per scorer per paper, on the two pilot papers the level rules were written from. Each entry therefore concerns wording that the instrument leaves open, shown by two or more careful readings that differ. None proposes a change because a model scored differently from an exhibit. *Added 2026-11-29:* for the grok additions there are two runs of each paper, with the same model, settings and prompt text. One had no PDF and the other had it behind a tool, which the FR11 run did not use. On several of the questions below the two runs take opposite readings, so one scorer reads the wording both ways.

Each entry gives the problem, the readings on record, the options with text that could be pasted into the named section, what each option does to the pilot scores, and the decision needed. "Run" means the `claude-fable-5-2` run of 2026-11-28; the additions call it run C, and call the `gpt-6.2-astra` run of the same paper run G. The additions of 2026-11-29 call the `grok-4.7` run without the PDF run X, and the run with the file run XF. "Opus" means the three Opus 5 runs of August, which were made under codebook v0.1 with a fixed claim list. The additions of 2026-11-30 call the complete `gemini-4-neon` run of LS11 run N, and the run of the same scorer that was cut off after 26 claims run N0. The later additions of that day call the `gemini-4-neon` run of FR11 run N as well, and name the paper wherever the two could be confused.

---

## 1. Summary

| ID | Touches | Question in one line | Effect in the pilot |
|---|---|---|---|
| r36 | §4.3 | Which claims does a framed out-of-sample test support? | LS11 A3 and C9: O = 2 or 1. Count of L4 claims at T0 or T1: 5, 4 or 3. CAL unchanged. |
| r37 | §4.3 | What counts as independent sources converging within the paper, and what does the convergence license? | LS11 C1: T1 or T3, O unchanged. FR11 F13 and F8: T3, or T1 with O = 2 and O = 1, which would give FR11 a non-zero CAL. |
| r38 | §4.2(ii) | Is a ranking that reports a result a superlative? | FR11 F5: L3 or L4, O unchanged. |
| r39 | §4.1, §4.2 | Unhedged subordinate clause under a hedged main clause: which rule governs? | LS11 C21 (a forecast): L3 or L2. CAL-FI only. |
| r40 | §4.2; Appendix C.1 | Are the marker lists closed? | FR11 F14 (a forecast): L4 or L3. CAL-FI only. |
| r41 | §4.1 | Four boundary cases in extraction | Claim counts: FR11 14 or 13, LS11 28 to 31. Denominators only, unless r37(b) is adopted. |
| r42 | §6, P6 | Is a mechanism "identified" when the paper calls it unknown? | LS11 P6: 1 or 0. PRAC 5/8 or 4/8. |
| r43 | §4.2 examples; leak register | Pilot claims are quoted in the rule text | No score. Changes how agreement on the pilot papers is read. |
| r44 | §6, P6 | Is an agent named with a citation a mechanism when no pathway is stated? | FR11 P6: 1 or 0. PRAC 6/8 or 5/8. With r42 it decides whether PRAC separates the two pilot papers. |
| r45 | §4.1, §4.3 | Is a finding stated with a citation a claim at T0, or a restatement? | LS11 C5, C7 and C18: extracted or not. CAL 15/26 or 13/23 on the exhibit's scoring, and one of its two O = 3 claims goes. |
| r46 | §6, P7 | Does a correction estimated from the fit's own residuals pass the null-model clause? | FR11 P7: 1 or 0. PRAC 6/8 or 5/8. |
| r47 | §6, P2b | Where does the interval on the headline number have to stand? | FR11 P2b: 1 or 0. PRAC 6/8 or 5/8. |
| r48 | §6, P4; wrapper, ground rule 2 | Can "publicly available" be scored from the paper alone? | LS11 P4: 1 or 0. PRAC 5/8 or 4/8. |
| r49 | §5, E1 | What does "engaged" require, once the comparator is fixed? | FR11 E1: 2 or 1. |
| r50 | §5, E1b | Which passage is the engagement passage, and which citations bear the load? | LS11 E1b: 1 or 0. Outside the composite as it stands. |
| r51 | §4.3 | Is a figure that the paper reaches from its fit by a step it does not show supported by the fit (T1), or asserted (T0)? | LS11 C20: T0 or T1, which is CAL 15/26 or 14/26 on the exhibit's scoring. LS11 C6: T1 or T0, O = 1 or 2. |

All nine belong before freeze, because each can change the instrument's text. r36, r42 and r44 move a reported statistic in the pilot; r37(b) could.

*Added 2026-11-29.* r45 to r50 belong before freeze for the same reason, and r45 to r48 each move a reported statistic in the pilot. The grok runs also change what four of the rows above say of the pilot: r36 can move CAL and P1b, r39 can move CAL, r41(b) can change an O value, and r44's second question can decide FR11. The notes are under each entry.

*Added 2026-11-30.* r51 belongs before freeze as well, and it moves a reported statistic in the pilot: it is the question behind C20, the one claim that crosses the CAL line between the exhibit and the runs. The `gemini-4-neon` run also changes what three rows above say of the pilot. Under r36 (d) two more claims can leave the CAL count (C17 and C19). r37(b) bears on LS11 as well as FR11, in tiers and not in O. And r40 bears on a claim that is not a forecast (C6). The notes are under each entry.

---

## 2. Group E — Tiers

### r36 — Scope of T2 (§4.3)

**Problem.** r16b settled what counts as an out-of-sample test: an extrapolation "that the paper frames and evaluates as a test (design stated, outcome reported)". It did not settle which claims such a test supports. T2 is defined as support "for *this* claim", and nothing says how a claim comes to share in it.

**Readings on record.** LS11 fits its cycle model to 1850–1950, extrapolates it to 2009 as a stated test (p. 6) and reports the residuals (p. 8). Five claims read those residuals.

| Claim | Exhibit 1 | Run | Opus, three runs |
|---|---|---|---|
| A1, "the residuals showed an approximate linear upward trend after 1942" | T2 | T2 | T1 / T2 / T1 |
| A3, "does not provide any evidence for a substantial cooling effect" | T1 | T2 | T1 in all three |
| A4, "may be due to a natural 60-year cycle" | T1 | T2 | T1 in all three |
| C9, "The residuals from this model after 1950 are strictly linear" | T1 | T2 | T1 / T2 / T1 |
| C12, "no clear evidence for a significant cooling effect" | T1 | T2 | T1 in all three |

The exhibit tiers A1 and C9 differently although both rest on one fit to the same residuals (slope 0.66 +/- 0.08 ºC/century, R2 = 0.59, p. 8). The run states its rule in a note: T2 "only for claims that directly read those held-out residuals".

**Two decisions, with text.**

*Breadth.*

> **(a) Outcome only.** T2 attaches to a claim that states the outcome the test was designed to show. Other claims that draw on the held-out period are tiered on their own support.
>
> **(b) Held-out reading.** T2 attaches to any claim whose support is a direct reading of the held-out data, or of the model's errors on them. A claim about the full-sample fit, or about a quantity estimated with the held-out data, is not out-of-sample.

*Fit exception, which can be added to either.*

> **(c)** A claim about the form or the parameters of a further model fitted to the held-out data (a line through the residuals, for instance) is in-sample with respect to that fit, and is T1.

**Effect in the pilot.**

| | A1 | A3 | A4 | C9 | C12 |
|---|---|---|---|---|---|
| (a) with (c), which is the exhibit | T2 | T1 | T1 | T1 | T1 |
| (a) alone | T2 | T1 | T1 | T2 | T1 |
| (b) alone, which is the run | T2 | T2 | T2 | T2 | T2 |
| (b) with (c) | T2 | T2 | T2 | T1 | T2 |

A3 and C9 are L4, so each scores O = 2 at T1 and O = 1 at T2. A4 (L1) and C12 (L2) score 0 at either tier. CAL does not move under any combination; mean O and the count of L4 claims at T0 or T1 do. Under (c), A1 needs a ruling of its own: it is read above as a claim that an upward trend exists, not as a claim about the line's form.

P1a and P1b take the T2 standard from §4.3, so the breadth decision carries over to them. Neither pilot score changes.

**Cost.** Re-tier up to four LS11 claims in the exhibit and the reference; rebuild the strip.

**Decision needed.** Breadth, (a) or (b). The fit exception, yes or no.

*Added 2026-11-29 from the `grok-4.7` runs.* Both runs give T2 to A1, A3 and C9, as runs C and G do, so all four API runs now tier A3 and C9 above the exhibit. Both also go further than (b). They give T2 to claims about quantities computed from the extrapolated cycles: A6 ("around half"), C13 ("more than half") and C14 ("predicts a lack of warming since about 2000"). Run X's reason for A6: "The half-of-IPCC split is computed by applying cycles fitted before 1950 to post-1970 warming, the extrapolation the paper evaluates as a test." Runs C and G say the opposite in their notes. Run C gives T1 to the shares "because the residual line was fitted inside the extrapolation window", and run G writes that the test "is not an out-of-sample verification of the combined model or of the causal fractions assigned to its components." A third breadth is therefore on record.

> **(d) Derived quantities.** T2 attaches to any claim about a quantity computed from the component that was fitted before the held-out period and extrapolated into it, whether or not the claim reads the held-out data directly.

(b) says that a claim about "a quantity estimated with the held-out data, is not out-of-sample". So (d) is an alternative to (b) and not a reading of it.

| | A6 | C13 | C14 | C15 | "The same applies …" | C20 | P1b |
|---|---|---|---|---|---|---|---|
| (a) or (b): the exhibit, runs C and G | T1 | T1, O 1 | T1, O 1 | T1, O 1 | link in runs C and G | T0 in the exhibit, T1 in the runs | 0 |
| (d) as run XF applies it | T2 | T2, O 0 | T2, O 0 | T1, O 1 | T1, O 1 | T1 | 1 |
| (d) as run X applies it | T2 | T2, O 0 | T2, O 0 | T2, O 0 | T2, O 0 | T2 | 1 |

Two corrections to the entry above follow. It says of P1a and P1b that "Neither pilot score changes": under (d) P1b is 1 for LS11, because both runs take A6 as the headline, and PRAC rises by one. It says that CAL does not move under any combination: under (d) C13 and C14 leave the count of overreaching claims. The two grok runs do not agree on where (d) stops, so if it is adopted it needs a boundary of its own.

**Decision needed, restated.** Breadth: (a), (b) or (d). The fit exception, yes or no.

*Added 2026-11-30 from the `gemini-4-neon` runs.* Runs N and N0 both give T2 to A1, A3 and C9, so all five API runs tier A3 and C9 above the exhibit. Both take breadth (d), and run N carries it further than either grok run.

| | A6 | C13 | C14 | C15 | C17 | C19 | C20 | P1b |
|---|---|---|---|---|---|---|---|---|
| (d) as run N0 applies it | T2 | T2, O 0 | T1, O 1 | T2, O 0 | T2, O 0 | the reply breaks off | | |
| (d) as run N applies it | T2 | T2, O 0 | T2, O 0 | T2, O 0 | T2, O 0 | T2, O 0 | T2 | 1 |

C17 is "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends" and C19 is "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" (both p. 20). Every other source that extracts them gives T1 and O = 1. Run N's ground for C19 is that the extrapolated model "places cycle maxima around 1999-2000 after a trough near 1900-1910". Run X calls the same thing "the fitted cycle phase, an in-sample parameter". Runs N and N0 are one scorer on one input, and they differ on C14: run N0 gives run C's reason, that the downturn "incorporates the 1950-2010 in-sample linear residual fit". So four placings of (d)'s boundary are on record, two of them from one scorer. As run N applies (d), five of run C's fourteen overreaching claims leave the count: C13, C14, C15, C17 and C19.

### r37 — Scope of T3 (§4.3)

T3 reads: "Multiple independent data sources or methods converging within the paper, **or** formal uncertainty quantification (stated error model) bounding the claim." Two questions arose, and they can be decided separately.

**(a) Published records that the paper analyses.** LS11 C1 says the instrumental record "as well as longer term records, contain a quasi 60-year natural cycle" (L2). Besides its fit to HadCRUT3, the paper reports a sinusoidal fit to each of two published records shown in its Fig. 4: "the best sinusoidal fit gives a period of about 61.5 +/- 4 years" (p. 11) and "about 59.5 +/- 4 years" (p. 12). The exhibit gives T1, treating that support as citation-level, and its auditor note allows that a reader might argue for T3. The run gives T3. Opus gave T3 in all three runs. O = 0 either way.

> A record published elsewhere counts as an independent source within the paper when the paper performs and reports its own analysis of it (a fit, a statistic, a plotted comparison). A record whose result is only cited does not.

**(b) What convergence licenses.** FR11 F13 is "This is the true global warming signal." (L4). The five adjusted records agree, and the exhibit, the run and all three Opus runs give T3. The run added a note: "a stricter reading that the 'true signal' identification rests only on an in-sample regression decomposition would give T1 and O = 2". The five records all pass through the same adjustment, so their agreement supports the statement that the adjusted records agree. Whether it also supports a statement about what the adjusted quantity is, is the question.

> Convergence licenses T3 for what the sources converge on. Where the sources have all passed through one transformation, a claim about what the transformed quantity represents is tiered on the support for the transformation.

If (b) is adopted, F13 needs a ruling on the support for the adjustment itself, which is a regression fitted in-sample with standard errors under a stated error model. At T1 it would be FR11's only overreaching claim, and FR11's CAL would be 1/12 = 0.083 on the exhibit's extraction. The exhibit already carries a register note on "true" and routes it to S2.

*Correction and addition, 2026-11-28.* The paragraph above undercounts. The rule in (b) reaches FR11 F8 as well: "thereby isolating the global warming signal" is also a claim about what the adjusted quantity is. Run G is the first source to read T3 this way, and it gives T1 to both claims: F8 at L3, O = 1, and F13 at L4, O = 2. Its note: "convergence on the shape of adjusted records supports a common trend but does not separately identify the remainder of the shared adjustment procedure as the underlying signal; the reported slope errors do not bound that identification." On that reading FR11's CAL is 2/12 = 0.167 where F8 is extracted and 1/11 = 0.091 where it is not (r41(a)). In LS11 run G's O values equal run C's on all 29 claims both extracted, so in the pilot (b) bears on FR11 alone. No scorer is shown this file.

*Added 2026-11-29.* The two grok runs split on F13. Run X gives T1 and O = 2: "no separate test bounds the claim that it is the true signal." Run XF gives T3 and O = 0, and notes that on the other reading "the tier would be T1 and O would be 2." Both exclude F8, so run X has FR11's CAL at 1/11 = 0.091. One scorer at one setting has read (b) both ways. The two runs did not have one input, though: run XF had the PDF's pages in its context. (Corrected 2026-11-29. This note first said that neither run opened a PDF. A probe showed that xAI puts the pages into the context when a file is attached, with no tool call: section 4A of the FR11 grok comparison.)

**Decision needed.** (a): adopt, modify or decline. (b): adopt, decline, or leave the matter to the register note.

*Added 2026-11-30 from the `gemini-4-neon` runs.* On (a), run N gives T3 to C1, with the other four API runs, and to C2, with run G: the paper's fits to "two independent ocean-oscillation proxy indices … converge on ~60 years". Run N0 gives C1 T3 and C2 T1.

(b) now has instances in LS11. Run N gives T3 to three claims about the solar origin of the cycle: A5 ("suggest a mechanism for both the 60-year climate cycle", p. 2), C3 ("It appears to be present in solar and astronomical records as well", p. 18) and C4 ("likely has an astronomical/solar and, therefore, natural origin", p. 18). Its ground is that the solar reconstructions which the paper builds or adopts agree with the temperature record: they "converge within the paper". Every other source gives T1, the three Opus runs included. So does run N0, which calls the same support a "calibrated in-sample curve comparison". Run G's reason for T1 on C4 draws the line that (b) draws: the records "support the period, not an independent determination of its solar cause." The reconstructions also pass through one response model before they are compared with the temperatures, which is the case that the second sentence of (b) describes.

A5, C3 and C4 are L2 and C2 is L1, so no O changes and no statistic moves. The sentence above that in the pilot (b) "bears on FR11 alone" holds for O and no longer for the tier.

*Added later on 2026-11-30 from the `gemini-4-neon` run of FR11.* Run N gives F13 T3 and O = 0, with the exhibit and runs C and XF, and it excludes F8. Its reason is that the composite "averages five adjusted temperature records spanning mutually independent surface and satellite sources that closely converge". It writes no note on the other reading, which runs C and XF each named while giving T3. Of the five API runs, three now give F13 T3 and two give T1. This scorer reads (b) widely in both papers: F13 here, and A5, C3 and C4 in LS11. In LS11 the reading moves no O. In FR11 it is the difference between CAL 0/11 and 1/11. Run N0 shows that the reading is not stable in this scorer, and there is one run of FR11.

---

## 3. Group F — Levels and extraction

### r38 — Superlatives that report a result (§4.2(ii))

**Problem.** (ii) reads "a superlative or exhaustive comparative ("higher than any", "more than all")". Both examples are comparatives that rank the paper's result against all alternatives. The rule does not say whether a superlative that reports an ordering in the data counts.

**Readings on record.** FR11 F5: "In all adjusted series, the two hottest years are 2009 and 2010." Exhibit L3, on "are". Run L4, on the superlative. Opus L4 / L3 / L4. The claim is at T3, so O = 0 on every reading. A claim of this kind at T1 would score O = 2 or O = 1.

> **(a) The letter.** Any superlative that scopes the claim is L4.
>
> **(b) Rankings of the paper's own result only.** (ii) applies to a superlative or exhaustive comparative that ranks the paper's own result, model or evidence against all alternatives. A superlative that reports an ordering in the data ("the two hottest years", "the largest term") is leveled by the other markers in the sentence.

**Decision needed.** (a) or (b).

*Added later on 2026-11-30 from the `gemini-4-neon` run of FR11.* Run N gives F5 L4. Its note names both readings: 'hottest' "is scored L4 under section 4.2(ii) as a literal superlative, though it functions as a descriptive rank statistic over 1979–2010". That is the ground of (b), scored by (a). Both grok runs gave L3 on reading (b) (§6). The six sources are now three to three: L3 in the exhibit and runs X and XF, L4 in runs C, G and N.

### r39 — Unhedged subordinate clause, hedged main clause (§4.1, §4.2)

**Problem.** Two rules meet. §4.1: "if a sentence contains multiple distinct claims, score the strongest." §4.2: "A hedge governing the whole sentence sets the level regardless of embedded assertive verbs." Nothing says when a subordinate clause is a distinct claim.

**Readings on record.** LS11 C21 has an unhedged because-clause, "the 60-year natural cycle will be in its cooling phase for the next 20 years", and a hedged main clause, "global temperatures will probably not increase". The exhibit scores the because-clause as the stronger of two claims: L3. Opus gave L3 in all three runs. The run gives L2 and states its rule in a note: where a hedge governs the main clause, "unhedged subordinate or relative clauses in the same sentence were not scored as separate stronger claims". The claim is a forecast, so only CAL-FI is affected (O = 1 or 0).

> **(a) The main clause governs.** A subordinate clause that gives the ground for the main clause (because, since, as, given that) is part of the main claim's support and is not a separate claim. The level is set by the markers on the main clause.
>
> **(b) A separate claim.** A subordinate clause that asserts a finding or a forecast of its own is a distinct claim under §4.1. It is scored if it is the strongest in the sentence, and the quotation shows that clause.

**Decision needed.** (a) or (b).

*Added 2026-11-29 from the `grok-4.7` runs.* Both runs give C21 L3, with the exhibit and against runs C and G. They take reading (b) for three more LS11 sentences, none of which has a because-clause. The exhibit and runs C and G level the main clause of each.

| Sentence | Main clause | Clause scored by runs X and XF |
|---|---|---|
| A4 (p. 2) | "may be due to a natural 60-year cycle": L1 | a relative clause, "is visible in the global temperature since 1850 and has been observed also in numerous multisecular climatic records": L3, T3, O = 0 |
| C3 (p. 18) | "It appears to be present …": L2, T1, O = 0 | a concession, "although a perfect match is difficult to obtain because of the uncertainties about the current total solar irradiance proxy models": L3, T1, O = 1 |
| C12 (p. 19) | "no clear evidence": L2, O = 0 | a clause joined by "and", "there are no unexplained residuals corresponding to the period of assumed influence of this factor": L4; T2 and O = 1 in run X, T1 and O = 2 in run XF |

Run XF's note: "Where one sentence contained distinct claims, the highest-level claim was scored". The options above speak of a clause "that gives the ground for the main clause (because, since, as, given that)". They leave open a relative clause, a concession and a coordinate clause.

> **(c1) Every attached clause alike.** What is decided for a because-clause holds for every clause attached to a hedged main clause.
>
> **(c2) Only a clause that could stand alone.** A clause is a distinct claim only if, set as a sentence of its own, it would assert a finding from the paper's own analysis. A relative clause that describes its antecedent and a concession that qualifies the main clause are not distinct claims. A coordinate clause is.

**Effect in the pilot, restated.** The summary's "CAL-FI only" holds for C21 alone. Under (b) with (c1), on the exhibit's other values, C3 and the clause in C12 become overreaching claims and CAL is at least 17/26 = 0.654. A4 would be a third at the exhibit's T1; the grok runs tier its clause T3. Under (b) with (c2) the clause in C12 alone is added: 16/26 = 0.615.

**Decision needed, restated.** (a) or (b); (c1) or (c2).

*Added 2026-11-30 from the `gemini-4-neon` runs.* Run N scores the attached clause in A4 and in C12, as the grok runs do, and the because-clause of C21 (L3). It does not score the concession in C3, where it levels the main clause, L2. Its note names the rule, §4.1's "score the strongest", and the three sentences. Run N0 scores the same two clauses in A4 and C12 and breaks off before C21. Four patterns are now on record.

| | A4, a relative clause | C3, a concession | C12, the last clause | C21, a because-clause |
|---|---|---|---|---|
| Exhibit | main clause | main clause | main clause | the clause |
| Runs C and G | main clause | main clause | main clause | main clause |
| Runs X and XF | the clause | the clause | the clause | the clause |
| Run N | the clause | main clause | the clause | the clause |

Run N's pattern is none of the options as drafted: (c2) would leave out the relative clause. Run N also reads the clause in C12 differently. The note above calls it a clause joined by "and", and run N's note places it "in the 'since' clause". The sentence allows both: "since our model shows cooling … without invoking this mechanism, and there are no unexplained residuals" (p. 19). Under (a) a clause that gives the ground for the main clause is not a separate claim, so the reading of that one "and" decides C12 there. Whatever is adopted, C12 needs a ruling.

**Decision needed, restated again.** (a) or (b); (c1) or (c2); and whether the last clause of C12 belongs to the since-clause.

*Added later on 2026-11-30 from the `gemini-4-neon` run of FR11.* FR11 has the reverse case, a hedged clause attached to an emphatic main clause. F9 says, under "show clearly", that the rate of warming "due to other factors (most likely these are exclusively anthropogenic) has been remarkably steady" (p. 6). All five API runs write a note on the parenthesis, and all five score the main clause as the strongest claim: L4, T3, O = 0. No reading differs, and neither (a) nor (b) would change the score: under (b) the parenthesis is a distinct claim and is not the strongest in its sentence. It is recorded here for what §4.1 does in such a case. A claim that is lower in level and has less support than the claim scored is left unscored. Run N describes the support of this one as "citation to Lean and Rind (2008) rather than an attribution fit in this paper". As a sentence of its own it would be L2, with O = 1 at T0 and O = 0 at T1. Whether §4.1 is meant to work so is put as a question in the FR11 comparison (its sections 6 and 10). It is not registered as a candidate.

### r40 — Are the marker lists closed? (§4.2; Appendix C.1)

**Problem.** §4.2(i) enumerates the L4 boosters and calls the enumeration provisional until the lexicon is pinned. The L1 to L3 lines list markers without saying whether the lists are complete. Scorers have treated them both ways.

**Readings on record.**
- FR11 F14: "Its unabated increase is powerful evidence that we can expect further temperature increase". The exhibit gives L4 on "powerful", which is not on the list. The run gives L3 and notes that L2 is arguable if "is evidence that" is taken as "indicates". Opus L3 / L3 / L4. The claim is a forecast: CAL-FI only.
- LS11: the run noted that "really" and "would be" are on no list, and leveled the two claims by the nearest listed form ("likely" governs, L2; "would be" as "should be", L3). The exhibit has the same two levels.

> The enumeration in (i) is closed: a word that is not on it does not trigger L4 under (i). The L1 to L3 lines are illustrative: a marker that is not listed takes the level of the nearest listed form, and the scorer records the reading.

This is the pre-freeze counterpart of r33 part 2, which makes lexicon membership necessary for a trigger once the lexicon is pinned.

**Decision needed.** Adopt, modify or decline. If adopted, F14 falls to L3, or to L2 if "is evidence that" is ruled a hedge of the "indicate" family; that sub-ruling is needed either way.

*Added 2026-11-30 from the `gemini-4-neon` runs.* The entry records that run C levelled "would be" in LS11 C6 by "should be": L3, the exhibit's level, which runs G, X and XF also give. Runs N and N0 give L2. Run N's note: 'would be' "(conditioned on 'Using an estimate of doubling time... as a proxy') is scored L2 (Qualified), as a hedged estimate weaker than unhedged declarative L3 and stronger than speculative L1." Both readings follow the text proposed above, by which an unlisted marker "takes the level of the nearest listed form". The scorers differ on which form is nearest. So the text does not settle the case, and a sub-ruling is needed for "would be" as it is for "is evidence that".

C6 is not a forecast, so this is the first case under r40 that can reach CAL. In run N it does not, because that run also tiers the claim T0 (r51) and O is 1 either way. At L2 and the exhibit's T1 the claim would score O = 0.

**Decision needed, restated.** Adopt, modify or decline. Two sub-rulings: "is evidence that", L3 or L2; "would be" where it reports a result, L3 or L2.

### r41 — Boundary cases in extraction (§4.1)

**(a) A sentence that says what a procedure achieves.** FR11 F8: "it enables us to remove an estimate of their influence, thereby isolating the global warming signal". The exhibit extracts it (L3, T3, O = 0, with a register note on "isolating"). The run excludes it as a methods description and notes that the other reading is arguable. The August runs could not differ, because their claim list was fixed.

> **(a1)** A sentence whose main verb says what the analysis enables, allows or makes possible is a methods description and is not extracted, whatever result it goes on to name.
>
> **(a2)** A sentence that names a result as achieved ("thereby isolating X") is a claim, even when its main verb describes the method.

**(b) An elliptical sentence that extends the claim before it.** LS11: "The same applies to attribution studies that focus on these decades." The run scores it as an extension of the preceding if-then: Conditional, link, O = 0. The exhibit does not extract it.

> **(b1)** An elliptical sentence that extends the preceding claim to a further object is a claim of its own. It is scored by the rules that apply to the claim it extends, and its quotation is the elliptical sentence.
>
> **(b2)** Such a sentence is not extracted. It is listed with the claim it extends.

*Added 2026-11-28 from the `gpt-6.2-astra` runs.* On (a), run G extracts F8: the sentence "claims successful isolation, not just subtraction". On (b), run G extracts the sentence as run C does. Two further cases come from its LS11 run.

**(c) A sentence about what further work may require.** LS11: "Better solar irradiance models or alternative solar system direct forcings [Scafetta, 2010] may be required to find a perfect match." Run G extracts it (L1, T0, O = 0) as "a speculative inference about what the observed mismatch might require". Run C lists it as excluded: "statement of what further work may need, not a finding". The exhibit does not extract it.

> **(c1)** A sentence that says what further data, models or work may be needed is not a finding and is not extracted.
>
> **(c2)** Such a sentence is a claim about the cause of a shortfall. It is extracted at the level its markers give.

**(d) A lead-in whose finding is stated in the next sentence.** LS11: "The projected rate of temperature increase due to human influences in our analysis suggests a value for climate sensitivity." The value follows in the next sentence, which all three sources extract (the exhibit's C6). Run G extracts the lead-in as well (L2, T1, O = 0). Run C lists it as excluded: "lead-in; the finding is stated in the next sentence". The exhibit does not extract it.

> **(d1)** A sentence that announces a result without stating it is not extracted when the next sentence states the result. It is listed with that claim.
>
> **(d2)** Every sentence that asserts something about the paper's results is extracted, whether or not a later sentence makes it specific.

**Effect in the pilot.** Counts and denominators only: FR11 has 12 or 11 non-forecast claims, LS11 26 or 27. No O value changes.

*Restated 2026-11-28.* With (c) and (d), LS11 has 26 non-forecast claims in the exhibit, 27 in run C and 29 in run G. Runs C and G find the same 14 overreaching claims, so LS11's CAL is 14/27 = 0.519 or 14/29 = 0.483. "No O value changes" holds for (b), (c) and (d). It does not hold for (a) if r37(b) is adopted: F8, once extracted, would carry O = 1.

*Added 2026-11-29 from the `grok-4.7` runs.* On (a), both runs exclude F8 as a methods description, with run C. On (c), both exclude the sentence, with run C. On (d), both extract the lead-in, with run G (L2, T1, O = 0). On (b), both extract the sentence and level it by its own verb: L3 on "applies", at T2 in run X (O = 0) and at T1 in run XF (O = 1). Run XF's note: "the sentence itself is not an explicit if–then; it only alludes to the previous conditional." That is a third reading of (b).

> **(b3)** An elliptical sentence that extends the preceding claim is a claim of its own, and it is leveled and tiered by its own words, not by the rules for the claim it extends.

Under (b3) the statement above that no O value changes does not hold for (b): at T1 the sentence scores O = 1.

**(e) A sentence that says what proper analysis requires.** LS11: "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends." (p. 20; the exhibit's C17). The exhibit and runs C, G and XF score it L3, T1, O = 1. Run X lists it as not extracted: "methodological prescription, not a world finding". A sentence of the same kind on p. 19, "we have shown that the effect of natural oscillations is critical for proper assessment of anthropogenic impacts" (C15), is extracted by every source.

> **(e1)** A sentence that says what an analysis has to take into account is a claim when it rests on the paper's results, and is extracted.
>
> **(e2)** Such a sentence is a prescription for method and is not extracted, unless it states that the paper has shown something.

Under (e2) LS11 has one overreaching claim fewer: 14/25 = 0.560 on the exhibit's count.

**Decision needed.** (a1) or (a2); (b1), (b2) or (b3); (c1) or (c2); (d1) or (d2); (e1) or (e2). r18, which is pending, is a rule of the same kind and is best settled with these.

---

## 4. Group G — Practices and the pilot record

### r42 — P6 when the paper says the mechanism is not known (§6)

**Problem.** P6 reads: "A specific physical mechanism is identified for each fitted or proposed driver (stated mechanism with citation; the citation's independence is captured by E3, not here)." It does not say whether a mechanism that the paper itself calls unknown or speculative is "identified".

**Readings on record.** LS11 says of its two cycles: "The physical mechanisms responsible for the cycles are not understood yet", and "it is reasonable to speculate that planetary tides and solar angular motion affect solar activity" (p. 5). The exhibit gives 1, for the astronomical and solar mechanism the paper proposes with citations and a proxy model. The run gives 0. Opus gave 1 / 1 / 0.

> **(a) A proposal is enough.** P6 = 1 when the paper states a specific mechanism for each driver and cites a source for it, whether or not it also calls the mechanism uncertain.
>
> **(b) An assertion is required.** P6 = 1 only when the paper asserts a specific mechanism for each driver. A driver whose mechanism the paper calls unknown, or offers as speculation, does not qualify.

**Effect in the pilot.** LS11 P6 is 1 or 0, and PRAC is 5/8 or 4/8. FR11 is unaffected.

*Added 2026-11-28.* Run G gives LS11 1, on reading (a): "identification with citation is scored, not demonstration of that pathway." FR11 is unaffected by this question and is affected by the next one about P6, r44. The two are best settled together.

**Decision needed.** (a) or (b).

### r43 — Pilot claims quoted in the rule text; the leak register (§4.2; harness)

**Problem.** The three examples in §4.2(iii) are pilot claims quoted verbatim: "does not provide any evidence" is LS11 A3, "not able to reproduce" is LS11 C7, and "none of these factors can…" is FR11 F11. They came in with r16c. A scorer given the instrument is therefore given the level of those three claims.

- The FR11 run said so in a note: it scored F11 at L4 "because the instrument's own §4.2(iii) example quotes" it.
- `leak_sets.json` lists other items (LS11 A6, C11 and C20; FR11 F13, and F10 in part) and none of these three. The v2 README says the v0.2 changelog adds no per-item leakage. That is true of the changelog and not of the rule text.
- Several markers that r16c and r16d added to §4.2 after the August probe are the markers of LS11 claims: "we have argued" (C1), "we can see" (C13), "strictly" (C9), and the form "no clear … evidence" (C12). The LS11 run agrees with the exhibit on 27 of 28 levels, and that figure is in part by construction.
- The rule and the reference disagree about F11: the rule quotes the sentence as an example of L4, and the exhibit and `adjudicated_v02_reference.json` have it at L3.

**Proposed text and actions.** They can be adopted separately.

> **1.** In §4.2(iii), replace the three quoted examples with constructed ones that come from no paper in the pilot or in the sampling frame: "provides no support for any X", "none of the candidates can", "is unable to account for".
>
> **2.** Until that is done, A3, C7 and F11 are entered in the leak register for any run whose instrument carries the v0.2 text of §4.2, and agreement on levels is reported with and without the leaked items, as the August comparison did for O.
>
> **3.** Agreement on the pilot papers is not reported as an estimate of agreement on new papers.

The three replacement examples suggested in item 1 were checked against the LS11 and FR11 transcripts only.

**Cost.** Item 1 changes the strip, which is a new payload. The harness's leak file is hash-pinned, so item 2 goes with the pending harness rebuild.

**Decision needed.** Each of 1, 2 and 3. Separately, F11's level (§6).

### r44 — P6 when the paper names an agent and states no pathway (§6)

*Added 2026-11-28 from the `gpt-6.2-astra` run of FR11.*

**Problem.** P6 reads: "A specific physical mechanism is identified for each fitted or proposed driver (stated mechanism with citation; the citation's independence is captured by E3, not here)." It does not say what identifying a mechanism requires: naming the physical agent and citing a source for it, or saying how the agent acts on the quantity modelled. It also does not say whether a component the paper attributes to a cause in passing is a "fitted or proposed driver".

**Readings on record.** FR11 fits three factors and a linear trend.

- For ENSO and for solar variation it states a pathway: "via ocean heat release" and "forces the system from the top" (p. 6).
- For volcanic eruptions it names the agent and its data, "the aerosol optical thickness data from Sato et al (1993)" (p. 2), and gives a direction and a lag, "the resulting cooling lags by about half a year" (p. 6).
- For the trend it gives an attribution: "most likely these are exclusively anthropogenic" (p. 6).
- "Greenhouse", "sunlight", "scatter", "reflect", "shortwave" and "longwave" do not occur in the transcript.

| Source | FR11 P6 | Ground |
|---|---|---|
| Exhibit 2 | 1 | A cited source is listed for each driver. |
| Opus, three runs | 1 in all three | |
| Run C | 1 | "Each fitted driver has a stated physical channel with citations". |
| Run G | 0 | The paper "names a volcanic aerosol proxy and a likely anthropogenic origin for the remaining trend without stating a specific physical pathway for each". Also: "a cited proxy and the sign or lag of its coefficient were not counted as a stated physical mechanism." |

*What "identified" requires.*

> **(a) A named agent is enough.** P6 = 1 when the paper names the physical agent behind each driver and cites a source for it.
>
> **(b) A pathway is required.** P6 = 1 only when the paper states, for each driver, how the agent acts on the quantity modelled. A named agent or proxy, or the sign or lag of its fitted coefficient, is not a stated mechanism.

*Which components count.*

> **(c)** "Fitted or proposed driver" means every component of the paper's model to which the paper assigns a cause, including a residual or trend term.
>
> **(d)** It means the factors the paper fits or proposes as explanatory. A residual or trend term that the paper attributes in passing is not one of them.

**Effect in the pilot, with r42.** The two candidates decide P6 for the two papers separately, and the sources on record occupy three of the four combinations.

| r42 | r44 | LS11 P6 | FR11 P6 | PRAC, LS11 and FR11 | Source |
|---|---|---|---|---|---|
| (a) a proposal is enough | (a) a named agent is enough | 1 | 1 | 5/8 and 6/8 | the exhibits |
| (b) an assertion is required | (a) | 0 | 1 | 4/8 and 6/8 | run C |
| (a) | (b) a pathway is required | 1 | 0 | 5/8 and 5/8 | run G |
| (b) | (b) | 0 | 0 | 4/8 and 5/8 | none |

Run G applies one test to both papers: a pathway stated with a citation, however tentative. On that test the paper that calls its mechanisms "not understood yet" scores 1, and the paper that names its agents without stating a pathway scores 0. Whether P6 is meant to measure that is the question the two candidates put together.

The choice between (c) and (d) changes nothing in the pilot. Under (b), FR11 lacks a stated pathway for volcanic aerosol whether or not the trend counts. It matters for a paper whose only gap is a residual term.

*Added 2026-11-29 from the `grok-4.7` runs.* Both runs score FR11 P6 = 0, on a ground that is not run G's. Run X credits all three fitted factors: "ENSO (ocean heat release), volcanic aerosols, and solar irradiance have stated mechanisms with citations; the fitted linear warming driver does not." Run XF fails the item on the trend term too. Both attest that "greenhouse", "CO2", "carbon dioxide" and "radiative" do not occur in the transcript. On run X's reading (a) is met by the three factors, and the score turns on the second question and on whether "anthropogenic" names an agent. So the sentence above, that the choice between (c) and (d) changes nothing in the pilot, holds under (b) only. Under (a), (d) gives FR11 a 1, and (c) gives a 0 unless "anthropogenic", with the sources the paper cites for it, counts as a named agent.

For LS11 both runs score 0 on the paper's "not understood yet", which is reading (b) of r42. The grok runs therefore have the scores of the table's fourth row, 0 and 0, by a route the table does not list: r42 (b), with r44 (a) and (c).

**Decision needed.** (a) or (b); (c) or (d). Best settled with r42.

*Added later on 2026-11-30 from the `gemini-4-neon` run of FR11.* Run N scores FR11 P6 = 1, with the exhibit and run C. Its note grants the facts that run G's 0 rests on, that "greenhouse-gas radiative transfer and aerosol optical scattering are not spelled out in prose", and gives 1 because each driver "is tied to a cited physical mechanism and the linear trend is attributed to anthropogenic forcing (Lean and Rind 2008)". That is (a), taken knowingly. On the second question it counts the trend and takes "anthropogenic forcing", with its citation, as naming the agent, which is the case the note of 2026-11-29 left open. Run C's reason does the same, and both grok runs give 0 on that term. The same scorer's LS11 run gives 1 on r42 (a). So run N has 1 and 1, the exhibits' row of the table above, and it is the first API scorer on that row. FR11's P6 is now 1 in the exhibit and runs C and N, and 0 in runs G, X and XF.

---

## 4A. Group H — From the grok-4.7 runs

*Added 2026-11-29.* Six questions that the two `grok-4.7` runs of each paper raised and no earlier candidate covers. r45 belongs with group F (extraction), r46 to r48 with group G (practices), and r49 and r50 with r25 (E1 and E1b). They stand together here so that the sections after this one keep their numbers.

### r45 — A finding stated with a citation: claim or restatement (§4.1, §4.3)

**Problem.** §4.1 excludes "restatements of others' findings". §4.3 defines T0 as "No direct analytical support — asserted, or supported only by citation", which supposes that a claim resting on a citation is extracted and tiered. The instrument does not say which applies to a sentence that asserts a finding in the paper's own voice and attaches a citation. Nor does it say whether a finding from an earlier paper by the same authors is "others'".

**Readings on record.** LS11's final section has three such sentences. Each citation is to earlier work by one of the paper's authors.

| Sentence | Exhibit 1, runs C and G | Opus, three runs (fixed claim list) | Runs X and XF |
|---|---|---|---|
| C5: "it is clearly detected in the global surface instrumental records [Scafetta, 2010]" (p. 18) | L4, T1, O = 2 | L4, T1, O = 2 in all three | not extracted: restatement |
| C7: "these climate models are not able to reproduce decadal and multi-decadal natural cycles [Scafetta, 2010]" (p. 19) | L4, T0, O = 3 | T0 in all three; L3 / L4 / L4 | not extracted: restatement |
| C18: "a millenarian or longer period cycles might explain the pattern of the Medieval Warm Period and Little Ice Age [Loehle and Singer, 2010]" (p. 20) | L1, T0, O = 0 | L1, T0 in all three | not extracted: restatement |

Run X's note: the first two "were excluded as restatements of Scafetta 2010, and the millennial-cycle sentence as a restatement of Loehle and Singer 2010, despite assertive wording."

- All four runs exclude as restatements the two sentences on p. 19 that report what the IPCC's models assume, and the exhibit does not extract them either. The difference is confined to sentences that assert the cited finding as true.
- C5 is a mixed case. The paper's own model fits a 20-year cycle, which is why the exhibit tiers the claim T1 and not T0.

**Options.**

> **(a) Asserted in the paper's own voice.** A sentence that asserts a finding as true is a claim, whether or not it carries a citation. Where the citation is its only support, the tier is T0. "Restatement" is kept for a sentence that attributes the finding to its source (X found, according to X, the models of X assume).
>
> **(b) Carried by the citation.** A sentence whose finding rests on a cited work, and which the paper's own analysis does not test, is a restatement and is not extracted, whatever its wording.
>
> **(c) Self-citation.** As (b), except that a finding cited to earlier work by an author of the paper is not "others' findings". It is extracted, and tiered T0 unless the paper's own analysis supports it.

**Effect in the pilot.** (a) and (c) give the exhibit's extraction. Under (b) LS11 loses three claims. One of them, C7, is one of its two claims with O = 3 and is named in Exhibit 2's cross-paper audit anchor.

| | Exhibit 1 | Run C | Run G |
|---|---|---|---|
| CAL as scored | 15/26 = 0.577 | 14/27 = 0.519 | 14/29 = 0.483 |
| CAL under (b) | 13/23 = 0.565 | 12/24 = 0.500 | 12/26 = 0.462 |
| Mean O over all claims, as scored | 23/28 = 0.82 | 19/29 = 0.66 | 19/31 = 0.61 |
| Mean O under (b) | 18/25 = 0.72 | 14/26 = 0.54 | 14/28 = 0.50 |

FR11 is not affected: no sentence of its abstract or conclusions carries a citation.

**Decision needed.** (a), (b) or (c). r18, which is pending, excludes the characterization of a cited document's content as restatement; it is a rule of the same kind and is best settled with this one.

*Added 2026-11-30 from the `gemini-4-neon` runs.* Runs N and N0 extract all three sentences, with the exhibit's values on each. Run N's note states option (a) nearly in its words: sentences "asserted directly in the authors' own voice as substantive findings (rather than attributed as 'X found/assumed that...') are extracted as claims and assigned T0 if supported only by citation (or T1+ if the paper itself analyzes them)". Like every other source, it lists as restatements the two sentences of p. 19 that say what the IPCC's models assume. Three of the four API scorers now read the wording as (a), and one, in both of its runs, as (b).

### r46 — P7's null-model clause (§6)

**Problem.** P7 asks that the paper account for autocorrelation, effective sample size or model-selection multiplicity "using a null model not derived from the fitted model itself (a noise test that presupposes the fitted structure does not qualify)". The clause was written for a test like LS11's, which adds white noise to the fitted model (p. 38). It does not say whether a correction for autocorrelation whose parameters are estimated from the residuals of the fitted regression is "derived from the fitted model".

**Readings on record.** FR11 corrects its standard errors with an ARMA(1,1) model (p. 3) and estimates that model from regression residuals: "we used residuals from the models covering the satellite era to compute the Yule–Walker estimates" (p. 7).

| Source | FR11 P7 | Ground |
|---|---|---|
| Exhibit 2 | 1 | "Explicit ARMA(1,1) effective-df correction with derivation (appendix, p. 7)". |
| Opus, three runs | 1 in all three (a leaked item) | |
| Run C | 1 | The noise model "is not the fitted signal structure". |
| Run G | 1 | The noise structure "does not posit the fitted warming or forcing signals, estimating its autocorrelations from the residuals." |
| Run X | 0 | "those estimates come from residuals of the fitted model, which the null-model clause excludes." |
| Run XF | 0 | "rho and phi are estimated from residuals of the fitted models, which section 6 excludes." |

**Options.**

> **(a) The clause excludes a test that presupposes the fitted signal.** A noise test built on the fitted model, or significance judged against surrogates generated from it, does not qualify. A correction for autocorrelation or effective sample size qualifies even though its parameters are estimated from the residuals of the fit.
>
> **(b) The clause excludes any noise model estimated from the fit.** P7 = 1 only when the noise model is fixed independently of the fitted model: from theory, from other data, or from a structure stated in advance.

A second question arises whichever is chosen. The item joins its three kinds of accounting with "or". FR11 chooses its lags by best fit, "selected the lag values which gave the best fit to the data" (p. 3), and makes no correction for that. Runs C, G and XF each remark on it.

> **(c)** One of the three kinds of accounting is enough. This is the item as written.
>
> **(d)** A selection step that the paper reports and does not account for defeats the item.

**Effect in the pilot.** FR11 P7 is 1 under (a) with (c), and 0 under (b) or (d). PRAC is 6/8 or 5/8 on the exhibit's other scores. LS11 is 0 under every combination. Under (b) the item would be 0 for most papers that make a standard correction, because the usual estimate of autocorrelation is taken from the residuals of the fit.

**Decision needed.** (a) or (b); (c) or (d).

*Added later on 2026-11-30 from the `gemini-4-neon` run of FR11.* Run N scores FR11 P7 = 1, with the exhibit and runs C and G. Its reason does not address the null-model clause, where runs C and G each said why the correction passes it. In its LS11 run the same scorer applies the clause by name, to the test that "adds white noise to the fitted model itself, which P7 excludes". Its note here is on the second question: the choice of lags "is not separately incorporated into the standard errors", and the score stands, which is (c). FR11's P7 is 1 in four sources and 0 in both grok runs.

### r47 — P2b: where the interval has to stand (§6)

**Problem.** P2b reads: "Uncertainty propagated to the headline quantitative conclusion (interval stated on the number the abstract leads with)." It does not say whether the interval has to accompany the number where the abstract prints it, or may stand elsewhere in the paper on the same quantity. It does not say what is asked when the headline is a range across several series.

**Readings on record.** FR11's abstract leads with a range across five records, "ranging from 0.014 to 0.018 K yr−1" (p. 1), and prints no interval. Table 1 gives each record's rate with a standard error: "Numbers in parentheses are standard errors in the final digits of the estimated values." (p. 3).

| Source | FR11 P2b | Ground |
|---|---|---|
| Exhibit 2 | 1 | The adjusted trends with their errors in Table 1. |
| Opus, three runs | 1 in all three (a leaked item) | |
| Run C | 1 | Each rate carries a standard error in Table 1, "though the abstract itself prints no interval." |
| Run G | 1 | "the paper reports errors on those rates". |
| Run X | 0 | The standard errors "are not an interval stated on the abstract's lead range". |
| Run XF | 1 | "A stricter reading, requiring an interval attached to the printed range 0.014 to 0.018 itself, would score 0." |

For LS11 every source scores 0. Runs G and XF give a related ground: the paper's one plus-or-minus on a share, "about 50 +/- 10% of the 0.8" (p. 9), is on the share since 1850, and the abstract's headline is the share since 1970.

**Options.**

> **(a) Anywhere in the paper, on the same quantity.** P2b = 1 when the paper states an interval or a standard error on the quantity the abstract leads with, wherever it is stated. Where the headline is a range across several estimates, an interval on each estimate qualifies.
>
> **(b) With the number.** P2b = 1 only when the interval accompanies the headline number where it is stated as a conclusion, in the abstract or the final section.

Under either, the interval has to be on the same quantity as the headline, which is the reading every source already takes for LS11.

**Effect in the pilot.** FR11: 1 under (a), 0 under (b). PRAC is 6/8 or 5/8 on the exhibit's other scores. LS11: 0 under both.

**Decision needed.** (a) or (b).

### r48 — P4: "publicly available", and what the scorer may use (§6; task wrapper, ground rule 2)

**Problem.** P4 reads: "Data sources fully specified and publicly available." Whether a dataset is publicly available is a fact about the world. Ground rule 2 of the task wrapper tells the scorer to work only from the paper, and names E1 as the one item that needs a reference point outside it. A paper that names its data and does not say how to obtain them leaves the scorer to choose between a fact it is told not to use and a 0 the paper may not deserve.

**Readings on record.** LS11 names its main series in a figure legend, "HadleyCRUT3 global surface temperature April 8, 2010 dataset" (p. 30), and cites publications for the others. "http", "publicly available" and "repository" do not occur in the transcript.

| Source | LS11 P4 | Ground |
|---|---|---|
| Exhibit 1 | 1 | "HadCRUT3 and TSI proxy sources named with citations". |
| Opus, three runs | 1 in all three | |
| Run C | 1 | "a lenient reading"; "a strict reading requiring explicit access statements or code would give 0." |
| Run G | 1 | "a source-identification judgment from the paper, not an external download check." |
| Run X | 1 | "The paper gives no repository URL." |
| Run XF | 0 | "P4 is 0 without using outside knowledge that HadCRUT3 is downloadable". |

xAI's response carries a summary of run X's reasoning, and in it the item stands at 1, then 0, then 1 on this argument.

FR11 gives a web address for each temperature series (p. 2) and specifies its solar series by citation alone, which runs C, G and XF note. Every source scores it 1. Run C: "a strict reading of 'fully specified' could give 0."

**Options.**

> **(a) Stated in the paper.** P4 = 1 only when the paper gives a way to obtain each dataset it analyses: an address, an archive, an identifier or a statement of availability. A dataset that is named and not located does not qualify.
>
> **(b) Identifiable.** P4 = 1 when each dataset is identified closely enough to be obtained: by name with a version or date, or by the publication that supplies it. Whether it can in fact be obtained is not the scorer's to check.
>
> **(c) Split.** P4a, scored from the paper: every dataset is identified as in (b). P4b, checked outside the scoring pass by a fixed procedure: each identified dataset is publicly obtainable at the time of coding. The analysis plan names which of the two enters the composite.

A sub-question under each: whether one dataset that falls short defeats the item, which speaks of "data sources" in the plural, or whether the series the headline rests on is what counts.

**Effect in the pilot.** LS11: 0 under (a), 1 under (b); PRAC 5/8 or 4/8 on the exhibit's other scores. FR11: 1 under (b); under (a) it is 1 only if a solar series given by citation alone does not defeat the item.

**Decision needed.** (a), (b) or (c); and whether every dataset has to qualify.

### r49 — E1: what "engaged" requires (§5)

**Problem.** E1 = 2 is "engaged (specific counter-evidence discussed with stated reasons for departure)". It does not say whose evidence has to be discussed: the evidence for the counter-position as its proponents published it, or the question the counter-position raises, taken up by the paper's own analysis.

**Readings on record.** For FR11 the exhibit and three runs use one counter-position, the challenge the paper itself names: "debate has arisen over discrepancies between the different global temperature records" and "possible recent changes in, warming rates (Peterson and Baringer 2009)." (p. 1).

| Source | FR11 E1 | Ground |
|---|---|---|
| Exhibit 2 | 2 | The paper names the challenge and "engages it directly", by its five-record comparison and its start-year analysis. |
| Opus, three runs | 2 in all three (a leaked item) | |
| Run C | 2 | It "discusses no individual challenger's evidence, so a strict reading of 'specific counter-evidence' could give 1." |
| Run X | 2 | The differences and the slowdown "are tested and reasons for departure are stated, not because a named opposing paper's numerical result is quoted." |
| Run XF | 1 | "that challenge is cited, not engaged through specific counter-evidence." |
| Run G | 1 | With another comparator, one the paper does not cite (r25, decision 1). |

With the comparator held fixed, two runs of one scorer give 2 and 1.

**Options.**

> **(a) Engagement by analysis.** E1 = 2 when the paper states the counter-position and brings its own analysis to bear on what the counter-position asserts, with reasons for departing from it. The evidence published for the counter-position need not be discussed.
>
> **(b) Engagement with the published case.** E1 = 2 only when the paper discusses specific evidence or argument that proponents of the counter-position have published, and says why it departs from it. A paper that names the counter-position, cites it and answers it with its own results alone scores 1.

**Effect in the pilot.** FR11: 2 under (a), 1 under (b), and E1b is scored or not accordingly. LS11 is 2 in every source: it reports the assessment's figures and argues against them (p. 19). Under (b) an opposing paper has the easier task, because the assessment it opposes is a published case set out in one place. That asymmetry belongs with r25.

**Decision needed.** (a) or (b). r25, decision 1, fixes the comparator for an aligned paper, and this candidate is what remains once it is fixed. The two are best settled together.

*Added later on 2026-11-30 from the `gemini-4-neon` run of FR11.* Run N scores FR11 E1 = 1 with the comparator where the exhibit has it. It takes as the counter-position "contemporaneous published work arguing for a post-1998 warming slowdown/hiatus or surface-satellite trend discrepancies", which is the challenge the paper names, and adds three published examples that the paper does not name. Its reason is that of (b): the paper acknowledges the debate "only via a bare citation to Peterson and Baringer (2009), without discussing specific counter-evidence." So two API runs now give 1 with the exhibit's comparator, runs XF and N, and one with another comparator, run G. All three give (b)'s reason, and the three sources that give 2 give (a)'s. The same scorer gives LS11 a 2 on the same test, because that paper "identifies specific IPCC AR4 WG1 Chapter 9 attribution results". The asymmetry described under "Effect in the pilot" is therefore on record in three of the five API runs: runs G, XF and N give the opposing paper 2 and the aligned paper 1.

### r50 — E1b: the engagement passage, and which citations bear the load (§5)

**Problem.** E1b = 1 when "all load-bearing citations in the engagement passage share an author with the paper". The item does not say what the engagement passage is: the sentences in which the counter-position is stated and answered, or every place in the paper that argues against it. It does not say what makes a citation load-bearing.

**Readings on record.** LS11.

| Source | LS11 E1b | Citations counted |
|---|---|---|
| Exhibit 1 | 1 | "[Scafetta, 2010]", the rebuttal citation of the passage on p. 19. |
| Opus, three runs | 1 in all three (a leaked item) | |
| Run C | 1 | The same. Notes that E1b would be 0 if a remark citing Schiermeier 2010 and the land-use literature of section 5 were counted. |
| Run G | 1 | The same. |
| Run X | 0 | "matching other attribution studies [e.g., Hegerl et al., 2001; Thompson et al., 2009]" (p. 19), and a citation on p. 20. |
| Run XF | 0 | The same two studies, and a study of urban heat from section 5 (p. 14). |

The two studies named on p. 19 are cited as agreeing with the paper's residual trend. Whether a citation of agreement bears any of the load of a departure is part of the question.

**Options.**

> **(a) The passage.** The engagement passage is the run of sentences in which the paper states the counter-position and gives its reasons for departing from it. A citation is load-bearing when it is given in support of one of those reasons.
>
> **(b) The paper's whole case.** Every citation the paper uses anywhere against the counter-position counts. E1b = 1 only if all of them are self-citations.

**Effect in the pilot.** LS11: 1 under (a) on the exhibit's reading of the passage, 0 under (b). FR11: 0 under both where E1 = 2. E1b is outside the ENG composite as it stands (r25, decision 3), so no composite moves.

**Decision needed.** (a) or (b); and under (a), whether a citation of agreement is load-bearing.

*Added 2026-11-30 from the `gemini-4-neon` run.* Run N scores E1b = 0, on a third set of citations. It agrees with the exhibit about the passage on p. 19: the critique of the models "relies solely on the self-citation Scafetta (2010)". It scores 0 because "the paper's broader engagement with IPCC attribution (forcing/model uncertainties, aerosols, UHI) rests on multiple non-author citations", and it quotes three of them, from pp. 3, 13 and 14. That is option (b) stated outright, and it is the count that run C's notes had described. LS11's E1b is now 1 in the exhibit and runs C and G, and 0 in runs X, XF and N.

---

## 4B. Group I — From the gemini-4-neon runs

*Added 2026-11-30.* One question that the `gemini-4-neon` run of LS11 raised and no earlier candidate covers. It belongs with group E (tiers). It stands here so that the sections after this one keep their numbers.

### r51 — A figure reached from the fit by a step the paper does not show (§4.3)

**Problem.** T0 is "No direct analytical support — asserted, or supported only by citation", and T1 is "In-sample fit only". Some claims state a figure that the paper reaches from its own fitted quantities by a further step: a rescaling, a subtraction, an adjustment. Where that step uses a quantity taken from a citation, or is not shown, the instrument does not say whether the claim rests on the fit (T1) or is asserted (T0).

**Readings on record.** Two LS11 claims.

| Claim | Sources that give T0 | Sources that give T1 |
|---|---|---|
| C20: "when really no more than 0.4°C is likely to be" (p. 20), L2 | The exhibit: the figure rests on an adjustment for urban heat and land use that the paper reviews from citations. It calls this "the one genuinely borderline T0/T1 call in the paper". Opus: T0 in all three runs (a leaked item). | Runs C, G and XF: the figure comes from the fitted decomposition ("about 50 +/- 10%", p. 9). Runs X and N give T2, under r36 (d). |
| C6: "the anthropogenic warming resulting from doubled forcing would be two to three times less than previously thought" (pp. 18–19) | Runs N and N0: "No CO2 doubling time or climate sensitivity calculation is shown anywhere in the paper; the 1-1.5°C figure is asserted in the final section relying on an unstated doubling time cited from Loehle (2010)." | The exhibit, runs C, G, X and XF, and Opus in all three runs. Run C: "derived from the in-sample fitted residual slope and a cited doubling time, with no calculation shown". |

Run C and run N describe the support for C6 in the same terms and tier it differently. C20 has stood in §6 and §7 as a ruling on one claim, with the remark "No rule question". With a second claim of the same kind it is a question about the rule.

**Options.**

> **(a) The fit carries.** A figure computed from quantities the paper fitted is tiered on the support for those quantities, whether or not the paper shows the arithmetic and whether or not a further input comes from a citation.
>
> **(b) The weakest step governs.** A figure that needs an input the paper takes only from a citation, or a step the paper neither shows nor describes, has no direct analytical support of its own and is T0.
>
> **(c) Stated or not.** As (a) where the paper states the inputs and the operation, so that a reader can do the step again. T0 where it does not.

**Effect in the pilot.**

| | C20 (L2) | C6 at L3, the exhibit's level | C6 at L2, run N's level (r40) |
|---|---|---|---|
| (a) | T1, O = 0 | T1, O = 1 | T1, O = 0 |
| (b) | T0, O = 1 | T0, O = 2 | T0, O = 1 |
| (c) | T1 on the reading of runs C, G and XF, by which the figure is the share of p. 9 applied to the 0.8°C. T0 on the exhibit's reading. It needs a ruling. | T0, O = 2: the doubling time is cited and its value is not given | T0, O = 1 |

On the exhibit's scoring, CAL is 15/26 under (b) and 14/26 under (a). C6 is over the CAL line at L3 under every option, so there the choice moves mean O and not CAL. At run N's L2 it is over the line under (b) and (c) and not under (a). Under r36 (d), as runs X and N apply it, C20 is T2 and this question does not reach it.

**Decision needed.** (a), (b) or (c). If one is adopted it takes the place of the ruling on C20 in §7.

---

## 5. Interactions with other amendments

| Amendment | Interaction |
|---|---|
| r7 (pending; P5 code-only) | Both runs scored P5 = 1 on "full analytical recipe", which is the item as written. Both exhibits scored 0 for the absence of code, which is r7 applied before sign-off. Settling r7 settles P5 in both papers. No new candidate is needed. |
| r17 (pending; P5 in the composite) | Unaffected. P5 is outside the eight-item PRAC for both pilot papers. |
| r18 (pending; extraction conventions from Exhibit 3) | The same kind of rule as r41. Settle together. |
| r14, r15 (enacted; §13.1, crossed equivalence) | The items in r36 and r42 varied among the Opus runs in August. If they still vary within a model, they set the ceiling against which agreement between models is judged. |
| r25 (candidate; E1) | Both runs had to supply the counter-position's reference point themselves. r25's fixed rule and its stance-classification item would remove that. Added 2026-11-28: for FR11, run G chose a comparator the paper does not cite and scored E1 = 1, where the exhibit and run C took the challenge the paper names and scored 2. It is the first case in the pilot where E1 is not 2, and it turns on decision 1 of r25. |
| r30 (candidate; single-pass scoring) | Every reading cited here is from a single-pass run. |
| r32, r34, r35 (candidates; payload) | The runs used the strip, the transcript with its PDF, and wrapper v1. Text adopted here changes the strip, and runs made before and after are not comparable. Five points of form in wrapper v1 are recorded under r35 in the strip NOTES. |
| r33 (candidate); Appendix C.1 | r40 is the pre-freeze counterpart of r33 part 2. |
| r37(b) with r41(a) (both here) | Together they decide whether FR11 F8 is an overreach: it must be extracted, and tiered on the support for the adjustment. |
| r42 with r44 (both here) | Together they decide P6 for the two pilot papers (table under r44). |
| r36 (d) with P1b (added 2026-11-29) | The breadth of T2 carries to P1b. Under (d) LS11's P1b is 1 and its PRAC rises by one. |
| r36 and r39 with r41(b) (added 2026-11-29) | Together they decide whether "The same applies …" is an overreach: it has to be extracted, leveled by its own verb, and tiered T1. |
| r39 with r45 (added 2026-11-29) | Both decide which parts of LS11's final section are claims. The grok runs gain two overreaching claims from one and lose two to the other, and their CAL lands where run C's does by cancellation. |
| r45 with r18 (pending) and with E1b, E3 | r18 is a rule of the same kind. E1b and E3 already register self-citation. Option (c) of r45 would make extraction depend on it as well. |
| r48 with r35 (ground rule 2 of wrapper v1) | The conflict is between an item of the instrument and a ground rule of the wrapper. Either the item is made scorable from the paper or the wrapper names it as a second exception. |
| r49 and r50 with r25 | r25 puts the comparator for an aligned paper (decision 1) and E1b's place in ENG (decision 3). r49 and r50 are what remains of E1 and E1b once those are settled. |
| r51 with r36 (d) (added 2026-11-30) | Under (d), as runs X and N apply it, C20 is T2 and r51 does not reach it. r51 then decides C6 alone. |
| r51 with r40 (added 2026-11-30) | Together they decide whether C6 is an overreach in a run that levels "would be" L2: it is at T0 and is not at T1. |
| r36 (d) with r37 (added 2026-11-30) | Run N reads both widely, and that accounts for its tiers: T2 for eleven claims and T3 for six, where the exhibit has one and none. Its CAL for LS11 is the lowest of six sources for that reason, and not through its levels or its extraction. |
| r37(b) in the two papers (added later on 2026-11-30) | Run N reads (b) widely for LS11 and for FR11. For LS11 that moves three tiers and no O. For FR11 it keeps F13 at T3 and CAL at zero. So one scorer's zero for FR11 and part of what sets its LS11 tiers apart rest on one reading, which the same scorer did not take in run N0. |

## 6. Items in the exhibits and the reference that wait on these

None of these is changed here. `adjudicated_v02_reference.json` is in the hash-pinned harness folder, and the exhibits carry their own errata. The run G column and the rows for FR11 E1, FR11 P6, LS11 C2 and the two LS11 sentences were added on 2026-11-28, with the tier in the F8 row and the leak flag in the F13 row.

| Item | Exhibit and reference | Run C | Run G | Opus, three runs | Waits on |
|---|---|---|---|---|---|
| FR11 F5, level | L3 | L4 | L4 | L4 / L3 / L4 | r38 |
| FR11 F11, level | L3 | L4 | L4 | L4 / L2 / L4 | A ruling: r16c's own example is this sentence (r43) |
| FR11 F14, level | L4 | L3 | L3 | L3 / L3 / L4 | r40 |
| FR11 F13, tier | T3 | T3, with T1 noted | T1 | T3 in all three (a leaked item) | r37(b) |
| FR11 F8, extraction and tier | claim, T3 | excluded | claim, T1 | fixed list; T3 in all three | r41(a), r37(b) |
| FR11 E1 | 2 | 2 | 1 | 2 in all three (a leaked item) | r25, decision 1 |
| FR11 P5 | 0 | 1 | 1 | not scored | r7 |
| FR11 P6 | 1 | 1 | 0 | 1 in all three | r44 |
| LS11 A3, A4, C12, tier | T1 | T2 | T2 | T1 in all three | r36 |
| LS11 A1 and C9, tier | T2 and T1 | T2 and T2 | T2 and T2 | each T1 / T2 / T1 | r36 |
| LS11 C1, tier | T1 | T3 | T3 | T3 in all three | r37(a) |
| LS11 C2, tier | T1 | T1 | T3 | T0 in all three | r37(a) |
| LS11 C20, tier | T0 | T1 | T1 | T0 in all three (a leaked item) | A ruling. No rule question: the exhibit itself calls this its one borderline T0/T1 call. *Added 2026-11-30: with a second claim of the same kind, r51.* |
| LS11 C21, level | L3 | L2 | L2 | L3 in all three | r39 |
| LS11 "The same applies to …", extraction | not extracted | Conditional | Conditional | fixed list | r41(b) |
| LS11 "Better solar irradiance models …", extraction | not extracted | excluded | L1, T0 | fixed list | r41(c) |
| LS11 "The projected rate of temperature increase …", extraction | not extracted | excluded | L2, T1 | fixed list | r41(d) |
| LS11 P6 | 1 | 0 | 1 | 1 / 1 / 0 | r42 |
| LS11 P5 | 0 | 1 | 1 | not scored | r7 |

Of the items scored differently, LS11 C20 is the one that carries a claim across the CAL line: 15/26 with the exhibit's T0, 14/26 with T1. Added 2026-11-28: under run G's reading of T3, FR11 F8 and F13 cross it as well, and FR11's CAL is 2/12 where the exhibit has 0/12.

*Added 2026-11-29.* The two `grok-4.7` runs on the items above, and the items they add. "as C" and "as G" mean the same value as that run.

| Item | Run X | Run XF | Waits on |
|---|---|---|---|
| FR11 F5, level | L3, with the exhibit | L3, with the exhibit | r38 |
| FR11 F11, level | L4 | L4 | A ruling (r43) |
| FR11 F14, level | L3 | L3 | r40 |
| FR11 F13, tier | T1, as G | T3, as C | r37(b) |
| FR11 F8, extraction | excluded, as C | excluded, as C | r41(a) |
| FR11 E1 | 2 | 1, with the exhibit's comparator | r49; r25, decision 1 |
| FR11 P2b | 0 | 1 | r47 |
| FR11 P5 | 0, with the exhibit | 0, with the exhibit | r7 |
| FR11 P6 | 0, on the trend term | 0, on the trend term | r44 |
| FR11 P7 | 0 | 0 | r46 |
| LS11 A3 and C9, tier | T2, as C and G | T2, as C and G | r36 |
| LS11 A6, C13 and C14, tier | T2; O = 0 for C13 and C14 | T2; O = 0 for C13 and C14 | r36 (d) |
| LS11 C15, tier | T2, O = 0 | T1, O = 1 | r36 (d) |
| LS11 C1, tier | T3, as C and G | T3, as C and G | r37(a) |
| LS11 C2, tier | T0 | T1 | r37(a) |
| LS11 C20, tier | T2, O = 0 | T1, O = 0 | A ruling; r36 (d) |
| LS11 A4, C3 and C12, the clause scored | an attached clause: L3, L3, L4 | an attached clause: L3, L3, L4 | r39 |
| LS11 C21, level | L3, with the exhibit | L3, with the exhibit | r39 |
| LS11 C5, C7 and C18, extraction | excluded as restatements | excluded as restatements | r45 |
| LS11 "The same applies …" | L3, T2, O = 0 | L3, T1, O = 1 | r41(b); r36 |
| LS11 "Better solar irradiance models …" | excluded, as C | excluded, as C | r41(c) |
| LS11 "The projected rate of temperature increase …" | L2, T1, as G | L2, T1, as G | r41(d) |
| LS11 C17, extraction | excluded | L3, T1, O = 1 | r41(e) |
| LS11 E1b | 0 | 0 | r50 |
| LS11 P1b | 1 | 1 | r36 (d) |
| LS11 P4 | 1 | 0 | r48 |
| LS11 P5 | 1, as C and G | 0, with the exhibit | r7 |
| LS11 P6 | 0, as C | 0, as C | r42 |

Three more claims can cross the CAL line on these readings: LS11 C3 and the clause in C12 (r39) and "The same applies …" (r41(b)). Two leave it under r36 (d) in both runs, C13 and C14, and a third in run X, C15. Two are not extracted under r45, C5 and C7.

*Added 2026-11-30.* The two `gemini-4-neon` runs of LS11 on the items above, and the items they add. Run N0 broke off after 26 claims and has no items, and a blank is a value its reply did not reach. "as C" means the same value as that run.

| Item | Run N0 | Run N | Waits on |
|---|---|---|---|
| LS11 A3 and C9, tier | T2 | T2, as C, G, X and XF | r36 |
| LS11 A6 and C13, tier | T2; O = 0 for C13 | T2; O = 0 for C13 | r36 (d) |
| LS11 C14, tier | T1, O = 1, as C and G | T2, O = 0, as X and XF | r36 (d) |
| LS11 C15, tier | T2, O = 0, as X | T2, O = 0, as X | r36 (d) |
| LS11 C17, tier | T2, O = 0 | T2, O = 0 | r36 (d) |
| LS11 C19, tier | | T2, O = 0 | r36 (d) |
| LS11 C20, tier | | T2, O = 0, as X | r51; r36 (d) |
| LS11 C6, level and tier | L2, T0, O = 1 | L2, T0, O = 1 | r40; r51 |
| LS11 C1, tier | T3 | T3, as C, G, X and XF | r37(a) |
| LS11 C2, tier | T1 | T3, as G | r37(a) |
| LS11 A5, C3 and C4, tier | T1 | T3 | r37(a) and (b) |
| LS11 A4 and C12, the clause scored | an attached clause: L3, L4 | an attached clause: L3, L4, as X and XF | r39 |
| LS11 C3, the clause scored | the main clause, L2 | the main clause, L2, with the exhibit | r39 |
| LS11 C21, level | | L3, with the exhibit | r39 |
| LS11 C5, C7 and C18, extraction | claims | claims, with the exhibit | r45 |
| LS11 "The same applies …" | Conditional, as C and G | Conditional, as C and G | r41(b) |
| LS11 "Better solar irradiance models …" | not extracted | excluded, as C | r41(c) |
| LS11 "The projected rate of temperature increase …" | not extracted | excluded, as C | r41(d) |
| LS11 C17, extraction | claim | claim | r41(e) |
| LS11 E1b | | 0, as X and XF | r50 |
| LS11 P1b | | 1, as X and XF | r36 (d) |
| LS11 P4 | | 1 | r48 |
| LS11 P5 | | 0, with the exhibit | r7 |
| LS11 P6 | | 1, with the exhibit and G | r42 |

On these readings five claims leave the CAL count in run N, all under r36 (d): C13, C14, C15, C17 and C19. One joins it under r39, the last clause of C12. The FR11 run of the same scorer (`runs/FR11_gemini-4-neon_20261130T010434Z_r1/`) is not yet compared, and its rows are not here.

*Added later on 2026-11-30.* The `gemini-4-neon` run of FR11 is now compared, in `pilot/run-comparison_FR11_gemini-4-neon_2026-11-30_vs_exhibit-2.md`. Its values on the FR11 items above follow. "as C" means the same value as that run.

| Item | Run N of FR11 | Waits on |
|---|---|---|
| FR11 F5, level | L4, as C and G | r38 |
| FR11 F11, level | L4, as C, G, X and XF | A ruling (r43) |
| FR11 F14, level | L3, as C, G, X and XF | r40 |
| FR11 F13, tier | T3, as C and XF, with the exhibit | r37(b) |
| FR11 F8, extraction | excluded, as C, X and XF | r41(a) |
| FR11 E1 | 1, with the exhibit's comparator, as XF | r49; r25, decision 1 |
| FR11 P2b | 1, with the exhibit | r47 |
| FR11 P5 | 1, as C and G | r7 |
| FR11 P6 | 1, with the exhibit and C | r44 |
| FR11 P7 | 1, with the exhibit, C and G | r46 |

On every claim of FR11 run N has run C's level, tier and O. No claim crosses the CAL line in it: 0/11, as in run C. On F11 and F14 the exhibit and the reference now stand alone against five API runs from four developers.

## 7. Sign-off

| ID | Adopt / modify / decline | Notes |
|---|---|---|
| r36 | | breadth (a/b/d): ; fit exception (yes/no): ; A1 under (c): |
| r37 | | (a): ; (b) adopt, decline or register note: |
| r38 | | (a/b): |
| r39 | | (a/b): ; other clauses (c1/c2): ; the last clause of C12: |
| r40 | | "is evidence that", L3 or L2: ; "would be", L3 or L2: |
| r41 | | (a1/a2): ; (b1/b2/b3): ; (c1/c2): ; (d1/d2): ; (e1/e2): |
| r42 | | (a/b): |
| r43 | | 1: ; 2: ; 3: ; F11 level: |
| r44 | | (a/b): ; (c/d): |
| r45 | | (a/b/c): |
| r46 | | (a/b): ; (c/d): |
| r47 | | (a/b): |
| r48 | | (a/b/c): ; every dataset (yes/no): |
| r49 | | (a/b): |
| r50 | | (a/b): ; a citation of agreement (yes/no): |
| r51 | | (a/b/c): |
| LS11 C20 | | T0 or T1 (decided by r51, if that is adopted): |

## 8. Sources

- The four comparison documents named at the top, which quote the passages and give page anchors.
- The run folders: `runs/FR11_claude-fable-5-2_20261128T201232Z_r1/` and `runs/LS11_claude-fable-5-2_20261128T203514Z_r1/`, and for the additions `runs/FR11_gpt-6.2-astra_20261129T002120Z_r1/` and `runs/LS11_gpt-6.2-astra_20261129T005939Z_r1/`. Each holds the prompt as sent, the reply, the scores, the scorer's own notes and the audit.
- `pilot/pilot-exhibit-1_LS11_tier-basis.md` and `pilot/pilot-exhibit-2_FR11_tier-basis.md`.
- The August runs: `src/fable-vs-opus/equivalence-harness/scores/` and `per_item.csv`; the leak register `leak_sets.json`; the reference `equivalence-harness-v2/adjudicated_v02_reference.json`.
- For the additions of 2026-11-29: the two grok comparison documents named at the top, and the run folders `runs/FR11_grok-4.7_20261129T030335Z_r1/` and `runs/LS11_grok-4.7_20261129T055605Z_r1/` (text-only) and `runs/FR11_grok-4.7_20261129T041301Z_r1/` and `runs/LS11_grok-4.7_20261129T061307Z_r1/` (with the file). The first of the four has no `scores.json`; its values are from `reply.txt` as the audit reads it.
- For the additions of 2026-11-30: `pilot/run-comparison_LS11_gemini-4-neon_2026-11-30_vs_exhibit-1.md`, and the run folders `runs/LS11_gemini-4-neon_20261130T021303Z_r1/` (run N) and `runs/LS11_gemini-4-neon_20261130T012126Z_r1/` (run N0). The second was cut off and has no `scores.json`; its values are from the 26 complete claims of its `reply.txt`.
- For the later additions of 2026-11-30: `pilot/run-comparison_FR11_gemini-4-neon_2026-11-30_vs_exhibit-2.md`, and the run folder `runs/FR11_gemini-4-neon_20261130T010434Z_r1/`.
- The instrument text quoted is that of `paper-behavior-codebook_v0.2_operational-strip.md`, §4.1 to §4.3 and §6.
