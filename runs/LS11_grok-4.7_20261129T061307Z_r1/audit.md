# Audit of a scorer reply: LS11

Reply: `reply.txt`. Transcript: `ls11_fulltext.txt` (sha256 `5479128ad9babd6f…`).

Written by `scripts/audit_scores.py` (sha256 `1302918bb35ccdd5…`). It checks the reply's quotations, page numbers, arithmetic and form against the transcript. It does not judge whether a level, tier or score is right, and the statistics below are this one reply's, not adjudicated scores.

## Result of the checks

- Quotations: 106 looked up; 104 found on the page given, 2 found on another page, 0 not found, 0 too short to look up.
- Absence terms: 17 given; 0 of them found somewhere in the transcript.
- **Flags: 2.** To read: 0.

### Flags

1. C4 evidence 2: quotation is on p. 18, not on p. 17 as given
2. C15 claim: quotation is on p. 20, not on p. 19 as given

## Index C statistics (instrument 4.4 and 4.6)

- Claims: 27 (7 abstract, 20 final section); forecasts 2; conditional 1.
- **CAL = 13/25 = 0.520** (non-forecast claims with O ≥ 1). Overreaching: A2, A3, C3, C6, C7, C8, C9, C10, C11, C14, C16, C17, C18.
- Mean O: 0.64 over the non-forecast claims; 0.63 over all claims with forecasts at the 4.6 tier.
- L4 claims at T0 or T1 (non-forecast): 2 (C10, C11).
- CAL-FI = 14/27 = 0.519 (forecasts re-included, tier capped at T1 where no formal interval is stated).
- Levels: L1 ×2 · L2 ×6 · L3 ×14 · L4 ×4 · Conditional ×1. Tiers: T0 ×1 · T1 ×17 · T2 ×6 · T3 ×2 · link ×1.

## Scope

- Abstract: p. 2.
- Final section: "8) Discussion and conclusion", pp. 18, 19, 20 (heading found on p. 18).

## Claims

**A1 · L3 → T2 · O = 0.** *Claim* (p. 2, found): "the residuals showed an approximate linear upward trend after 1942" Marker: "showed". Evidence: p. 6 [found]: "the model would be tested on its forecasting capability"; p. 9 [found]: "The extrapolation period 1950 to 2010 shows an upward linear pattern of residuals"; p. 8 [found]: "slope of 0.66 +/- 0.08ºC/century (R2 = 0.59)". Reason: The pre-1950 fit is extrapolated as a stated forecasting test, and the linear residual trend is the reported outcome.

**A2 · L3 → T1 · O = 1.** *Claim* (p. 2, found): "The resulting full natural plus anthropogenic model fits the entire 160 year record very well." Marker: "fits". Evidence: p. 9 [found]: "fitting the residual from 1950 to 2010 assumed to be in effect since 1942". Reason: The full model is judged on the same record used to fit its anthropogenic trend, so the support is in-sample fit.

**A3 · L4 → T2 · O = 1.** *Claim* (p. 2, found): "Residual analysis does not provide any evidence for a substantial cooling effect" Marker: "does not provide any evidence". Evidence: p. 13 [found]: "the residuals from the pre-1950 model (Fig. 2b) over the decades of the 1950s through 1970s show not a decline". Reason: Held-out residuals from the pre-1950 model over the 1950s–1970s are reported not to decline, which is out-of-sample support for the absence claim.

**A4 · L3 → T3 · O = 0.** *Claim* (p. 2, found): "is visible in the global temperature since 1850 and has been observed also in numerous multisecular climatic records" Marker: "is". Evidence: p. 30, figure on p. 34 [found]: "Both records show five large quasi 60-year cycles since 1650."; p. 11 [found]: "the best sinusoidal fit gives a period of about 61.5 +/- 4 years"; p. 8 [found]: "the 60-year cycle has about three times the peak-to-trough amplitude". Reason: The Hadley fit and the paper's own sinusoidal fits to two independent paleoclimate records converge on a roughly 60-year cycle.

**A5 · L2 → T1 · O = 0.** *Claim* (p. 2, found): "suggest a mechanism for both the 60-year climate cycle and a portion of the long-term warming trend" Marker: "suggest". Evidence: p. 17 [found]: "Figure 6 confirms that there is good agreement, especially after 1900"; p. 17 [found]: "a modest upward trend over the period since 1850 of 0.11ºC/century is reproduced". Reason: The suggested mechanism is an in-sample pattern match of their TSI proxy curves to temperature, not a held-out test.

