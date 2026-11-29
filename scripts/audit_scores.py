#!/usr/bin/env python3
"""Check a scorer's reply against the paper transcript and write a readable report.

    usage: audit_scores.py REPLY TRANSCRIPT [-o REPORT.md]

REPLY is a scorer's reply in the form set by sources/scorer-task-wrapper_v1.txt:
one JSON object (a code fence or stray text around it is ignored). TRANSCRIPT is
the transcript the scorer was given, as written by extract_fulltext.py.

One defect of form is mended so that the rest of the reply can be checked: a
comma left before a closing brace or bracket is dropped. The report says that
this was done and where, and counts it as a flag. Nothing else is mended, and
the reply file is never changed. A reply that is not valid JSON for any other
reason cannot be audited.

Nothing here re-scores the paper or judges whether a level, tier or score is
right. The script checks what can be checked by machine and sets the rest out
for a reader:

  - every quotation is looked up in the transcript (matching as in
    check_quotes.py) and the page given is compared with the page found;
  - every term in an attested absence is counted in the transcript;
  - O is recomputed from level and tier (instrument 4.4), and a forecast's tier
    is compared with the 4.6 cap;
  - the form of the reply is checked: keys, permitted values, ids, word limits;
  - the Index C statistics defined in 4.4 and 4.6 are computed.

"Flags" are things wrong on their face (a quotation not found, a page that does
not match, an O that does not follow from level and tier, a missing key). "To
read" lists things only a reader can settle (an absence term that does occur
somewhere in the paper, a quotation too short to look up).

Exit status: 0 no flags, 1 flags raised (a dropped comma is one), 2 the reply
could not be read as JSON.
"""
import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True                  # leave no __pycache__ in scripts/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_quotes as cq  # noqa: E402

LEVELS = {"L1": 1, "L2": 2, "L3": 3, "L4": 4}
PERMITTED = {"T0": 1, "T1": 2, "T2": 3, "T3": 4}     # 4.4: T0->L1, T1->L2, T2->L3, T3->L4
P_ITEMS = ["P1a", "P1b", "P2a", "P2b", "P3", "P4", "P5", "P6", "P7"]
ITEMS = ["E1", "E1b"] + P_ITEMS
SCORES_ALLOWED = {"E1": (0, 1, 2), "E1b": (0, 1, None)}
EXCLUDED_REASONS = ("methods", "restatement", "normative", "raw_data", "assumption", "other")
MAX_WORDS = 25
ELLIPSIS = r"…|\.\.\."
FENCE = re.compile(r"```(?:json)?")
CLOSER = re.compile(r"[ \t\n\r]*([}\]])")       # JSON's white space, then a closing brace or bracket


def stray_commas(body):
    """[(position, the closing character it stands before)] for every comma that is outside a string
    and has nothing but white space between it and a closing brace or bracket."""
    found, in_string, escaped = [], False, False
    for i, ch in enumerate(body):
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
        elif ch == '"':
            in_string = True
        elif ch == ",":
            m = CLOSER.match(body, i + 1)
            if m:
                found.append((i, m.group(1)))
    return found


def parse_reply(text):
    """(the JSON object in a reply, repairs). Raises ValueError if no object can be read.

    One defect of form is mended so that the rest of the reply can be checked: a comma left before a
    closing brace or bracket is dropped. repairs lists each comma dropped, with its line and column in
    the reply as given; it is empty for a reply that was valid. Nothing else is mended: if the reply is
    still not valid JSON, the error raised is the one the reply gave as it stood.
    """
    kept, at = [], 0                    # where each character left after taking out code fences sits in the reply
    for m in FENCE.finditer(text):
        kept.extend(range(at, m.start()))
        at = m.end()
    kept.extend(range(at, len(text)))
    plain = "".join(text[i] for i in kept)
    start, end = plain.find("{"), plain.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("no JSON object in the reply")
    body = plain[start:end + 1]
    try:
        return json.loads(body), []
    except ValueError as err:
        strays = stray_commas(body)
        if not strays:
            raise
        drop = {i for i, _ in strays}
        try:
            scores = json.loads("".join(ch for i, ch in enumerate(body) if i not in drop))
        except ValueError:
            raise err from None         # something else is wrong too: report the reply as it stood
        repairs = []
        for i, closer in strays:
            pos = kept[start + i]
            repairs.append({"dropped": "comma", "before": closer, "line": text.count("\n", 0, pos) + 1,
                            "column": pos - text.rfind("\n", 0, pos)})
        return scores, repairs


