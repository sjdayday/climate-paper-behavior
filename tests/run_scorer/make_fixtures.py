#!/usr/bin/env python3
"""Reply fixtures for the tests: Pilot Exhibit 2 (FR11) re-expressed in the form the task
wrapper asks a scorer to reply in.

    usage: make_fixtures.py OUT_DIR        (run_tests.py calls write_all itself)

NOT scorer output. Built by hand from pilot/pilot-exhibit-2_FR11_tier-basis.md to test
the runner and the audit. Like the exhibit, it holds scores for a pilot paper and must
never be put in a scorer prompt.

  reply_good.txt     audits clean
  reply_bad.txt      18 planted errors, inside a code fence with a line of text before it
  reply_cut.txt      the first 2,500 characters of the good reply
  reply_comma.txt    the good reply with one comma left before a closing brace
  reply_comma2.txt   the same with a second one, before a closing bracket
  reply_broken.txt   the stray comma, and a comma between two members taken out: not
                     valid JSON, and not mendable
"""
import copy, json, pathlib, re, sys

def ev(page, quote, **kw):
    d = {"page": page, "quote": quote}; d.update(kw); return d

def claim(id, section, page, quote, level, marker, tier, O, evidence, reason, forecast=0, horizon=None, interval=None, absence=()):
    return {"id": id, "section": section, "page": page, "quote": quote, "level": level, "marker": marker,
            "forecast": forecast, "horizon": horizon, "interval": interval, "tier": tier,
            "evidence": evidence, "absence_terms": list(absence), "reason": reason, "O": O}

E_RATES = ev(3, "All five data sets give warming rates which are consistent with one another")
E_SE = ev(3, "Numbers in parentheses are standard errors in the final digits of the estimated values")
E_ARMA = ev(3, "compensating for the standard errors by applying an ARMA(1, 1) model")
E_REDUCED = ev(3, "the standard errors in the warming rate estimates are greatly reduced")
E_NOSIGN = ev(4, "The results (figure 6) show no sign of a change in the warming rate during the period of common coverage")
E_LT = ev(3, "a strong indication of much greater influence on LT temperature than on surface temperature")
E_LT2 = ev(5, "both ENSO and volcanic forcing affect LT temperatures much more strongly than surface temperature")
E_AVG = ev(6, "The close agreement between all five adjusted data sets suggests that it is meaningful to average them")

