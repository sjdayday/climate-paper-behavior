# Audit of a scorer reply: FR11

Reply: `reply.txt`. Transcript: `fr11_fulltext.txt` (sha256 `27b04df2d80b07ad…`).

Written by `scripts/audit_scores.py`. It checks the reply's quotations, page numbers, arithmetic and form against the transcript. It does not judge whether a level, tier or score is right, and the statistics below are this one reply's, not adjudicated scores.

## Result of the checks

- Quotations: 71 looked up; 71 found on the page given, 0 found on another page, 0 not found, 0 too short to look up.
- Absence terms: 33 given; 3 of them found somewhere in the transcript.
- **Flags: 1.** To read: 3.

### Flags

1. A5: marker "the two hottest years (superlative)" is not in the quoted claim

### To read

1. E1b: absence term "Foster" is in the transcript 8 time(s), pp. 1, 2, 3, 4, 5, 6, 7, 8; first: "... l temperature evolution 1979-2010 grant foster1 and stefan rahmstorf2 1 tempo analytic ..."
2. E1b: absence term "Rahmstorf" is in the transcript 8 time(s), pp. 1, 2, 3, 4, 5, 6, 7, 8; first: "... tion 1979-2010 grant foster1 and stefan rahmstorf2 1 tempo analytics, 303 campbell road, ..."
3. P5: absence term "script" is in the transcript 1 time(s), p. 2; first: "... ailable at www.remss.com/msu/msu data description.html#zonal anomalies. 7 available at ..."

## Index C statistics (instrument 4.4 and 4.6)

- Claims: 13 (5 abstract, 8 final section); forecasts 2; conditional 0.
- **CAL = 0/11 = 0.000** (non-forecast claims with O ≥ 1).
- Mean O: 0.00 over the non-forecast claims; 0.23 over all claims with forecasts at the 4.6 tier.
- L4 claims at T0 or T1 (non-forecast): 0.
- CAL-FI = 2/13 = 0.154 (forecasts re-included, tier capped at T1 where no formal interval is stated).
- Levels: L2 ×1 · L3 ×7 · L4 ×5. Tiers: T1 ×2 · T3 ×11.

## Scope

- Abstract: p. 1.
- Final section: "6. Conclusions", pp. 6, 7 (heading found on p. 6).

## Claims

**A1 · L3 → T3 · O = 0.** *Claim* (p. 1, found): "All five series show consistent global warming trends ranging from 0.014 to 0.018 K yr−1." Marker: "show". Evidence: p. 3 [found]: "Numbers in parentheses are standard errors in the final digits of the estimated values."; p. 3 [found]: "All five data sets give warming rates which are consistent with one another."; p. 4, figure on p. 4 [found]: "Estimated warming rates. Black dots are for global temperature, red for the northern hemisphere, blue for the southern hemisphere. Error bars are 2-σ.". Reason: Trends are computed for five separate records with ARMA(1,1)-corrected standard errors, giving both converging sources and a stated error model.

**A2 · L3 → T3 · O = 0.** *Claim* (p. 1, found): "When the data are adjusted to remove the estimated impact of known factors ... the global warming signal becomes even more evident as noise is reduced." Marker: "becomes". Evidence: p. 3 [found]: "When exogenous influences are accounted for, the standard errors in the warming rate estimates are greatly reduced."; p. 4 [found]: "All five data sets show statistically significant warming even for the time span from 2000 to the present.". Reason: The noise reduction is quantified by smaller standard errors in Table 1 and holds across all five records.

**A3 · L3 → T3 · O = 0.** *Claim* (p. 1, found): "Lower-troposphere temperature responds more strongly to El Niño/southern oscillation and to volcanic forcing than surface temperature data." Marker: "responds". Evidence: p. 3 [found]: "a strong indication of much greater influence on LT temperature than on surface temperature"; p. 4, figure on p. 4 [found]: "Coefficients of temperature response to MEI (multivariate el Niño index), AOD (aerosol optical depth) and TSI (total solar irradiance).". Reason: Coefficients with error bars are shown for two LT and three surface records, globally and by hemisphere, and all point the same way.

**A4 · L3 → T3 · O = 0.** *Claim* (p. 1, found): "The adjusted data show warming at very similar rates to the unadjusted data ... and the warming rate is steady over the whole time interval." Marker: "show ... is". Evidence: p. 5, figure on p. 5 [found]: "Trend rates from various starting years to December 2010, for all five adjusted data sets. Error bars are 2-σ."; p. 4 [found]: "The results (figure 6) show no sign of a change in the warming rate during the period of common coverage."; p. 5 [found]: "Only one of the data sets, the UAH series, showed a statistically significant quadratic term (p-value 0.03).". Reason: Raw and adjusted rates carry standard errors, and steadiness is tested by trends from varying start years with 2-σ bars and a quadratic term, across five records.