def places(repairs):
    return "; ".join(f"line {r['line']}, column {r['column']}" for r in repairs)


def as_int(x):
    if isinstance(x, bool):
        return None
    if isinstance(x, int):
        return x
    if isinstance(x, str) and x.strip().isdigit():
        return int(x)
    return None


def words(quote):
    return len(re.findall(r"\S+", re.sub(ELLIPSIS + r"|\[[^\]]*\]", " ", quote)))


def locate(quote, pages):
    """("found" | "missing" | "short", pages the quotation is on)."""
    parts = cq.pieces(quote)
    if not parts:
        return "short", []
    per_piece = []
    for part in parts:
        hits, _ = cq.find(part, pages)
        if not hits:
            return "missing", []
        per_piece.append(set(hits))
    common = set.intersection(*per_piece)
    return "found", sorted(common or set.union(*per_piece))


def occurrences(text, pages):
    """(count, pages, first occurrence in context) of a word or phrase in the transcript.

    Matched as quotations are, and as a string of letters, so a stem ("autocorrel")
    counts, and so does the same letters inside another word.
    """
    t = cq.norm(text)
    if not t:
        return 0, [], ""
    per_page = {n: max(v.count(t) for v in vs) for n, vs in pages.items()}
    where = sorted(n for n, k in per_page.items() if k)
    context = ""
    if where:
        v = max(pages[where[0]], key=lambda x: x.count(t))
        at = v.find(t)
        context = v[max(0, at - 40):at + len(t) + 40].strip()
    return sum(per_page.values()), where, context


def longest_run(quote, pages, least=4):
    """The longest run of consecutive words of a quotation that is in the transcript."""
    best, best_page = "", None
    for piece in cq.pieces(quote):
        w = piece.split()
        for i in range(len(w)):
            for j in range(len(w), i + max(least, len(best.split()) + 1) - 1, -1):
                run = " ".join(w[i:j])
                hit = next((n for n in sorted(pages) if any(run in v for v in pages[n])), None)
                if hit is not None:
                    best, best_page = run, hit
                    break
    return best, best_page


def marker_in_quote(marker, quote):
    q, pos = cq.norm(quote), 0
    for part in re.split(ELLIPSIS, marker):
        part = cq.norm(part).strip(" \"'")
        if not part:
            continue
        at = q.find(part, pos)
        if at < 0:
            return False
        pos = at + len(part)
    return True


def page_list(ps):
    return ("p. " if len(ps) == 1 else "pp. ") + ", ".join(map(str, ps)) if ps else "no page"


class Audit:
    def __init__(self, pages):
        self.pages = pages
        self.flags, self.to_read = [], []
        self.quotes = Counter()          # found / other_page / missing / short
        self.terms = Counter()           # given / occurring

    def quote(self, owner, quote, page, limit=MAX_WORDS):
        """Look a quotation up; record the outcome; return a short verdict for the report."""
        if not isinstance(quote, str) or not quote.strip():
            self.flags.append(f"{owner}: no quotation given")
            return "no quotation"
        if limit and words(quote) > limit:
            self.flags.append(f"{owner}: quotation runs to {words(quote)} words (limit {limit})")
        status, found = locate(quote, self.pages)
        if status == "short":
            self.quotes["short"] += 1
            self.to_read.append(f"{owner}: quotation too short to look up: \"{quote}\"")
            return "too short to look up"
        if status == "missing":
            self.quotes["missing"] += 1
            run, at = longest_run(quote, self.pages)
            near = (f" Longest run of its words that is there (p. {at}): \"{run}\"." if run
                    else " No run of four or more of its words is there.")
            self.flags.append(f"{owner}: quotation NOT FOUND in the transcript: \"{quote}\".{near}")
            return "NOT FOUND"
        n = as_int(page)
        if n in found:
            self.quotes["found"] += 1
            return "found"
        self.quotes["other_page"] += 1
        self.flags.append(f"{owner}: quotation is on {page_list(found)}, not on p. {page} as given")
        return f"found on {page_list(found)}, not p. {page}"

    def support(self, owner, entry, needed=True):
        """Check an entry's evidence and absence terms; return the report text for them."""
        ev, terms = entry.get("evidence"), entry.get("absence_terms")
        if ev is None or not isinstance(ev, list):
            self.flags.append(f"{owner}: \"evidence\" is missing or not a list")
            ev = []
        if terms is None or not isinstance(terms, list):
            self.flags.append(f"{owner}: \"absence_terms\" is missing or not a list")
            terms = []
        if needed and not ev and not terms:
            self.flags.append(f"{owner}: neither evidence nor absence terms given")
        if len(ev) > 3:
            self.flags.append(f"{owner}: {len(ev)} evidence entries (limit 3)")
        out = []
        for i, e in enumerate(ev, 1):
            if not isinstance(e, dict):
                self.flags.append(f"{owner} evidence {i}: not in the form {{page, quote}}")
                continue
            verdict = self.quote(f"{owner} evidence {i}", e.get("quote"), e.get("page"))
            fig = f", figure on p. {e['figure_page']}" if e.get("figure_page") is not None else ""
            out.append(f"p. {e.get('page')}{fig} [{verdict}]: \"{e.get('quote')}\"")
        text = "Evidence: " + "; ".join(out) + ". " if out else ""
        if terms:
            shown = []
            for t in terms:
                count, where, context = occurrences(str(t), self.pages)
                self.terms["given"] += 1
                if count:
                    self.terms["occurring"] += 1
                    self.to_read.append(
                        f"{owner}: absence term \"{t}\" is in the transcript {count} time(s), "
                        f"{page_list(where[:8])}{' ...' if len(where) > 8 else ''}; first: \"... {context} ...\"")
                    shown.append(f"\"{t}\" ({count}: {page_list(where[:8])})")
                else:
                    shown.append(f"\"{t}\" (0)")
            text += "Absence terms (occurrences in the transcript): " + ", ".join(shown) + ". "
        return text


