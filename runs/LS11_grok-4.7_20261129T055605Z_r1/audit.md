# Audit of a scorer reply: LS11

Reply: `reply.txt`. Transcript: `ls11_fulltext.txt` (sha256 `5479128ad9babd6f…`).

Written by `scripts/audit_scores.py` (sha256 `1302918bb35ccdd5…`). It checks the reply's quotations, page numbers, arithmetic and form against the transcript. It does not judge whether a level, tier or score is right, and the statistics below are this one reply's, not adjudicated scores.

## Result of the checks

- Quotations: 110 looked up; 105 found on the page given, 4 found on another page, 1 not found, 0 too short to look up.
- Absence terms: 18 given; 2 of them found somewhere in the transcript.
- **Flags: 5.** To read: 2.

### Flags

1. C1 evidence 2: quotation is on p. 12, not on p. 11 as given
2. C1 evidence 3: quotation is on p. 8, not on p. 9 as given
3. C13 evidence 1: quotation is on p. 16, not on p. 15 as given
4. C17 evidence 2: quotation NOT FOUND in the transcript: "T1 1998.58 +/- 1.3 year". Longest run of its words that is there (p. 29): "1998.58 +/- 1.3 year".
5. C19 evidence 1: quotation is on p. 16, not on p. 15 as given

### To read

1. P2b: absence term "+/-" is in the transcript 16 time(s), pp. 8, 9, 11, 12, 29; first: "... since 1950 (fig. 3) has a slope of 0.66 +/- 0.08°c/century (r2 = 0.59) and begins ( ..."
2. P2b: absence term "uncertainty" is in the transcript 4 time(s), pp. 3, 13, 21, 28; first: "... ser et al., 2000]. for example, a large uncertainty regarding the equilibrium climate sensi ..."

## Index C statistics (instrument 4.4 and 4.6)

- Claims: 26 (7 abstract, 19 final section); forecasts 2; conditional 1.
- **CAL = 10/24 = 0.417** (non-forecast claims with O ≥ 1). Overreaching: A2, A3, C3, C6, C7, C8, C9, C10, C11, C17.
- Mean O: 0.50 over the non-forecast claims; 0.50 over all claims with forecasts at the 4.6 tier.
- L4 claims at T0 or T1 (non-forecast): 1 (C10).
- CAL-FI = 11/26 = 0.423 (forecasts re-included, tier capped at T1 where no formal interval is stated).
- Levels: L1 ×2 · L2 ×6 · L3 ×13 · L4 ×4 · Conditional ×1. Tiers: T0 ×2 · T1 ×11 · T2 ×10 · T3 ×2 · link ×1.

## Scope

- Abstract: p. 2.
- Final section: "8) Discussion and conclusion", pp. 18, 19, 20 (heading found on p. 18).

## Claims

**A1 · L3 → T2 · O = 0.** *Claim* (p. 2, found): "the residuals showed an approximate linear upward trend after 1942" Marker: "showed". Evidence: p. 9 [found]: "The extrapolation period 1950 to 2010 shows an upward linear pattern of residuals"; p. 6 [found]: "the model would be tested on its forecasting capability"; p. 8 [found]: "has a slope of 0.66 +/- 0.08ºC/century". Reason: The upward residual trend is the reported outcome of the pre-1950 fit extrapolated past 1950, which the paper frames as a forecasting test.

**A2 · L3 → T1 · O = 1.** *Claim* (p. 2, found): "The resulting full natural plus anthropogenic model fits the entire 160 year record very well." Marker: "fits". Evidence: p. 9 [found]: "fits the entire 160-year record better than any model we have seen"; p. 9 [found]: "assumed to be in effect since 1942". Reason: The full model’s agreement is goodness of fit on the same record used to set both the natural coefficients and the residual anthropogenic trend.

