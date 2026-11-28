#!/usr/bin/env python3
"""Send one paper to a scorer model, keep the record, and audit the reply.

    usage: run_scorer.py --model MODEL TRANSCRIPT [--runs N] [--effort LEVEL] [--no-pdf]
           run_scorer.py --dry-run TRANSCRIPT          (no API call: write the prompt and stop)

The scorer receives one user message and nothing else:

  1. the PDF the transcript was extracted from, as a document (unless --no-pdf);
  2. one block of text: the task wrapper, with the instrument, the transcript and
     a paper label put in at its {{INSTRUMENT}}, {{TRANSCRIPT}} and {{PAPER_LABEL}}
     markers.

There is no system prompt, no tool, no earlier turn and no sampling parameter.
This script is the operator's tool; no part of it reaches the scorer.

TRANSCRIPT is a file written by extract_fulltext.py. Its header names the PDF it
was extracted from and gives that file's sha256. The PDF is looked for beside
the transcript and in the folder above it (or is given with --pdf), and the run
stops if its sha256 differs from the header's.

Each run gets a folder under --outdir (default: runs/ at the top of the repo):

    prompt.txt      the text block exactly as sent
    response.json   the API's message, as returned
    reply.txt       the text of the reply
    scores.json     the reply parsed as JSON (absent if it could not be parsed)
    audit.md        audit_scores.py's report: quotations and pages checked
                    against the transcript, O recomputed, Index C statistics
    run.json        the record: model, settings, sha256 of every part sent and of
                    this code, token usage, stop reason

Settings. Effort is sent on every call (default high), because the default
differs between models. The thinking field is not sent unless --thinking is
given: current models think adaptively by default and several reject any other
setting. Sampling parameters are never sent: current models reject them. If the
API refuses a request the script stops and records the API's message. It never
retries with different settings, so run.json always states what was sent.

The API key is read from ANTHROPIC_API_KEY and is neither printed nor saved.
Standard library only. Exit status: 0 clean, 1 an audit raised flags, 2 a run
failed or a reply could not be read.
"""
import argparse
import base64
import datetime
import hashlib
import http.client
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
sys.dont_write_bytecode = True                  # leave no __pycache__ in scripts/
sys.path.insert(0, str(HERE))
import audit_scores  # noqa: E402

API_VERSION = "2023-06-01"
TIMEOUT = 900                                   # seconds without any data from the API
RETRY_HTTP = (408, 429, 500, 502, 503, 504, 529)
RETRY_STREAM = ("overloaded_error", "api_error", "rate_limit_error", "timeout_error")
ATTEMPTS = 4
MARKERS = ("{{INSTRUMENT}}", "{{TRANSCRIPT}}", "{{PAPER_LABEL}}")


class Retryable(Exception):
    """Worth sending the same request again: overload, rate limit, dropped connection."""


class Failed(Exception):
    """The run cannot be completed. stop=True when a second try could not differ."""

    def __init__(self, text, stop=False):
        super().__init__(text)
        self.stop = stop


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def shown(path):
    """A path relative to the repo where possible, for the record."""
    p = pathlib.Path(path).resolve()
    try:
        return p.relative_to(REPO).as_posix()
    except ValueError:
        return str(p)


def transcript_source(text):
    """(PDF file name, sha256) from the header extract_fulltext.py writes."""
    head = text.split("=== END OF NOTE ===", 1)
    name = re.search(r"^Source: (.+?) \(\d+ pages\)$", head[0], re.M)
    digest = re.search(r"^sha256: ([0-9a-f]{64})$", head[0], re.M)
    if len(head) != 2 or not name or not digest:
        sys.exit("The transcript has no header naming its source PDF. Use a transcript written "
                 "by scripts/extract_fulltext.py (see sources/fulltext/README.md).")
    return name.group(1), digest.group(1)


def find_pdf(transcript_path, name, digest, given):
    places = [pathlib.Path(given)] if given else [transcript_path.parent / name,
                                                  transcript_path.parent.parent / name]
    for p in places:
        if p.is_file():
            data = p.read_bytes()
            if sha256(data) != digest:
                sys.exit(f"{p} is not the file the transcript was extracted from:\n"
                         f"  transcript header sha256 {digest}\n  this file         sha256 {sha256(data)}")
            return p, data
    sys.exit(f"PDF not found ({', '.join(str(p) for p in places)}). "
             f"Give it with --pdf, or use --no-pdf for a text-only run.")