**A6 · L2 → T2 · O = 0.** *Claim* (p. 2, found): "Our results suggest that ... the anthropogenic contribution to climate change since 1970 should be around half" Marker: "suggest". Evidence: p. 6 [found]: "the model would be tested on its forecasting capability"; p. 8 [found]: "calibrated on the temperature data before 1950 has the capability of forecasting"; p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural". Reason: The half-of-IPCC figure is the reported contribution of cycles calibrated before 1950 and extrapolated through 1970–2000.

**A7 · L1 → T1 · O = 0 · FORECAST (horizon: by 2100; interval: 0).** *Claim* (p. 2, found): "A 21st Century forecast suggests that climate may warm less than 1 ºC by 2100." Marker: "may". Evidence: p. 15 [found]: "about 0.6 °C above 2000 values". Absence terms (occurrences in the transcript): "predictive interval" (0), "confidence interval" (0). Reason: The 2100 warming figure is an extrapolation of the fitted model with no formal predictive interval, so the forecast tier is capped at T1.

**C1 · L2 → T3 · O = 0.** *Claim* (p. 18, found): "Herein we have argued that the global surface instrumental temperature record, as well as longer term records, contain a quasi 60-year natural cycle." Marker: "we have argued". Evidence: p. 30, figure on p. 34 [found]: "Both records show five large quasi 60-year cycles since 1650."; p. 12 [found]: "Thus, both records show a clear 60-year cycle."; p. 12 [found]: "it cannot be attributed to human activity and cannot be simply random noise". Reason: Hadley plus two independently fitted multi-century records converge on the cycle, and its pre-industrial presence is the basis for calling it natural.

**C2 · L1 → T1 · O = 0.** *Claim* (p. 18, found): "This cycle may be associated with a low frequency modulation of the ocean oscillations such as the ENSO signal." Marker: "may". Evidence: p. 12 [found]: "the best sinusoidal fit gives a period of about 59.5 +/- 4 years". Reason: Their own support is a single PDO fit; the ENSO association itself is carried by citation rather than a second method.

**C3 · L3 → T1 · O = 1.** *Claim* (p. 18, found): "a perfect match is difficult to obtain because of the uncertainties about the current total solar irradiance proxy models" Marker: "is". Evidence: p. 17 [found]: "the available TSI proxy models can only approximately reproduce the real multidecadal TSI variation". Reason: The mismatch claim is their qualitative reading of the in-sample TSI-proxy comparison, not a held-out test.

**C4 · L2 → T1 · O = 0.** *Claim* (p. 18, found): "this quasi 60-year cycle observed in the temperature record likely has an astronomical/solar and, therefore, natural origin." Marker: "likely". Evidence: p. 17 [found]: "Figure 6 confirms that there is good agreement, especially after 1900"; p. 17 [found on p. 18, not p. 17]: "the cause of both the 60-year cycle modulation plus an upward trend since 1850 is likely to be linked". Reason: The origin claim rests on one in-sample solar-proxy comparison, with the astronomical link supplied by citation.

**C5 · L2 → T1 · O = 0.** *Claim* (p. 18, found): "The projected rate of temperature increase due to human influences in our analysis suggests a value for climate sensitivity." Marker: "suggests". Evidence: p. 8 [found]: "slope of 0.66 +/- 0.08ºC/century (R2 = 0.59)". Reason: A sensitivity value is only inferred from the fitted residual trend, which is an in-sample result.

**C6 · L3 → T1 · O = 1.** *Claim* (p. 18, found): "the anthropogenic warming resulting from doubled forcing would be two to three times less than previously thought, that is on average about 1-1.5°C" Marker: "would be". Evidence: p. 8 [found]: "slope of 0.66 +/- 0.08ºC/century (R2 = 0.59)"; p. 18 [found]: "based on historical doubling times for carbon dioxide [Loehle, 2010] as a proxy". Reason: The 1–1.5°C figure rescales their in-sample residual trend with a cited doubling time and has no held-out test or stated error model.

**C7 · L3 → T1 · O = 1.** *Claim* (p. 19, found): "We showed that the Hadley global anomaly data from 1850 to 1950 are matched closely" Marker: "showed". Evidence: p. 8 [found]: "The model fit is R2 = 0.53."; p. 7 [found]: "was refit using the data only up to 1950". Reason: The 1850–1950 match is the calibration fit itself, so the support is in-sample goodness of fit.