**A3 · L4 → T2 · O = 1.** *Claim* (p. 2, found): "Residual analysis does not provide any evidence for a substantial cooling effect due to sulfate aerosols from 1940 to 1970." Marker: "does not provide any evidence". Evidence: p. 13 [found]: "show not a decline but a constant linear rise"; p. 13 [found]: "determined fitting the data before 1950"; p. 6 [found]: "tested on its forecasting capability". Reason: The no-cooling conclusion is drawn from residuals of the pre-1950 model over 1950–1970, the held-out span the paper treats as a test.

**A4 · L3 → T3 · O = 0.** *Claim* (p. 2, found): "which is visible in the global temperature since 1850 and has been observed also in numerous multisecular climatic records" Marker: "is". Evidence: p. 12 [found]: "both records show a clear 60-year cycle"; p. 11 [found]: "the best sinusoidal fit gives a period of about 61.5 +/- 4 years"; p. 8 [found]: "The model fit is R2 = 0.53.". Reason: Hadley fit, the post-1950 extrapolation, and the paper’s own sinusoidal fits to two independent multi-secular records converge on the asserted cycle.

**A5 · L2 → T1 · O = 0.** *Claim* (p. 2, found): "suggest a mechanism for both the 60-year climate cycle and a portion of the long-term warming trend" Marker: "suggest". Evidence: p. 17 [found]: "these TSI proxy models can approximately reproduce the quasi 60-year modulation"; p. 17 [found]: "0.11ºC/century is reproduced by the TSI reconstructions"; p. 41 [found]: "calibrate the model to reproduce the ACRIM trend increase from 1980 to 2000". Reason: The solar-mechanism suggestion rests on an in-sample phenomenological match, and the proxy is calibrated to ACRIM rather than tested out of sample.

**A6 · L2 → T2 · O = 0.** *Claim* (p. 2, found): "Our results suggest that ... the anthropogenic contribution to climate change since 1970 should be around half of that previously claimed" Marker: "suggest". Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural"; p. 9 [found]: "combined warming of about 0.32oC on the total observed warming of about 0.5oC since 1970"; p. 6 [found]: "the model would be tested on its forecasting capability". Reason: The half-of-IPCC split is computed by applying cycles fitted before 1950 to post-1970 warming, the extrapolation the paper evaluates as a test.

**A7 · L1 → T1 · O = 0 · FORECAST (horizon: by 2100; interval: 0).** *Claim* (p. 2, found): "A 21st Century forecast suggests that climate may warm less than 1 ºC by 2100." Marker: "may". Evidence: p. 15 [found]: "about 0.6 °C above 2000 values". Absence terms (occurrences in the transcript): "prediction interval" (0), "confidence interval" (0), "uncertainty band" (0). Reason: The 2100 figure is a point extrapolation, and with no formal predictive interval the forecast tier is capped at T1.

**C1 · L2 → T3 · O = 0.** *Claim* (p. 18, found): "Herein we have argued that the global surface instrumental temperature record, as well as longer term records, contain a quasi 60-year natural cycle." Marker: "we have argued". Evidence: p. 12 [found]: "both records show a clear 60-year cycle"; p. 11 [found on p. 12, not p. 11]: "a period of about 59.5 +/- 4 years"; p. 9 [found on p. 8, not p. 9]: "forecasting the multidecadal oscillations of the temperature after 1942". Reason: The cycle claim is supported by the Hadley decomposition, its post-1950 extrapolation, and independent multi-secular fits reported in the paper.

**C2 · L1 → T0 · O = 0.** *Claim* (p. 18, found): "This cycle may be associated with a low frequency modulation of the ocean oscillations such as the ENSO signal." Marker: "may". Evidence: p. 10 [found]: "The long-term ENSO-type signal has been shown to be quasi-periodic". Reason: The ENSO association is asserted from cited studies; this paper does not analyze an ENSO series itself.

**C3 · L3 → T1 · O = 1.** *Claim* (p. 18, found): "a perfect match is difficult to obtain because of the uncertainties" Marker: "is". Evidence: p. 17 [found]: "can only approximately reproduce the real multidecadal TSI variation". Reason: The difficulty of a perfect match is the authors’ reading of their in-sample TSI-proxy comparison, not a held-out test.