def build_prompt(wrapper, instrument, transcript, label):
    for m in MARKERS[:2]:
        if wrapper.count(m) != 1:
            sys.exit(f"The wrapper must contain {m} exactly once (found {wrapper.count(m)}).")
    if MARKERS[2] not in wrapper:
        sys.exit(f"The wrapper must contain {MARKERS[2]}.")
    for tag, body in (("</instrument>", instrument), ("</transcript>", transcript)):
        if tag in body:
            sys.exit(f"The text to insert contains \"{tag}\", which would end its block early.")
    parts = {"{{INSTRUMENT}}": instrument.strip("\n"), "{{TRANSCRIPT}}": transcript.strip("\n"),
             "{{PAPER_LABEL}}": label}
    # one pass over the wrapper only, so nothing inside the inserted texts is replaced
    return re.sub("|".join(map(re.escape, MARKERS)), lambda m: parts[m.group(0)], wrapper)


def build_body(model, prompt, pdf, effort, thinking, max_tokens, stream):
    content = []
    if pdf is not None:
        content.append({"type": "document",
                        "source": {"type": "base64", "media_type": "application/pdf",
                                   "data": base64.b64encode(pdf).decode("ascii")}})
    content.append({"type": "text", "text": prompt})
    body = {"model": model, "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": content}]}
    if effort != "default":
        body["output_config"] = {"effort": effort}
    if thinking != "default":
        body["thinking"] = {"type": thinking}
    if stream:
        body["stream"] = True
    return body


def read_stream(resp):
    """Assemble the message from a server-sent-event stream."""
    state = {"message": None, "blocks": {}, "done": False}

    def handle(lines):
        try:
            ev = json.loads("\n".join(lines))
        except ValueError:
            return                              # not an event this script knows; ignore it
        kind = ev.get("type")
        if kind == "message_start":
            state["message"] = ev["message"]
        elif kind == "content_block_start":
            state["blocks"][ev["index"]] = dict(ev["content_block"])
        elif kind == "content_block_delta":
            block, delta = state["blocks"][ev["index"]], ev["delta"]
            for key in ("text", "thinking", "signature", "partial_json"):
                if key in delta:
                    block[key] = block.get(key, "") + delta[key]
        elif kind == "message_delta":
            state["message"].update(ev.get("delta", {}))
            state["message"].setdefault("usage", {}).update(ev.get("usage", {}))   # cumulative counts
        elif kind == "message_stop":
            state["done"] = True
        elif kind == "error":
            err = ev.get("error", {})
            text = f"{err.get('type')}: {err.get('message')}"
            if err.get("type") in RETRY_STREAM:
                raise Retryable(text)
            raise Failed(f"API error in the stream. Nothing was retried or changed.\n{text}", stop=True)

    data = []
    for raw in resp:
        line = raw.decode("utf-8").rstrip("\r\n")
        if line.startswith("data:"):
            data.append(line[5:].lstrip())
        elif not line and data:                 # a blank line ends an event
            handle(data)
            data = []
    if data:
        handle(data)
    message = state["message"]
    if message is None or not state["done"]:
        raise Retryable("the stream ended before the message was complete")
    message["content"] = [state["blocks"][i] for i in sorted(state["blocks"])]
    return message


