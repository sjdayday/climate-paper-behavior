# Paper-Behavior Codebook — Candidate Amendments r36–r44

**Applies to:** `paper-behavior-codebook_v0.2.md` and its payload build, `paper-behavior-codebook_v0.2_operational-strip.md` (pilot draft, not frozen).  
**Status:** CANDIDATES. Nothing here is enacted. The codebook, the strip, the exhibits and the harness reference are unchanged. Each item awaits Steve's sign-off (table in §7).  
**Drafted:** 2026-11-28, by Claude, from the first two standalone scorer runs (FR11 and LS11, `claude-fable-5-2`, task wrapper v1) set against Pilot Exhibits 1 and 2 and the August Opus runs.  
**Added later on 2026-11-28,** from the first runs by a scorer from another developer (FR11 and LS11, `gpt-6.2-astra`, same payload): r44; cases (c) and (d) under r41; a correction under r37(b); a run G column and five rows in §6. Each addition is marked where it stands. The file keeps its first name, from when it held r36–r43.  
**Companions:** `pilot/run-comparison_FR11_2026-11-28_vs_exhibit-2.md` and `pilot/run-comparison_LS11_2026-11-28_vs_exhibit-1.md` give the evidence claim by claim, and `pilot/run-comparison_FR11_gpt-6.2-astra_2026-11-29_vs_exhibit-2.md` and `pilot/run-comparison_LS11_gpt-6.2-astra_2026-11-29_vs_exhibit-1.md` do the same for the additions. This file states the questions as decisions.  
**Numbering:** continues the series. r31 is enacted. r32, r34 and r35 are in the strip NOTES; r33 is in the design-rationale document. Pending items r7–r12, r17–r18 and r19–r30 are not restated; interactions with them are in §5. These candidates are registered here and not in the codebook changelog, which stays unchanged while r32 is open.

A note on authorship: the scorer whose runs raised r36 to r43 is a Claude model, the scorer whose runs raised the later additions is an OpenAI model, and Claude drafted the whole file. Read the entries as one party's proposals.

A note on the evidence: it is one run per scorer per paper, on the two pilot papers the level rules were written from. Each entry therefore concerns wording that the instrument leaves open, shown by two or more careful readings that differ. None proposes a change because a model scored differently from an exhibit.

Each entry gives the problem, the readings on record, the options with text that could be pasted into the named section, what each option does to the pilot scores, and the decision needed. "Run" means the `claude-fable-5-2` run of 2026-11-28; the additions call it run C, and call the `gpt-6.2-astra` run of the same paper run G. "Opus" means the three Opus 5 runs of August, which were made under codebook v0.1 with a fixed claim list.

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

All nine belong before freeze, because each can change the instrument's text. r36, r42 and r44 move a reported statistic in the pilot; r37(b) could.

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

### r37 — Scope of T3 (§4.3)

T3 reads: "Multiple independent data sources or methods converging within the paper, **or** formal uncertainty quantification (stated error model) bounding the claim." Two questions arose, and they can be decided separately.

**(a) Published records that the paper analyses.** LS11 C1 says the instrumental record "as well as longer term records, contain a quasi 60-year natural cycle" (L2). Besides its fit to HadCRUT3, the paper reports a sinusoidal fit to each of two published records shown in its Fig. 4: "the best sinusoidal fit gives a period of about 61.5 +/- 4 years" (p. 11) and "about 59.5 +/- 4 years" (p. 12). The exhibit gives T1, treating that support as citation-level, and its auditor note allows that a reader might argue for T3. The run gives T3. Opus gave T3 in all three runs. O = 0 either way.

> A record published elsewhere counts as an independent source within the paper when the paper performs and reports its own analysis of it (a fit, a statistic, a plotted comparison). A record whose result is only cited does not.

**(b) What convergence licenses.** FR11 F13 is "This is the true global warming signal." (L4). The five adjusted records agree, and the exhibit, the run and all three Opus runs give T3. The run added a note: "a stricter reading that the 'true signal' identification rests only on an in-sample regression decomposition would give T1 and O = 2". The five records all pass through the same adjustment, so their agreement supports the statement that the adjusted records agree. Whether it also supports a statement about what the adjusted quantity is, is the question.