**C4 · L2 → T1 · O = 0.** *Claim* (p. 18, found): "this quasi 60-year cycle observed in the temperature record likely has an astronomical/solar and, therefore, natural origin." Marker: "likely". Evidence: p. 17 [found]: "Figure 6 confirms that there is good agreement, especially after 1900". Reason: The solar-origin inference is supported by the in-sample Figure 6 correspondence, not by a held-out test of that attribution.

**C5 · L2 → T1 · O = 0.** *Claim* (p. 18, found): "The projected rate of temperature increase due to human influences in our analysis suggests a value for climate sensitivity." Marker: "suggests". Evidence: p. 8 [found]: "has a slope of 0.66 +/- 0.08ºC/century". Reason: The sensitivity inference is a transformation of the fitted residual slope, not itself an out-of-sample test.

**C6 · L3 → T1 · O = 1.** *Claim* (p. 18, found): "the anthropogenic warming resulting from doubled forcing would be ... about 1-1.5°C from our linear model" Marker: "would be". Evidence: p. 8 [found]: "has a slope of 0.66 +/- 0.08ºC/century"; p. 18 [found]: "based on historical doubling times for carbon dioxide [Loehle, 2010]". Reason: The 1–1.5°C figure is calculated from the fitted residual slope plus a cited doubling time, without an out-of-sample test of that number.

**C7 · L3 → T1 · O = 1.** *Claim* (p. 19, found): "We showed that the Hadley global anomaly data from 1850 to 1950 are matched closely" Marker: "showed". Evidence: p. 8 [found]: "The model fit is R2 = 0.53.". Reason: The close match is the in-sample fit of the harmonic model to the 1850–1950 data used to estimate it.

**C8 · L4 → T2 · O = 1.** *Claim* (p. 19, found): "The residuals from this model after 1950 are strictly linear" Marker: "strictly". Evidence: p. 8 [found]: "A linear fit to the residuals since 1950 ... has a slope of 0.66 +/- 0.08ºC/century"; p. 6 [found]: "the model would be tested on its forecasting capability". Reason: Strict linearity is their characterization of post-1950 residuals from the extrapolation they frame and report as a forecasting test.

**C9 · L3 → T1 · O = 1.** *Claim* (p. 19, found): "our full model (natural plus anthropogenic effects after 1942) closely matched the full 160-year record." Marker: "matched". Evidence: p. 9 [found]: "fits the entire 160-year record better than any model we have seen". Reason: The full-record match uses an anthropogenic trend fitted to the same 1950–2010 residuals being described, so it is in-sample fit.

**C10 · L4 → T0 · O = 3.** *Claim* (p. 19, found): "It had far higher pattern accuracy than any traditional analytical computer general circulation climate model output." Marker: "higher ... than any". Evidence: p. 5 [found]: "do not reproduce the climate oscillations at the decadal and multidecadal scales [Scafetta, 2010]". Absence terms (occurrences in the transcript): "RMSE" (0), "skill score" (0), "mean squared error" (0). Reason: No pattern-accuracy comparison with circulation-model output is computed in this paper; the GCM side is only cited.

**C11 · L4 → T2 · O = 1.** *Claim* (p. 19, found): "there are no unexplained residuals corresponding to the period of assumed influence" Marker: "no". Evidence: p. 13 [found]: "shows a cooling in the 1950s through 1970s without any forcing from tropospheric aerosols"; p. 13 [found]: "determined fitting the data before 1950". Reason: The negative residual claim is the reported reading of the pre-1950 model’s held-out residuals, which the paper treats as a test.

**C12 · L3 → T2 · O = 0.** *Claim* (p. 19, found): "we can see that more than half of the warming since the 1970s is the result of the timing of the upturn" Marker: "we can see". Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural"; p. 6 [found]: "tested on its forecasting capability". Reason: The more-than-half split applies pre-1950 cycle amplitudes to post-1970 warming in the extrapolation the paper evaluates as a test.

