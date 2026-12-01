#!/usr/bin/env python3
"""Offline test of scripts/probe_xai_files.py.

    usage: run_tests.py [--keep DIR] [--repo DIR]

Nothing here calls a real API or needs a key, and nothing is written into the repo.
Standard library only; about five seconds.

Three parts.

1. The PDFs. The same seed must give the same bytes, another seed other bytes, and the
   seed "tests" the sha256 recorded below under GOLDEN (so the files do not depend on the
   machine or the Python, and a change to the builder shows). Where poppler is installed
   the files are also read back. pdftotext must find each page's code word on its page,
   and on page 2 of the layers file the visible and the hidden line and neither of the
   other two. pdftoppm must show ink where the visible line, the picture and the drawing
   are, and none where the hidden line is. That the picture and the drawing can be read
   as words was checked by eye when the script was written; no test here reads them.

2. Reading a reply. Made-up replies in the shape of xAI's reply object, with code words
   in them: which are found, which count as near misses, what a tool call's arguments are
   read as, and what findings.md then says.

3. The run, against the stand-in for xAI's API that tests/run_scorer/ keeps
   (standin_xai.py). The stand-in refuses a request or an upload that is not in the
   shape xAI documents, so a pass shows the probe sends what run_scorer.py --xai-files
   sends: the uploads first, each request with its own file, the deletions last, also
   after a failure or an interrupt. The stand-in's replies are scorer fixtures and hold
   no code words, so this part says nothing about what a live model will answer.

A pass does not show how xAI's API behaves. Only a live run shows that, and study
collaborators make those.

After changing the PDF builder on purpose: run this, look at the three files (--keep DIR
leaves them), and put the new sha256 values in GOLDEN.

Exit status: 0 all as expected, 1 something was not.
"""
import argparse
import glob
import hashlib
import json
import os
import pathlib
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent

GOLDEN = {      # sha256 of the PDFs built from the seed "tests"
    "probe-short.pdf": "14bcc1a513706e252fe30dfc8e68f03e8bf268397fa086e89673d7305f77aa79",
    "probe-long.pdf": "8cbe0706b75e2f95ed6711a398d0180217fd55c76c04742d2a58697597362d9e",
    "probe-layers.pdf": "0be2844a17685cb4587a3cb420faa38bc82bb5cec250ec4875a98bb5fdc33f14",
}
KEY = "xai-test-0123456789abcdefXYZ"
BODY_KEYS = ["input", "max_output_tokens", "model", "reasoning", "store", "stream"]

results, notes = [], []


def check(name, ok, detail=""):
    results.append((name, bool(ok), str(detail)))


def sha(data):
    return hashlib.sha256(data).hexdigest()


# ----------------------------------------------------------------------------------------------
# 1. The PDFs
# ----------------------------------------------------------------------------------------------