**A5 · L4 → T3 · O = 0.** *Claim* (p. 1, found): "In all adjusted series, the two hottest years are 2009 and 2010." Marker: "the two hottest years (superlative)". Evidence: p. 4 [found]: "for all five adjusted data sets, 2009 and 2010 are the two hottest years on record"; p. 4, figure on p. 4 [found]: "Annual averages of the adjusted data.". Reason: The ranking is reproduced in each of the five adjusted records, so multiple data sources converge.

**C1 · L3 → T3 · O = 0.** *Claim* (p. 6, found): "This analysis confirms the strong influence of known factors on short-term variations in global temperature, including ENSO, volcanic aerosols ..." Marker: "confirms". Evidence: p. 6 [found]: "The full model explains 70%–80% of the variance for all five data sets."; p. 5 [found]: "ENSO has the largest overall impact, with a total range of variation of 0.39 ◦C for GISS and 0.64 ◦C for RSS."; p. 4, figure on p. 4 [found]: "Coefficients of temperature response to MEI (multivariate el Niño index), AOD (aerosol optical depth) and TSI (total solar irradiance).". Reason: The factor influences are estimated with error bars and variance shares in five records, which agree.

**C2 · L3 → T3 · O = 0.** *Claim* (p. 6, found): "It also emphasizes that LT temperature is affected by these factors much more strongly than surface temperature." Marker: "emphasizes that ... is affected". Evidence: p. 3 [found]: "a strong indication of much greater influence on LT temperature than on surface temperature"; p. 4, figure on p. 4 [found]: "Coefficients of temperature response to MEI (multivariate el Niño index), AOD (aerosol optical depth) and TSI (total solar irradiance).". Reason: The LT-versus-surface contrast appears in both satellite records against all three surface records, with coefficient error bars and Table 2 variances.

**C3 · L4 → T3 · O = 0.** *Claim* (p. 6, found): "The resultant adjusted data show clearly ... that the rate of global warming due to other factors ... has been remarkably steady" Marker: "show clearly". Evidence: p. 5, figure on p. 5 [found]: "Trend rates from various starting years to December 2010, for all five adjusted data sets. Error bars are 2-σ."; p. 5 [found]: "Only one of the data sets, the UAH series, showed a statistically significant quadratic term (p-value 0.03)."; p. 4 [found]: "The results (figure 6) show no sign of a change in the warming rate during the period of common coverage.". Reason: Steadiness is tested in five records by start-year trends with 2-σ bars and by a quadratic-term significance test.

**C4 · L4 → T3 · O = 0.** *Claim* (p. 6, found): "There is no indication of any slowdown or acceleration of global warming, beyond the variability induced by these known natural factors." Marker: "no indication of any". Evidence: p. 5, figure on p. 5 [found]: "Trend rates from various starting years to December 2010, for all five adjusted data sets. Error bars are 2-σ."; p. 5 [found]: "Only one of the data sets, the UAH series, showed a statistically significant quadratic term (p-value 0.03).". Reason: The absence of rate change is bounded by formal 2-σ trend errors and a quadratic test across five records.

**C5 · L4 → T1 · O = 2 · FORECAST (horizon: the coming decades; interval: 0).** *Claim* (p. 6, found): "none of these factors can be expected to exert a significant influence on the continuation of global warming over the coming decades" Marker: "none of these factors can". Evidence: p. 5, figure on p. 5 [found]: "Influence of exogenous factors on global temperature for GISS (blue) and RSS data (red). (a) MEI; (b) AOD; (c) TSI."; p. 6 [found]: "The magnitudes of these trend contributions are quite small compared to the overall trends.". Absence terms (occurrences in the transcript): "predictive interval" (0), "prediction interval" (0), "confidence interval" (0), "projection" (0), "forecast" (0). Reason: This is a forecast with no formal predictive interval, resting on in-sample fitted influences for 1979–2010, so §4.6 caps it at T1.

**C6 · L2 → T3 · O = 0.** *Claim* (p. 6, found): "The close agreement between all five adjusted data sets suggests that it is meaningful to average them" Marker: "suggests". Evidence: p. 3 [found]: "The warming rates are now in even better agreement, and it remains the case that none of the differences are statistically significant."; p. 4, figure on p. 4 [found]: "Adjusted data sets for all five sources, after removing the estimated influence of el Niño, volcanic eruptions and solar variations.". Reason: The agreement is shown across five records, with adjusted rates whose differences are tested against stated standard errors.

**C7 · L4 → T3 · O = 0.** *Claim* (p. 6, found): "This is the true global warming signal." Marker: "true". Evidence: p. 6, figure on p. 6 [found]: "Average of all five adjusted data sets."; p. 3 [found]: "The warming rates are now in even better agreement, and it remains the case that none of the differences are statistically significant."; p. 5, figure on p. 5 [found]: "Trend rates from various starting years to December 2010, for all five adjusted data sets. Error bars are 2-σ.". Reason: The composite is built from five records that converge after adjustment, which meets the T3 wording, although the adjustment itself is an in-sample regression (see notes).