**C13 · L3 → T2 · O = 0.** *Claim* (p. 19, found): "Our empirical model further predicts a lack of warming since about 2000, in contrast to IPCC models" Marker: "predicts". Evidence: p. 15 [found on p. 16, not p. 15]: "the downturn in temperature evident in the satellite observations after 2000"; p. 2 [found]: "extrapolated from 1951 to 2009". Reason: The post-2000 downturn is inside the 1951–2009 extrapolation the paper frames as a test and compares with observations already in hand by publication.

**C14 · L3 → T2 · O = 0.** *Claim* (p. 19, found): "we have shown that the effect of natural oscillations is critical for proper assessment of anthropogenic impacts on the climate system." Marker: "we have shown". Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural". Reason: The importance claim is inferred from the out-of-sample attribution split, in which natural cycles account for most post-1970 warming.

**C15 · Conditional → link · O = 0.** *Claim* (p. 20, found): "If ... is due partially to natural cycles, then any model-based estimate of climate sensitivity ... will be too high" Marker: "If ... then". Evidence: p. 9 [found]: "is mostly a consequence of the combination of the 20- and 60-year natural cycles". Reason: The if-then link is logical: assigning the natural portion of recent warming to greenhouse gases raises the implied sensitivity.

**C16 · L3 → T2 · O = 0.** *Claim* (p. 20, found): "The same applies to attribution studies that focus on these decades." Marker: "applies". Evidence: p. 9 [found]: "warming increase observed from 1970 to 2000 is mostly a consequence of ... natural cycles". Reason: The extension to attribution studies rests on the same out-of-sample result that 1970–2000 warming is mostly cyclic.

**C17 · L3 → T1 · O = 1.** *Claim* (p. 20, found): "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" Marker: "give". Evidence: p. 9 [found]: "Both cycles were at their minima in about 1970 and at their maxima around 2000"; p. 29 [NOT FOUND]: "T1 1998.58 +/- 1.3 year". Reason: The exaggeration claim is read off the fitted cycle phase, an in-sample parameter, not a held-out test of the depictions.

**C18 · L2 → T2 · O = 0.** *Claim* (p. 20, found): "no more than 0.4°C is likely to be" Marker: "likely". Evidence: p. 9 [found]: "about 50 +/- 10% of the 0.8oC global surface warming"; p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural". Reason: The 0.4°C bound is half of the reported 0.8°C, taken from the decomposition whose cycle part was evaluated on the post-1950 extrapolation.

**C19 · L3 → T1 · O = 1 · FORECAST (horizon: next 20 years; interval: 0).** *Claim* (p. 20, found): "the 60-year natural cycle will be in its cooling phase for the next 20 years" Marker: "will be". Evidence: p. 15 [found on p. 16, not p. 15]: "masked by the natural multidecadal 20 and 60-year cycles until 2040". Absence terms (occurrences in the transcript): "prediction interval" (0), "confidence interval" (0), "uncertainty band" (0). Reason: The cooling-phase statement is a forward extrapolation, and no formal predictive interval accompanies it, so the forecast tier is capped at T1.

## Items

**E1 = 2.** Central claim: A6. Counter-position taken: The paper opposes the contemporaneous IPCC AR4 WG1 attribution chapter (the instrument’s reference point): about 100% of warming since 1970 was anthropogenic, and natural forcing alone would have induced cooling. Evidence: p. 19 [found]: "about 100% of the warming observed since 1970 has been caused by anthropogenic forcing"; p. 19 [found]: "natural forcing alone (solar plus volcano) would have induced a cooling since 1970"; p. 19 [found]: "more than half of the warming since the 1970s is the result of the timing of the upturn". Reason: The paper names IPCC figures 9.5a and 9.5b and the 100% anthropogenic claim, then departs using its own cycle-timing and residual results.

