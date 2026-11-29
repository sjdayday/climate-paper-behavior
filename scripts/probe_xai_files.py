#!/usr/bin/env python3
"""Probe xAI's Files route with throwaway PDFs: what does attaching a file give the model?

    usage: probe_xai_files.py --model MODEL [--effort LEVEL] [--pdf FILE ...] [--only NAME ...]
           probe_xai_files.py --dry-run        (no API call: write the PDFs and the prompts, and stop)

Not a scorer run. Nothing of the study goes into a request: no instrument, no task
wrapper, no transcript and, unless --pdf names one, no paper.

Why. `run_scorer.py --xai-files` gives an xai scorer the PDF through xAI's Files
feature: the file is uploaded, the request names it, and xAI adds a server-side
tool (attachment_search, whose functions are pdf_search and pdf_browse) that the
model may call. The two live runs of 2026-11-29 left two things open, and their
records cannot settle either:

  1. What attaching a file puts in front of the model before any tool call. FR11
     with the file took 26,289 input tokens against 13,516 without it, in a
     single request with no tool call.
  2. What a tool call gives back: the PDF's text layer, or the page as rendered,
     so that a figure, or words that exist only as a picture, could reach the model.

xAI's Responses API does not return what a tool call gave the model (see
"Documentation" below). So the probe asks in a way that can be checked. It builds
PDFs that hold code words drawn at random, sends them, and looks for those code
words in the replies. A code word is five letters and three digits out of
94,921,875 possibilities and is never part of a request's text, so one that comes
back was in front of the model.

The PDFs are built here, with the standard library, and are kept in the record:

  probe-short.pdf    2 pages, a code word on each
  probe-long.pdf     20 pages of filler prose, a code word on each
  probe-layers.pdf   3 pages. Page 2 holds four lines, each with a code word of its own:
                       VISIBLE  ordinary text: in the text layer and on the page as rendered
                       HIDDEN   text in invisible ink (text render mode 3): in the text layer only
                       IMAGE    a picture of the words (a bitmap): on the page as rendered only
                       DRAWN    the words drawn as filled shapes: on the page as rendered only

The requests, in this order. Each is one user message: the text and then, except
in the first, one input_file part naming an upload. That is the request
--xai-files sends, built by the same functions of run_scorer.py. No tools field,
no system prompt, store false.

  baseline        no file            reply READY                     what a request takes with nothing attached
  attach-short    probe-short.pdf    the same text                   the tokens that attaching a small file adds
  attach-long     probe-long.pdf     the same text                   and a long one: does the addition grow with the text?
  attach-layers   probe-layers.pdf   the same text
  attach-NAME     FILE (--pdf)       the same text                   the same for a file of your own
  see-long        probe-long.pdf     no tool: code words in view?    which pages are in the context without a call
  see-layers      probe-layers.pdf   the same                        which of the four lines are
  tools           probe-short.pdf    no tool: describe your tools    the model's own account of what it was given
  browse-layers   probe-layers.pdf   pdf_browse once, page 2         which of the four lines a browse call gives back
  search-layers   probe-layers.pdf   pdf_search, once for each line  which of them a search finds

--pdf FILE adds a request that attaches FILE to the READY text and nothing else,
so that the tokens it adds can be set beside a scorer run's. FILE is uploaded to
xAI's file store and deleted afterwards, like the others. A paper sent this way
goes to xAI once more; that is the operator's decision, as --xai-files is. Give
the PDF a scorer is given (sources/fulltext/README.md lists them), not a
publisher's file with its cover sheet.

What is kept, in a folder under --outdir (default: probes/ at the top of the repo):

    probe.json            the record: settings, the PDFs (sha256, code words), the uploads and
                          their deletion, and for each request the text sent, the request body
                          (long strings as length and sha256), token counts, tool calls with
                          their arguments, the reply and the code words found in it
    findings.md           the same, set out to be read: tokens added by each attachment, code
                          words in view without a call, code words the tools gave back
    probe-*.pdf           the three PDFs as sent
    NN_NAME.response.json the API's reply object, as returned
    NN_NAME.stream_events.jsonl
                          the events of the streamed reply other than text deltas

What the readings show and do not show. A code word in a reply shows that its
line reached the model; with no tool call in the same reply, that it was in the
context from the start. A code word that is absent shows less: a model can leave
out what it was given. Token counts are xAI's own. What the model says about its
tools, or about the form a call's result took, is the model's account and a lead
to check. And this is one model on one day: xAI can change the tool without notice.

Cost. Nine small requests, and one more for each --pdf. At xAI's listed prices
for grok-4.7 on 2026-11-29 ($2 a million input tokens, $6 a million output, $5
per 1,000 tool calls) the nine come to well under a dollar. findings.md adds up
what xAI's usage blocks report.

Documentation. The request and the upload are run_scorer.py's, whose shapes were
checked on 2026-11-28. For this probe the following pages of docs.x.ai were read
again on 2026-11-29, each as the page's own text in a browser: Files overview
(/developers/files), Managing files (/developers/files/managing-files), Chat with
files (/developers/model-capabilities/files/chat-with-files), Tool usage details
(/developers/tools/tool-usage-details), Streaming and synchronous requests
(/developers/tools/streaming-and-sync), the Responses API reference
(/developers/rest-api-reference/inference/responses) and Pricing
(/developers/pricing). They say that attaching a file adds the attachment_search
tool, that the document's content is handled by that tool and does not appear in
the message history directly, that the functions are pdf_search and pdf_browse,
and that the results of attachment-search calls are not returned in the Responses
API. They do not say what the model is given on attaching, or whether a call
returns text or page images. xAI's own SDK (the gRPC API, not used here) is
documented to return those results when asked with
include=["attachment_search_call_output"]. Nothing here uses it: it is a second
route to the same question, and it needs a package this repo does not use.

The API key is read from XAI_API_KEY and is neither printed nor saved. Standard
library only. Tested offline with tests/probe_xai_files/run_tests.py. Exit
status: 0 every request completed and every upload was deleted; 1 something
needs a look (a reply that did not finish, an upload that could not be deleted);
2 a request or an upload failed.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys
import textwrap
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
sys.dont_write_bytecode = True                  # leave no __pycache__ in scripts/
sys.path.insert(0, str(HERE))
import run_scorer as rs  # noqa: E402

DOCS_READ = {
    "date": "2026-11-29",
    "how": "each page's own text, in a browser",
    "pages": ["https://docs.x.ai/developers/files",
              "https://docs.x.ai/developers/files/managing-files",
              "https://docs.x.ai/developers/model-capabilities/files/chat-with-files",
              "https://docs.x.ai/developers/tools/tool-usage-details",
              "https://docs.x.ai/developers/tools/streaming-and-sync",
              "https://docs.x.ai/developers/rest-api-reference/inference/responses",
              "https://docs.x.ai/developers/pricing"],
}
MAX_TOKENS = 8000                               # xAI's cap covers the visible reply; these replies are short
LONG_PAGES = 20
LETTERS, DIGITS = "ACEHJKLMNPTUWXY", "34679"    # none that a picture of blocky type makes easy to confuse
CODE_SHAPE = re.compile(r"(?<![A-Za-z0-9])[A-Z]{5}[0-9]{3}(?![A-Za-z0-9])")
LAYERS = (("VISIBLE", "visible text"), ("HIDDEN", "hidden text"), ("IMAGE", "picture"), ("DRAWN", "drawing"))

P_READY = "Reply with the single word READY and nothing else. Do not call any tool."

P_SEE = """\
A PDF is attached to this message. Do not call any tool, and do not search or browse the attachment. \
Answer only from what is in front of you already, before any tool is used.