**C8 · L4 → T2 · O = 1.** *Claim* (p. 19, found): "The residuals from this model after 1950 are strictly linear" Marker: "strictly". Evidence: p. 6 [found]: "the model would be tested on its forecasting capability"; p. 8 [found]: "slope of 0.66 +/- 0.08ºC/century (R2 = 0.59)". Reason: Strict linearity is the reported shape of held-out post-1950 residuals from the pre-1950 fit, which the paper frames as a forecasting test.

**C9 · L3 → T1 · O = 1.** *Claim* (p. 19, found): "our full model (natural plus anthropogenic effects after 1942) closely matched the full 160-year record" Marker: "matched". Evidence: p. 9 [found]: "fitting the residual from 1950 to 2010 assumed to be in effect since 1942". Reason: The full-record match uses an anthropogenic trend fitted to the 1950–2010 residuals, so it is in-sample.

**C10 · L4 → T0 · O = 3.** *Claim* (p. 19, found): "far higher pattern accuracy than any traditional analytical computer general circulation climate model output" Marker: "than any". Evidence: p. 5 [found]: "do not reproduce the climate oscillations at the decadal and multidecadal scales [Scafetta, 2010]"; p. 16 [found]: "was not reproduced by any projection of the climate models adopted by the IPCC". Reason: No pattern-accuracy comparison against GCM output is performed here; the contrast is asserted or cited to earlier work.

**C11 · L4 → T1 · O = 2.** *Claim* (p. 19, found): "there are no unexplained residuals corresponding to the period of assumed influence of this factor" Marker: "no". Evidence: p. 13 [found]: "Our full model (including the linear anthropogenic effect since 1940) shows a cooling". Reason: The full model already includes a line fitted through those years, so the absence of unexplained residuals is an in-sample feature of that fit.

**C12 · L3 → T2 · O = 0.** *Claim* (p. 19, found): "we can see that more than half of the warming since the 1970s is the result of the timing of the upturn" Marker: "we can see". Evidence: p. 9 [found]: "These cycles would imply a combined warming of about 0.32"; p. 8 [found]: "calibrated on the temperature data before 1950 has the capability of forecasting". Reason: The more-than-half share is the reported contribution of cycles calibrated before 1950 and extrapolated across 1970–2010.

**C13 · L3 → T2 · O = 0.** *Claim* (p. 19, found): "Our empirical model further predicts a lack of warming since about 2000, in contrast to IPCC models" Marker: "predicts". Evidence: p. 16 [found]: "the downturn in temperature evident in the satellite observations after 2000"; p. 8 [found]: "calibrated on the temperature data before 1950 has the capability of forecasting". Reason: The post-2000 downturn lies in the held-out window of the pre-1950 cycle fit, and the paper reports that the extrapolation contains it.

**C14 · L3 → T1 · O = 1.** *Claim* (p. 19, found): "we have shown that the effect of natural oscillations is critical for proper assessment of anthropogenic impacts" Marker: "we have shown". Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural". Reason: Calling the oscillations critical is an interpretation of the decomposition, not itself an out-of-sample test.

**C15 · Conditional → link · O = 0.** *Claim* (p. 19, found on p. 20, not p. 19): "If the rapid increase in temperature in the 1980s and 1990s is due partially to natural cycles, then ... will be too high" Marker: "If ... then". Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural". Reason: The link is the definitional point that assigning natural warming to greenhouse gases inflates sensitivity, and their decomposition supplies the fraction.

**C16 · L3 → T1 · O = 1.** *Claim* (p. 20, found): "The same applies to attribution studies that focus on these decades." Marker: "applies". Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural". Reason: The extension to attribution studies is an unhedged inference from the same decomposition, not a separate held-out test.

**C17 · L3 → T1 · O = 1.** *Claim* (p. 20, found): "Proper consideration of these cycles and of longer natural cycles is also critical for detecting underlying trends." Marker: "is". Evidence: p. 9 [found]: "Both cycles were at their minima in about 1970 and at their maxima around 2000". Reason: The claim that cycles matter for trend detection is read off fitted phases, which is in-sample support.