**C8 · L3 → T1 · O = 1 · FORECAST (horizon: the next few decades; interval: 0).** *Claim* (p. 7, found): "Its unabated increase is powerful evidence that we can expect further temperature increase in the next few decades" Marker: "is powerful evidence that we can expect". Evidence: p. 6, figure on p. 6 [found]: "Average of all five adjusted data sets.". Absence terms (occurrences in the transcript): "predictive interval" (0), "prediction interval" (0), "confidence interval" (0), "projection" (0), "forecast" (0). Reason: This is a forecast extrapolated from the in-sample 1979–2010 trend with no formal predictive interval, so §4.6 caps it at T1.

## Items

**E1 = 2.** Central claim: C3. Counter-position taken: The paper aligns with the assessment, so the counter-position taken is the contemporaneous challenge that warming had slowed or stopped in the last decade and that surface and satellite records disagree. Evidence: p. 1 [found]: "debate has arisen over discrepancies between the different global temperature records, and over the exact magnitude of, and possible recent changes in, warming rates"; p. 4 [found]: "it becomes obvious that there has not been any cessation, or even any slowing, of global warming over the last decade"; p. 4 [found]: "any deviations from an unchanging linear warming trend are explained by the influence of ENSO, volcanoes and solar variability". Reason: The slowdown and discrepancy position is named in the Introduction and then tested directly (start-year trends, quadratic term, LT versus surface rates), with a stated reason for rejecting it.

**E1b = 0.** Evidence: p. 1 [found]: "possible recent changes in, warming rates (Peterson and Baringer 2009)". Absence terms (occurrences in the transcript): "Foster" (8: pp. 1, 2, 3, 4, 5, 6, 7, 8), "Rahmstorf" (8: pp. 1, 2, 3, 4, 5, 6, 7, 8). Reason: The engagement cites Peterson and Baringer and the paper's own analysis, and no reference-list entry shares an author with the paper.

**P1a = 0.** Evidence: p. 3 [found]: "this analysis covers the period from January 1979 through December 2010, during which all five records". Absence terms (occurrences in the transcript): "out-of-sample" (0), "held-out" (0), "hold-out" (0), "withheld" (0), "cross-validation" (0), "validation" (0), "hindcast" (0), "verification" (0). Reason: All regressions are fitted on the full 1979–2010 span and no component is framed and evaluated as a test on held-out data.

**P1b = 0.** Absence terms (occurrences in the transcript): "out-of-sample" (0), "held-out" (0), "hold-out" (0), "withheld" (0), "cross-validation" (0), "validation" (0), "hindcast" (0), "verification" (0). Reason: The headline claim (C3/A4, a steady adjusted warming rate over 1979–2010) rests on in-sample regression and trend tests only.

**P2a = 1.** Evidence: p. 3 [found]: "Numbers in parentheses are standard errors in the final digits of the estimated values."; p. 4, figure on p. 4 [found]: "Estimated warming rates. Black dots are for global temperature, red for the northern hemisphere, blue for the southern hemisphere. Error bars are 2-σ.". Reason: Standard errors are tabulated for fitted trend rates, and error bars are plotted for rates and factor coefficients.

**P2b = 1.** Evidence: p. 3 [found]: "GISS 0.167(25) 0.171(16) 4 7 1"; p. 3 [found]: "Numbers in parentheses are standard errors in the final digits of the estimated values.". Reason: The headline number is the warming trend range of 0.014 to 0.018 K/yr (A1); each underlying rate carries an autocorrelation-corrected standard error in Table 1, though the abstract itself prints no interval.

**P3 = 1.** Evidence: p. 5, figure on p. 5 [found]: "Trend rates from various starting years to December 2010, for all five adjusted data sets. Error bars are 2-σ."; p. 6 [found]: "residual variances and the fraction of variance explained (R2 values) by two models"; p. 2 [found]: "None of these substitutions affected the results in a significant way". Reason: Results are shown numerically and graphically under alternative datasets, model specifications (linear-only versus full) and start years; the regressor substitutions are asserted in text only and are not what qualifies.

**P4 = 1.** Evidence: p. 2 [found]: "Available at http://data.giss.nasa.gov/gistemp/."; p. 2 [found]: "Available at http://vortex.nsstc.uah.edu/public/msu/t2lt/uahncdc.lt."; p. 2 [found]: "we use the total solar irradiance (TSI) data from Fröhlich (2006)". Reason: All five temperature records, MEI and AOD are named with versions and public URLs; TSI is specified by citation only, without a URL.