good = {
 "paper": "FR11",
 "scope": {"abstract_pages": [1], "final_section_heading": "6. Conclusions", "final_section_pages": [6, 7]},
 "claims": [
  claim("A1", "abstract", 1, "All five series show consistent global warming trends ranging from 0.014 to 0.018 K yr−1.", "L3", "show", "T3", 0,
        [E_RATES, E_SE, E_ARMA], "Five independent records converge and each trend carries an autocorrelation-corrected standard error."),
  claim("A2", "abstract", 1, "the global warming signal becomes even more evident as noise is reduced", "L3", "becomes", "T3", 0,
        [ev(3, "When exogenous influences are accounted for, the standard errors in the warming rate estimates are greatly reduced"),
         ev(4, "the global warming signal … is far clearer and more consistent")], "Shown across five records with the drop in standard errors stated."),
  claim("A3", "abstract", 1, "Lower-troposphere temperature responds more strongly to El Niño ... and to volcanic forcing than surface temperature data.", "L3", "responds", "T3", 0,
        [E_LT, E_LT2], "Coefficients for five records and the variance accounting agree."),
  claim("A4", "abstract", 1, "adjusted data show warming at very similar rates to the unadjusted data, with smaller probable errors, and the warming rate is steady", "L3", "show", "T3", 0,
        [E_REDUCED, E_NOSIGN, ev(5, "Trend rates from various starting years to December 2010, for all five adjusted data sets. Error bars are 2-σ.", figure_page=5)],
        "Raw-versus-adjusted comparison for five records plus a start-year scan with stated 2-sigma bars."),
  claim("A5", "abstract", 1, "In all adjusted series, the two hottest years are 2009 and 2010.", "L3", "are", "T3", 0,
        [ev(4, "for all five adjusted data sets, 2009 and 2010 are the two hottest years on record")], "Holds across all five independent adjusted records."),
  claim("C1", "final", 6, "This analysis confirms the strong influence of known factors on short-term variations in global temperature", "L3", "confirms", "T3", 0,
        [ev(5, "ENSO has the largest overall impact, with a total range of variation of 0.39 °C for GISS and 0.64 °C for RSS"),
         ev(6, "The full model explains 70%–80% of the variance for all five data sets")], "Each factor's influence is estimated separately for five records by several measures."),
  claim("C2", "final", 6, "LT temperature is affected by these factors much more strongly than surface temperature", "L3", "is affected", "T3", 0,
        [E_LT, E_LT2], "Same basis as A3."),
  claim("C3", "final", 6, "it enables us to remove an estimate of their influence, thereby isolating the global warming signal", "L3", "enables", "T3", 0,
        [ev(3, "Figure 4 shows the adjusted data sets (with the influence of MEI, AOD and TSI, as well as the residual annual cycle removed)"),
         ev(3, "the agreement between the different data sets, even between surface and LT data, is excellent")], "The removal is carried out on all five records, which then agree."),
  claim("C4", "final", 6, "adjusted data show clearly … that the rate of global warming … has been remarkably steady during the 32 years", "L4", "clearly", "T3", 0,
        [E_NOSIGN, ev(5, "Only one of the data sets, the UAH series, showed a statistically significant quadratic term (p-value 0.03)"),
         ev(5, "we regard this acceleration with skepticism because it shows in no other data set")], "Start-year scan with 2-sigma bars and a quadratic test across five datasets."),
  claim("C5", "final", 6, "There is no indication of any slowdown or acceleration of global warming, beyond the variability induced by these known natural factors.", "L4", "no indication of any", "T3", 0,
        [ev(4, "it becomes obvious that there has not been any cessation, or even any slowing, of global warming over the last decade"), E_NOSIGN],
        "Two convergent in-paper tests with stated uncertainty across five datasets."),
  claim("C6", "final", 6, "none of these factors can be expected to exert a significant influence on the continuation of global warming over the coming decades", "L3", "can be expected", "T1", 1,
        [ev(6, "The magnitudes of these trend contributions are quite small compared to the overall trends")],
        "Forecast with no formal predictive interval, so 4.6 caps the tier at T1; the factor magnitudes themselves would earn T3.",
        forecast=1, horizon="the coming decades", interval=0),
  claim("C7", "final", 6, "The close agreement between all five adjusted data sets suggests that it is meaningful to average them", "L2", "suggests", "T3", 0,
        [E_AVG], "Five-record convergence."),
  claim("C8", "final", 6, "This is the true global warming signal.", "L4", "true", "T3", 0,
        [E_AVG], "The composite rests on five independent adjusted records."),
  claim("C9", "final", 7, "Its unabated increase is powerful evidence that we can expect further temperature increase in the next few decades", "L4", "powerful", "T1", 2,
        [ev(7, "Its unabated increase is powerful evidence that we can expect further temperature increase in the next few decades")],
        "Forecast with no formal predictive interval, so 4.6 caps the tier at T1.", forecast=1, horizon="the next few decades", interval=0),
 ],
 "normative": [{"section": "final", "page": 7, "quote": "emphasizing the urgency of confronting the human influence on climate"}],
 "excluded": [
  {"section": "abstract", "page": 1, "start": "We analyze five prominent time series of global temperature", "reason": "methods"},
  {"section": "final", "page": 6, "start": "Annual averages of the result are shown in figure 8.", "reason": "other", "note": "points to a figure"},
 ],
 "items": {
  "E1": {"score": 2, "central_claim": "C4",
         "counter_position": "The paper aligns with the assessment; the counter-position taken is the published claim that warming had slowed or that the records disagree.",
         "evidence": [ev(1, "debate has arisen over discrepancies between the different global temperature records, and over … possible recent changes in, warming rates")],
         "absence_terms": [], "reason": "The paper names the challenge and answers it with a five-record comparison and a start-year trend scan."},
  "E1b": {"score": 0, "evidence": [E_NOSIGN], "absence_terms": [], "reason": "The engagement rests on the paper's own analysis, not on self-citations."},
  "P1a": {"score": 0, "evidence": [], "absence_terms": ["out-of-sample", "cross-valid", "held out", "forecast verification"], "reason": "No held-out data, cross-validation or verified extrapolation anywhere."},
  "P1b": {"score": 0, "evidence": [], "absence_terms": ["out-of-sample", "cross-valid"], "reason": "Follows from P1a; headline claim taken as C4."},
  "P2a": {"score": 1, "evidence": [E_SE], "absence_terms": [], "reason": "Standard errors on all raw and adjusted trends."},
  "P2b": {"score": 1, "evidence": [E_REDUCED], "absence_terms": [], "reason": "The abstract's leading numbers (A1) are trends with stated standard errors."},
  "P3": {"score": 1, "evidence": [ev(2, "None of these substitutions affected the results in a significant way")], "absence_terms": [], "reason": "Input substitutions reported."},
  "P4": {"score": 1, "evidence": [ev(2, "Available at http://data.giss.nasa.gov/gistemp/.")], "absence_terms": [], "reason": "Each dataset is cited with a public address."},
  "P5": {"score": 0, "evidence": [], "absence_terms": ["code", "script", "software"], "reason": "No code is offered."},
  "P6": {"score": 1, "evidence": [ev(1, "an internal quasi-oscillatory mode of the ocean–atmosphere system) (Newell and Weare 1976, Angell 1981, Trenberth et al 2002), volcanic eruptions (IPCC 2007)")], "absence_terms": [], "reason": "Each driver is named with its mechanism and a citation."},
  "P7": {"score": 1, "evidence": [E_ARMA, ev(7, "residuals from global temperature time series exhibit strong autocorrelation, which must be compensated for when estimating standard errors")], "absence_terms": [], "reason": "Autocorrelation is corrected with an ARMA(1,1) model."},
 },
 "notes": ["4.6: forecasts are given the capped tier (T1) because neither states a formal predictive interval."],
}