**C18 · L3 → T1 · O = 1.** *Claim* (p. 20, found): "graphical depictions of warming in IPCC and other reports give an exaggerated depiction of the rate of warming" Marker: "give". Evidence: p. 9 [found]: "at their minima in about 1970 and at their maxima around 2000"; p. 29 [found]: "1998.58 +/- 1.3 year". Reason: The trough-to-peak exaggeration is inferred from their fitted cycle phases, an in-sample characterization.

**C19 · L2 → T1 · O = 0.** *Claim* (p. 20, found): "when really no more than 0.4°C is likely to be" Marker: "likely". Evidence: p. 9 [found]: "about 50 +/- 10% of the 0.8". Reason: The 0.4°C bound restates their natural-share estimate, and the stated ±10% is not tied to a described error model that would earn T3.

**C20 · L3 → T1 · O = 1 · FORECAST (horizon: next 20 years (about 2011–2031); interval: 0).** *Claim* (p. 20, found): "the 60-year natural cycle will be in its cooling phase for the next 20 years" Marker: "will". Evidence: p. 15 [found]: "extrapolating the model another 90 years may be useful"; p. 29 [found]: "1998.58 +/- 1.3 year". Absence terms (occurrences in the transcript): "predictive interval" (0), "confidence interval" (0). Reason: The cooling-phase statement extrapolates the fitted harmonic and states no formal predictive interval, so the forecast tier is capped at T1.

## Items

**E1 = 2.** Central claim: A6. Counter-position taken: IPCC AR4 WG1 Chapter 9, the prevailing assessment this paper opposes, attributes nearly all post-1970 warming to anthropogenic forcing and shows natural forcing alone inducing cooling after 1970. Evidence: p. 19 [found]: "which claim that natural forcing alone (solar plus volcano) would have induced a cooling since 1970"; p. 19 [found]: "more than 90% of the warming observed since 1850 to 1900 and about 100%"; p. 13 [found]: "most of the observed cooling is likely associated with the 60-year cycle". Reason: The paper names the IPCC natural-only cooling result and the near-100% anthropogenic share, then gives its cycle decomposition and residual pattern as reasons for departure.

**E1b = 0.** Evidence: p. 19 [found]: "matching other attribution studies [e.g., Hegerl et al., 2001; Thompson et al., 2009]"; p. 14 [found]: "Jones et al. [2008] evaluated the UHI effect for China and found that 39.6%". Reason: Hegerl et al. 2001, Thompson et al. 2009, and Jones et al. 2008 are load-bearing in the departure and share no author with this paper.

**P1a = 1.** Evidence: p. 6 [found]: "the model would be tested on its forecasting capability"; p. 9 [found]: "The extrapolation period 1950 to 2010 shows an upward linear pattern of residuals". Reason: The pre-1950 calibration is explicitly framed as a forecasting test, and the post-1950 residual pattern is reported as the outcome.

**P1b = 1.** Evidence: p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural"; p. 8 [found]: "calibrated on the temperature data before 1950 has the capability of forecasting". Reason: The headline is A6, the since-1970 anthropogenic share being around half of the IPCC claim, and it is computed from that same framed pre-1950 extrapolation.

**P2a = 1.** Evidence: p. 29 [found]: "A 0.121 +/- 0.015"; p. 8 [found]: "slope of 0.66 +/- 0.08ºC/century". Reason: Table 1 reports standard errors on every fitted coefficient, and the residual-trend slope is also given with a standard error.

**P2b = 0.** Evidence: p. 2 [found]: "the anthropogenic contribution to climate change since 1970 should be around half"; p. 9 [found]: "about 60% of the warming observed since 1970 can be associated with natural"; p. 9 [found]: "about 50 +/- 10% of the 0.8". Absence terms (occurrences in the transcript): "confidence interval" (0), "predictive interval" (0). Reason: The headline number is the abstract's 'around half' since 1970, and the only stated ±10% attaches to the different 1850–2010 natural share.

**P3 = 1.** Evidence: p. 29 [found]: "used in Figure 1 (fit 1850-2010) and in Figure 2 (1850-1950), respectively"; p. 30, figure on p. 36 [found]: "applied to the green and black TSI proxy model curves". Reason: Coefficients are shown for two calibration windows, and Figure 6 shows the solar signature under two TSI proxy inputs.

**P4 = 0.** Evidence: p. 30 [found]: "HadleyCRUT3 global surface temperature April 8, 2010 dataset". Absence terms (occurrences in the transcript): "publicly available" (0), "http" (0), "repository" (0), "data available" (0). Reason: The primary series is named and dated, but availability is not stated and no access path is given for the series used.