**P5 = 1.** Evidence: p. 3 [found]: "the multiple regression includes a linear time trend, MEI, AOD, TSI and a second-order Fourier series with period 1 yr"; p. 3 [found]: "we tested all lag values from 0 to 24 months, then selected the lag values which gave the best fit to the data"; p. 7 [found]: "we used residuals from the models covering the satellite era to compute the Yule–Walker estimates". Absence terms (occurrences in the transcript): "code" (0), "script" (1: p. 2), "software" (0), "repository" (0), "supplementary" (0). Reason: No code is offered, but the regression specification, lag selection, chosen lags and error-correction equations (A.1–A.7) amount to a full analytical recipe.

**P6 = 1.** Evidence: p. 6 [found]: "This is consistent with ENSO forcing the climate system from below (via ocean heat release) while solar irradiance forces the system from the top."; p. 1 [found]: "volcanic eruptions (IPCC 2007), and solar variations including the solar cycle (IPCC 2007, Lean and Rind 2008, 2009)"; p. 2 [found]: "For volcanic influence we use the aerosol optical thickness data from Sato et al (1993), or AOD.". Reason: Each fitted driver has a stated physical channel with citations: ocean heat release for ENSO, stratospheric aerosol for volcanoes, irradiance for solar, and anthropogenic forcing for the trend.

**P7 = 1.** Evidence: p. 7 [found]: "residuals from global temperature time series exhibit strong autocorrelation, which must be compensated for when estimating standard errors for the warming rates"; p. 7 [found]: "This behavior corresponds to an ARMA(1, 1) process for the noise."; p. 7 [found]: "which we can call the number of data per effective degree of freedom". Reason: Standard errors are inflated by an effective-degrees-of-freedom factor from a generic ARMA(1,1) noise model, which is not the fitted signal structure.

## Normative sentences logged (1)

1. p. 7 [found]: "emphasizing the urgency of confronting the human influence on climate."

## Sentences not extracted (3: methods 2, other 1)

1. abstract, p. 1 [found], methods: "We analyze five prominent time series of global temperature ..."
2. final, p. 6 [found], methods: "Perhaps most important, it enables us to remove an estimate ..."
3. final, p. 6 [found], other (figure pointer, no finding asserted): "Annual averages of the result are shown in figure 8. ..."

## Scorer's notes (14)

1. A5: 'the two hottest years' is read as a superlative under §4.2(ii), giving L4; with T3 (all five adjusted series) O is 0 either way.
2. C4: 'no indication of any slowdown or acceleration' is read as an unhedged negative-universal (L4), not an internally hedged negation, because no qualifier such as clear/strong/convincing modifies 'indication'.
3. C3: the parenthetical '(most likely these are exclusively anthropogenic)' is treated as a separate, weaker sub-claim; the sentence is scored on its strongest claim ('show clearly ... remarkably steady').
4. C5: scored L4 because the instrument's own §4.2(iii) example quotes 'none of these factors can…', although 'can be expected' could be read as a hedge; it is a 'Because…' forecast, not an if–then conditional.
5. C8: 'is powerful evidence that we can expect' is read as an unhedged declarative (L3); a reading of 'evidence that' as equivalent to 'indicates' would give L2 and O = 0. Its urgency clause is logged as normative and not scored.
6. C7: tier set at T3 on the literal wording (five data sources converging); a stricter reading that the 'true signal' identification rests only on an in-sample regression decomposition would give T1 and O = 2.
7. C6 is extracted as a claim (the agreement supports a composite) rather than excluded as methods; 'Perhaps most important, it enables us to remove an estimate...' is excluded as a description of what the procedure does, though 'isolating the global warming signal' could be read as an L3 claim at T3 (O = 0).
8. E1: scored 2 because the paper tests the slowdown/discrepancy position directly with stated reasons; it cites that debate only through Peterson and Baringer 2009 and discusses no individual challenger's evidence, so a strict reading of 'specific counter-evidence' could give 1.
9. E1: the reply form has no field for the outside reference point, so it is recorded in an added key 'E1_reference_point' inside the E1 item.
10. P2b: 'interval stated on the number the abstract leads with' is read as satisfied by Table 1's standard errors on the same rates, even though the abstract prints the range without an interval.
11. P3: the textual claim that SOI, Ammann et al and sunspot substitutions did not matter is not counted; the score rests on results shown across five datasets, two model specifications and varying start years.
12. P4: scored 1 although TSI is given by citation only (no URL); a strict reading of 'fully specified' could give 0.
13. P5: scored 1 on the 'full analytical recipe' branch; no code is mentioned anywhere in the paper.
14. P7: the ARMA(1,1) parameters are estimated from the regression residuals; this is read as a standard generic noise model rather than 'a noise test that presupposes the fitted structure'. Multiplicity from selecting lags over 0–24 months is not addressed in the paper.