**E1b = 0.** Evidence: p. 19 [found]: "matching other attribution studies [e.g., Hegerl et al., 2001; Thompson et al., 2009]"; p. 20 [found]: "a point also made by ... Klyashtorin and Lyubushin [2003]". Reason: Load-bearing engagement citations include Hegerl et al. 2001, Thompson et al. 2009, and Klyashtorin and Lyubushin 2003, who share no author with this paper.

**P1a = 1.** Evidence: p. 9 [found]: "The extrapolation period 1950 to 2010 shows an upward linear pattern of residuals"; p. 6 [found]: "the model would be tested on its forecasting capability"; p. 2 [found]: "extrapolated from 1951 to 2009". Reason: The harmonic model is fitted only through 1950, extrapolated to 2009, and the residual outcome is reported as a forecasting test.

**P1b = 1.** Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural"; p. 9 [found]: "combined warming of about 0.32oC on the total observed warming of about 0.5oC since 1970"; p. 6 [found]: "tested on its forecasting capability". Reason: Headline taken as A6, anthropogenic contribution since 1970 around half of the IPCC claim; that split is the reported outcome of the pre-1950 extrapolation.

**P2a = 1.** Evidence: p. 29 [found]: "A 0.121 +/- 0.015 ºC"; p. 29 [found]: "C 0.0042 +/- 0.0002 ºC/year". Reason: Table 1 reports standard errors on every fitted coefficient of the harmonic-plus-trend model.

**P2b = 0.** Evidence: p. 2 [found]: "should be around half of that previously claimed by the IPCC"; p. 2 [found]: "may warm less than 1 ºC by 2100". Absence terms (occurrences in the transcript): "+/-" (16: pp. 8, 9, 11, 12, 29), "confidence interval" (0), "standard error" (0), "uncertainty" (4: pp. 3, 13, 21, 28). Reason: Headline numbers taken as the abstract’s around half and less than 1 ºC; no uncertainty interval is stated on either.

**P3 = 1.** Evidence: p. 29 [found]: "used in Figure 1 (fit 1850-2010) and in Figure 2 (1850-1950)"; p. 30 [found]: "applied to the green and black TSI proxy model curves". Reason: Table 1 shows coefficients under two calibration windows, and Figure 6 shows the solar signature under two proxy inputs.

**P4 = 1.** Evidence: p. 30 [found]: "HadleyCRUT3 global surface temperature April 8, 2010 dataset"; p. 3 [found]: "global instrumental temperature estimates are first available [Brohan et al., 2006]". Reason: The primary series is named, dated, and tied to a published dataset paper, and the other series are cited to published sources.

**P5 = 1.** Evidence: p. 7 [found]: "fit by nonlinear least squares estimation using Mathematica functions, with phase and amplitude free but period fixed as above"; p. 7 [found]: "y (t) = A cos[2π (t-T1)/60] + B cos[2π (t-T2)/20] + C (t-1900) + D". Reason: Equation (1) plus the free and fixed parameters and the least-squares estimator is a full recipe in the paper, though no code archive is given.

**P6 = 0.** Evidence: p. 5 [found]: "The physical mechanisms responsible for the cycles are not understood yet"; p. 5 [found]: "it is reasonable to speculate that planetary tides and solar angular motion affect solar activity". Reason: The fitted 60- and 20-year drivers are only speculated about; the paper says their physical mechanisms are not understood.

**P7 = 0.** Evidence: p. 38 [found]: "randomly adding white noise to this model with variance derived from Fig. 1b". Absence terms (occurrences in the transcript): "autocorrelation" (0), "serial correlation" (0), "effective sample size" (0), "degrees of freedom" (0), "multiplicity" (0). Reason: No autocorrelation, effective-sample-size, or multiplicity adjustment is reported, and the supplemental noise test presupposes the fitted model.

## Normative sentences logged (1)

1. p. 20 [found]: "Reporting such a lower number would probably cause much less alarm than what was recently claimed by Rockström et al. [2009]."