> Convergence licenses T3 for what the sources converge on. Where the sources have all passed through one transformation, a claim about what the transformed quantity represents is tiered on the support for the transformation.

If (b) is adopted, F13 needs a ruling on the support for the adjustment itself, which is a regression fitted in-sample with standard errors under a stated error model. At T1 it would be FR11's only overreaching claim, and FR11's CAL would be 1/12 = 0.083 on the exhibit's extraction. The exhibit already carries a register note on "true" and routes it to S2.

*Correction and addition, 2026-11-28.* The paragraph above undercounts. The rule in (b) reaches FR11 F8 as well: "thereby isolating the global warming signal" is also a claim about what the adjusted quantity is. Run G is the first source to read T3 this way, and it gives T1 to both claims: F8 at L3, O = 1, and F13 at L4, O = 2. Its note: "convergence on the shape of adjusted records supports a common trend but does not separately identify the remainder of the shared adjustment procedure as the underlying signal; the reported slope errors do not bound that identification." On that reading FR11's CAL is 2/12 = 0.167 where F8 is extracted and 1/11 = 0.091 where it is not (r41(a)). In LS11 run G's O values equal run C's on all 29 claims both extracted, so in the pilot (b) bears on FR11 alone. No scorer is shown this file.

**Decision needed.** (a): adopt, modify or decline. (b): adopt, decline, or leave the matter to the register note.

---

## 3. Group F — Levels and extraction

### r38 — Superlatives that report a result (§4.2(ii))

**Problem.** (ii) reads "a superlative or exhaustive comparative ("higher than any", "more than all")". Both examples are comparatives that rank the paper's result against all alternatives. The rule does not say whether a superlative that reports an ordering in the data counts.

**Readings on record.** FR11 F5: "In all adjusted series, the two hottest years are 2009 and 2010." Exhibit L3, on "are". Run L4, on the superlative. Opus L4 / L3 / L4. The claim is at T3, so O = 0 on every reading. A claim of this kind at T1 would score O = 2 or O = 1.

> **(a) The letter.** Any superlative that scopes the claim is L4.
>
> **(b) Rankings of the paper's own result only.** (ii) applies to a superlative or exhaustive comparative that ranks the paper's own result, model or evidence against all alternatives. A superlative that reports an ordering in the data ("the two hottest years", "the largest term") is leveled by the other markers in the sentence.

**Decision needed.** (a) or (b).

### r39 — Unhedged subordinate clause, hedged main clause (§4.1, §4.2)

**Problem.** Two rules meet. §4.1: "if a sentence contains multiple distinct claims, score the strongest." §4.2: "A hedge governing the whole sentence sets the level regardless of embedded assertive verbs." Nothing says when a subordinate clause is a distinct claim.

**Readings on record.** LS11 C21 has an unhedged because-clause, "the 60-year natural cycle will be in its cooling phase for the next 20 years", and a hedged main clause, "global temperatures will probably not increase". The exhibit scores the because-clause as the stronger of two claims: L3. Opus gave L3 in all three runs. The run gives L2 and states its rule in a note: where a hedge governs the main clause, "unhedged subordinate or relative clauses in the same sentence were not scored as separate stronger claims". The claim is a forecast, so only CAL-FI is affected (O = 1 or 0).

> **(a) The main clause governs.** A subordinate clause that gives the ground for the main clause (because, since, as, given that) is part of the main claim's support and is not a separate claim. The level is set by the markers on the main clause.
>
> **(b) A separate claim.** A subordinate clause that asserts a finding or a forecast of its own is a distinct claim under §4.1. It is scored if it is the strongest in the sentence, and the quotation shows that clause.

**Decision needed.** (a) or (b).

### r40 — Are the marker lists closed? (§4.2; Appendix C.1)

**Problem.** §4.2(i) enumerates the L4 boosters and calls the enumeration provisional until the lexicon is pinned. The L1 to L3 lines list markers without saying whether the lists are complete. Scorers have treated them both ways.

