#!/usr/bin/env python3
"""Mechanical full-text transcript of a paper PDF, for scorer payloads.

One rule for every paper. Text is extracted page by page with poppler's
pdftotext, each page is prefixed with a page marker, and only the
character-level cleanup listed under CLEANUP is applied. Nothing is
summarised, re-typed or omitted, words split across lines stay split, and no
page is skipped. If a PDF carries front matter that is not part of the article
(a publisher's download cover sheet, say), remove it from the PDF first and
record that, so the transcript and the PDF given to the scorer stay
page-for-page identical.

    usage: extract_fulltext.py [--order stream|layout] PAPER.pdf OUT.txt

Page markers have the form "=== ARCHIVE PAGE n ===", where n is the page's
index in PAPER.pdf (1-based). The header written at the top of OUT.txt is the
scorer-facing note on how the transcript and the PDF are to be used.

Text order. The default, "stream", is the order of the PDF's content stream
(pdftotext -raw): the order the typesetter wrote the text in, with every line
as it stands on the page. "layout" is poppler's layout analysis, which
re-orders blocks and joins words hyphenated across lines. Neither is right for
every PDF, so the script extracts both and reports, page by page, how far the
two word orders agree. Where they agree the order is not in doubt. Where they
disagree, check the page against the PDF and use the order that is right; the
order used is recorded in the header.

Requires poppler-utils (pdfinfo, pdftotext). Output depends on the poppler
version, which is recorded in the header; the committed transcript is the
pinned artifact.
"""
import argparse
import difflib
import hashlib
import re
import subprocess
import unicodedata

NOTE_VERSION = "1"

NOTE = """\
PAPER TRANSCRIPT
Mechanical text extraction of the paper named below; nothing summarised, re-typed or omitted.
Source: {name} ({pages} pages)
sha256: {sha}
Extractor: extract_fulltext.py, note v{note_version}; {tool}; {order_label}

How to use this transcript when scoring
1. Quotations: quote only from this transcript and copy the words exactly. Line breaks, and a hyphen that only splits a word across two lines, may be dropped.
2. Page anchors: cite pages by the "=== ARCHIVE PAGE n ===" markers. ARCHIVE PAGE n is page n of the source PDF. Do not cite the page numbers printed on the pages themselves.
3. The PDF, when attached, is a reference copy for what plain text cannot carry: figures, typeset equations, tables and special symbols. For evidence that is graphical, quote the figure's caption from this transcript and cite the page of the figure (and of the caption, if it is on another page). If the PDF and this transcript differ in wording, quote the transcript and say so.
=== END OF NOTE ===
"""

ORDER_LABEL = {
    "stream": "text in content-stream order, lines as on the page",
    "layout": "text in layout-analysis order, words hyphenated across lines joined",
}

# CLEANUP: character-level only, applied in this order. Counts are reported.
LIGATURES = {
    "ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi",
    "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st",
}
CONTROL = r"[\x00-\x08\x0b\x0e-\x1f\x7f-\x9f]"


def clean(text, counts):
    # 1. form feeds: pdftotext's page separator
    counts["form feeds"] += text.count("\f")
    text = text.replace("\f", "").replace("\r", "")
    # 2. other control characters (C0/C1) except newline and tab, e.g. the
    #    U+0002 some extractors leave at discretionary hyphens inside words
    counts["control characters"] += len(re.findall(CONTROL, text))
    text = re.sub(CONTROL, "", text)
    # 3. soft hyphens (invisible break opportunities)
    counts["soft hyphens"] += text.count("­")
    text = text.replace("­", "")
    # 4. Latin ligature code points -> their letters
    for lig, plain in LIGATURES.items():
        counts["ligatures"] += text.count(lig)
        text = text.replace(lig, plain)
    # 5. every Unicode space separator other than U+0020 -> ordinary space
    out = []
    for ch in text:
        if ch != " " and unicodedata.category(ch) == "Zs":
            counts["non-standard spaces"] += 1
            out.append(" ")
        else:
            out.append(ch)
    text = "".join(out)
    # 6. whitespace only: trailing spaces, leading/trailing blank lines,
    #    runs of blank lines collapsed to one
    text = "\n".join(ln.rstrip() for ln in text.split("\n")).strip("\n")
    return re.sub(r"\n{3,}", "\n\n", text)


def run(*cmd):
    return subprocess.run(cmd, check=True, capture_output=True)


def page_text(pdf, n, order):
    cmd = ["pdftotext", "-f", str(n), "-l", str(n), "-enc", "UTF-8", "-eol", "unix"]
    if order == "stream":
        cmd.append("-raw")
    return run(*cmd, pdf, "-").stdout.decode("utf-8", "replace")


def order_agreement(a, b):
    """Share of page a's words that appear in the same order in page b."""
    def words(t):
        return re.findall(r"\S+", re.sub(r"(\w)-\n(\w)", r"\1\2", t))
    wa, wb = words(a), words(b)
    if not wa:
        return 1.0
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    return sum(m.size for m in sm.get_matching_blocks()) / len(wa)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("out")
    ap.add_argument("--order", choices=("stream", "layout"), default="stream")
    a = ap.parse_args()

    sha = hashlib.sha256(open(a.pdf, "rb").read()).hexdigest()
    info = run("pdfinfo", a.pdf).stdout.decode("utf-8", "replace")
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
    tool = run("pdftotext", "-v").stderr.decode().splitlines()[0].strip()

    counts = {k: 0 for k in ("form feeds", "control characters", "soft hyphens",
                             "ligatures", "non-standard spaces")}
    other = "layout" if a.order == "stream" else "stream"
    private_use, empty_pages, doubtful, body = 0, [], [], []
    for n in range(1, pages + 1):
        raw = page_text(a.pdf, n, a.order)
        agree = order_agreement(raw, page_text(a.pdf, n, other))
        if agree < 0.95:
            doubtful.append(f"{n} ({agree:.0%})")
        text = clean(raw, counts)
        private_use += sum(1 for ch in text if unicodedata.category(ch) == "Co")
        if not text:
            empty_pages.append(n)
            text = "[no text layer on this page]"
        body.append(f"=== ARCHIVE PAGE {n} ===\n{text}\n")

    name = a.pdf.replace("\\", "/").rsplit("/", 1)[-1]
    header = NOTE.format(name=name, pages=pages, sha=sha, tool=tool,
                         note_version=NOTE_VERSION, order_label=ORDER_LABEL[a.order])
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(header + "\n" + "\n".join(body))

    print(f"{name}: {pages} pages -> {a.out}  [order: {a.order}]")
    print("  cleanup: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    print(f"  left as extracted: {private_use} private-use glyphs "
          "(unmapped symbol-font characters; the PDF resolves them)")
    if empty_pages:
        print(f"  pages with no text layer: {empty_pages}")
    if doubtful:
        print(f"  word order differs from '{other}' order on pages (agreement): "
              + ", ".join(doubtful))
        print("  -> check those pages against the PDF before relying on this order")
    else:
        print(f"  word order agrees with '{other}' order on every page (>= 95%)")


if __name__ == "__main__":
    main()