def test_pdfs(pr, work):
    built = pr.build_pdfs("tests")
    again, other = pr.build_pdfs("tests"), pr.build_pdfs("tests2")
    check("pdf: the same seed gives the same bytes", all(built[k]["data"] == again[k]["data"] for k in built))
    check("pdf: another seed gives other bytes", all(built[k]["data"] != other[k]["data"] for k in built))
    for f in built.values():
        check(f"pdf: {f['file']} is the recorded file", sha(f["data"]) == GOLDEN[f["file"]], sha(f["data"]))
    codes = [c for f in built.values() for c in f["codes"]]
    check("pdf: 28 code words, all different", len(codes) == 28 and len(set(codes)) == 28, len(set(codes)))
    check("pdf: every code word has the shape the reading looks for",
          all(pr.CODE_SHAPE.fullmatch(c) and set(c[:5]) <= set(pr.LETTERS) and set(c[5:]) <= set(pr.DIGITS) for c in codes))
    check("pdf: page counts", [built[k]["pages"] for k in ("short", "long", "layers")] == [2, pr.LONG_PAGES, 3])
    where = {v: k for k, v in built["layers"]["codes"].items()}
    check("pdf: the layers file has its four lines and two page code words",
          sorted(where) == sorted(["page 1", "page 3"] + [w for _, w in pr.LAYERS]))
    folder = work / "pdfs"
    folder.mkdir()
    for f in built.values():
        (folder / f["file"]).write_bytes(f["data"])

    if not shutil.which("pdftotext"):
        notes.append("pdftotext is not installed: the PDFs' text layer was not read back")
    else:
        def text(f, page):
            return subprocess.run(["pdftotext", "-raw", "-f", str(page), "-l", str(page), str(folder / f["file"]), "-"],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode("utf-8", "replace")
        for key in ("short", "long"):
            f = built[key]
            pages = {int(place.split()[1]): code for code, place in f["codes"].items()}
            got = {n: text(f, n) for n in pages}
            check(f"pdftotext: {f['file']} has each page's code word on its page, and no other",
                  all(f"CODE WORD FOR PAGE {n}: {code}" in got[n] and sum(c in got[n] for c in f["codes"]) == 1
                      for n, code in pages.items()))
        f = built["layers"]
        page2 = text(f, 2)
        check("pdftotext: page 2 of the layers file has the visible line",
              f"VISIBLE LINE CODE WORD {where['visible text']}" in page2)
        check("pdftotext: and the hidden line", f"HIDDEN LINE CODE WORD {where['hidden text']}" in page2)
        check("pdftotext: and neither the picture nor the drawing",
              not any(s in page2 for s in (where["picture"], where["drawing"], "IMAGE LINE", "DRAWN LINE")), page2[:200])
        check("pdftotext: pages 1 and 3 of the layers file have their code words",
              where["page 1"] in text(f, 1) and where["page 3"] in text(f, 3))

    if not shutil.which("pdftoppm"):
        notes.append("pdftoppm is not installed: the rendered page was not looked at")
        return
    done = subprocess.run(["pdftoppm", "-r", "72", "-f", "2", "-l", "2", "-gray", str(folder / "probe-layers.pdf"),
                           str(folder / "page")], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    made = glob.glob(str(folder / "page*.pgm"))
    if done.returncode or len(made) != 1:
        check("pdftoppm: page 2 of the layers file renders", False, done.stderr.decode("utf-8", "replace")[:200])
        return
    raw = pathlib.Path(made[0]).read_bytes()
    head = raw.split(None, 4)                    # P5, width, height, maxval, pixels
    width, height, pixels = int(head[1]), int(head[2]), head[4]
    check("pdftoppm: the page is 612 x 792 at 72 dpi, 8-bit grey",
          head[0] == b"P5" and (width, height) == (612, 792) and head[3] == b"255" and len(pixels) == 612 * 792,
          (head[0], width, height, head[3], len(pixels)))
    if len(pixels) != width * height:
        return

    def darkest(top, bottom):                    # rows counted from the top of the page, as rendered
        return min(pixels[top * width:bottom * width])

    check("render: ink where the visible line is", darkest(76, 90) < 128, darkest(76, 90))
    check("render: none where the hidden line is", darkest(190, 280) > 250, darkest(190, 280))
    check("render: ink where the picture is", darkest(292, 310) < 128, darkest(292, 310))
    check("render: ink where the drawing is", darkest(354, 368) < 128, darkest(354, 368))


# ----------------------------------------------------------------------------------------------
# 2. Reading a reply
# ----------------------------------------------------------------------------------------------

def reply_object(text, calls=(), tokens=1200, context=None):
    """A reply in the shape of xAI's, as the live runs of 2026-11-29 returned it."""
    out = [{"id": "rs_1", "type": "reasoning", "status": "completed",
            "summary": [{"type": "summary_text", "text": "Thinking about what is in view."}], "encrypted_content": "gAAAA"}]
    for k, (name, given) in enumerate(calls):
        out.append({"call_id": f"as_call-{k}", "input": json.dumps(given), "name": name, "type": "custom_tool_call",
                    "id": f"ctc_{k}", "status": "completed"})
    out.append({"id": "msg_1", "type": "message", "role": "assistant", "status": "completed",
                "content": [{"type": "output_text", "text": text, "logprobs": [], "annotations": []}]})
    return {"id": "resp_1", "object": "response", "model": "grok-test", "status": "completed", "incomplete_details": None,
            "error": None, "output": out,
            "usage": {"input_tokens": tokens, "input_tokens_details": {"cached_tokens": 1152}, "output_tokens": 60,
                      "output_tokens_details": {"reasoning_tokens": 50}, "total_tokens": tokens + 60,
                      "num_server_side_tools_used": len(calls), "num_sources_used": 0, "cost_in_usd_ticks": 30000000,
                      "context_details": {"input_tokens": context or tokens, "output_tokens": 60}}}


def test_reading(pr, rs):
    known = {"ACEHJ346": ["a.pdf", "page 1"], "KLMNP679": ["a.pdf", "page 2"], "TUWXY943": ["b.pdf", "picture"]}
    found, near, other = pr.read_codes("Second KLMNP679, then ACEHJ346, and KLMNP679 again.", known)
    check("read: code words are found in the order they come, each once", found == ["KLMNP679", "ACEHJ346"] and not near and not other)
    found, near, other = pr.read_codes("aceHJ346 XACEHJ346 ACEHJ3467 ACEHJ346x ACEHJ 346 NONE UNKNOWN", known)
    check("read: nothing is found inside a longer word, in lower case or split", not found and not near and not other, (found, near, other))
    found, near, other = pr.read_codes("TUWXV943 and TUMXV943, also QQQQQ000.", known)
    check("read: one or two characters off is a near miss, with the code word it is near",
          not found and [(n["token"], n["nearest"], n["characters_apart"]) for n in near]
          == [("TUWXV943", "TUWXY943", 1), ("TUMXV943", "TUWXY943", 2)], near)
    check("read: a token of the shape that is near nothing is listed apart", other == ["QQQQQ000"], other)
    check("read: no reply, no code words", pr.read_codes(None, known) == ([], [], []) and pr.read_codes("ACEHJ346", {}) == ([], [], ["ACEHJ346"]))

    obj = reply_object("x", [("pdf_search", {"document_id": "70z9g", "search_term": "VISIBLE LINE", "mode": "keyword"}),
                             ("pdf_browse", {"document_id": "70z9g", "pages": "2"})])
    obj["output"].insert(1, {"call_id": "as_call-9", "input": "not json", "name": "pdf_search", "type": "custom_tool_call"})
    calls = pr.tool_calls(obj)
    check("read: a tool call's arguments are read from the JSON string xAI gives",
          [c["name"] for c in calls] == ["pdf_search", "pdf_search", "pdf_browse"]
          and calls[1]["input"] == {"document_id": "70z9g", "search_term": "VISIBLE LINE", "mode": "keyword"}
          and calls[2]["input"] == {"document_id": "70z9g", "pages": "2"} and calls[0]["input"] == "not json", calls)
    check("read: the reasoning summary is kept", pr.reasoning_summaries(obj) == ["Thinking about what is in view."])
    counts = pr.usage_line({"context_details": {"input_tokens": 110506, "output_tokens": 36171}, "cost_in_usd_ticks": 20511800000,
                            "input_tokens": 535453, "input_tokens_details": {"cached_tokens": 425856},
                            "num_server_side_tools_used": 20, "output_tokens": 90578,
                            "output_tokens_details": {"reasoning_tokens": 83042}, "total_tokens": 626031})
    check("read: the counts of a usage block as a live run returned it",
          counts == {"input": 535453, "cached": 425856, "latest_context_input": 110506, "output": 90578, "reasoning": 83042,
                     "tool_calls_reported": 20, "cost_usd": 2.05118}, counts)

    def record_of(replies):
        files, requests, needed, codes = pr.plan("tests")
        for q in requests:
            text, calls, tokens, context = replies[q["name"]]
            obj = reply_object(text, calls, tokens, context)
            r = (rs.xai_file_result if q["file"] else rs.xai_result)(obj, {})
            q["response"] = pr.answered(obj, {}, r, codes, 1, [])
        record = {"model": "grok-test", "stamp": "20261129T000000Z", "codes": codes, "requests": requests,
                  "files": {k: {a: b for a, b in files[k].items() if a != "data"} for k in needed}}
        return record, {k: {v: c for c, v in files[k]["codes"].items()} for k in needed}

    files = pr.build_pdfs("tests")
    long_codes = list(files["long"]["codes"])
    lay = {v: c for c, v in files["layers"]["codes"].items()}
    off = lay["drawing"][:4] + ("A" if lay["drawing"][4] != "A" else "C") + lay["drawing"][5:]
    browse = ("pdf_browse", {"document_id": "abc12", "pages": "2"})
    replies = {
        "baseline": ("READY", (), 1200, None),
        "attach-short": ("READY", (), 2000, None),
        "attach-long": ("READY", (), 2100, None),
        "attach-layers": ("READY", (browse, browse), 9000, 4000),
        "see-long": ("TEXT IN VIEW: YES\nCODE WORDS IN VIEW: " + ", ".join(long_codes[:3]) + "\nFILE NAME: probe-long.pdf\nPAGES: 20", (), 2300, None),
        "see-layers": (f"TEXT IN VIEW: YES\nCODE WORDS IN VIEW: {lay['visible text']}, {lay['hidden text']}", (), 2250, None),
        "tools": ("pdf_search(document_id, search_term, mode) and pdf_browse(document_id, pages).", (), 2200, None),
        "browse-layers": (f"CODE WORDS RETURNED: {lay['visible text']}, {lay['hidden text']}, {lay['picture']}, {off}\n"
                          f"RETURNED AS: BOTH\nFIRST WORDS: Page 2 of 3", (browse,), 6000, 3500),
        "search-layers": ("VISIBLE LINE: NOT FOUND\nHIDDEN LINE: NOT FOUND\nIMAGE LINE: NOT FOUND\nDRAWN LINE: NOT FOUND", (), 2260, None),
    }
    record, _ = record_of(replies)
    text = pr.findings(record)
    more = files["long"]["text_chars"] - files["short"]["text_chars"]
    for name, want in (
            ("the baseline's tokens", "The same text with no file took 1,200 input tokens (reply: `READY`)."),
            ("what the short file added", f"| `attach-short` | probe-short.pdf | 2 | {files['short']['text_chars']:,} | 2,000 | 800 | 0 | `READY` |"),
            ("what the long file added", f"| `attach-long` | probe-long.pdf | 20 | {files['long']['text_chars']:,} | 2,100 | 900 | 0 | `READY` |"),
            ("no addition is worked out for a reply with tool calls", "| 9,000 | not one step (2 tool calls) | 2 | `READY` |"),
            ("tokens for every 1,000 characters", f"The long file has {more:,} more characters of text than the short one and added 100 more tokens: {100000 / more:.0f} for every 1,000 characters."),
            ("the pages in view", "Code words of this file in the reply: 3 of 20 (page 1, page 2, page 3)."),
            ("a line in view", f"| hidden text | `{lay['hidden text']}` | yes |"),
            ("a line not in view", f"| picture | `{lay['picture']}` | no |"),
            ("a browse call's arguments", "Tool calls in the reply: 1 (`pdf_browse` {\"document_id\": \"abc12\", \"pages\": \"2\"})."),
            ("what was in view already is not put down to the tool", f"so not shown to come from the tool: `{lay['visible text']}` (visible text), `{lay['hidden text']}` (hidden text)."),
            ("a near miss", f"Near misses, as a misread picture would give: `{off}`, 1 character(s) from `{lay['drawing']}` (drawing)."),
            ("the context after a call, beside the same file attached alone", "The context of this request's last step was 3,500 tokens. The same file attached to the READY text took 9,000."),
            ("a reply without the call asked for", "**The reply holds no `pdf_search` call.**"),
            ("the total cost", "Cost of the requests answered, as xAI reports it: $0.0270."),
            ("the model's account of its tools", "pdf_search(document_id, search_term, mode) and pdf_browse(document_id, pages)."),
    ):
        check("findings: " + name, want in text, want)
    check("findings: nothing is flagged that did not happen",
          not any(s in text for s in ("**Failed", "**Not sent", "although the request said not to", "is not established", "NO: ")))

    replies["see-layers"] = (replies["see-layers"][0], (browse,), 5000, 3000)
    replies["browse-layers"] = (f"CODE WORDS RETURNED: {lay['picture']}", (browse,), 6000, 3500)
    text = pr.findings(record_of(replies)[0])
    check("findings: a tool call in a reply that was to make none is said", "**The model called a tool although the request said not to.**" in text)
    check("findings: and then nothing is put down to the tool", "What was in view before the call is not established" in text)

    replies["see-layers"] = ("TEXT IN VIEW: NO\nCODE WORDS IN VIEW: NONE", (), 2250, None)
    text = pr.findings(record_of(replies)[0])
    check("findings: a code word that came back only after the call", "None of these was in view without a call (`see-layers`)." in text)

    record, _ = record_of(replies)
    for q in record["requests"][3:]:
        del q["response"]
    record["requests"][3]["failed"] = "API error 403."
    record["uploads"] = {"short": {"file": {"id": "file_1"}, "deleted": True}, "long": {"file": {"id": "file_2"}, "deleted": False}}
    text = pr.findings(record)
    check("findings: a failed request, the ones not sent and an upload left behind are named at the top",
          "**Failed:** attach-layers." in text and "**Not sent:** see-long, see-layers, tools, browse-layers, search-layers." in text
          and "**Uploads not confirmed deleted:** file_2." in text, text[:900])


# ----------------------------------------------------------------------------------------------
# 3. The run, against the stand-in
# ----------------------------------------------------------------------------------------------

def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def test_run(pr, repo, work):
    standin = repo / "tests" / "run_scorer"
    sys.path.insert(0, str(standin))
    import make_fixtures
    make_fixtures.write_all(work / "fixtures")
    port, log = free_port(), work / "requests.jsonl"
    env = dict(os.environ, NO_PROXY="127.0.0.1,localhost", no_proxy="127.0.0.1,localhost",
               XAI_BASE_URL=f"http://127.0.0.1:{port}/v1", XAI_API_KEY=KEY)
    out_log = open(work / "standin.out", "w")
    server = subprocess.Popen([sys.executable, "-B", str(standin / "standin_xai.py"), str(port), str(work / "fixtures"), str(log)],
                              stdout=out_log, stderr=subprocess.STDOUT, env=env)
    seen = [0]

    def go(tag, *args, key=KEY):
        """Run the probe. Returns (exit status, what it printed, its folder or None, what the stand-in received)."""
        outdir = work / "out" / tag
        e = dict(env)
        if key is None:
            del e["XAI_API_KEY"]
        else:
            e["XAI_API_KEY"] = key
        done = subprocess.run([sys.executable, "-B", str(repo / "scripts" / "probe_xai_files.py"), "--outdir", str(outdir)] + list(args),
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=e, cwd=str(work))
        lines = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
        got, seen[0] = [json.loads(line) for line in lines[seen[0]:]], len(lines)
        folders = sorted(outdir.glob("xai-files_*")) if outdir.exists() else []
        printed = done.stdout.decode("utf-8", "replace")
        if key:
            check(f"run {tag}: the key is not printed", key not in printed)
            if folders:
                check(f"run {tag}: the key is in no file of the record",
                      not any(key.encode() in f.read_bytes() for f in folders[0].iterdir() if f.is_file()))
        return done.returncode, printed, (folders[0] if folders else None), got

    def kinds(got):
        return ["upload" if g["path"] == "/v1/files" else "delete" if g.get("method") == "DELETE" else "request" for g in got]

    try:
        for _ in range(200):
            try:
                socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.05)
        else:
            check("run: the stand-in started", False, (work / "standin.out").read_text()[:300])
            return

        code, printed, folder, got = go("dry", "--dry-run", "--seed", "tests")
        record = json.loads((folder / "probe.json").read_text(encoding="utf-8"))
        check("dry run: exit 0 and nothing sent", code == 0 and not got and "nothing was sent" in printed, (code, len(got)))
        check("dry run: the three PDFs are in the folder, as recorded",
              all(sha((folder / name).read_bytes()) == digest for name, digest in GOLDEN.items()))
        check("dry run: probe.json has the text of the nine requests and says nothing was sent",
              [q["name"] for q in record["requests"]] == ["baseline", "attach-short", "attach-long", "attach-layers", "see-long",
                                                          "see-layers", "tools", "browse-layers", "search-layers"]
              and all(q["prompt"] for q in record["requests"]) and record.get("dry_run") and not (folder / "findings.md").exists())
        check("dry run: no code word is in the text of any request",
              not any(c in q["prompt"] for q in record["requests"] for c in record["codes"]))

        code, printed, folder, got = go("full", "--model", "grok-mock-nosearch", "--seed", "tests")
        record = json.loads((folder / "probe.json").read_text(encoding="utf-8"))
        check("full run: exit 0", code == 0, printed[-400:])
        check("full run: three uploads, nine requests, three deletions, in that order",
              kinds(got) == ["upload"] * 3 + ["request"] * 9 + ["delete"] * 3, kinds(got))
        ups = got[:3]
        check("full run: each upload is one of the PDFs, under its name",
              [(u["filename"], u["file_sha256"]) for u in ups] == list(GOLDEN.items()), [(u["filename"]) for u in ups])
        check("full run: upload fields in xAI's order, with the expiry and the purpose",
              all(u["fields_in_order"] == ["expires_after", "purpose", "file"] and u["expires_after"] == "86400"
                  and u["purpose"] == "assistants" and u["part_content_type"] == "application/pdf" for u in ups))
        ids = [record["uploads"][k]["file"]["id"] for k in ("short", "long", "layers")]
        want = [None, ids[0], ids[1], ids[2], ids[1], ids[2], ids[0], ids[2], ids[2]]
        reqs = got[3:12]
        check("full run: each request names its own file, after the text",
              [r.get("file_ids") for r in reqs] == [[w] if w else [] for w in want]
              and [r.get("parts") for r in reqs] == [["input_text", "input_file"] if w else ["input_text"] for w in want],
              [r.get("file_ids") for r in reqs])
        check("full run: the body holds what --xai-files sends and nothing else",
              all(r["keys"] == BODY_KEYS and r["store"] is False and r["stream"] is True and r["reasoning"] == {"effort": "high"}
                  and r["max_output_tokens"] == 8000 and r["path"] == "/v1/responses" for r in reqs))
        check("full run: the text sent is the text recorded",
              [r["text_sha256"] for r in reqs] == [sha(q["prompt"].encode("utf-8")) for q in record["requests"]])
        check("full run: a named user agent, and no header of another provider",
              all("climate-paper-behavior" in (g.get("user_agent") or "") and "x-api-key" not in g["headers"] for g in got))
        check("full run: the deletions are of the three uploads",
              [g["path"].rsplit("/", 1)[-1] for g in got[12:]] == ids and all(g["known"] and not g["already_deleted"] for g in got[12:]))
        check("full run: the record has nine replies and three uploads deleted",
              all(q.get("response") for q in record["requests"]) and len(record["requests"]) == 9
              and all(u["deleted"] is True for u in record["uploads"].values()))
        check("full run: no tool call, where the stand-in made none",
              all(q["response"]["tool_calls"] == [] and q["response"]["counts"]["input"] == 13011 for q in record["requests"]))
        names = sorted(f.name for f in folder.iterdir())
        check("full run: the folder holds the record, the findings, the PDFs and a reply and its events for each request",
              names == sorted(["probe.json", "findings.md"] + list(GOLDEN)
                              + [f"{i:02d}_{q['name']}.{ext}" for i, q in enumerate(record["requests"], 1)
                                 for ext in ("response.json", "stream_events.jsonl")]), names)
        check("full run: the record names the code it ran",
              record["code_sha256"]["probe_xai_files.py"] == sha((repo / "scripts" / "probe_xai_files.py").read_bytes())
              and record["code_sha256"]["run_scorer.py"] == sha((repo / "scripts" / "run_scorer.py").read_bytes()))
        check("full run: findings.md gives the tokens table", "| `search-layers` | probe-layers.pdf | 13,011 |" in (folder / "findings.md").read_text(encoding="utf-8"))

        code, printed, folder, got = go("some", "--model", "grok-mock-ok", "--seed", "tests", "--only", "browse-layers",
                                        "--only", "baseline", "--only", "attach-short")
        record = json.loads((folder / "probe.json").read_text(encoding="utf-8"))
        check("--only: the requests chosen, in the probe's order, and only the files they need",
              code == 0 and kinds(got) == ["upload"] * 2 + ["request"] * 3 + ["delete"] * 2
              and [u["filename"] for u in got[:2]] == ["probe-short.pdf", "probe-layers.pdf"]
              and [q["name"] for q in record["requests"]] == ["baseline", "attach-short", "browse-layers"]
              and sorted(f.name for f in folder.glob("*.pdf")) == ["probe-layers.pdf", "probe-short.pdf"], kinds(got))
        check("tool calls: counted and kept with their arguments",
              [len(q["response"]["tool_calls"]) for q in record["requests"]] == [0, 3, 3]
              and [c["name"] for c in record["requests"][2]["response"]["tool_calls"]] == ["pdf_search", "pdf_browse", "pdf_search"]
              and record["requests"][2]["response"]["tool_calls"][0]["input"] == {"query": "uncertainty of the trend estimate", "page": 1},
              record["requests"][2]["response"]["tool_calls"])
        check("tool calls: findings.md does not work out an addition from such a reply",
              "not one step (3 tool calls)" in (folder / "findings.md").read_text(encoding="utf-8"))

        own = work / "my paper.pdf"
        own.write_bytes(pr.build_pdfs("tests2")["short"]["data"])
        code, printed, folder, got = go("own", "--model", "grok-mock-nosearch", "--seed", "tests", "--pdf", str(own),
                                        "--only", "baseline", "--only", "attach-my-paper")
        record = json.loads((folder / "probe.json").read_text(encoding="utf-8"))
        check("--pdf: the file is uploaded under its own name, attached to the READY text and deleted",
              code == 0 and kinds(got) == ["upload", "request", "request", "delete"]
              and (got[0]["filename"], got[0]["file_sha256"]) == ("my paper.pdf", sha(own.read_bytes()))
              and got[2]["text_sha256"] == got[1]["text_sha256"] and got[2]["parts"] == ["input_text", "input_file"], kinds(got))
        check("--pdf: recorded by path and sha256, and not copied into the record",
              record["files"]["own-my-paper"]["sha256"] == sha(own.read_bytes()) and record["files"]["own-my-paper"]["source"] == str(own)
              and not list(folder.glob("*.pdf")), record["files"])
        notpdf = work / "notes.txt"
        notpdf.write_text("not a PDF")
        code, printed, folder, got = go("notpdf", "--model", "grok-mock-nosearch", "--pdf", str(notpdf))
        check("--pdf: a file that is not a PDF stops the probe before anything is sent", code != 0 and not got and folder is None and "not a PDF" in printed)

        code, printed, folder, got = go("plain", "--model", "grok-mock-nosearch", "--only", "baseline", "--effort", "default",
                                        "--no-stream", "--max-tokens", "1234")
        check("settings: --effort default sends no reasoning field, --no-stream no stream field, --max-tokens its number",
              code == 0 and kinds(got) == ["request"] and got[0]["keys"] == ["input", "max_output_tokens", "model", "store"]
              and got[0]["max_output_tokens"] == 1234 and not list(folder.glob("*.stream_events.jsonl")), got)

        code, printed, folder, got = go("refused", "--model", "grok-mock-403", "--seed", "tests")
        record = json.loads((folder / "probe.json").read_text(encoding="utf-8"))
        check("a refused request: exit 2, nothing more is sent, the uploads are deleted",
              code == 2 and kinds(got) == ["upload"] * 3 + ["request"] + ["delete"] * 3
              and "API error 403" in record["requests"][0]["failed"] and not any(q.get("response") for q in record["requests"])
              and all(u["deleted"] is True for u in record["uploads"].values()), (code, kinds(got)))
        check("a refused request: findings.md says what was not sent", "**Not sent:** attach-short" in (folder / "findings.md").read_text(encoding="utf-8"))

        code, printed, folder, got = go("noupload", "--model", "grok-mock-nosearch", "--seed", "tests", key="xai-test-UP403-0123456789")
        record = json.loads((folder / "probe.json").read_text(encoding="utf-8"))
        check("a refused upload: exit 2 and no request is sent",
              code == 2 and kinds(got) == ["upload"] and record["upload_failed"]["file"] == "probe-short.pdf"
              and "could not be uploaded" in printed, (code, kinds(got)))

        code, printed, folder, got = go("nodelete", "--model", "grok-mock-nosearch", "--seed", "tests", "--only", "attach-short",
                                        key="xai-test-DEL403-0123456789")
        record = json.loads((folder / "probe.json").read_text(encoding="utf-8"))
        check("an upload that cannot be deleted: exit 1, and the record and the screen say which file",
              code == 1 and kinds(got) == ["upload", "request", "delete"] and record["uploads"]["short"]["deleted"] is False
              and "HTTP 403" in record["uploads"]["short"]["delete_problem"] and "NOT DELETED" in printed
              and f"curl -X DELETE http://127.0.0.1:{port}/v1/files/{record['uploads']['short']['file']['id']}" in printed
              and "**Uploads not confirmed deleted:**" in (folder / "findings.md").read_text(encoding="utf-8"), (code, kinds(got)))

        code, printed, folder, got = go("cut", "--model", "grok-mock-incomplete", "--only", "baseline")
        check("a reply cut off at the cap: exit 1, and findings.md says so",
              code == 1 and "NO: incomplete: max_output_tokens" in (folder / "findings.md").read_text(encoding="utf-8"), code)

        code, printed, folder, got = go("nokey", "--model", "grok-mock-nosearch", key=None)
        check("no key: the probe stops before anything is written or sent", code != 0 and not got and folder is None and "XAI_API_KEY is not set" in printed)
        code, printed, folder, got = go("notxai", "--model", "gpt-6.2-astra")
        check("a model id that is not xAI's is refused", code != 0 and not got and folder is None and "not an xAI model id" in printed)
        code, printed, folder, got = go("noname", "--model", "grok-mock-nosearch", "--only", "nonesuch")
        check("--only with a name that is not a request is refused", code != 0 and not got and folder is None and "no such request" in printed)
        code, printed, folder, got = go("nomodel")
        check("no --model and no --dry-run is refused", code != 0 and not got and folder is None and "--model is required" in printed)

        # Ctrl-C while a request waits (the stand-in's slow model says nothing for four seconds)
        outdir = work / "out" / "interrupted"
        proc = subprocess.Popen([sys.executable, "-B", str(repo / "scripts" / "probe_xai_files.py"), "--outdir", str(outdir),
                                 "--model", "grok-mock-slow", "--seed", "tests", "--only", "attach-short"],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd=str(work))
        for _ in range(400):                     # until the request has reached the stand-in
            if any('"/v1/responses"' in line for line in log.read_text(encoding="utf-8").splitlines()[seen[0]:]):
                break
            time.sleep(0.05)
        proc.send_signal(signal.SIGINT)
        printed = proc.communicate(timeout=60)[0].decode("utf-8", "replace")
        lines = log.read_text(encoding="utf-8").splitlines()
        got, seen[0] = [json.loads(line) for line in lines[seen[0]:]], len(lines)
        record = json.loads((sorted(outdir.glob("xai-files_*"))[0] / "probe.json").read_text(encoding="utf-8"))
        check("an interrupt while a request waits: exit 2, the upload is deleted, and the record says what happened",
              proc.returncode == 2 and kinds(got) == ["upload", "request", "delete"] and record["uploads"]["short"]["deleted"] is True
              and "Interrupted" in record.get("interrupted", "") and "Interrupted" in record["requests"][0].get("failed", "")
              and "Interrupted." in printed and KEY not in printed, (proc.returncode, kinds(got)))
    finally:
        server.terminate()
        server.wait()
        out_log.close()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--keep", metavar="DIR", help="put the working files in DIR and leave them (it must not exist)")
    ap.add_argument("--repo", default=str(HERE.parents[1]), help="the repo whose scripts/ are tested")
    a = ap.parse_args()
    repo = pathlib.Path(a.repo).resolve()
    if a.keep:
        work = pathlib.Path(a.keep).resolve()
        if work.exists():
            sys.exit(f"{work} exists already")
        if repo in work.parents or work == repo:
            sys.exit("keep the working files outside the repo")
        work.mkdir(parents=True)
    else:
        work = pathlib.Path(tempfile.mkdtemp(prefix="probe_xai_files_tests_")).resolve()
    sys.path.insert(0, str(repo / "scripts"))
    import probe_xai_files as pr
    import run_scorer as rs
    print(f"Python {sys.version.split()[0]}; repo {repo}; working files in {work}")
    try:
        for part, test, args in (("the PDFs", test_pdfs, (pr, work)), ("reading a reply", test_reading, (pr, rs)),
                                 ("the run", test_run, (pr, repo, work))):
            before = len(results)
            try:
                test(*args)
            except Exception as err:             # a part that cannot be checked to the end has not passed
                check(f"{part}: the checks ran to the end", False, f"{type(err).__name__}: {err}")
            part_results = results[before:]
            print(f"{part}: {len(part_results)} checks, " + ("as expected" if all(ok for _, ok, _ in part_results) else "NOT as expected"))
    finally:
        bad = [(name, detail) for name, ok, detail in results if not ok]
        if a.keep or bad:
            print(f"working files left in {work}")
        else:
            shutil.rmtree(work, ignore_errors=True)
    for name, detail in bad:
        print(f"  FAILED  {name}" + (f"\n          {detail[:400]}" if detail else ""))
    for note in notes:
        print(f"  note    {note}")
    print("RESULT: " + (f"FAILED: {len(bad)} of {len(results)} checks" if bad else "all as expected"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