def call_api(url, key, body, stream):
    """Return (message, attempts). Retries only what is worth retrying, unchanged."""
    payload = json.dumps(body).encode("utf-8")
    for attempt in range(1, ATTEMPTS + 1):
        req = urllib.request.Request(url, data=payload, method="POST", headers={
            "content-type": "application/json", "x-api-key": key, "anthropic-version": API_VERSION})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                return (read_stream(resp) if stream else json.load(resp)), attempt
        except urllib.error.HTTPError as err:
            detail = err.read().decode("utf-8", "replace")[:800]
            if err.code not in RETRY_HTTP:
                raise Failed(f"API error {err.code}. Nothing was retried or changed.\n{detail}", stop=True)
            why = f"HTTP {err.code}"
        except Retryable as err:
            why = str(err)
        except (OSError, http.client.HTTPException) as err:      # timeouts, resets, cut-off streams
            why = f"connection problem ({err.__class__.__name__}: {err})"
        if attempt == ATTEMPTS:
            raise Failed(f"gave up after {ATTEMPTS} attempts; last problem: {why}")
        wait = 15 * attempt
        print(f"  {why}; trying again in {wait}s", file=sys.stderr)
        time.sleep(wait)


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 epilog="See the top of this file for what is sent and what is kept.")
    ap.add_argument("transcript", help="transcript written by extract_fulltext.py")
    ap.add_argument("--model", help="API model id, e.g. claude-fable-5-2 (no default)")
    ap.add_argument("--pdf", help="the PDF the transcript was extracted from (default: found from its header)")
    ap.add_argument("--no-pdf", action="store_true", help="text-only run: send no PDF")
    ap.add_argument("--instrument", default=str(REPO / "sources/paper-behavior-codebook_v0.2_operational-strip.md"))
    ap.add_argument("--wrapper", default=str(REPO / "sources/scorer-task-wrapper_v1.txt"))
    ap.add_argument("--label", help="paper label shown to the scorer (default: from the transcript's file name)")
    ap.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max", "default"],
                    help="output_config.effort; 'default' sends no effort field (default: high)")
    ap.add_argument("--thinking", default="default", choices=["default", "adaptive", "disabled"],
                    help="thinking.type; 'default' sends no thinking field (default)")
    ap.add_argument("--max-tokens", type=int, default=64000,
                    help="cap on thinking plus reply (default: 64000)")
    ap.add_argument("--runs", type=int, default=1, help="independent runs of the same prompt (default: 1)")
    ap.add_argument("--outdir", default=str(REPO / "runs"))
    ap.add_argument("--no-stream", action="store_true", help="ask for the reply in one piece")
    ap.add_argument("--dry-run", action="store_true", help="write the prompt, call nothing")
    a = ap.parse_args()

    tpath = pathlib.Path(a.transcript)
    parts, texts = {}, {}
    for name, path in (("instrument", a.instrument), ("wrapper", a.wrapper), ("transcript", tpath)):
        data = pathlib.Path(path).read_bytes()
        texts[name] = data.decode("utf-8")
        parts[name] = {"file": shown(path), "sha256": sha256(data), "bytes": len(data)}
    pdf_name, pdf_sha = transcript_source(texts["transcript"])
    pdf = None
    if a.no_pdf:
        parts["pdf"] = None
    else:
        pdf_path, pdf = find_pdf(tpath, pdf_name, pdf_sha, a.pdf)
        parts["pdf"] = {"file": shown(pdf_path), "sha256": pdf_sha, "bytes": len(pdf)}
    label = a.label or tpath.name.split("_")[0].split(".")[0].upper()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._-]*", label):
        sys.exit("--label: letters, digits, spaces, dots, hyphens and underscores only.")
    prompt = build_prompt(texts["wrapper"], texts["instrument"], texts["transcript"], label)
    outdir = pathlib.Path(a.outdir)
    slug = re.sub(r"[^A-Za-z0-9.-]+", "-", label)

    print(f"paper       {label}")
    for name in ("instrument", "wrapper", "transcript", "pdf"):
        p = parts[name]
        print(f"{name:<11} " + (f"{p['file']}  sha256 {p['sha256'][:16]}…  {p['bytes']:,} bytes"
                                if p else "not sent (--no-pdf)"))
    print(f"prompt      {len(prompt):,} characters, sha256 {sha256(prompt.encode('utf-8'))[:16]}…")

    if a.dry_run:
        outdir.mkdir(parents=True, exist_ok=True)
        target = outdir / f"{slug}_prompt.txt"
        write(target, prompt)
        print(f"\nDry run: nothing was sent. Prompt written to {target}")
        print("To run it by hand: start a chat that has no project, memory, search or earlier turns,\n"
              + ("attach the PDF above, " if pdf else "")
              + "paste the prompt as the only message, save the reply to a file, then\n"
              f"  python3 scripts/audit_scores.py REPLY_FILE {shown(tpath)}")
        return
    if not a.model:
        sys.exit("--model is required (or use --dry-run).")
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("ANTHROPIC_API_KEY is not set. Use --dry-run to see the prompt without calling the API.")
    base = os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com").rstrip("/")
    stream = not a.no_stream
    body = build_body(a.model, prompt, pdf, a.effort, a.thinking, a.max_tokens, stream)
    requested = {
        "model": a.model, "max_tokens": a.max_tokens, "stream": stream,
        "effort": a.effort if a.effort != "default" else "not sent (model default)",
        "thinking": a.thinking if a.thinking != "default" else "not sent (model default)",
        "sampling_parameters": "not sent", "system_prompt": None, "tools": None,
        "content_blocks": [b["type"] for b in body["messages"][0]["content"]],
        "api_version": API_VERSION, "endpoint": base + "/v1/messages",
    }
    code = {f: sha256((HERE / f).read_bytes()) for f in ("run_scorer.py", "audit_scores.py", "check_quotes.py")}
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    model_slug = re.sub(r"[^A-Za-z0-9.-]+", "-", a.model)
    print(f"model       {a.model}  effort {requested['effort']}  thinking {requested['thinking']}  "
          f"max_tokens {a.max_tokens}\n")

    worst = 0
    for i in range(1, a.runs + 1):
        folder = outdir / f"{slug}_{model_slug}_{stamp}_r{i}"
        folder.mkdir(parents=True, exist_ok=False)
        write(folder / "prompt.txt", prompt)
        record = {"written_by": "scripts/run_scorer.py", "paper_label": label, "run": i, "of": a.runs,
                  "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                  "requested": requested, "parts": parts,
                  "prompt_text_sha256": sha256(prompt.encode("utf-8")), "code_sha256": code}
        print(f"[run {i}/{a.runs}] calling {a.model} ...", file=sys.stderr)
        try:
            message, attempts = call_api(base + "/v1/messages", key, body, stream)
        except Failed as err:
            record["failed"] = str(err)
            write(folder / "run.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
            print(f"[run {i}/{a.runs}] FAILED: {err}\n  -> {folder}")
            worst = 2
            if err.stop:
                break
            continue
        write(folder / "response.json", json.dumps(message, indent=1, ensure_ascii=False) + "\n")
        reply = "\n".join(b.get("text", "") for b in message.get("content", []) if b.get("type") == "text")
        write(folder / "reply.txt", reply)
        usage = message.get("usage", {})
        record["finished_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        record["response"] = {
            "id": message.get("id"), "model": message.get("model"), "attempts": attempts,
            "stop_reason": message.get("stop_reason"), "stop_details": message.get("stop_details"),
            "content_blocks": [b.get("type") for b in message.get("content", [])], "usage": usage}
        line = (f"[run {i}/{a.runs}] stop: {message.get('stop_reason')}; tokens in "
                f"{usage.get('input_tokens')}, out {usage.get('output_tokens')}")
        stop = message.get("stop_reason")
        if stop == "max_tokens":
            line += "\n  The reply was cut off at max_tokens (thinking counts toward it): raise --max-tokens or lower --effort."
        elif stop != "end_turn":
            line += f"\n  Unexpected stop reason; details: {message.get('stop_details')}"
        try:
            scores = audit_scores.parse_reply(reply)
            report, summary = audit_scores.audit(scores, str(tpath), "reply.txt", label)
            write(folder / "scores.json", json.dumps(scores, indent=1, ensure_ascii=False) + "\n")
            write(folder / "audit.md", report)
            record["audit"] = summary
            q = summary["quotations"]
            cal = "not defined" if summary["CAL"] is None else f"{summary['CAL']:.3f}"
            line += (f"\n  {summary['claims']} claims ({summary['forecasts']} forecasts), CAL {cal}; "
                     f"quotations {q['found_on_page']}/{q['looked_up']} found on the page given; "
                     f"{summary['flags']} flag(s), {summary['to_read']} to read")
            worst = max(worst, 1 if summary["flags"] or stop != "end_turn" else 0)
        except ValueError as err:
            record["audit"] = {"unreadable": str(err)}
            line += f"\n  The reply could not be read as JSON ({err}); see reply.txt."
            worst = 2
        write(folder / "run.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
        print(line + f"\n  -> {folder}")
    sys.exit(worst)


if __name__ == "__main__":
    main()