def audit(scores, transcript_path, reply_name="reply", label=None, repairs=None):
    """Return (report in Markdown, summary dict) for a parsed reply.

    label, if given, is the paper label the scorer was sent; the reply must carry it.
    repairs is what parse_reply had to drop to read the reply; each entry is reported as a flag.
    """
    pages = cq.load_pages(transcript_path)
    if not pages:
        raise ValueError(f"no \"=== ARCHIVE PAGE n ===\" markers in {transcript_path}")
    a = Audit(pages)
    flags = a.flags
    if not isinstance(scores, dict):
        raise ValueError("the reply's JSON is not an object")
    repairs = list(repairs or [])
    for r in repairs:
        flags.append(f"reply: not valid JSON as returned: the comma before the closing \"{r['before']}\" at "
                     f"line {r['line']}, column {r['column']} was dropped so that the reply could be read")
    for key in ("paper", "scope", "claims", "normative", "excluded", "items", "notes"):
        if key not in scores:
            flags.append(f"reply: key \"{key}\" is missing")
    if label is not None and scores.get("paper") != label:
        flags.append(f"reply: paper is {scores.get('paper')!r}; the label sent was {label!r}")

    # ---- scope
    scope = scores.get("scope") if isinstance(scores.get("scope"), dict) else {}
    in_scope = {"abstract": [as_int(p) for p in scope.get("abstract_pages") or []],
                "final": [as_int(p) for p in scope.get("final_section_pages") or []]}
    heading = scope.get("final_section_heading")
    scope_lines = [f"- Abstract: {page_list(in_scope['abstract'])}."]
    if isinstance(heading, str) and heading.strip():
        _, where, _ = occurrences(heading, pages)
        near = [p for p in where if p in in_scope["final"]]
        if not where:
            flags.append(f"scope: final-section heading \"{heading}\" is not in the transcript")
        elif not near:
            flags.append(f"scope: heading \"{heading}\" is on {page_list(where[:8])}, "
                         f"not on the pages given for the final section")
        scope_lines.append(f"- Final section: \"{heading}\", {page_list(in_scope['final'])} "
                           f"(heading {'found on ' + page_list(near) if near else 'not confirmed'}).")
    else:
        flags.append("scope: no final-section heading given")
    for part in ("abstract", "final"):
        if not in_scope[part] or None in in_scope[part]:
            flags.append(f"scope: pages of the {part} section missing or not numbers")

    # ---- claims
    claims = scores.get("claims") if isinstance(scores.get("claims"), list) else []
    ledger, rows, seen = [], [], set()
    for k, c in enumerate(claims, 1):
        if not isinstance(c, dict):
            flags.append(f"claim {k}: not an object")
            continue
        cid = str(c.get("id", f"#{k}"))
        level, tier, sect = c.get("level"), c.get("tier"), c.get("section")
        fc = as_int(c.get("forecast"))
        if cid in seen:
            flags.append(f"{cid}: id used more than once")
        seen.add(cid)
        want = {"abstract": "A", "final": "C"}.get(sect)
        if want is None:
            flags.append(f"{cid}: section is \"{sect}\" (abstract or final expected)")
        elif not re.fullmatch(want + r"\d+", cid):
            flags.append(f"{cid}: id does not fit section \"{sect}\" ({want}1, {want}2, ... expected)")
        if want and in_scope[sect] and as_int(c.get("page")) not in in_scope[sect]:
            flags.append(f"{cid}: p. {c.get('page')} is outside the pages given for the {sect} section")
        verdict = a.quote(f"{cid} claim", c.get("quote"), c.get("page"))
        marker = c.get("marker")
        if not isinstance(marker, str) or not marker.strip():
            flags.append(f"{cid}: no marker given")
        elif isinstance(c.get("quote"), str) and not marker_in_quote(marker, c["quote"]):
            flags.append(f"{cid}: marker \"{marker}\" is not in the quoted claim")
        if fc not in (0, 1):
            flags.append(f"{cid}: forecast is {c.get('forecast')!r} (0 or 1 expected)")
        # O: recomputed where level and tier are on the scales; taken as given for a conditional
        given = as_int(c.get("O"))
        if given is None:
            flags.append(f"{cid}: O is {c.get('O')!r} (a whole number expected)")
        if level == "Conditional" or tier == "link":
            if (level, tier) != ("Conditional", "link"):
                flags.append(f"{cid}: level \"{level}\" with tier \"{tier}\" "
                             f"(Conditional goes with link, and only with it)")
            o = given
        elif level in LEVELS and tier in PERMITTED:
            o = max(0, LEVELS[level] - PERMITTED[tier])
            if given is not None and given != o:
                flags.append(f"{cid}: O given as {given}; {level} at {tier} gives {o} (4.4)")
        else:
            flags.append(f"{cid}: level \"{level}\" or tier \"{tier}\" is not on the instrument's scales")
            o = None
        # forecast: tier for the sensitivity statistic is capped at T1 unless an interval is stated
        o_fi, tail = o, ""
        if fc == 1:
            interval = as_int(c.get("interval"))
            if interval not in (0, 1):
                flags.append(f"{cid}: forecast without interval 0 or 1")
            if not c.get("horizon"):
                flags.append(f"{cid}: forecast without a horizon")
            if interval != 1 and tier in ("T2", "T3") and level in LEVELS:
                o_fi = max(0, LEVELS[level] - PERMITTED["T1"])
                flags.append(f"{cid}: forecast at {tier} with no formal interval; 4.6 caps the tier "
                             f"at T1 (O {o_fi} under the cap)")
            tail = f" · FORECAST (horizon: {c.get('horizon')}; interval: {c.get('interval')})"
        rows.append({"id": cid, "section": sect, "level": level, "tier": tier,
                     "forecast": fc == 1, "o": o, "o_fi": o_fi})
        ledger.append(
            f"**{cid} · {level} → {tier} · O = {o if o is not None else '?'}{tail}.** "
            f"*Claim* (p. {c.get('page')}, {verdict}): \"{c.get('quote')}\" "
            f"Marker: \"{marker}\". " + a.support(cid, c) + f"Reason: {c.get('reason')}")
    if not claims:
        flags.append("reply: no claims")

    # ---- normative and excluded
    normative = scores.get("normative") if isinstance(scores.get("normative"), list) else []
    norm_lines = []
    for k, n in enumerate(normative, 1):
        if not isinstance(n, dict):
            flags.append(f"normative {k}: not an object")
            continue
        verdict = a.quote(f"normative {k}", n.get("quote"), n.get("page"), limit=None)
        norm_lines.append(f"{k}. p. {n.get('page')} [{verdict}]: \"{n.get('quote')}\"")
    excluded = scores.get("excluded") if isinstance(scores.get("excluded"), list) else []
    excl_lines, excl_reasons = [], Counter()
    for k, e in enumerate(excluded, 1):
        if not isinstance(e, dict):
            flags.append(f"excluded {k}: not an object")
            continue
        verdict = a.quote(f"excluded {k}", e.get("start"), e.get("page"), limit=None)
        reason = e.get("reason")
        if reason not in EXCLUDED_REASONS:
            flags.append(f"excluded {k}: reason \"{reason}\" is not one of the listed reasons")
        excl_reasons[str(reason)] += 1
        note = f" ({e['note']})" if e.get("note") else ""
        excl_lines.append(f"{k}. {e.get('section')}, p. {e.get('page')} [{verdict}], "
                          f"{reason}{note}: \"{e.get('start')} ...\"")

    # ---- items
    items = scores.get("items") if isinstance(scores.get("items"), dict) else {}
    item_lines = []
    for name in ITEMS:
        it = items.get(name)
        if not isinstance(it, dict):
            flags.append(f"{name}: item missing")
            continue
        score = it.get("score")
        if isinstance(score, bool) or score not in SCORES_ALLOWED.get(name, (0, 1)):
            flags.append(f"{name}: score is {score!r}")
        extra = ""
        if name == "E1":
            extra = (f"Central claim: {it.get('central_claim')}. "
                     f"Counter-position taken: {it.get('counter_position')} ")
            if it.get("central_claim") not in seen:
                flags.append(f"E1: central_claim \"{it.get('central_claim')}\" is not a claim id")
            if not it.get("counter_position"):
                flags.append("E1: no counter-position stated")
        e1 = items.get("E1", {}).get("score") if isinstance(items.get("E1"), dict) else None
        if name == "E1b" and (score is None) != (e1 != 2):
            flags.append(f"E1b: score is {score!r} with E1 = {e1!r} (null unless E1 is 2)")
        shown = "not applicable" if score is None else score
        item_lines.append(f"**{name} = {shown}.** {extra}"
                          + a.support(name, it, needed=not (name == "E1b" and score is None))
                          + f"Reason: {it.get('reason')}")
    for name in items:
        if name not in ITEMS:
            flags.append(f"{name}: item is not part of this task")

    # ---- Index C statistics (4.4, 4.6)
    usable = [r for r in rows if r["o"] is not None]
    nonf = [r for r in usable if not r["forecast"]]
    over = [r for r in nonf if r["o"] >= 1]
    over_fi = [r for r in usable if r["o_fi"] >= 1]
    l4_low = [r["id"] for r in nonf if r["level"] == "L4" and r["tier"] in ("T0", "T1")]

    def ratio(k, n):
        return f"{k}/{n} = {k / n:.3f}" if n else "not defined (no claims)"

    def mean(vals):
        return f"{sum(vals) / len(vals):.2f}" if vals else "not defined"

    def spread(key, order):
        c = Counter(r[key] for r in rows)
        return " · ".join(f"{x} ×{c[x]}" for x in order + sorted(set(c) - set(order), key=str) if c[x])

    n_abs = sum(1 for r in rows if r["section"] == "abstract")
    stats = [
        f"- Claims: {len(rows)} ({n_abs} abstract, {len(rows) - n_abs} final section); "
        f"forecasts {sum(r['forecast'] for r in rows)}; "
        f"conditional {sum(r['level'] == 'Conditional' for r in rows)}.",
        f"- **CAL = {ratio(len(over), len(nonf))}** (non-forecast claims with O ≥ 1)."
        + (f" Overreaching: {', '.join(r['id'] for r in over)}." if over else ""),
        f"- Mean O: {mean([r['o'] for r in nonf])} over the non-forecast claims; "
        f"{mean([r['o_fi'] for r in usable])} over all claims with forecasts at the 4.6 tier.",
        f"- L4 claims at T0 or T1 (non-forecast): {len(l4_low)}"
        + (f" ({', '.join(l4_low)})." if l4_low else "."),
        f"- CAL-FI = {ratio(len(over_fi), len(usable))} (forecasts re-included, tier capped at T1 "
        f"where no formal interval is stated).",
        f"- Levels: {spread('level', ['L1', 'L2', 'L3', 'L4', 'Conditional'])}. "
        f"Tiers: {spread('tier', ['T0', 'T1', 'T2', 'T3', 'link'])}.",
    ]
    if len(usable) < len(rows):
        stats.append(f"- {len(rows) - len(usable)} claim(s) left out of the statistics: no usable O.")

    # ---- report
    q = a.quotes
    n_q = sum(q.values())
    sha = hashlib.sha256(open(transcript_path, "rb").read()).hexdigest()
    own = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    notes = scores.get("notes") if isinstance(scores.get("notes"), list) else []
    mended = []
    if repairs:
        one = len(repairs) == 1
        mended = [f"**The reply was not valid JSON as returned.** {'One comma' if one else f'{len(repairs)} commas'} "
                  f"left before a closing brace or bracket {'was' if one else 'were'} dropped so that it could be "
                  f"read ({places(repairs)}). Nothing else was changed, and the reply file is as the scorer "
                  f"returned it.", ""]
    out = [
        f"# Audit of a scorer reply: {scores.get('paper', '(no label)')}",
        "",
        f"Reply: `{reply_name}`. Transcript: `{os.path.basename(transcript_path)}` (sha256 `{sha[:16]}…`).",
        "",
    ] + mended + [
        f"Written by `scripts/audit_scores.py` (sha256 `{own[:16]}…`). It checks the reply's quotations, "
        "page numbers, arithmetic and form against the transcript. It does not judge whether a level, tier "
        "or score is right, and the statistics below are this one reply's, not adjudicated scores.",
        "",
        "## Result of the checks",
        "",
        f"- Quotations: {n_q} looked up; {q['found']} found on the page given, {q['other_page']} found "
        f"on another page, {q['missing']} not found, {q['short']} too short to look up.",
        f"- Absence terms: {a.terms['given']} given; {a.terms['occurring']} of them found somewhere in the transcript.",
        f"- **Flags: {len(flags)}.** To read: {len(a.to_read)}.",
        "",
    ]
    if flags:
        out += ["### Flags", ""] + [f"{i}. {f}" for i, f in enumerate(flags, 1)] + [""]
    if a.to_read:
        out += ["### To read", ""] + [f"{i}. {f}" for i, f in enumerate(a.to_read, 1)] + [""]
    out += ["## Index C statistics (instrument 4.4 and 4.6)", ""] + stats + [""]
    out += ["## Scope", ""] + scope_lines + [""]
    out += ["## Claims", ""]
    for line in ledger:
        out += [line, ""]
    out += ["## Items", ""]
    for line in item_lines:
        out += [line, ""]
    out += [f"## Normative sentences logged ({len(norm_lines)})", ""] + (norm_lines or ["None."]) + [""]
    reasons = ", ".join(f"{k} {v}" for k, v in sorted(excl_reasons.items()))
    out += [f"## Sentences not extracted ({len(excl_lines)}{': ' + reasons if reasons else ''})", ""]
    out += (excl_lines or ["None listed."]) + [""]
    out += [f"## Scorer's notes ({len(notes)})", ""]
    out += [f"{i}. {n}" for i, n in enumerate(notes, 1)] or ["None."]
    summary = {
        "claims": len(rows), "forecasts": sum(r["forecast"] for r in rows),
        "CAL": round(len(over) / len(nonf), 3) if nonf else None,
        "CAL_FI": round(len(over_fi) / len(usable), 3) if usable else None,
        "quotations": {"looked_up": n_q, "found_on_page": q["found"], "other_page": q["other_page"],
                       "not_found": q["missing"], "too_short": q["short"]},
        "absence_terms": {"given": a.terms["given"], "occurring": a.terms["occurring"]},
        "items": {k: items[k].get("score") for k in ITEMS if isinstance(items.get(k), dict)},
        "repairs": repairs, "flags": len(flags), "to_read": len(a.to_read),
    }
    return "\n".join(out) + "\n", summary


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("reply", help="file holding the scorer's reply")
    ap.add_argument("transcript", help="the transcript the scorer was given")
    ap.add_argument("-o", "--out", help="write the report here (default: print it)")
    args = ap.parse_args()
    try:
        scores, repairs = parse_reply(open(args.reply, encoding="utf-8").read())
    except ValueError as err:
        print(f"The reply could not be read as JSON: {err}", file=sys.stderr)
        sys.exit(2)
    if repairs:
        print(f"The reply was not valid JSON as returned: {len(repairs)} stray comma(s) dropped to read it "
              f"({places(repairs)}). The reply file is unchanged.", file=sys.stderr)
    try:
        report, summary = audit(scores, args.transcript, os.path.basename(args.reply), repairs=repairs)
    except ValueError as err:
        print(f"Cannot audit: {err}", file=sys.stderr)
        sys.exit(2)
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(report)
        cal = "not defined" if summary["CAL"] is None else f"{summary['CAL']:.3f}"
        print(f"{summary['claims']} claims, CAL {cal}, "
              f"{summary['flags']} flag(s), {summary['to_read']} to read -> {args.out}")
    else:
        sys.stdout.write(report)
    sys.exit(1 if summary["flags"] else 0)


if __name__ == "__main__":
    main()
