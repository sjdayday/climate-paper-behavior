#!/usr/bin/env python3
"""Check that quotations appear in a paper transcript, and on which page.

    usage: check_quotes.py TRANSCRIPT [QUOTES.txt]

TRANSCRIPT is a file written by extract_fulltext.py. Quotes are read one per
line from QUOTES.txt (or standard input). For each quote the script prints the
archive page(s) it was found on, or NOT FOUND. Exit status is 1 if any quote
was not found.

A quote is split at ellipses and at bracketed editorial insertions; every
piece of three or more words must be found. Matching ignores only what cannot
change the wording: case, line breaks and runs of spaces, a hyphen that splits
a word across two lines, the style of quotation marks, dashes and degree
signs, a space before closing punctuation, and a full stop ending the quote.
A piece that runs over a page break is reported as found across the two
pages.
"""
import re
import sys
import unicodedata

DASHES = "‐‑‒–—−"
DEGREES = "º◦˚"          # masculine ordinal, white bullet, ring above
MIN_WORDS = 3
FOOT, HEAD = 120, 1500                  # characters allowed after / before the two parts


def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = re.sub("[‘’‚′]", "'", s)
    s = re.sub("[“”„″]", '"', s)
    s = re.sub(f"[{DASHES}]", "-", s)
    s = re.sub(f"[{DEGREES}]", "°", s)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"(?<=\d) ?o ?(?=C\b)", "\u00b0", s)   # superscript o set as a letter
    s = re.sub(r" ([,.;:)\]%])", r"\1", s)      # no space before closing punctuation
    s = re.sub(r"([(\[]) ", r"\1", s)
    s = re.sub(r"° (?=[CFK]\b)", "°", s)
    return s.strip().casefold()


def variants(page_text):
    """A page with words hyphenated across lines joined, kept, and untouched."""
    return {
        norm(re.sub(r"(\w)-\n(\w)", r"\1\2", page_text)),
        norm(re.sub(r"(\w)-\n(\w)", r"\1-\2", page_text)),
        norm(page_text),
    }


def load_pages(path):
    text = open(path, encoding="utf-8").read()
    text = text.split("=== END OF NOTE ===", 1)[-1]
    parts = re.split(r"^=== ARCHIVE PAGE (\d+) ===$", text, flags=re.M)
    return {int(parts[i]): variants(parts[i + 1]) for i in range(1, len(parts), 2)}


def pieces(quote):
    quote = quote.strip().strip('"“”')
    parts = re.split(r"…|\.\.\.|\[[^\]]*\]", quote)
    return [p for p in (norm(x).strip(" ,;:.") for x in parts) if len(p.split()) >= MIN_WORDS]


def find(piece, pages):
    hits = [n for n, vs in pages.items() if any(piece in v for v in vs)]
    if hits:
        return hits, False
    # Runs over a page break? The first part must end at the foot of one page
    # and the rest must begin near the head of the next (a printed page number,
    # a running head or figure captions may sit in between).
    words = piece.split()
    for cut in range(2, len(words)):
        left, right = " ".join(words[:cut]), " ".join(words[cut:])
        for n in sorted(pages):
            if n + 1 not in pages:
                continue
            at_foot = any(0 <= v.rfind(left) and v.rfind(left) + len(left) >= len(v) - FOOT
                          for v in pages[n])
            at_head = any(0 <= v.find(right) <= HEAD for v in pages[n + 1])
            if at_foot and at_head:
                return [n, n + 1], True
    return [], False


def check(quote, pages):
    """Return (found, description) for one quote."""
    ps = pieces(quote)
    if not ps:
        return True, "skipped (fewer than %d words)" % MIN_WORDS
    out, ok = [], True
    for p in ps:
        hits, across = find(p, pages)
        if not hits:
            ok = False
            out.append("NOT FOUND: “%s”" % p[:70])
        elif across:
            out.append("pp. %d-%d (runs over the page break)" % tuple(hits))
        else:
            out.append("p. " + ", ".join(map(str, hits)))
    return ok, "; ".join(out)


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    pages = load_pages(sys.argv[1])
    src = open(sys.argv[2], encoding="utf-8") if len(sys.argv) == 3 else sys.stdin
    bad = 0
    for line in src:
        if not line.strip():
            continue
        ok, desc = check(line, pages)
        bad += not ok
        print(("ok   " if ok else "FAIL ") + desc + "  |  " + line.strip()[:80])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