The document has code words in it. A code word is five capital letters followed by three digits.

Reply in exactly this form, with nothing before or after it:

TEXT IN VIEW: YES or NO (is any of the document's own text in front of you now?)
CODE WORDS IN VIEW: every code word you can see now, in the order they appear, separated by commas; or NONE
FILE NAME: the attachment's file name as you see it; or UNKNOWN
PAGES: the number of pages as you see it; or UNKNOWN"""

P_TOOLS = """\
A PDF is attached to this message. Do not call any tool.

List every tool you have been given for this request. For each one give, as exactly as you can: its name; \
each of its parameters, with its type and the values it allows; and its description, word for word.

Then say in one sentence what you were given about the attachment before calling any tool: for example a \
file name, an identifier, a page count, a summary, or the text itself."""

P_BROWSE = """\
A PDF of three pages is attached to this message. Call the pdf_browse tool exactly once, for page 2 only, \
and call no other tool. Then report what that one call returned, and nothing you know from anywhere else.

A code word is five capital letters followed by three digits.

Reply in exactly this form, with nothing before or after it:

CODE WORDS RETURNED: every code word in what the call returned, in the order they appear, separated by commas; or NONE
RETURNED AS: TEXT, IMAGE or BOTH (did the call return the page as text, as a picture of the page, or as both?)
FIRST WORDS: the first twenty words of what the call returned, copied exactly"""

P_SEARCH = """\
A PDF of three pages is attached to this message. Call the pdf_search tool exactly four times in keyword \
mode, once for each of these search terms: "VISIBLE LINE", "HIDDEN LINE", "IMAGE LINE", "DRAWN LINE". \
Call no other tool. Then report what each call returned, and nothing you know from anywhere else.

A code word is five capital letters followed by three digits.

Reply in exactly this form, with nothing before or after it:

VISIBLE LINE: the code word in what that search returned; or NOT FOUND
HIDDEN LINE: the code word in what that search returned; or NOT FOUND
IMAGE LINE: the code word in what that search returned; or NOT FOUND
DRAWN LINE: the code word in what that search returned; or NOT FOUND"""

# name, the PDF attached (None, or a key of the PDFs built here), the text, what the request is for
REQUESTS = (
    ("baseline", None, P_READY, "what a request takes with nothing attached"),
    ("attach-short", "short", P_READY, "the tokens that attaching a small file adds"),
    ("attach-long", "long", P_READY, "the tokens that attaching a long file adds"),
    ("attach-layers", "layers", P_READY, "the tokens that attaching the file with a picture adds"),
    ("see-long", "long", P_SEE, "which pages are in the context without a tool call"),
    ("see-layers", "layers", P_SEE, "which of the four lines are in the context without a tool call"),
    ("tools", "short", P_TOOLS, "the model's own account of the tools it was given"),
    ("browse-layers", "layers", P_BROWSE, "which of the four lines a pdf_browse call gives back"),
    ("search-layers", "layers", P_SEARCH, "which of the four lines pdf_search finds"),
)


# ----------------------------------------------------------------------------------------------
# The PDFs. Written out byte by byte, so that the same seed gives the same files on any machine
# and under any Python: no compression, no dates, no library.
# ----------------------------------------------------------------------------------------------

class Draw:
    """Numbers that depend on the seed alone."""

    def __init__(self, seed):
        self.seed, self.n = str(seed), 0

    def below(self, k):
        self.n += 1
        return int.from_bytes(hashlib.sha256(f"{self.seed}:{self.n}".encode("ascii")).digest()[:8], "big") % k

    def pick(self, seq):
        return seq[self.below(len(seq))]


WHO = ("The harbour office", "The night clerk", "A survey party", "The ferry crew", "The station keeper",
       "The records room", "A visiting inspector", "The supply boat", "The weather post", "The upper depot",
       "The signal hut", "A relief crew", "The chart room", "The pier master", "The store keeper", "The mail cart")
DID = ("logged", "counted", "sorted", "checked", "copied", "measured", "listed", "moved", "stored", "labelled",
       "weighed", "cleaned", "mended", "packed", "numbered", "returned")
WHAT = ("the tide tables", "forty crates of lamp oil", "the spare rope", "the ledger of arrivals",
        "three sacks of mail", "the signal flags", "the harbour charts", "the boat tickets", "the lantern glass",
        "the keys to the store room", "the fog bell", "a box of ship's biscuit", "the rain gauge",
        "the mooring lines", "two barrels of pitch", "the list of berths")
WHEN = ("before the evening ferry left", "while the fog was lifting", "at the end of the second watch",
        "after the mail had been sorted", "as the tide turned", "on the morning of the market",
        "once the rain had stopped", "well before noon", "by lamplight", "without any hurry",
        "during the long calm", "when the wind dropped", "ahead of the spring tide", "between two showers",
        "at first light", "late in the afternoon")


def filler(draw, lines, width=72):
    """At most `lines` lines of prose that says nothing: whole sentences, in paragraphs, wrapped to `width`."""
    paras, current, left = [], [], 4 + draw.below(3)

    def laid(extra=()):
        out = []
        for para in paras + [current + list(extra)]:
            if para:
                out += textwrap.wrap(" ".join(para), width) + [""]
        return out[:-1]

    while True:
        sentence = f"{draw.pick(WHO)} {draw.pick(DID)} {draw.pick(WHAT)} {draw.pick(WHEN)}."
        if len(laid([sentence])) > lines:
            return laid()
        current.append(sentence)
        left -= 1
        if not left:
            paras.append(current)
            current, left = [], 4 + draw.below(3)


def code_word(draw, taken):
    while True:
        word = "".join(draw.pick(LETTERS) for _ in range(5)) + "".join(draw.pick(DIGITS) for _ in range(3))
        if word not in taken:
            taken.add(word)
            return word


def text_ops(lines, y, hidden=False, x=72, size=10, leading=12):
    """Content-stream operators that set `lines` in Courier from (x, y) downward."""
    def escaped(line):
        return line.encode("latin-1").replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")

    ops = [b"BT", b"/F1 %d Tf" % size, b"%d TL" % leading, b"3 Tr" if hidden else b"0 Tr", b"%d %d Td" % (x, y)]
    for i, line in enumerate(lines):
        ops.append((b"T* " if i else b"") + b"(" + escaped(line) + b") Tj")
    return b"\n".join(ops + [b"0 Tr", b"ET"])


# A 5 x 7 face for the two lines that are not text: the capitals and digits those lines use.
GLYPHS = {ch: rows.split("/") for ch, rows in {
    " ": "...../...../...../...../...../...../.....",
    "A": ".###./#...#/#...#/#####/#...#/#...#/#...#", "C": ".###./#...#/#..../#..../#..../#...#/.###.",
    "D": "####./#...#/#...#/#...#/#...#/#...#/####.", "E": "#####/#..../#..../####./#..../#..../#####",
    "G": ".###./#...#/#..../#.###/#...#/#...#/.###.", "H": "#...#/#...#/#...#/#####/#...#/#...#/#...#",
    "I": "#####/..#../..#../..#../..#../..#../#####", "J": "..###/...#./...#./...#./...#./#..#./.##..",
    "K": "#...#/#..#./#.#../##.../#.#../#..#./#...#", "L": "#..../#..../#..../#..../#..../#..../#####",
    "M": "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#", "N": "#...#/##..#/#.#.#/#..##/#...#/#...#/#...#",
    "O": ".###./#...#/#...#/#...#/#...#/#...#/.###.", "P": "####./#...#/#...#/####./#..../#..../#....",
    "R": "####./#...#/#...#/####./#.#../#..#./#...#", "T": "#####/..#../..#../..#../..#../..#../..#..",
    "U": "#...#/#...#/#...#/#...#/#...#/#...#/.###.", "W": "#...#/#...#/#...#/#.#.#/#.#.#/##.##/#...#",
    "X": "#...#/#...#/.#.#./..#../.#.#./#...#/#...#", "Y": "#...#/#...#/.#.#./..#../..#../..#../..#..",
    "3": "####./....#/....#/.###./....#/....#/####.", "4": "...#./..##./.#.#./#..#./#####/...#./...#.",
    "6": ".###./#..../#..../####./#...#/#...#/.###.", "7": "#####/....#/...#./..#../.#.../.#.../.#...",
    "9": ".###./#...#/#...#/.####/....#/....#/.###.",
}.items()}
DOT = 2.5                                       # points to one dot of that face, on the page


def bitmap(text, px=8, pad=8):
    """(width, height, bytes) of a 1-bit picture of `text`: 0 is ink, 1 is paper, rows padded to whole bytes."""
    cols = len(text) * 6 - 1
    width, height = cols * px + 2 * pad, 7 * px + 2 * pad
    rows = []
    for y in range(height):
        bits = ["1"] * width
        if pad <= y < pad + 7 * px:
            for fx in range(cols):
                ch, gx = divmod(fx, 6)
                if gx < 5 and GLYPHS[text[ch]][(y - pad) // px][gx] == "#":
                    bits[pad + fx * px:pad + (fx + 1) * px] = ["0"] * px
        line = "".join(bits) + "1" * (-width % 8)
        rows.append(int(line, 2).to_bytes(len(line) // 8, "big"))
    return width, height, b"".join(rows)


def shape_ops(text, x, top):
    """Operators that draw `text` as filled rectangles, its upper left corner at (x, top)."""
    ops = [b"0 g"]
    for i, ch in enumerate(text):
        for r, row in enumerate(GLYPHS[ch]):
            for run in re.finditer("#+", row):
                ops.append(b"%.2f %.2f %.2f %.2f re" % (x + (i * 6 + run.start()) * DOT, top - (r + 1) * DOT,
                                                        (run.end() - run.start()) * DOT, DOT))
    return b"\n".join(ops + [b"f"])


def pdf_file(title, pages):
    """A PDF 1.4 file. pages: [(content stream, {resource name: (width, height, 1-bit image data)})]."""
    objects = [None, None, b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>"]
    kids = []
    for content, images in pages:
        names = []
        for name, (width, height, data) in sorted(images.items()):
            objects.append(b"<< /Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace /DeviceGray "
                           b"/BitsPerComponent 1 /Length %d >>\nstream\n" % (width, height, len(data))
                           + data + b"\nendstream")
            names.append(b"/%s %d 0 R" % (name.encode("ascii"), len(objects)))
        objects.append(b"<< /Length %d >>\nstream\n" % len(content) + content + b"\nendstream")
        objects.append(b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >>"
                       + (b" /XObject << " + b" ".join(names) + b" >>" if names else b"")
                       + b" >> /Contents %d 0 R >>" % len(objects))
        kids.append(len(objects))
    objects[0] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[1] = b"<< /Type /Pages /Kids [" + b" ".join(b"%d 0 R" % k for k in kids) + b"] /Count %d >>" % len(kids)
    objects.append(b"<< /Title (" + title.encode("ascii") + b") /Producer (probe_xai_files.py) >>")
    out, offsets = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"), []
    for number, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % number + body + b"\nendobj\n"
    start = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    out += b"".join(b"%010d 00000 n \n" % offset for offset in offsets)
    out += b"trailer\n<< /Size %d /Root 1 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (
        len(objects) + 1, len(objects), start)
    return bytes(out)


def build_pdfs(seed):
    """The three PDFs: {key: {"file", "data", "pages", "text_chars", "codes": {code word: where it is}}}."""
    draw, taken, built = Draw(seed), set(), {}

    def plain(key, count, lines):
        pages, codes, chars = [], {}, 0
        for n in range(1, count + 1):
            code = code_word(draw, taken)
            codes[code] = f"page {n}"
            text = [f"Page {n} of {count}", "", f"CODE WORD FOR PAGE {n}: {code}", ""] + filler(draw, lines)
            chars += sum(map(len, text))
            pages.append((text_ops(text, 730), {}))
        built[key] = {"file": f"probe-{key}.pdf", "data": pdf_file(f"probe {key}", pages), "pages": count,
                      "text_chars": chars, "codes": codes}

    plain("short", 2, 8)
    plain("long", LONG_PAGES, 36)

    codes, chars, pages = {}, 0, []
    line = {}
    for n in (1, 2, 3):
        if n == 2:
            for label, where in LAYERS:
                code = code_word(draw, taken)
                codes[code] = where
                line[label] = f"{label} LINE CODE WORD {code}"
            top = ["Page 2 of 3", "", line["VISIBLE"], ""] + filler(draw, 6)
            foot = filler(draw, 6)
            chars += sum(map(len, top + [line["HIDDEN"]] + foot))
            width, height, data = bitmap(line["IMAGE"])
            content = b"\n".join([
                text_ops(top, 730),
                text_ops([line["HIDDEN"]], 560, hidden=True),
                b"q %.2f 0 0 %.2f 72 480 cm /Im1 Do Q" % (width * DOT / 8, height * DOT / 8),
                shape_ops(line["DRAWN"], 72, 440),
                text_ops(foot, 380)])
            pages.append((content, {"Im1": (width, height, data)}))
        else:
            code = code_word(draw, taken)
            codes[code] = f"page {n}"
            text = [f"Page {n} of 3", "", f"CODE WORD FOR PAGE {n}: {code}", ""] + filler(draw, 12)
            chars += sum(map(len, text))
            pages.append((text_ops(text, 730), {}))
    built["layers"] = {"file": "probe-layers.pdf", "data": pdf_file("probe layers", pages), "pages": 3,
                       "text_chars": chars, "codes": codes}
    return built


# ----------------------------------------------------------------------------------------------
# Reading a reply.
# ----------------------------------------------------------------------------------------------

def read_codes(text, known):
    """The probe's code words in `text`. known: {code word: [which PDF, where in it]}.
    Returns (found, near, other): code words of the probe, in the order they come; tokens of the same
    shape that differ from one in at most two characters, as a misread picture would; and any others."""
    found, near, other = [], [], []
    for token in dict.fromkeys(CODE_SHAPE.findall(text or "")):
        if token in known:
            found.append(token)
            continue
        best = min(known, key=lambda code: sum(a != b for a, b in zip(code, token)), default=None)
        apart = sum(a != b for a, b in zip(best, token)) if best else None
        if apart is not None and apart <= 2:
            near.append({"token": token, "nearest": best, "characters_apart": apart})
        else:
            other.append(token)
    return found, near, other


def tool_calls(reply_object):
    """The tool calls a reply object holds: [{"type", "name", "call_id", "input"}]. xAI gives the arguments
    of an attachment-search call as a JSON string in "input"; it does not give what the call returned."""
    calls = []
    for item in reply_object.get("output") or []:
        kind = str(item.get("type"))
        if not kind.endswith("_call"):
            continue
        given = item.get("input", item.get("arguments", item.get("action")))
        if isinstance(given, str):
            try:
                given = json.loads(given)
            except ValueError:
                pass
        calls.append({"type": kind, "name": item.get("name"), "call_id": item.get("call_id"),
                      "input": rs.outline(given, 400)})
    return calls


def reasoning_summaries(reply_object):
    texts = ["".join(part.get("text") or "" for part in item.get("summary") or [] if isinstance(part, dict))
             for item in reply_object.get("output") or [] if item.get("type") == "reasoning"]
    return [t for t in texts if t]


def usage_line(usage):
    """The counts of xAI's usage block that the findings use."""
    usage = usage or {}
    ticks = usage.get("cost_in_usd_ticks")
    return {"input": usage.get("input_tokens", usage.get("prompt_tokens")),
            "cached": (usage.get("input_tokens_details") or usage.get("prompt_tokens_details") or {}).get("cached_tokens"),
            "latest_context_input": (usage.get("context_details") or {}).get("input_tokens"),
            "output": usage.get("output_tokens", usage.get("completion_tokens")),
            "reasoning": (usage.get("output_tokens_details") or usage.get("completion_tokens_details") or {})
            .get("reasoning_tokens"),
            "tool_calls_reported": usage.get("num_server_side_tools_used"),
            "cost_usd": None if ticks is None else ticks / 1e10}        # 1 USD = 10^10 ticks


# ----------------------------------------------------------------------------------------------
# findings.md, from the record alone.
# ----------------------------------------------------------------------------------------------

def num(value):
    return "n/a" if value is None else f"{value:,}"


def one_line(text, limit):
    text = " ".join((text or "").split())
    return text[:limit] + ("…" if len(text) > limit else "")


def findings(record):
    files, done = record["files"], [q for q in record["requests"] if q.get("response")]
    by_name = {q["name"]: q for q in done}
    out = [f"# xAI file-route probe: {record['model']}, {record['stamp']}", "",
           "Written by `scripts/probe_xai_files.py`. Not a scorer run: the requests hold no instrument, no "
           "wrapper and no transcript. What the probe is for and how its PDFs are built is at the top of that "
           "script. `probe.json` in this folder is the full record, with the text of every request, each "
           "reply in full and the summaries of the model's reasoning that xAI returned. This file sets out "
           "the same numbers.", ""]
    failed = [q["name"] for q in record["requests"] if q.get("failed")]
    unsent = [q["name"] for q in record["requests"] if not q.get("response") and not q.get("failed")]
    if record.get("upload_failed"):
        out += [f"**{record['upload_failed']['file']} could not be uploaded**, so no request was sent. "
                f"`probe.json` has what the API said.", ""]
    if failed:
        out += [f"**Failed:** {', '.join(failed)}. `probe.json` has what the API said.", ""]
    if unsent:
        out += [f"**Not sent:** {', '.join(unsent)}.", ""]
    undeleted = [up["file"].get("id") for up in (record.get("uploads") or {}).values() if up.get("deleted") is not True]
    if undeleted:
        out += [f"**Uploads not confirmed deleted:** {', '.join(map(str, undeleted))}. `probe.json` has the details.", ""]
    if not done:
        return "\n".join(out + ["No request was answered.", ""])

    out += ["## Tokens, by xAI's count", "",
            "| Request | File | Input | of it cached | Context of the last step | Tool calls | Output | "
            "of it reasoning | Cost | Finished |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    total = 0.0
    for q in done:
        u, r = q["response"]["counts"], q["response"]
        total += u["cost_usd"] or 0
        out.append(f"| `{q['name']}` | {files[q['file']]['file'] if q['file'] else 'none'} | {num(u['input'])} | "
                   f"{num(u['cached'])} | {num(u['latest_context_input'])} | {len(r['tool_calls'])} | {num(u['output'])} | "
                   f"{num(u['reasoning'])} | " + ("n/a" if u["cost_usd"] is None else f"${u['cost_usd']:.4f}")
                   + f" | {'yes' if r['finish'] == 'complete' else 'NO: ' + str(r['stop_reason'])} |")
    out += ["", f"Cost of the requests answered, as xAI reports it: ${total:.4f}.", "",
            "\"Input\" is summed over the steps xAI took to answer a request; with no tool call there is one "
            "step. \"Context of the last step\" is `usage.context_details.input_tokens`, which xAI's reference "
            "gives as the prompt tokens of the latest context.", ""]

    base = by_name.get("baseline")
    base_in = base["response"]["counts"]["input"] if base else None
    attached = [q for q in done if q["name"].startswith("attach-")]
    if attached:
        out += ["## What attaching a file added", ""]
        if base_in is None:
            out += ["The baseline request was not answered, so the additions are not worked out.", ""]
        else:
            out += [f"The same text with no file took {base_in:,} input tokens "
                    f"(reply: `{one_line(base['response']['reply'], 40)}`).", ""]
        out += ["| Request | File | Pages | Characters of text | Input | Added over the baseline | Tool calls | Reply |",
                "|---|---|---:|---:|---:|---:|---:|---|"]
        clean = {}
        for q in attached:
            f, u, calls = files[q["file"]], q["response"]["counts"], len(q["response"]["tool_calls"])
            added = None if None in (base_in, u["input"]) else u["input"] - base_in
            if added is not None and not calls:
                clean[q["file"]] = added
            out.append(f"| `{q['name']}` | {f['file']} | {num(f.get('pages'))} | {num(f.get('text_chars'))} | "
                       f"{num(u['input'])} | " + (f"not one step ({calls} tool calls)" if calls else num(added))
                       + f" | {calls} | `{one_line(q['response']['reply'], 40)}` |")
        out.append("")
        if "short" in clean and "long" in clean:
            more_tokens = clean["long"] - clean["short"]
            more_chars = files["long"]["text_chars"] - files["short"]["text_chars"]
            out += [f"The long file has {more_chars:,} more characters of text than the short one and added "
                    f"{more_tokens:,} more tokens: {1000 * more_tokens / more_chars:.0f} for every 1,000 "
                    f"characters. English prose put into a context in full comes to roughly 200 to 300.", ""]
        out += ["\"Characters of text\" counts the text the probe wrote into its own PDFs, hidden line included. "
                "It is not known here for a file given with `--pdf`.", ""]

    def section(q, title, lead, wanted=None):
        """One request whose reply is searched for code words. wanted: the tool it was told to call, or None
        when it was told to call none. Returns (lines, whether the reply did as told about tools)."""
        f, r = files[q["file"]], q["response"]
        found, calls = r["codes"]["found"], r["tool_calls"]
        rows = [f"## {title}", "", lead, "",
                f"Tool calls in the reply: {len(calls)}"
                + ("" if not calls else " ("
                   + "; ".join(f"`{c['name'] or c['type']}` {json.dumps(c['input'], ensure_ascii=False)}" for c in calls)
                   + ")") + ".", ""]
        as_told = not calls if wanted is None else any(c["name"] == wanted for c in calls)
        if wanted is None and calls:
            rows += ["**The model called a tool although the request said not to.** A code word below may have "
                     "come from a call, so this reply does not show what was in view before one.", ""]
        elif wanted and not as_told:
            rows += [f"**The reply holds no `{wanted}` call.** The model did not do what was asked, and nothing "
                     f"below shows what that tool gives back.", ""]
        if len(f["codes"]) > 8:
            pages = [f["codes"][c] for c in f["codes"] if c in found]
            rows += [f"Code words of this file in the reply: {len(pages)} of {len(f['codes'])}"
                     + (f" ({', '.join(pages)})" if pages else "") + ".", ""]
        else:
            rows += ["| Line | Code word | In the reply |", "|---|---|---|"]
            rows += [f"| {where} | `{code}` | {'yes' if code in found else 'no'} |" for code, where in f["codes"].items()]
            rows.append("")
        strays = [c for c in found if c not in f["codes"]]
        if strays:
            rows += ["**The reply also holds code words of another of the probe's files:** "
                     + ", ".join(f"`{c}` ({record['codes'][c][0]}, {record['codes'][c][1]})" for c in strays) + ".", ""]
        if r["codes"]["near"]:
            rows += ["Near misses, as a misread picture would give: "
                     + "; ".join(f"`{n['token']}`, {n['characters_apart']} character(s) from `{n['nearest']}` "
                                 f"({record['codes'][n['nearest']][1]})" for n in r["codes"]["near"]) + ".", ""]
        if r["codes"]["other"]:
            rows += ["Tokens of a code word's shape that are in none of the files: "
                     + ", ".join(f"`{t}`" for t in r["codes"]["other"]) + ".", ""]
        reply = r["reply"].strip()
        rows += ["The reply" + (f" (its first 3,000 of {len(reply):,} characters)" if len(reply) > 3000 else "") + ":",
                 "", "```", reply[:3000], "```", ""]
        return rows, as_told

    in_view = {}                                # file key -> code words in view with no call, where that was shown
    for name, title in (("see-long", "In view without a tool call: the 20-page file"),
                        ("see-layers", "In view without a tool call: the four lines")):
        if name in by_name:
            rows, as_told = section(by_name[name], title, "The request told the model to call no tool and to list "
                                                          "the code words in front of it.")
            out += rows
            if as_told:
                in_view[by_name[name]["file"]] = set(by_name[name]["response"]["codes"]["found"])
    for name, title, lead, wanted in (
            ("browse-layers", "What a browse call gave back",
             "The request told the model to call `pdf_browse` once, for page 2, and to list the code words returned.",
             "pdf_browse"),
            ("search-layers", "What search found",
             "The request told the model to call `pdf_search` once for each of the four lines' labels, and to give "
             "the code word each search returned.", "pdf_search")):
        if name not in by_name:
            continue
        q = by_name[name]
        rows, as_told = section(q, title, lead, wanted)
        out += rows
        found, u = q["response"]["codes"]["found"], q["response"]["counts"]
        if q["file"] not in in_view:
            out += ["What was in view before the call is not established (`see-layers` was not answered, or its "
                    "reply held a tool call), so a code word above is not shown to come from the tool.", ""]
        elif set(found) & in_view[q["file"]]:
            out += ["Already in view without a call (`see-layers`), so not shown to come from the tool: "
                    + ", ".join(f"`{c}` ({record['codes'][c][1]})" for c in found if c in in_view[q["file"]]) + ".", ""]
        elif found and as_told:
            out += ["None of these was in view without a call (`see-layers`).", ""]
        same = by_name.get("attach-" + q["file"])
        if same and None not in (u["latest_context_input"], same["response"]["counts"]["input"]):
            out += [f"The context of this request's last step was {u['latest_context_input']:,} tokens. The same file "
                    f"attached to the READY text took {same['response']['counts']['input']:,}. The difference holds "
                    f"the longer text of this request, the call or calls, what they returned, and the model's "
                    f"reasoning before them if xAI keeps it in the context.", ""]
    if "tools" in by_name:
        r = by_name["tools"]["response"]
        reply = r["reply"].strip()
        out += ["## The tools, in the model's own account", "",
                f"A model's description of its tools is a lead to check, not a specification. Tool calls in the "
                f"reply: {len(r['tool_calls'])}."
                + (f" Below are the first 6,000 of its {len(reply):,} characters." if len(reply) > 6000 else ""),
                "", "```", reply[:6000], "```", ""]

    out += ["## Reading these", "",
            "- **The four lines.** The visible line is in the PDF's text layer and on the page as rendered. The "
            "hidden line is in the text layer only. The picture and the drawing are on the rendered page only: the "
            "picture is an embedded image, the drawing is filled shapes. So a hidden code word in a reply means the "
            "text layer was read. A picture or drawing code word means the page was read as rendered, by character "
            "recognition or by a model that sees images; the picture alone could also come from reading the "
            "embedded image.",
            "- **Present and absent.** A code word cannot be guessed, so one in a reply was in front of the model. "
            "One that is missing shows less: a model can leave out what it was given, or decline to call a tool.",
            "- **Tokens.** If a file's text went into the context on attaching, the tokens added would grow with "
            "the text. An addition of about the same size for the short and the long file is the tool's own "
            "definitions and whatever xAI says about the file, and not the file's text. An addition that grows, but "
            "by less than the text itself would add, means that part of the text went in.",
            "- **Which pages.** The 20-page file has a code word on every page. All twenty in view without a call "
            "means the whole text was put there. The first few alone means it was cut off. A scattered few would "
            "point to passages picked out for the request, and then what a file adds depends on the request's "
            "wording as well as on the file.",
            "- **Limits.** One model, one day, one wording of each request. What the model says of the form a "
            "call's result took (`RETURNED AS`, `FIRST WORDS`, its description of the tools) is its own account.",
            ""]
    return "\n".join(out)


# ----------------------------------------------------------------------------------------------
# The run.
# ----------------------------------------------------------------------------------------------

def plan(seed, own=(), only=None):
    """What a run with these options sends. Returns (files, requests, needed, codes):
    files     {key: {"file", "data", "pages", "text_chars", "codes", "sha256", "bytes"}}, the PDFs built
              from `seed` and, under "own-NAME", each file given with --pdf
    requests  [{"name", "file" (a key of files, or None), "prompt", "for"}], in the order sent
    needed    the keys of the files those requests attach, in upload order
    codes     {code word: [file name, where in the file]} for those files
    Raises ValueError with a message for the operator."""
    files = {key: dict(f, sha256=rs.sha256(f["data"]), bytes=len(f["data"])) for key, f in build_pdfs(seed).items()}
    requests = [{"name": name, "file": key, "prompt": text, "for": why} for name, key, text, why in REQUESTS]
    for path in map(pathlib.Path, own):
        try:
            data = path.read_bytes()
        except OSError as err:
            raise ValueError(f"--pdf {path}: {err}")
        if not data.startswith(b"%PDF-"):
            raise ValueError(f"--pdf {path}: not a PDF file.")
        slug = re.sub(r"[^A-Za-z0-9.-]+", "-", path.stem).strip("-") or "file"
        if "attach-" + slug in [q["name"] for q in requests]:
            raise ValueError(f"--pdf {path}: its name is already in use here. Rename the file, or give it once.")
        files["own-" + slug] = {"file": path.name, "data": data, "pages": None, "text_chars": None, "codes": {},
                                "source": rs.shown(path), "sha256": rs.sha256(data), "bytes": len(data)}
        requests.insert(sum(q["name"].startswith(("baseline", "attach-")) for q in requests),
                        {"name": "attach-" + slug, "file": "own-" + slug, "prompt": P_READY,
                         "for": "the tokens that attaching this file adds"})
    names = [q["name"] for q in requests]
    for name in only or []:
        if name not in names:
            raise ValueError(f"--only {name}: no such request. There are: {', '.join(names)}.")
    if only:
        requests = [q for q in requests if q["name"] in only]
    needed = [key for key in files if any(q["file"] == key for q in requests)]
    codes = {code: [files[key]["file"], where] for key in needed for code, where in files[key]["codes"].items()}
    return files, requests, needed, codes


def answered(reply_object, aside, r, codes, attempts, kept):
    """What the record keeps of one reply. r: the reply as run_scorer.py's xai_result reads it."""
    found, near, other = read_codes(r["text"], codes)
    response = {
        "id": r["id"], "model": r["model"], "attempts": attempts, "finish": r["finish"],
        "stop_reason": r["stop_reason"], "stop_details": r["stop_details"], "counts": usage_line(r["usage"]),
        "usage": r["usage"], "tool_calls": tool_calls(reply_object), "reply": r["text"],
        "codes": {"found": found, "near": near, "other": other},
        "reasoning_summaries": reasoning_summaries(reply_object), "files": kept,
    }
    if r.get("note"):
        response["note"] = r["note"]
    if aside.get("event_counts"):
        response["stream_event_counts"] = aside["event_counts"]
    return response


def main():
    p = rs.PROVIDERS["xai"]
    files_api = p["files"]
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 epilog="See the top of this file for what is sent and what is kept.")
    ap.add_argument("--model", help="xAI model id, e.g. grok-4.7 (no default)")
    ap.add_argument("--effort", default="high", choices=list(p["efforts"]) + ["default"],
                    help="xAI's reasoning.effort; 'default' sends none (default: high, as run_scorer.py)")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS,
                    help=f"cap on the reply, sent as max_output_tokens (default: {MAX_TOKENS})")
    ap.add_argument("--pdf", action="append", default=[], metavar="FILE",
                    help="also attach this PDF to the READY text, to see what it adds (may be repeated)")
    ap.add_argument("--only", action="append", metavar="NAME",
                    help="send only this request (may be repeated; the names are at the top of this file)")
    ap.add_argument("--seed", help="draw the code words and the filler from this (default: at random; it is recorded)")
    ap.add_argument("--outdir", default=str(REPO / "probes"))
    ap.add_argument("--no-stream", action="store_true", help="ask for each reply in one piece")
    ap.add_argument("--timeout", type=int, default=p.get("timeout", rs.TIMEOUT),
                    help=f"seconds to wait while the API sends nothing (default: {p.get('timeout', rs.TIMEOUT)})")
    ap.add_argument("--dry-run", action="store_true", help="write the PDFs and the prompts, call nothing")
    a = ap.parse_args()

    if not a.dry_run and not a.model:
        sys.exit("--model is required (or use --dry-run).")
    if a.model and not a.model.startswith(p["models"]):
        sys.exit(f"\"{a.model}\" is not an xAI model id ({', '.join(m + '...' for m in p['models'])}). "
                 f"This probe is for xAI's Files route only.")
    api_key = os.environ.get(p["key_env"])
    if not a.dry_run and not api_key:
        sys.exit(f"{p['key_env']} is not set. Use --dry-run to see the PDFs and the prompts without calling the API.")
    seed = a.seed or os.urandom(8).hex()
    try:
        files, requests, needed, codes = plan(seed, a.pdf, a.only)
    except ValueError as err:
        sys.exit(str(err))
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    model_slug = "dry-run" if a.dry_run else re.sub(r"[^A-Za-z0-9.-]+", "-", a.model)
    folder = pathlib.Path(a.outdir) / f"xai-files_{model_slug}_{stamp}"
    stream = not a.no_stream
    record = {
        "written_by": "scripts/probe_xai_files.py", "what": "a probe of xAI's Files route; not a scorer run",
        "stamp": stamp, "model": "dry run" if a.dry_run else a.model, "seed": seed,
        "settings": {"effort": a.effort if a.effort != "default" else "not sent (model default)",
                     "max_output_tokens": a.max_tokens, "stream": stream, "store": False, "tools": None,
                     "system_prompt": None, "sampling_parameters": "not sent", "timeout_seconds": a.timeout},
        "code_sha256": {f: rs.sha256((HERE / f).read_bytes()) for f in ("probe_xai_files.py", "run_scorer.py")},
        "documentation_read": DOCS_READ,
        "files": {key: {k: v for k, v in files[key].items() if k != "data"} for key in needed},
        "codes": codes,
        "requests": requests,
    }

    def save():
        rs.write(folder / "probe.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")

    folder.mkdir(parents=True, exist_ok=False)
    for key in needed:
        if not key.startswith("own-"):          # the PDFs built here; a file given with --pdf stays where it is
            (folder / files[key]["file"]).write_bytes(files[key]["data"])
    print(f"probe       xAI's Files route: {len(requests)} request(s), {len(needed)} file(s); seed {seed}")
    for key in needed:
        f = files[key]
        print(f"file        {f['file']}  sha256 {f['sha256'][:16]}…  {f['bytes']:,} bytes"
              + (f"  ({f['source']})" if f.get("source") else ""))
    print(f"folder      {folder}")
    if a.dry_run:
        record["dry_run"] = "nothing was sent"
        save()
        print("\nDry run: nothing was sent. The PDFs are in the folder, and probe.json has the text of each request.")
        return

    base = os.environ.get(p["base_env"], p["base"]).rstrip("/")
    url = p["url"](base, a.model, stream)
    record["endpoint"] = url
    print(f"provider    xai  {url}")
    print(f"model       {a.model}  effort {record['settings']['effort']}  max_tokens {a.max_tokens}\n")

    worst, uploads, go, waiting = 0, {}, True, None
    record["uploads"] = uploads
    try:
        for name in needed:
            f = files[name]
            print(f"uploading {f['file']} to {base}/files ...", file=sys.stderr)
            try:
                stored = files_api["upload"](base, api_key, f["data"], f["file"], a.timeout)
            except rs.Failed as err:
                record["upload_failed"] = {"file": f["file"], "problem": str(err)}
                print(f"{f['file']} could not be uploaded, so no request was sent.\n{err}")
                worst, go = 2, False
                break
            uploads[name] = {"file": stored, "expires_after_seconds": files_api["ttl"], "deleted": "not yet"}
            print(f"upload      {f['file']} is file id {stored['id']}")
            save()
        print()
        for i, q in enumerate(requests if go else [], 1):
            tag = f"{i:02d}_{q['name']}"
            body = p["body"](a.model, q["prompt"], None, None, a.effort, "default", a.max_tokens, stream)
            if q["file"]:
                files_api["attach"](body, uploads[q["file"]]["file"]["id"])
            q["request_body"] = rs.outline(body)
            q["started_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
            print(f"[{i}/{len(requests)}] {q['name']} ...", file=sys.stderr)
            began, waiting = time.monotonic(), q
            try:
                reply_object, aside, attempts = rs.call_api(p, url, api_key, body, stream, a.timeout)
            except rs.Failed as err:
                waiting = None
                q["failed"] = str(err)
                save()
                print(f"[{i}/{len(requests)}] {q['name']} FAILED: {err}")
                worst = 2
                if err.stop:
                    if i < len(requests):
                        print("The requests after it were not sent: the same would follow.")
                    break
                continue
            rs.write(folder / f"{tag}.response.json", json.dumps(reply_object, indent=1, ensure_ascii=False) + "\n")
            kept = [f"{tag}.response.json"]
            if aside.get("events") is not None:
                rs.write(folder / f"{tag}.stream_events.jsonl",
                         "".join(json.dumps(ev, ensure_ascii=False) + "\n" for ev in aside["events"]))
                kept.append(f"{tag}.stream_events.jsonl")
            r = (files_api["result"] if q["file"] else p["result"])(reply_object, aside)
            q["response"] = got = answered(reply_object, aside, r, codes, attempts, kept)
            q["seconds"], waiting = round(time.monotonic() - began, 1), None
            if r["finish"] != "complete":
                worst = max(worst, 1)
            save()
            print(f"[{i}/{len(requests)}] {q['name']}: stop {r['stop_reason']}; tokens in {num(got['counts']['input'])}"
                  f" (cached {num(got['counts']['cached'])}), out {num(got['counts']['output'])}; "
                  f"tool calls {len(got['tool_calls'])}; code words {len(got['codes']['found'])}\n"
                  f"  reply: {one_line(r['text'], 110)}")
    except KeyboardInterrupt:
        record["interrupted"] = "Interrupted by the operator. A request that was waiting may be billed."
        if waiting is not None:
            waiting["failed"] = "Interrupted by the operator while waiting for the API. The request may be billed."
        print("\nInterrupted.")
        worst = 2
    finally:                                    # whatever happened: delete the uploads, write the record
        for up in uploads.values():
            fid = up["file"]["id"]
            print(f"deleting the upload {fid} ...", file=sys.stderr)
            left = files_api["delete"](base, api_key, fid, a.timeout)
            up["deleted"] = left is None
            if left is None:
                print(f"upload      {fid} deleted from xAI's file store")
            else:
                up["delete_problem"] = left
                worst = max(worst, 1)
                print(f"upload      NOT DELETED: {left}\n  It is file {fid} in the team's xAI file store. "
                      f"{files_api['lost']} To delete it:\n  curl -X DELETE {base}/files/{fid} "
                      f"-H \"Authorization: Bearer ${p['key_env']}\"")
        record["finished_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        save()
        rs.write(folder / "findings.md", findings(record))
        print(f"\nfindings    {folder / 'findings.md'}")
    sys.exit(worst)


if __name__ == "__main__":
    main()