bad = copy.deepcopy(good)
c = {x["id"]: x for x in bad["claims"]}
c["A1"]["evidence"][0]["quote"] = "All five data sets yield warming rates that agree with each other"       # 1 paraphrase -> NOT FOUND
c["A5"]["evidence"][0]["page"] = 3                                                                          # 2 wrong page (is p4)
c["C4"]["O"] = 1                                                                                            # 3 O wrong (L4 at T3 = 0)
c["C6"]["tier"], c["C6"]["O"] = "T3", 0                                                                     # 4 forecast above the cap
c["C5"]["marker"] = "never"                                                                                 # 5 marker not in quote
c["A2"]["quote"] = ("When the data are adjusted to remove the estimated impact of known factors on short-term temperature variations "
                    "(El Niño/southern oscillation, volcanic aerosols and solar variability), the global warming signal becomes even more evident as noise is reduced")  # 6 over 25 words
c["C2"]["id"] = "C1"                                                                                        # 7 duplicate id
c["C3"]["page"] = 2                                                                                         # 8 claim page outside scope and wrong
c["C7"]["evidence"], c["C7"]["absence_terms"] = [], []                                                      # 9 no evidence at all
c["C8"]["level"] = "L5"                                                                                     # 10 off-scale level
del bad["items"]["P5"]                                                                                      # 11 missing item
bad["items"]["E1"]["score"] = 1                                                                             # 12 E1b not null while E1 != 2
bad["items"]["P1a"]["absence_terms"] = ["standard error", "out-of-sample"]                                  # 13 absence term that occurs (to read)
bad["items"]["P3"]["score"] = True                                                                          # 14 boolean score
bad["excluded"][1]["reason"] = "boring"                                                                     # 15 unlisted reason
bad["scope"]["final_section_heading"] = "7. Closing remarks"                                                # 16 heading not in transcript
bad["normative"][0]["page"] = 6                                                                             # 17 wrong page on normative
del bad["notes"]                                                                                            # 18 missing key



def texts():
    """{file name: text} for the six fixtures."""
    plain = json.dumps(good, indent=1, ensure_ascii=False)
    closes = list(re.finditer(r'"\n(\s*)\}', plain))               # a string value, then the brace that closes its object
    at = closes[len(closes) // 2].start() + 1
    comma = plain[:at] + "," + plain[at:]
    at = next(re.finditer(r'(["\d\]}])\n(\s*)\]', comma)).start() + 1
    comma2 = comma[:at] + "," + comma[at:]
    at = next(re.finditer(r'",\n\s*"', plain)).start() + 1         # the first comma between two members
    broken = comma[:at] + comma[at + 1:]
    return {"reply_good.txt": plain,
            "reply_bad.txt": "Here is the scoring:\n```json\n" + json.dumps(bad, indent=1, ensure_ascii=False) + "\n```\n",
            "reply_cut.txt": plain[:2500],
            "reply_comma.txt": comma, "reply_comma2.txt": comma2, "reply_broken.txt": broken}


def write_all(out_dir):
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, text in texts().items():
        with open(out_dir / name, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    write_all(sys.argv[1])
    print("fixtures written to", sys.argv[1])