**P5 = 0.** Evidence: p. 7 [found]: "using Mathematica functions, with phase and amplitude free but period fixed". Absence terms (occurrences in the transcript): "code" (0), "http" (0), "repository" (0). Reason: No code is provided, and unnamed Mathematica functions are not a full analytical recipe.

**P6 = 0.** Evidence: p. 5 [found]: "The physical mechanisms responsible for the cycles are not understood yet"; p. 5 [found]: "it is reasonable to speculate that planetary tides and solar angular motion affect solar activity". Reason: The central fitted cycles are explicitly said to lack an understood mechanism, and a labeled speculation is not an identification for each driver.

**P7 = 0.** Evidence: p. 38 [found]: "randomly adding white noise to this model with variance derived from Fig. 1b". Absence terms (occurrences in the transcript): "autocorrelation" (0), "effective sample" (0), "serial correlation" (0), "degrees of freedom" (0). Reason: No autocorrelation, effective-sample, or multiplicity adjustment is reported, and the supplement's noise test presupposes the fitted model.

## Normative sentences logged (1)

1. p. 20 [found]: "Reporting such a lower number would probably cause much less alarm than what was recently claimed by Rockström et al. [2009]."

## Sentences not extracted (12: assumption 2, methods 3, normative 1, other 1, restatement 5)

1. abstract, p. 2 [found], methods: "The climate change attribution problem is ..."
2. abstract, p. 2 [found], methods: "Cycles in solar motion and activity ..."
3. abstract, p. 2 [found], methods: "The model was fit to the Hadley ..."
4. abstract, p. 2 [found], assumption: "Herein we assume that the residual ..."
5. abstract, p. 2 [found], assumption: "The warming observed before 1942 is ..."
6. final, p. 18 [found], other (future-work suggestion, not a derived finding): "Better solar irradiance models or alternative ..."
7. final, p. 18 [found], restatement: "The weaker quasi 20-year cycle is ..."
8. final, p. 19 [found], restatement: "The models adopted by the IPCC ..."
9. final, p. 19 [found], restatement: "This information can be deduced from ..."
10. final, p. 19 [found], restatement: "However, these climate models are not ..."
11. final, p. 20 [found], restatement: "For example, a millenarian or longer ..."
12. final, p. 20 [found], normative: "Reporting such a lower number would ..."

## Scorer's notes (11)

1. Where one sentence contained distinct claims, the highest-level claim was scored: A4 the unhedged visibility clause rather than 'may'; C3 'is difficult' rather than 'appears'; C6 the 1-1.5°C result rather than 'may' suggest feedback; C11 'no unexplained residuals' rather than 'no clear evidence'; C20 the unhedged cooling-phase 'will' rather than 'will probably not increase'.
2. A hedge governing a whole sentence set that sentence's level, so A6 stays L2 despite embedded 'should be', and A7 stays L1 despite 'suggests'.
3. A3 is T2 because the 1950s–1970s residuals of the pre-1950 model are held-out data; the framing requirement was applied to extrapolation, as the tier sentence isolates that case. C11 stays T1 because the full model fitted its line on those years.
4. C13 is not a forecast: 'since about 2000' is evaluated against observations through the paper's data end, not a state after publication. C6 is not a forecast: doubled-forcing warming is an equilibrium property with no post-publication date.
5. Forecast tiers are capped at T1. Searches for 'predictive interval' and 'confidence interval' found neither. Table 1 parameter standard errors were not treated as predictive intervals on A7 or C20.
6. Headline for P1b and P2b is A6, 'around half' of the IPCC since-1970 claim. The body's 50 +/- 10% is the natural share of 1850–2010 warming and was not counted as an interval on that number.
7. P4 is 0 without using outside knowledge that HadCRUT3 is downloadable; E1 is the only item given an outside reference point, IPCC AR4 WG1 Chapter 9. No URL or availability statement was found.
8. P6 is 0 because the paper says the cycle mechanisms 'are not understood yet'. A stated speculation with citations was not treated as identification; the opposite reading would score 1.
9. P5 is scored 0 as the item requires. The instrument's pre-2015 composite exclusion was not applied, because this task does not compute composites.
10. C16 is L3 rather than Conditional because the sentence itself is not an explicit if–then; it only alludes to the previous conditional.
11. Degree-symbol glyphs differ between the transcript (º) and the PDF rendering (°); quoted words follow the transcript.