## Sentences not extracted (13: assumption 2, methods 3, normative 1, other 2, restatement 5)

1. abstract, p. 2 [found], methods: "The climate change attribution problem is addressed ..."
2. abstract, p. 2 [found], methods: "Cycles in solar motion and activity of 60 ..."
3. abstract, p. 2 [found], methods: "The model was fit to the Hadley global ..."
4. abstract, p. 2 [found], assumption: "Herein we assume that the residual upward ..."
5. abstract, p. 2 [found], assumption: "The warming observed before 1942 is relatively ..."
6. final, p. 18 [found], other (methodological recommendation, not a world finding): "Better solar irradiance models or alternative solar ..."
7. final, p. 18 [found], restatement: "The weaker quasi 20-year cycle is not ..."
8. final, p. 19 [found], restatement: "The models adopted by the IPCC [2007] assume ..."
9. final, p. 19 [found], restatement: "This information can be deduced from a ..."
10. final, p. 19 [found], restatement: "However, these climate models are not able ..."
11. final, p. 20 [found], other (methodological prescription, not a world finding): "Proper consideration of these cycles and of ..."
12. final, p. 20 [found], restatement: "For example, a millenarian or longer period ..."
13. final, p. 20 [found], normative: "Reporting such a lower number would probably ..."

## Scorer's notes (18)

1. Where a sentence contained more than one distinct finding, the highest certainty level was scored, per section 4.1.
2. very, closely, and really were not treated as boosters because they are outside the provisional section 4.2(i) list.
3. The abstract aerosol sentence was scored L4 on the instrument’s example does not provide any evidence. In the conclusion, no clear evidence is L2, but the coordinate clause there are no unexplained residuals was scored as the stronger L4 claim.
4. A pre-1950 fit extrapolated to 2009 was treated as T2 only where the paper frames that extrapolation as a forecasting test and reports the outcome. Fit of a model on data used to construct it, including the full natural-plus-anthropogenic reconstruction, was T1.
5. Forecast tiers were capped at T1 because no formal predictive interval is stated. Table 1 phase standard errors were not treated as an interval accompanying the forecast.
6. E1’s outside reference point is IPCC AR4 WG1 Chapter 9 (2007), the contemporaneous attribution chapter, because the paper opposes that assessment.
7. The 20-year clearly detected sentence and the GCM not able to reproduce sentence were excluded as restatements of Scafetta 2010, and the millennial-cycle sentence as a restatement of Loehle and Singer 2010, despite assertive wording.
8. P2b is 0 because the abstract leads with around half and less than 1 ºC, and no interval is stated on either; 0.66 +/- 0.08 and 50 +/- 10% in the body are different numbers.
9. P4 is 1 from the dated HadCRUT3 name and published-source citations. The paper gives no repository URL.
10. P5 is 1 because Equation (1) and the least-squares specification are a recipe in the paper. No code archive is provided.
11. P6 is 0 because the paper says cycle mechanisms are not understood and only speculates, so a mechanism is not identified for each fitted driver.
12. P7 fails because the supplemental white-noise test presupposes the fitted structure, and autocorrelation, effective sample size, and multiplicity are absent.
13. The explicit if-then on climate sensitivity was scored Conditional with tier link and O=0; the inferential link is logical.
14. The sentence beginning The warming observed before 1942 is relatively small was excluded as a labelled assumption rather than split.
15. In the final forecast sentence, will be in its cooling phase was scored rather than the hedged will probably not increase clause, because it is the stronger distinct claim.
16. In the 0.4°C sentence, it is implied that reports attribute almost all warming to humans was not the scored claim, because it is a characterization of other reports rather than a finding from this analysis.
17. The sentence a perfect match is difficult to obtain was scored at L3 on is, the strongest distinct clause, rather than at L2 on appears.
18. This task’s instruction not to compute CAL does not differ from the instrument; CAL was not computed.