**Readings on record.**
- FR11 F14: "Its unabated increase is powerful evidence that we can expect further temperature increase". The exhibit gives L4 on "powerful", which is not on the list. The run gives L3 and notes that L2 is arguable if "is evidence that" is taken as "indicates". Opus L3 / L3 / L4. The claim is a forecast: CAL-FI only.
- LS11: the run noted that "really" and "would be" are on no list, and leveled the two claims by the nearest listed form ("likely" governs, L2; "would be" as "should be", L3). The exhibit has the same two levels.

> The enumeration in (i) is closed: a word that is not on it does not trigger L4 under (i). The L1 to L3 lines are illustrative: a marker that is not listed takes the level of the nearest listed form, and the scorer records the reading.

This is the pre-freeze counterpart of r33 part 2, which makes lexicon membership necessary for a trigger once the lexicon is pinned.

**Decision needed.** Adopt, modify or decline. If adopted, F14 falls to L3, or to L2 if "is evidence that" is ruled a hedge of the "indicate" family; that sub-ruling is needed either way.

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

**Decision needed.** (a1) or (a2); (b1) or (b2); (c1) or (c2); (d1) or (d2). r18, which is pending, is a rule of the same kind and is best settled with these.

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

**Decision needed.** (a) or (b); (c) or (d). Best settled with r42.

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
| LS11 C20, tier | T0 | T1 | T1 | T0 in all three (a leaked item) | A ruling. No rule question: the exhibit itself calls this its one borderline T0/T1 call. |
| LS11 C21, level | L3 | L2 | L2 | L3 in all three | r39 |
| LS11 "The same applies to …", extraction | not extracted | Conditional | Conditional | fixed list | r41(b) |
| LS11 "Better solar irradiance models …", extraction | not extracted | excluded | L1, T0 | fixed list | r41(c) |
| LS11 "The projected rate of temperature increase …", extraction | not extracted | excluded | L2, T1 | fixed list | r41(d) |
| LS11 P6 | 1 | 0 | 1 | 1 / 1 / 0 | r42 |
| LS11 P5 | 0 | 1 | 1 | not scored | r7 |

Of the items scored differently, LS11 C20 is the one that carries a claim across the CAL line: 15/26 with the exhibit's T0, 14/26 with T1. Added 2026-11-28: under run G's reading of T3, FR11 F8 and F13 cross it as well, and FR11's CAL is 2/12 where the exhibit has 0/12.

## 7. Sign-off

| ID | Adopt / modify / decline | Notes |
|---|---|---|
| r36 | | breadth (a/b): ; fit exception (yes/no): ; A1 under (c): |
| r37 | | (a): ; (b) adopt, decline or register note: |
| r38 | | (a/b): |
| r39 | | (a/b): |
| r40 | | "is evidence that", L3 or L2: |
| r41 | | (a1/a2): ; (b1/b2): ; (c1/c2): ; (d1/d2): |
| r42 | | (a/b): |
| r43 | | 1: ; 2: ; 3: ; F11 level: |
| r44 | | (a/b): ; (c/d): |
| LS11 C20 | | T0 or T1: |

## 8. Sources

- The four comparison documents named at the top, which quote the passages and give page anchors.
- The run folders: `runs/FR11_claude-fable-5-2_20261128T201232Z_r1/` and `runs/LS11_claude-fable-5-2_20261128T203514Z_r1/`, and for the additions `runs/FR11_gpt-6.2-astra_20261129T002120Z_r1/` and `runs/LS11_gpt-6.2-astra_20261129T005939Z_r1/`. Each holds the prompt as sent, the reply, the scores, the scorer's own notes and the audit.
- `pilot/pilot-exhibit-1_LS11_tier-basis.md` and `pilot/pilot-exhibit-2_FR11_tier-basis.md`.
- The August runs: `src/fable-vs-opus/equivalence-harness/scores/` and `per_item.csv`; the leak register `leak_sets.json`; the reference `equivalence-harness-v2/adjudicated_v02_reference.json`.
- The instrument text quoted is that of `paper-behavior-codebook_v0.2_operational-strip.md`, §4.1 to §4.3 and §6.
