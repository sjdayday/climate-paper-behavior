#!/usr/bin/env python3
"""Send one paper to a scorer model, keep the record, and audit the reply.

    usage: run_scorer.py --model MODEL TRANSCRIPT [--runs N] [--effort LEVEL] [--no-pdf | --xai-files]
           run_scorer.py --dry-run TRANSCRIPT          (no API call: write the prompt and stop)

The scorer receives one user message and nothing else:

  1. the PDF the transcript was extracted from, as a document (unless --no-pdf);
  2. one block of text: the task wrapper, with the instrument, the transcript and
     a paper label put in at its {{INSTRUMENT}}, {{TRANSCRIPT}} and {{PAPER_LABEL}}
     markers.

There is no system prompt, no tool, no earlier turn and no sampling parameter.
This script is the operator's tool; no part of it reaches the scorer. The one
exception is --xai-files (below): it has to be asked for, and it is recorded.

Providers. The same message can go to more than one company's API. The provider
is taken from the model id, or given with --provider:

    provider    model ids               key read from        request
    anthropic   claude-...              ANTHROPIC_API_KEY    POST /v1/messages
    openai      gpt-..., o1/o3/o4...    OPENAI_API_KEY       POST /v1/responses
    xai         grok-...                XAI_API_KEY          POST /v1/responses (the PDF: see below)
    google      gemini-...              GEMINI_API_KEY       POST /v1beta/models/MODEL:generateContent (see below)

Whatever differs between providers is in the functions named after them
(anthropic_*, openai_*, xai_*, google_*) and in the PROVIDERS table: the request body and
headers, how a streamed reply is put together, which errors are worth a second
try, and where the reply text, stop reason and token counts are found. The
prompt, the PDF check, the retries, the run folder and the audit are the same
for every provider. To add one, write its functions and add its row.

xai and the PDF. xAI's documentation offers a file only through its Files
feature: the file is uploaded and the request names it by id. xAI then adds a
server-side tool (attachment_search) to the request. The file is not part of
the message this script sends, and xAI's documentation says its content is
handled by that tool. This script sends no tools, so by default an xai model is
sent no PDF: the run needs --no-pdf and is a text-only run.

--xai-files is the exception, for comparing the two. It uploads the PDF, names
the upload in the request after the text, and deletes the upload when the runs
end (an expiry of 24 hours is set in case the script cannot). Nothing else in
the request changes, and no tools field is sent. run.json records the
exception, the upload, its deletion and the tool calls in the reply. A run of
this kind is a third kind of input, beside text-only and PDF-in-the-message.
What the model is given was probed on 2026-11-29 (probe_xai_files.py). When a
file is attached, xAI puts the document's pages into the model's context
itself, as text made from the rendered pages and not the PDF's text layer,
before any tool call and whether or not one follows. So a reply that holds no
tool call is not a text-only run. That is one model on one day, and xAI can
change it.

google. The request goes to the Gemini API's generateContent, which takes the
PDF in the message itself. The model id is part of the URL, and so is the choice
of a streamed reply; the body holds neither. Google's documentation calls
generateContent its legacy API, fully supported, and recommends its Interactions
API for new work. This script uses generateContent: one request and one reply,
with nothing kept between them. The cap (--max-tokens) covers thinking and reply
together, and a single request has a limit of its own, which depends on the
model and on whether the reply is streamed. Asked for more than that limit
(--max-tokens above 65,536 for a Gemini 4 model), the API ends the reply there
and gives a token for a further request. This script then sends the same request
again with that token and nothing else changed, as Google's guide directs, and
goes on until the reply ends in some other way. The pieces are joined into one
reply, and the reply to every request is kept. Google also ends a streamed reply
after 20 minutes and an unstreamed call after 10. A reply that ends unfinished
at that point is not asked for again: the same would follow.

TRANSCRIPT is a file written by extract_fulltext.py. Its header names the PDF it
was extracted from and gives that file's sha256. The PDF is looked for beside
the transcript and in the folder above it (or is given with --pdf), and the run
stops if its sha256 differs from the header's.

Each run gets a folder under --outdir (default: runs/ at the top of the repo):

    prompt.txt      the text block exactly as sent
    response.json   the API's reply object, as returned. Where a google reply took
                    more than one request (above), the replies to the later ones
                    are response_2.json and so on, and reply.txt is all joined
    reply.txt       the text of the reply
    scores.json     the reply parsed as JSON (absent if it could not be parsed; if a
                    comma left before a closing brace or bracket had to be dropped
                    to parse it, audit.md and run.json say where)
    audit.md        audit_scores.py's report: quotations and pages checked
                    against the transcript, O recomputed, Index C statistics
    run.json        the record: provider, model, settings, the request as sent
                    (the prompt and the PDF shown as length and sha256), sha256
                    of every part sent and of this code, token usage, stop reason
    stream_events.jsonl
                    --xai-files runs: the events of the streamed reply other than
                    text deltas, with long strings as length and sha256.
                    Streamed google runs: every chunk of the reply as it arrived,
                    its text shown as a length. For those runs response.json is
                    the chunks put together. The chunks of a further request are
                    in stream_events_2.jsonl and so on

Settings. Effort is sent on every call (default high), because the default
differs between models and between providers. It is each provider's own setting
(Anthropic output_config.effort, OpenAI and xAI reasoning.effort, Google
thinkingConfig.thinkingLevel): the same word is not a promise of the same amount
of reasoning at two providers. The thinking field
is Anthropic's alone and is not sent unless --thinking is given: current models
think adaptively by default and several reject any other setting. Sampling
parameters are never sent: current models reject them. If the API refuses a
request the script stops and records the API's message. It never retries with
different settings, so run.json always states what was sent.

The API key is read from the environment and is neither printed nor saved.
Standard library only. Exit status: 0 clean; 1 something needs a look (an audit
flag, a reply that stopped early, a tool call the run did not ask for, an upload
that could not be deleted); 2 a run failed or a reply could not be read.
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
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
sys.dont_write_bytecode = True                  # leave no __pycache__ in scripts/
sys.path.insert(0, str(HERE))
import audit_scores  # noqa: E402

TIMEOUT = 900                                   # seconds without any data from the API (--timeout)
USER_AGENT = "climate-paper-behavior-run-scorer/1"
ATTEMPTS = 4
MARKERS = ("{{INSTRUMENT}}", "{{TRANSCRIPT}}", "{{PAPER_LABEL}}")


class Retryable(Exception):
    """Worth sending the same request again: overload, rate limit, dropped connection."""


class Failed(Exception):
    """The run cannot be completed. stop=True when a second try could not differ."""

    def __init__(self, text, stop=False, status=None):
        super().__init__(text)
        self.stop = stop
        self.status = status                    # the HTTP status, where that was the problem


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


# ----------------------------------------------------------------------------------------------
# Providers. Each one supplies the same six functions:
#
#   NAME_url(base, model, stream)       where the request goes
#   NAME_headers(key)                   request headers
#   NAME_body(model, prompt, pdf, pdf_name, effort, thinking, max_tokens, stream)
#                                       the request body: one user message, nothing else
#   NAME_stream(events)                 (reply object, aside) from the JSON events of a streamed
#                                       reply; raises Retryable or Failed for an error event
#   NAME_check(reply)                   raises Retryable or Failed when a reply that arrived
#                                       with HTTP 200 says it failed
#   NAME_result(reply, aside)           the reply in the one form main() reads: id, model, text,
#                                       finish (complete | max_tokens | refusal | other), the
#                                       provider's own stop reason and details, token counts
# ----------------------------------------------------------------------------------------------

# Anthropic: POST /v1/messages. Shapes from Anthropic's documentation as read on 2026-11-28
# (Messages API, PDF support, streaming, thinking, effort).

ANTHROPIC_VERSION = "2023-06-01"
ANTHROPIC_RETRY_STREAM = ("overloaded_error", "api_error", "rate_limit_error", "timeout_error")


def anthropic_url(base, model, stream):
    return base + "/v1/messages"


def anthropic_headers(key):
    return {"content-type": "application/json", "x-api-key": key, "anthropic-version": ANTHROPIC_VERSION}


def anthropic_body(model, prompt, pdf, pdf_name, effort, thinking, max_tokens, stream):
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


def anthropic_stream(events):
    """Put the message together from the events of a streamed reply."""
    message, blocks, done = None, {}, False
    for ev in events:
        kind = ev.get("type")
        if kind == "message_start":
            message = ev["message"]
        elif kind == "content_block_start":
            blocks[ev["index"]] = dict(ev["content_block"])
        elif kind == "content_block_delta":
            block, delta = blocks[ev["index"]], ev["delta"]
            for key in ("text", "thinking", "signature", "partial_json"):
                if key in delta:
                    block[key] = block.get(key, "") + delta[key]
        elif kind == "message_delta":
            message.update(ev.get("delta", {}))
            message.setdefault("usage", {}).update(ev.get("usage", {}))   # cumulative counts
        elif kind == "message_stop":
            done = True
        elif kind == "error":
            err = ev.get("error", {})
            text = f"{err.get('type')}: {err.get('message')}"
            if err.get("type") in ANTHROPIC_RETRY_STREAM:
                raise Retryable(text)
            raise Failed(f"API error in the stream. Nothing was retried or changed.\n{text}", stop=True)
    if message is None or not done:
        raise Retryable("the stream ended before the message was complete")
    message["content"] = [blocks[i] for i in sorted(blocks)]
    return message, {}


def anthropic_check(message):
    pass                                        # this API reports failure by HTTP status or in the stream


def anthropic_result(message, aside):
    usage = message.get("usage") or {}
    stop = message.get("stop_reason")
    blocks = message.get("content") or []
    return {"id": message.get("id"), "model": message.get("model"),
            "text": "\n".join(b.get("text", "") for b in blocks if b.get("type") == "text"),
            "finish": {"end_turn": "complete", "max_tokens": "max_tokens", "refusal": "refusal"}.get(stop, "other"),
            "stop_reason": stop, "stop_details": message.get("stop_details"),
            "content_blocks": [b.get("type") for b in blocks], "usage": usage,
            "tokens": {"input": usage.get("input_tokens"), "output": usage.get("output_tokens"),
                       "reasoning": (usage.get("output_tokens_details") or {}).get("thinking_tokens")}}


# OpenAI: POST /v1/responses (the Responses API). Shapes from OpenAI's documentation as read on
# 2026-11-28 (file inputs, reasoning, streaming events, error codes, create-a-response reference).
# Not sent: instructions (that is a system prompt), tools, temperature, top_p, a reasoning summary
# request, a text format. "store": false asks OpenAI not to keep the response for later retrieval.

OPENAI_RETRY = ("server_error", "server_is_overloaded", "rate_limit_exceeded", "slow_down")
# Out of credit or at a spending limit: a second try cannot help. The first five are in the
# error-code documentation; the last two are older codes kept because not retrying is the safe side.
OPENAI_NO_CREDIT = ("insufficient_quota", "credit_balance_exhausted", "organization_spend_limit_exceeded",
                    "project_spend_limit_exceeded", "organization_usage_limit_exceeded",
                    "billing_hard_limit_reached", "billing_not_active")


def openai_url(base, model, stream):
    return base + "/responses"


def openai_headers(key):
    # A named user-agent as a precaution: some API front ends turn away Python's default one.
    return {"content-type": "application/json", "authorization": "Bearer " + key,
            "user-agent": USER_AGENT}


def openai_body(model, prompt, pdf, pdf_name, effort, thinking, max_tokens, stream):
    content = []
    if pdf is not None:
        content.append({"type": "input_file", "filename": pdf_name,
                        "file_data": "data:application/pdf;base64," + base64.b64encode(pdf).decode("ascii")})
    content.append({"type": "input_text", "text": prompt})
    body = {"model": model, "max_output_tokens": max_tokens,
            "input": [{"role": "user", "content": content}],
            "store": False}
    if effort != "default":
        body["reasoning"] = {"effort": effort}
    if stream:
        body["stream"] = True
    return body


def openai_problem(code, kind, message):
    """The exception for an error this API reports inside a reply or a stream."""
    text = f"{code or kind}: {message}"
    if code in OPENAI_NO_CREDIT or kind in OPENAI_NO_CREDIT:
        return Failed("The account is out of credit or at a spending limit, so nothing was retried.\n" + text,
                      stop=True)
    if code in OPENAI_RETRY:
        return Retryable(text)
    return Failed(f"API error in the reply. Nothing was retried or changed.\n{text}", stop=True)


def openai_no_retry(status, detail):
    """Why an HTTP error whose status is normally retried should not be: no credit left."""
    try:
        err = json.loads(detail).get("error") or {}
    except (ValueError, AttributeError):
        return None
    if err.get("code") in OPENAI_NO_CREDIT or err.get("type") in OPENAI_NO_CREDIT:
        return "The account is out of credit or at a spending limit, so nothing was retried."
    return None


def openai_stream(events):
    """The final response object from the events of a streamed reply."""
    heard = []
    for ev in events:
        kind = ev.get("type")
        if kind == "response.output_text.delta":
            heard.append(ev.get("delta") or "")
        elif kind in ("response.completed", "response.incomplete", "response.failed"):
            return ev.get("response") or {}, {"stream_text": "".join(heard)}
        elif kind == "error":                   # documented with code and message at the top level
            err = ev.get("error") if isinstance(ev.get("error"), dict) else ev
            raise openai_problem(err.get("code"), None if err is ev else err.get("type"), err.get("message"))
    raise Retryable("the stream ended before the response was complete")


def openai_check(response):
    status = response.get("status")
    if status == "failed":
        err = response.get("error") or {}
        raise openai_problem(err.get("code"), err.get("type"), err.get("message"))
    if status not in ("completed", "incomplete"):
        raise Failed(f"The API returned a response with status {status!r}, which an ordinary request "
                     f"should not produce. Nothing was retried or changed.", stop=True)


def openai_result(response, aside):
    texts, refusals, kinds = [], [], []
    for item in response.get("output") or []:
        parts = (item.get("content") or []) if item.get("type") == "message" else []
        kinds.append(f"message[{', '.join(str(part.get('type')) for part in parts)}]" if parts
                     else item.get("type"))
        for part in parts:
            if part.get("type") == "output_text":
                texts.append(part.get("text") or "")
            elif part.get("type") == "refusal":
                refusals.append(part.get("refusal") or "")
    text, note = "".join(texts), None
    if not text and aside.get("stream_text"):
        text = aside["stream_text"]
        note = "reply text taken from the stream's text deltas: the final response object held none"
    status = response.get("status")
    details = response.get("incomplete_details")
    reason = (details or {}).get("reason")
    if status == "completed":
        finish = "refusal" if refusals and not text else "complete"
    else:
        finish = "max_tokens" if reason == "max_output_tokens" else "other"
    if refusals:
        details = dict(details or {}, refusal=refusals)
    usage = response.get("usage") or {}
    return {"id": response.get("id"), "model": response.get("model"), "text": text, "note": note,
            "finish": finish, "stop_reason": status if not reason else f"{status}: {reason}",
            "stop_details": details, "content_blocks": kinds, "usage": usage,
            "tokens": {"input": usage.get("input_tokens"), "output": usage.get("output_tokens"),
                       "reasoning": (usage.get("output_tokens_details") or {}).get("reasoning_tokens")}}


# xAI: POST /v1/responses. Shapes from xAI's documentation as read on 2026-11-28 (Responses API
# reference, streaming, reasoning, files, image understanding, debugging, rate limits, cost tracking,
# tool usage details). The request and the reply have the shape of OpenAI's Responses API, and the
# reply is read by the same code. Three things differ.
# - No PDF in the message. The documentation gives two ways to pass a file, by upload or by public
#   URL, and says that attaching one "implicitly adds the attachment_search server-side tool to your
#   request", with the document kept out of the message history. That is a tool, so by default
#   main() refuses to send a PDF to this provider. Inline file data, as OpenAI takes it, is not
#   documented. --xai-files is the exception; its steps are xai_upload, xai_attach and xai_delete.
#   (Observed on 2026-11-29 with probe_xai_files.py: the document's pages are in the model's context
#   all the same, as xAI's own reading of the rendered pages, before any tool call.)
# - The documented effort values have no "max" or "minimal"; "none" is accepted by one model only.
# - xAI documents no error event in a stream, no body for an HTTP error and no reply for an account
#   that is out of credit. A stream error stops the run. An HTTP 429 is retried like a rate limit,
#   because the two cases cannot be told apart.

XAI_NO_PDF = ("xAI's documentation offers a file only through its Files feature (upload or public URL), which "
              "adds a server-side search tool (attachment_search) to the request. The model is then given xAI's "
              "own reading of the document's pages, and not the file. This script sends no tools, so by default "
              "it does not send the PDF to an xai model.")
# The exception (--xai-files): what it changes in the record of what was asked for.
XAI_FILES_RECORD = {
    "tools": "none listed in the request; xAI adds its server-side attachment_search tool because a file is attached",
    "pdf_route": "the xai exception (--xai-files): the PDF is uploaded to xAI's file store and named in the request "
                 "by file id; it is not part of the message. By a probe of 2026-11-29 (scripts/probe_xai_files.py) "
                 "xAI puts its own reading of the document's pages into the model's context when a file is attached, "
                 "before any tool call; the model can also search and browse the file by tool calls",
}
XAI_FILE_TTL = 86400            # seconds until xAI drops an upload this script failed to delete (3600 to 2592000)
XAI_FILE_LOST = (f"If the upload did reach xAI, the file expires there on its own {XAI_FILE_TTL // 3600} hours after "
                 f"it arrived. GET /v1/files lists what the team's file store holds.")
XAI_SEARCH = ("pdf_search", "pdf_browse")       # the functions of attachment_search, as xAI documents them
XAI_RETRY_HTTP = (408, 429, 500, 502, 503, 504)


def xai_url(base, model, stream):
    return base + "/responses"


def xai_headers(key):
    return {"content-type": "application/json", "authorization": "Bearer " + key, "user-agent": USER_AGENT}


def xai_body(model, prompt, pdf, pdf_name, effort, thinking, max_tokens, stream):
    if pdf is not None:                         # main() stops before this; kept so the body can never carry a file
        raise Failed(XAI_NO_PDF, stop=True)
    body = {"model": model, "max_output_tokens": max_tokens,
            "input": [{"role": "user", "content": [{"type": "input_text", "text": prompt}]}],
            "store": False}
    if effort != "default":
        body["reasoning"] = {"effort": effort}
    if stream:
        body["stream"] = True
    return body


def xai_files_call(method, url, key, timeout, payload=None, content_type=None):
    """One request to xAI's Files endpoints. Returns the JSON object of the reply, or raises Failed."""
    headers = {"authorization": "Bearer " + key, "user-agent": USER_AGENT}
    if content_type:
        headers["content-type"] = content_type
    req = urllib.request.Request(url, data=payload, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            reply = json.load(resp)
    except urllib.error.HTTPError as err:
        try:
            said = scrub(err.read().decode("utf-8", "replace"), key)[:800]
        except (OSError, http.client.HTTPException):
            said = "(the body of the error could not be read)"
        raise Failed(f"HTTP {err.code}: {said}", stop=True, status=err.code)
    except ValueError as err:
        raise Failed(f"the reply could not be read ({err})", stop=True)
    except (OSError, http.client.HTTPException) as err:
        raise Failed(scrub(f"connection problem ({err.__class__.__name__}: {err})", key), stop=True)
    if not isinstance(reply, dict):
        raise Failed("the reply was not a JSON object", stop=True)
    return reply


def xai_upload(base, key, pdf, pdf_name, timeout):
    """The xai exception, step 1: put the PDF in xAI's file store. Returns the file object the API
    replies with. One attempt only: a second could leave a second copy behind."""
    boundary = "run-scorer-" + os.urandom(16).hex()
    while boundary.encode("ascii") in pdf:
        boundary = "run-scorer-" + os.urandom(16).hex()
    name = pdf_name.replace('"', "%22").replace("\r", "%0D").replace("\n", "%0A")

    def field(key_, value):
        return f'--{boundary}\r\nContent-Disposition: form-data; name="{key_}"\r\n\r\n{value}\r\n'.encode("utf-8")

    payload = b"".join([                        # field order as in xAI's own example with an expiry
        field("expires_after", XAI_FILE_TTL),   # must come before the file, or xAI answers 400
        field("purpose", "assistants"),         # xAI's examples send this value; xAI says it does not interpret it
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
        f"Content-Type: application/pdf\r\n\r\n".encode("utf-8"), pdf, b"\r\n",
        f"--{boundary}--\r\n".encode("ascii")])
    try:
        stored = xai_files_call("POST", base + "/files", key, timeout, payload,
                                "multipart/form-data; boundary=" + boundary)
    except Failed as err:                       # with no HTTP status, the file may have arrived all the same
        raise Failed(str(err) + ("" if err.status else "\n" + XAI_FILE_LOST), stop=True, status=err.status)
    if not isinstance(stored.get("id"), str) or not stored["id"]:
        raise Failed("the reply names no file id: " + scrub(json.dumps(stored, ensure_ascii=False)[:400], key)
                     + "\n" + XAI_FILE_LOST, stop=True)
    if isinstance(stored.get("bytes"), int) and stored["bytes"] != len(pdf):
        left = xai_delete(base, key, stored["id"], timeout)
        raise Failed(f"xAI says it stored {stored['bytes']:,} bytes, and the PDF has {len(pdf):,}. The upload was "
                     + ("deleted." if left is None else f"NOT deleted ({left}); it is file {stored['id']}."), stop=True)
    return stored


def xai_attach(body, file_id):
    """The xai exception, step 2: name the upload in the request, after the text as in xAI's examples.
    Nothing else changes and no tools field is sent: xAI adds attachment_search itself."""
    body["input"][0]["content"].append({"type": "input_file", "file_id": file_id})


def xai_delete(base, key, file_id, timeout):
    """The xai exception, step 3: delete the upload. Returns None when xAI confirms it, else what went wrong."""
    url = base + "/files/" + urllib.parse.quote(file_id, safe="")
    problem = "not tried"
    for attempt in range(3):
        if attempt:
            time.sleep(5)
        try:
            reply = xai_files_call("DELETE", url, key, min(timeout, 120))
        except Failed as err:
            if err.status == 404 and attempt:   # an earlier try got through and its reply was lost
                return None
            problem = str(err)
            if err.status is not None and err.status not in XAI_RETRY_HTTP:
                break                           # a refusal: asking again would not differ
            continue
        if reply.get("deleted") is True:
            return None
        problem = "the API did not confirm the deletion: " + scrub(json.dumps(reply, ensure_ascii=False)[:300], key)
    return problem


def xai_stream(events):
    """The final response object from the events of a streamed reply. "response.completed" carries it.
    Also kept, for a run with a file attached: how many events of each type arrived, and every event
    that is not a text delta (tool calls are among them), long strings as length and sha256."""
    heard, counts, kept = [], {}, []
    for ev in events:
        kind = ev.get("type")
        counts[str(kind)] = counts.get(str(kind), 0) + 1
        if kind == "response.output_text.delta":
            heard.append(ev.get("delta") or "")
        elif kind in ("response.completed", "response.incomplete", "response.failed"):
            return ev.get("response") or {}, {"stream_text": "".join(heard), "event_counts": counts, "events": kept}
        elif kind == "error":                   # not documented by xAI: record it as it arrived and stop
            raise Failed("API error in the stream. Nothing was retried or changed.\n"
                         + json.dumps(ev, ensure_ascii=False)[:800], stop=True)
        elif not str(kind).endswith(".delta"):
            kept.append(outline(ev, 1000))
    raise Retryable("the stream ended before the response was complete")


def xai_check(response):
    status = response.get("status")
    if status not in ("completed", "incomplete"):
        detail = json.dumps(response.get("error"), ensure_ascii=False)[:600] if response.get("error") else "no error given"
        raise Failed(f"The API returned a response with status {status!r} ({detail}). "
                     f"Nothing was retried or changed.", stop=True)


def xai_tool_calls(response, reported, sources):
    """(note, record, flag) for a run with a file attached: the tool calls the reply reports and holds.
    xAI documents an attachment_search call as a custom_tool_call item whose call_id begins "as_", with
    the function name pdf_search or pdf_browse, and says the outputs of the calls are not returned.
    The flag is raised when the reply holds a call to any other tool: the run asked for none."""
    searches, others = {}, {}
    for item in response.get("output") or []:
        kind = str(item.get("type"))
        if not kind.endswith("_call"):
            continue
        name = str(item.get("name") or kind)
        ours = kind == "custom_tool_call" and (
            name in XAI_SEARCH or str(item.get("call_id") or item.get("id") or "").startswith("as_"))
        tally = searches if ours else others
        tally[name] = tally.get(name, 0) + 1
    usage = response.get("usage") or {}
    record = {"calls_reported": reported, "sources_reported": sources,
              "by_tool_reported": usage.get("server_side_tool_usage", response.get("server_side_tool_usage")),
              "attachment_search_calls_in_reply": searches, "other_tool_calls_in_reply": others}

    def spelled(tally):
        return ", ".join(f"{name} x{count}" for name, count in sorted(tally.items()))

    note = ("PDF attached through xAI's Files feature: the API "
            + ("gives no count of server-side tool calls" if reported is None
               else f"reports {reported} server-side tool call(s)")
            + (f" and {sources} source(s)" if sources else "")
            + (f"; the reply holds {sum(searches.values())} attachment_search call(s) ({spelled(searches)})" if searches
               else "; the reply holds no attachment_search call"))
    if not reported and not searches:           # no call is not no PDF: "xai and the PDF", at the top
        note += ("; with no call the scorer still had what xAI puts into the context when a file is attached "
                 "(by a probe of 2026-11-29, its own reading of the document's pages)")
    if others:
        note += (f"; the reply ALSO holds {sum(others.values())} call(s) to other tools ({spelled(others)}), "
                 f"which this run did not ask for")
    return note, record, bool(others)


def xai_result(response, aside, attached=False):
    r = openai_result(response, aside)          # same output list, status and incomplete_details
    usage = r["usage"]                          # xAI's pages show two spellings of the token counts
    t_in = usage.get("input_tokens", usage.get("prompt_tokens"))
    t_out = usage.get("output_tokens", usage.get("completion_tokens"))
    reasoning = ((usage.get("output_tokens_details") or usage.get("completion_tokens_details") or {})
                 .get("reasoning_tokens"))
    total, inside = usage.get("total_tokens"), None     # xAI does not say whether output includes reasoning
    if None not in (t_in, t_out, reasoning, total) and reasoning > 0:
        if total == t_in + t_out and reasoning <= t_out:
            inside = True
        elif total == t_in + t_out + reasoning:
            inside = False
    r["tokens"] = {"input": t_in, "output": t_out, "reasoning": reasoning, "output_includes_reasoning": inside}
    if usage.get("cost_in_usd_ticks") is not None:
        r["cost_usd"] = usage["cost_in_usd_ticks"] / 1e10       # 1 USD = 10^10 ticks
    tools, sources = usage.get("num_server_side_tools_used"), usage.get("num_sources_used")
    if attached:                                # the xai exception: tool calls are expected
        note, r["server_tools"], r["flag"] = xai_tool_calls(response, tools, sources)
    elif tools or sources:
        note = (f"the API reports {tools or 0} server-side tool call(s) and {sources or 0} source(s) used; "
                f"the request listed no tools")
    else:
        return r
    r["note"] = f"{r['note']}; {note}" if r.get("note") else note
    return r


def xai_file_result(response, aside):
    return xai_result(response, aside, attached=True)


# Google: the Gemini API's generateContent. POST /v1beta/models/MODEL:generateContent, or
# :streamGenerateContent?alt=sse for a streamed reply. Shapes from Google's documentation as read on
# 2026-11-29 (the generateContent and streamGenerateContent reference, document processing, thinking,
# thought signatures, long decode, token counting, API errors, troubleshooting, rate limits, billing, logs,
# safety settings, API versions, the model pages).
# - Which API. That documentation calls generateContent Google's legacy API, "fully supported", and
#   recommends the Interactions API (POST /v1beta/interactions) for new work. This script uses
#   generateContent: one request and one reply, nothing kept between them, the PDF in the message.
# - Which version. v1beta, the one in the REST examples of Google's guides. Google calls v1 the stable
#   version, and the v1 reference lists every field used here: GEMINI_BASE_URL can name it instead.
# - The model id and the choice of a streamed reply are in the URL. The reference also lists "model" as a
#   field of the body; Google's REST examples leave it out, and so does this script.
# - The key goes in the x-goog-api-key header. Some of Google's examples give it in the URL (?key=). This
#   script never does, so the key is never part of an address that is printed or recorded.
# - The PDF comes before the text, both in one message, as in the example in Google's guide to documents.
#   (The example in its guide to file input methods has the text first, in a message of its own.) The
#   part's keys are spelled as in the reference: inlineData and mimeType.
# - Not sent: systemInstruction, tools, safetySettings, sampling parameters, candidateCount, a media
#   resolution, a request for thought summaries, a display name for the PDF. "store": false asks Google
#   not to log the request, whatever the project's own logging setting is.
# - Effort is generationConfig.thinkingConfig.thinkingLevel. The values a model takes differ by model
#   (the Gemini 4 models take no "minimal", and two of them no "xhigh"); the API refuses the others.
# - maxOutputTokens caps thinking and reply together. One request also has a limit of its own: 65,536
#   tokens on the Gemini 4 models, and 32,768 on two of them when the reply is not streamed (a higher cap
#   on such a request is refused). With a cap above 65,536, a reply that reaches the limit ends there with
#   finishReason CONTINUATION and a token for a further request.
# - The further request (Google's "long decode"). Steve decided on 2026-11-29, Pacific time, that the script
#   sends it, after a reply for LS11 ended at 65,536 tokens with the scores unfinished. It follows the rules
#   of Google's long-decode guide as read that day, and the loop in Google's own SDK (google-genai 2.30.1),
#   which the guide gives as the reference: the same request with the latest token added and nothing else
#   changed; none of the reply so far put into the message; on while the finishReason is CONTINUATION and
#   no further on any other; the parts joined in order. Each request reports its own counts, and a later
#   request counts the prompt and all that was generated before it again as its input. The record of the
#   whole reply adds the requests' counts, which is what is billed, and gives the first request's
#   promptTokenCount as the prompt's own size. One rule of the guide is not followed. A stream may carry a
#   token before its end (a checkpoint), from which a stream that drops could be taken up. Here a request
#   whose stream drops is sent again whole, as any request is, and a checkpoint's token is not used.
# - candidatesTokenCount does not include thinking: totalTokenCount is documented as prompt + tool-use
#   prompt + thoughts + candidates. google_result checks that each reply adds up so, and says if not.
# - The documentation does not describe the bytes of a streamed reply, what ends one, or an error inside
#   one. They are read here as follows. Each "data:" line is one GenerateContentResponse carrying the next
#   piece. The reply is complete once a candidate has a finishReason (the reference: "If empty, the model
#   has not stopped generating tokens") or the prompt is reported blocked. An error is the error object
#   of an HTTP error. Every chunk is kept for the record, because only a live run shows the rest.
# - Time. The long-decode guide says the server closes a streamed reply after 20 minutes and an unstreamed
#   call after 10. A reply that ends unfinished at that point is not asked for again (call_api). The script
#   also waits 21 minutes for a silent stream before giving up, where for the other providers it waits 15:
#   the guide to gemini-4-carbon asks for client timeouts of "at least 20 minutes per call".

GOOGLE_RETRY_HTTP = (408, 429, 500, 502, 503, 504)      # documented: retry "transient errors (like 429, 408, or 5xx)"
GOOGLE_NO_CREDIT = "The account's prepaid credit is used up, so nothing was retried."       # HTTP 402, as documented
GOOGLE_CLOSES_AFTER = {True: 1200, False: 600}          # seconds: a streamed reply, an unstreamed call
GOOGLE_TIMEOUT = 1260                                   # seconds of silence before this script gives up (--timeout)
# finishReason values with which the API stops or withholds a reply over its content, or over the account's
# standing under Google's Prohibited Use Policy. They are recorded as a refusal, as a blocked prompt is.
GOOGLE_BLOCKED = ("SAFETY", "RECITATION", "LANGUAGE", "BLOCKLIST", "PROHIBITED_CONTENT", "SPII", "ESCALATION",
                  "PUP_LIMITED_DISABLED")


def google_url(base, model, stream):
    return (base + "/models/" + urllib.parse.quote(model, safe="")
            + (":streamGenerateContent?alt=sse" if stream else ":generateContent"))


def google_headers(key):
    return {"content-type": "application/json", "x-goog-api-key": key, "user-agent": USER_AGENT}


def google_body(model, prompt, pdf, pdf_name, effort, thinking, max_tokens, stream):
    parts = []
    if pdf is not None:                         # the PDF, then the text (see above)
        parts.append({"inlineData": {"mimeType": "application/pdf",
                                     "data": base64.b64encode(pdf).decode("ascii")}})
    parts.append({"text": prompt})
    config = {"maxOutputTokens": max_tokens}
    if effort != "default":
        config["thinkingConfig"] = {"thinkingLevel": effort}
    return {"contents": [{"role": "user", "parts": parts}], "generationConfig": config, "store": False}


def google_problem(err, where):
    """The exception for an error object found in a reply or in a stream. As documented for the body of
    an HTTP error, error.code is the HTTP status."""
    if isinstance(err, dict):
        code, text = err.get("code"), f"{err.get('status') or err.get('code')}: {err.get('message')}"
    else:
        code, text = None, json.dumps(err, ensure_ascii=False)[:800]
    if code == 402:
        return Failed(GOOGLE_NO_CREDIT + "\n" + text, stop=True)
    if code in GOOGLE_RETRY_HTTP:
        return Retryable(text)
    return Failed(f"API error {where}. Nothing was retried or changed.\n{text}", stop=True)


def google_no_retry(status, detail):
    """Why an HTTP error should not be tried again. 402: the account is out of prepaid credit."""
    return GOOGLE_NO_CREDIT if status == 402 else None


def google_parts(candidate):
    """The parts of a candidate's content, in order (those that are objects); none if it has no content."""
    content = candidate.get("content") if isinstance(candidate, dict) else None
    parts = content.get("parts") if isinstance(content, dict) else None
    return [part for part in parts if isinstance(part, dict)] if isinstance(parts, list) else []


def google_chunk_record(ev):
    """A chunk of a streamed reply for stream_events.jsonl: as it arrived, with the text of each part
    shown as a character count (the text is in response.json) and any other long string as its length
    and sha256."""
    ev = json.loads(json.dumps(ev))             # a copy to change
    candidates = ev.get("candidates")
    for candidate in candidates if isinstance(candidates, list) else []:
        for part in google_parts(candidate):
            if isinstance(part.get("text"), str):
                part["text"] = f"<{len(part['text']):,} characters>"
    return outline(ev, 1000)


def google_stream(events):
    """One reply object from the chunks of a streamed reply. Each chunk is a GenerateContentResponse that
    carries the next piece. Text parts that follow one another are joined; a part with anything else in
    it (a thought signature, say) is kept as it came; for every other field the latest chunk's value
    stands. Also kept, for the record: every chunk, and the number of chunks each field arrived in."""
    reply, found, counts, kept = {}, {}, {"chunks": 0}, []
    for ev in events:
        if "error" in ev:                       # not documented for a stream; read as the error object of an HTTP error
            raise google_problem(ev["error"], "in the stream")
        counts["chunks"] += 1
        kept.append(google_chunk_record(ev))
        for key, value in ev.items():
            counts[key] = counts.get(key, 0) + 1
            if key != "candidates":
                reply[key] = value
        candidates = ev.get("candidates")
        for candidate in candidates if isinstance(candidates, list) else []:
            if not isinstance(candidate, dict):
                continue
            index = candidate.get("index")
            mine = found.setdefault(index if isinstance(index, int) else 0, {})
            mine.update({key: value for key, value in candidate.items() if key != "content"})
            if candidate.get("finishReason") and "continuationToken" not in candidate:
                mine.pop("continuationToken", None)     # a token from earlier in the stream (a checkpoint) is not the ending's
            content = candidate.get("content")
            if not isinstance(content, dict):
                continue
            whole = mine.setdefault("content", {})
            whole.update({key: value for key, value in content.items() if key != "parts"})
            if not isinstance(content.get("parts"), list):
                continue
            joined = whole.setdefault("parts", [])
            for part in content["parts"]:
                last = joined[-1] if joined else None
                if (isinstance(part, dict) and isinstance(last, dict) and set(part) == set(last)
                        and set(part) <= {"text", "thought"} and part.get("thought") == last.get("thought")
                        and isinstance(part.get("text"), str) and isinstance(last.get("text"), str)):
                    last["text"] += part["text"]
                else:
                    joined.append(dict(part) if isinstance(part, dict) else part)
    if found:
        reply["candidates"] = [found[index] for index in sorted(found)]
    feedback = reply.get("promptFeedback")
    if not (any(candidate.get("finishReason") for candidate in found.values())
            or (isinstance(feedback, dict) and feedback.get("blockReason"))):
        raise Retryable("the stream ended before the reply was complete")
    return reply, {"events": kept, "event_counts": counts}


def google_check(reply):
    if "error" in reply:                        # not documented under HTTP 200; an error object is one all the same
        raise google_problem(reply["error"], "in the reply")


def google_result(reply, aside):
    candidates = reply.get("candidates")
    first = next((c for c in candidates if isinstance(c, dict)), {}) if isinstance(candidates, list) else {}
    parts = google_parts(first)
    feedback = reply.get("promptFeedback") if isinstance(reply.get("promptFeedback"), dict) else {}
    block, reason = feedback.get("blockReason"), first.get("finishReason")
    notes = []
    if first:
        finish = ("complete" if reason == "STOP" else "max_tokens" if reason == "MAX_TOKENS"
                  else "refusal" if reason in GOOGLE_BLOCKED else "other")
        stop = reason                           # CONTINUATION: main() sends the further request (google_further)
    elif block:                                 # documented: the prompt was blocked and no candidates are returned
        finish, stop = "refusal", f"prompt blocked: {block}"
    else:
        finish, stop = "other", None
        notes.append("the reply holds no candidate and gives no reason for that")
    details = {} if finish == "complete" else {key: first[key] for key in ("finishMessage", "safetyRatings",
                                                                             "citationMetadata") if key in first}
    if isinstance(first.get("continuationToken"), str):
        details["continuationToken"] = f"<{len(first['continuationToken']):,} characters, kept in the response file>"
    if feedback and (block or finish != "complete"):
        details["promptFeedback"] = feedback
    usage = reply.get("usageMetadata") if isinstance(reply.get("usageMetadata"), dict) else {}

    def count(key):
        value = usage.get(key)
        return value if isinstance(value, int) and not isinstance(value, bool) else None

    t_in, t_out, thought, total = map(count, ("promptTokenCount", "candidatesTokenCount", "thoughtsTokenCount",
                                               "totalTokenCount"))
    inside = False                              # as documented: thinking is counted beside the candidates, not in them
    if None not in (t_in, t_out, thought, total) and thought > 0:
        rest = t_in + (count("toolUsePromptTokenCount") or 0) + t_out
        if total != rest + thought:
            inside = True if total == rest and thought <= t_out else None
            notes.append(f"the token counts do not add up as documented: totalTokenCount is {total}, and prompt, "
                         f"tool-use prompt, thinking and output come to {rest + thought}")
    return {"id": reply.get("responseId"), "model": reply.get("modelVersion"),
            "text": "".join(part["text"] for part in parts
                            if isinstance(part.get("text"), str) and not part.get("thought")),
            "note": "; ".join(notes) or None, "finish": finish, "stop_reason": stop, "stop_details": details or None,
            "content_blocks": ["thought" if part.get("thought") else "+".join(part) or "empty" for part in parts],
            "usage": usage,
            "tokens": {"input": t_in, "output": t_out, "reasoning": thought, "output_includes_reasoning": inside}}


def google_further(body, reply):
    """The body of the next request, when a reply ended at Google's limit for one request with tokens left
    under the cap (finishReason CONTINUATION, with a continuation token): the same body with that token
    added. None when the reply calls for no further request, whatever else it holds."""
    candidates = reply.get("candidates")
    first = next((c for c in candidates if isinstance(c, dict)), {}) if isinstance(candidates, list) else {}
    token = first.get("continuationToken")
    if first.get("finishReason") == "CONTINUATION" and isinstance(token, str) and token:
        return dict(body, continuationToken=token)
    return None


def google_request_limit(max_tokens):
    """The most requests sent for one reply under this cap. The API calls for a further request only when a
    request has reached its own limit, which is 32,768 tokens at the least, so a reply cannot rightly take
    more requests than the cap holds of those. One more is allowed for."""
    return -(-max_tokens // 32768) + 1


def google_whole(results):
    """One result for a reply that took several requests, from the result of each in order: the text joined,
    the counts added, the ending of the last. tokens.prompt is the prompt's own size, the first request's
    input. tokens.input is the input of all the requests, in which the prompt is counted once for each."""
    last = results[-1]

    def added(key):
        values = [r["tokens"][key] for r in results]
        return sum(v or 0 for v in values) if any(isinstance(v, int) for v in values) else None

    usage = {}
    for r in results:
        for key, value in r["usage"].items():
            if isinstance(value, int) and not isinstance(value, bool):
                usage[key] = usage.get(key, 0) + value
    inside = [r["tokens"]["output_includes_reasoning"] for r in results]
    notes = [f"request {n}: {r['note']}" for n, r in enumerate(results, 1) if r.get("note")]
    return {"id": results[0]["id"], "model": last["model"], "text": "".join(r["text"] for r in results),
            "note": "; ".join(notes) or None, "finish": last["finish"], "stop_reason": last["stop_reason"],
            "stop_details": last["stop_details"],
            "content_blocks": [block for r in results for block in r["content_blocks"]],
            "usage": usage,
            "tokens": {"input": added("input"), "output": added("output"), "reasoning": added("reasoning"),
                       "output_includes_reasoning": (False if all(v is False for v in inside)
                                                     else True if any(v is True for v in inside) else None),
                       "prompt": results[0]["tokens"]["input"], "requests": len(results)}}


PROVIDERS = {
    "anthropic": {
        "models": ("claude-",),
        "key_env": "ANTHROPIC_API_KEY", "base_env": "ANTHROPIC_BASE_URL", "base": "https://api.anthropic.com",
        "url": anthropic_url, "headers": anthropic_headers, "body": anthropic_body,
        "stream": anthropic_stream, "check": anthropic_check, "result": anthropic_result,
        "content": lambda body: body["messages"][0]["content"],
        "efforts": ("low", "medium", "high", "xhigh", "max"), "thinking_field": True,
        "retry_http": (408, 429, 500, 502, 503, 504, 529), "no_retry": lambda status, detail: None,
        "thought": "thinking", "thought_in_cap": "counts", "reasoning_in_output": True, "no_pdf": None,
        "record": {"api_version": ANTHROPIC_VERSION}, "files": None,
        "keep_stream": False, "timeout": TIMEOUT, "closes_after": None, "further": None,
    },
    "openai": {
        "models": ("gpt-", "chatgpt-", "o1", "o3", "o4"),
        "key_env": "OPENAI_API_KEY", "base_env": "OPENAI_BASE_URL", "base": "https://api.openai.com/v1",
        "url": openai_url, "headers": openai_headers, "body": openai_body,
        "stream": openai_stream, "check": openai_check, "result": openai_result,
        "content": lambda body: body["input"][0]["content"],
        "efforts": ("none", "minimal", "low", "medium", "high", "xhigh", "max"), "thinking_field": False,
        "retry_http": (408, 409, 429, 500, 502, 503, 504), "no_retry": openai_no_retry,
        "thought": "reasoning", "thought_in_cap": "counts", "reasoning_in_output": True, "no_pdf": None,
        "record": {}, "files": None,
        "keep_stream": False, "timeout": TIMEOUT, "closes_after": None, "further": None,
    },
    "xai": {
        "models": ("grok-",),
        "key_env": "XAI_API_KEY", "base_env": "XAI_BASE_URL", "base": "https://api.x.ai/v1",
        "url": xai_url, "headers": xai_headers, "body": xai_body,
        "stream": xai_stream, "check": xai_check, "result": xai_result,
        "content": lambda body: body["input"][0]["content"],
        "efforts": ("none", "low", "medium", "high", "xhigh"), "thinking_field": False,
        "retry_http": (408, 429, 500, 502, 503, 504), "no_retry": lambda status, detail: None,
        "thought": "reasoning", "thought_in_cap": "may count", "reasoning_in_output": None, "no_pdf": XAI_NO_PDF,
        "record": {},
        "files": {"upload": xai_upload, "attach": xai_attach, "delete": xai_delete, "result": xai_file_result,
                  "record": XAI_FILES_RECORD, "ttl": XAI_FILE_TTL, "lost": XAI_FILE_LOST},
        "keep_stream": False, "timeout": TIMEOUT, "closes_after": None, "further": None,     # --xai-files keeps the stream's events
    },
    "google": {
        "models": ("gemini-",),
        "key_env": "GEMINI_API_KEY", "base_env": "GEMINI_BASE_URL",
        "base": "https://generativelanguage.googleapis.com/v1beta",
        "url": google_url, "headers": google_headers, "body": google_body,
        "stream": google_stream, "check": google_check, "result": google_result,
        "content": lambda body: [{"type": next(iter(part))} for part in body["contents"][0]["parts"]],
        "efforts": ("minimal", "low", "medium", "high", "xhigh"), "thinking_field": False,
        "retry_http": GOOGLE_RETRY_HTTP, "no_retry": google_no_retry,
        "thought": "thinking", "thought_in_cap": "counts", "reasoning_in_output": False, "no_pdf": None,
        "record": {}, "files": None,
        "keep_stream": True, "timeout": GOOGLE_TIMEOUT, "closes_after": GOOGLE_CLOSES_AFTER,
        "further": {"next": google_further, "whole": google_whole, "limit": google_request_limit},
    },
}
# The last four keys of a row. keep_stream: keep the pieces of a streamed reply in the run folder. timeout:
# the seconds of silence after which the script gives up, unless --timeout says otherwise. closes_after: the
# seconds after which, by its documentation, the API itself ends a streamed reply (True) and an unstreamed
# call (False); None where the documentation gives no such limit. further: for an API that can end a reply
# with a call for a further request, the body of that request (next), one result from the results of all
# the requests (whole) and the most requests sent for one reply under a cap (limit); None where a reply is
# always one request's.


def provider_for(model, given):
    if given:
        return given
    for name, p in PROVIDERS.items():
        if model.startswith(p["models"]):
            return name
    sys.exit(f"Cannot tell from the model id \"{model}\" which API serves it. "
             f"Say which with --provider ({', '.join(PROVIDERS)}).")


# ----------------------------------------------------------------------------------------------
# The same for every provider from here on.
# ----------------------------------------------------------------------------------------------

def sse_events(resp):
    """The JSON events of a server-sent-event stream. Lines that are not JSON data are passed over:
    comments, keep-alives, an end marker."""
    def parsed(lines):
        try:
            ev = json.loads("\n".join(lines))
        except ValueError:
            return None
        return ev if isinstance(ev, dict) else None

    data = []
    for raw in resp:
        line = raw.decode("utf-8").rstrip("\r\n")
        if line.startswith("data:"):
            data.append(line[5:].lstrip())
        elif not line and data:                 # a blank line ends an event
            ev, data = parsed(data), []
            if ev is not None:
                yield ev
    if data:                                    # the stream ended without the blank line
        ev = parsed(data)
        if ev is not None:
            yield ev


def scrub(text, key):
    """An API's error message with anything key-like taken out (some echo part of the key)."""
    return re.sub(r"\b(sk|xai)-[A-Za-z0-9_*.\-]{6,}", r"\1-[removed]", text.replace(key, "[key removed]"))


def retry_after(headers):
    """Seconds the API asked us to wait, from its Retry-After header; 0 if it did not say."""
    try:
        return max(0.0, min(float(headers.get("retry-after", "")), 300.0))
    except (TypeError, ValueError):
        return 0.0


def outline(value, limit=200):
    """The request body for the record: long strings (the prompt, the PDF) as length and sha256."""
    if isinstance(value, dict):
        return {k: outline(v, limit) for k, v in value.items()}
    if isinstance(value, list):
        return [outline(v, limit) for v in value]
    if isinstance(value, str) and len(value) > limit:
        return f"<{len(value):,} characters, sha256 {sha256(value.encode('utf-8'))}>"
    return value


def call_api(p, url, key, body, stream, timeout):
    """Return (reply object, aside, attempts). Retries only what is worth retrying, unchanged."""
    payload = json.dumps(body).encode("utf-8")
    limit = (p["closes_after"] or {}).get(stream)       # seconds after which the API itself ends such a request
    for attempt in range(1, ATTEMPTS + 1):
        req = urllib.request.Request(url, data=payload, method="POST", headers=p["headers"](key))
        wait, said = 15 * attempt, ""           # said: what the API said, when the problem was an HTTP error
        began = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                reply, aside = p["stream"](sse_events(resp)) if stream else (json.load(resp), {})
            if not isinstance(reply, dict):
                raise ValueError("not a JSON object")
            p["check"](reply)
            return reply, aside, attempt
        except urllib.error.HTTPError as err:
            detail = scrub(err.read().decode("utf-8", "replace"), key)
            why_not = p["no_retry"](err.code, detail)
            if err.code not in p["retry_http"] or why_not:
                raise Failed(f"API error {err.code}. {why_not or 'Nothing was retried or changed.'}\n{detail[:800]}",
                             stop=True)
            why, said = f"HTTP {err.code}", detail[:800]
            wait = max(wait, retry_after(err.headers))
        except Retryable as err:
            why = str(err)
        except Failed as err:
            raise Failed(scrub(str(err), key), stop=err.stop)
        except ValueError as err:               # HTTP 200 with a body that is not the JSON expected
            raise Failed(f"The API's reply could not be read ({err}). Nothing was retried or changed.", stop=True)
        except (socket.timeout, TimeoutError):  # the request was accepted, then nothing came for too long
            raise Failed(f"The API sent nothing for {timeout} seconds, so the script stopped waiting. The model "
                         f"may still have been working, and the request may be billed. Nothing was retried: "
                         f"the same wait would follow. Allow longer with --timeout, or lower --effort.", stop=True)
        except (OSError, http.client.HTTPException) as err:      # refused or reset connections, cut-off streams
            why = f"connection problem ({err.__class__.__name__}: {err})"
        lasted = time.monotonic() - began
        if limit and lasted >= limit - 60:      # the API's own limit on time, not a passing fault
            raise Failed(f"{scrub(why, key)}, {lasted / 60:.0f} minutes after the request was sent. The API's "
                         f"documentation says it ends {'a streamed reply' if stream else 'an unstreamed call'} after "
                         f"{limit // 60} minutes, so nothing was retried: the same would follow. The request may be "
                         f"billed. Lower --effort" + ("." if stream else ", or leave out --no-stream.")
                         + (f"\n{said}" if said else ""), stop=True)
        if attempt == ATTEMPTS:
            raise Failed(f"gave up after {ATTEMPTS} attempts; last problem: {scrub(why, key)}"
                         + (f"\n{said}" if said else ""))
        print(f"  {scrub(why, key)}; trying again in {wait:g}s", file=sys.stderr)
        time.sleep(wait)


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    efforts = [e for e in ("none", "minimal", "low", "medium", "high", "xhigh", "max")
               if any(e in p["efforts"] for p in PROVIDERS.values())]
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 epilog="See the top of this file for what is sent and what is kept.")
    ap.add_argument("transcript", help="transcript written by extract_fulltext.py")
    ap.add_argument("--model", help="API model id, e.g. claude-fable-5-2, gpt-6.2-astra, grok-4.7 or "
                                    "gemini-4-carbon (no default)")
    ap.add_argument("--provider", choices=sorted(PROVIDERS),
                    help="whose API to call (default: told from the model id)")
    ap.add_argument("--pdf", help="the PDF the transcript was extracted from (default: found from its header)")
    ap.add_argument("--no-pdf", action="store_true",
                    help="text-only run: send no PDF (an xai run needs this or --xai-files)")
    ap.add_argument("--xai-files", action="store_true",
                    help="xai only, the one exception to 'no tools': send the PDF through xAI's Files feature "
                         "(upload it, name it in the request, delete it afterwards). xAI then gives the model "
                         "its own reading of the pages and adds its server-side attachment_search tool")
    ap.add_argument("--instrument", default=str(REPO / "sources/paper-behavior-codebook_v0.2_operational-strip.md"))
    ap.add_argument("--wrapper", default=str(REPO / "sources/scorer-task-wrapper_v1.txt"))
    ap.add_argument("--label", help="paper label shown to the scorer (default: from the transcript's file name)")
    ap.add_argument("--effort", default="high", choices=efforts + ["default"],
                    help="the provider's effort setting (Anthropic output_config.effort, OpenAI and "
                         "xAI reasoning.effort, Google thinkingConfig.thinkingLevel); 'default' sends none "
                         "(default: high)")
    ap.add_argument("--thinking", default="default", choices=["default", "adaptive", "disabled"],
                    help="Anthropic only: thinking.type; 'default' sends no thinking field (default)")
    ap.add_argument("--max-tokens", type=int, default=64000,
                    help="cap on thinking or reasoning plus reply (default: 64000). For google, above 65536 "
                         "a reply may take more than one request")
    ap.add_argument("--runs", type=int, default=1, help="independent runs of the same prompt (default: 1)")
    ap.add_argument("--outdir", default=str(REPO / "runs"))
    ap.add_argument("--no-stream", action="store_true", help="ask for the reply in one piece")
    ap.add_argument("--timeout", type=int,
                    help=f"seconds to wait while the API sends nothing (default: {TIMEOUT}; for google "
                         f"{GOOGLE_TIMEOUT}, because its API ends a streamed reply only after 20 minutes)")
    ap.add_argument("--dry-run", action="store_true", help="write the prompt, call nothing")
    a = ap.parse_args()
    if a.xai_files and a.no_pdf:
        sys.exit("--xai-files sends the PDF and --no-pdf sends none. Give one of them.")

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
        part = parts[name]
        print(f"{name:<11} " + (f"{part['file']}  sha256 {part['sha256'][:16]}…  {part['bytes']:,} bytes"
                                if part else "not sent (--no-pdf)"))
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
    pname = provider_for(a.model, a.provider)
    p = PROVIDERS[pname]
    if a.timeout is None:
        a.timeout = p["timeout"]
    if a.effort != "default" and a.effort not in p["efforts"]:
        sys.exit(f"--effort {a.effort} is not a setting of the {pname} API (it has: {', '.join(p['efforts'])}).")
    if a.thinking != "default" and not p["thinking_field"]:
        sys.exit(f"--thinking sets a field of the Anthropic API; the {pname} API has none like it. "
                 f"Use --effort to set how much the model reasons.")
    files = p["files"] if a.xai_files else None
    if a.xai_files and not files:
        sys.exit(f"--xai-files is for the xai API only. The {pname} API takes the PDF in the message itself.")
    if pdf is not None and p["no_pdf"] and not files:
        sys.exit(f"{p['no_pdf']}\nAdd --no-pdf for a text-only run (the transcript still goes in full), or "
                 f"--xai-files to send the PDF through that feature as a recorded exception.")
    key = os.environ.get(p["key_env"])
    if not key:
        sys.exit(f"{p['key_env']} is not set. Use --dry-run to see the prompt without calling the API.")
    base = os.environ.get(p["base_env"], p["base"]).rstrip("/")
    stream = not a.no_stream
    url = p["url"](base, a.model, stream)
    body = p["body"](a.model, prompt, None if files else pdf, pdf_name, a.effort, a.thinking, a.max_tokens, stream)
    requested = {
        "provider": pname, "model": a.model, "max_tokens": a.max_tokens, "stream": stream,
        "effort": a.effort if a.effort != "default" else "not sent (model default)",
        "thinking": ("no such field in this API" if not p["thinking_field"]
                     else a.thinking if a.thinking != "default" else "not sent (model default)"),
        "sampling_parameters": "not sent", "system_prompt": None, "tools": None,
        "content_blocks": [b["type"] for b in p["content"](body)],
    }
    requested.update(p["record"])
    if files:
        requested.update(files["record"])
    requested.update({
        "endpoint": url, "timeout_seconds": a.timeout,
        "headers": {k: ("not recorded" if key in v else v) for k, v in p["headers"](key).items()},
        "body": outline(body),
    })
    code = {f: sha256((HERE / f).read_bytes()) for f in ("run_scorer.py", "audit_scores.py", "check_quotes.py")}
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    model_slug = re.sub(r"[^A-Za-z0-9.-]+", "-", a.model)
    print(f"provider    {pname}  {url}")
    print(f"model       {a.model}  effort {requested['effort']}  "
          + (f"thinking {requested['thinking']}  " if p["thinking_field"] else "")
          + f"max_tokens {a.max_tokens}")

    stored = upload = None                      # the xai exception: the PDF in xAI's file store
    if files:
        print("pdf route   xAI Files: uploaded and named in the request; xAI gives the model its own reading of the "
              "pages, with its attachment_search tool")
        print(f"uploading {pdf_name} to {base}/files ...", file=sys.stderr)
        try:
            stored = files["upload"](base, key, pdf, pdf_name, a.timeout)
        except KeyboardInterrupt:
            print(f"\nInterrupted during the upload. No run was started. {files['lost']}")
            sys.exit(130)
        except Failed as err:
            print(f"The PDF could not be uploaded, so no run was started.\n{err}")
            sys.exit(2)
        upload = {"file": stored, "expires_after_seconds": files["ttl"],
                  "deleted": "not yet: the upload is deleted when the last run of this invocation ends"}
        files["attach"](body, stored["id"])
        requested["content_blocks"] = [b["type"] for b in p["content"](body)]
        requested["body"] = outline(body)
        print(f"upload      file id {stored['id']}")
    print()

    worst, kept = 0, []
    try:
        for i in range(1, a.runs + 1):
            folder = outdir / f"{slug}_{model_slug}_{stamp}_r{i}"
            folder.mkdir(parents=True, exist_ok=False)
            write(folder / "prompt.txt", prompt)
            record = {"written_by": "scripts/run_scorer.py", "paper_label": label, "run": i, "of": a.runs,
                      "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                      "requested": requested, "parts": parts,
                      "prompt_text_sha256": sha256(prompt.encode("utf-8")), "code_sha256": code}
            if upload:
                record["xai_files"] = upload
                kept.append((folder, record))
            print(f"[run {i}/{a.runs}] calling {a.model} ...", file=sys.stderr)
            try:
                reply_object, aside, attempts = call_api(p, url, key, body, stream, a.timeout)
            except KeyboardInterrupt:
                record["failed"] = "Interrupted by the operator while waiting for the API. The request may be billed."
                write(folder / "run.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
                print(f"\n[run {i}/{a.runs}] interrupted\n  -> {folder}")
                sys.exit(130)
            except Failed as err:
                record["failed"] = str(err)
                write(folder / "run.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
                print(f"[run {i}/{a.runs}] FAILED: {err}\n  -> {folder}")
                worst = 2
                if err.stop:
                    break
                continue
            write(folder / "response.json", json.dumps(reply_object, indent=1, ensure_ascii=False) + "\n")
            r = (files["result"] if files else p["result"])(reply_object, aside)
            steps = [{"result": r, "aside": aside, "attempts": attempts, "added": None}]
            more, unfinished = (None if files else p["further"]), None
            while more:                         # an API that hands a reply over in more than one request
                body_n = more["next"](body, reply_object)
                if body_n is None:
                    break
                n = len(steps) + 1
                if n > more["limit"](a.max_tokens):
                    unfinished = (None, f"the reply called for a further request after {n - 1}, the most this script "
                                        f"sends for one reply under this cap, so it is incomplete")
                    break
                print(f"[run {i}/{a.runs}] the reply goes on in a further request ({n}) ...", file=sys.stderr)
                try:
                    reply_object, aside_n, attempts_n = call_api(p, url, key, body_n, stream, a.timeout)
                except KeyboardInterrupt:
                    unfinished = (130, f"Interrupted by the operator while waiting for request {n} of this reply. The "
                                       f"requests may be billed. What the {n - 1} before it returned is kept.")
                    break
                except Failed as err:
                    unfinished = (err, f"Request {n} of this reply failed, so the reply is incomplete. What the "
                                       f"{n - 1} before it returned is kept.\n{err}")
                    break
                write(folder / f"response_{n}.json", json.dumps(reply_object, indent=1, ensure_ascii=False) + "\n")
                steps.append({"result": p["result"](reply_object, aside_n), "aside": aside_n, "attempts": attempts_n,
                              "added": outline({k: v for k, v in body_n.items() if k not in body})})
            if len(steps) > 1:
                r = more["whole"]([s["result"] for s in steps])
            if unfinished and unfinished[0] is None:
                r = dict(r, note=f"{r['note']}; {unfinished[1]}" if r.get("note") else unfinished[1])
            elif unfinished:
                record["failed"] = unfinished[1]
            reply, tokens = r["text"], dict(r["tokens"])
            tokens.setdefault("output_includes_reasoning", p["reasoning_in_output"])
            write(folder / "reply.txt", reply)
            record["finished_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
            record["response"] = {
                "id": r["id"], "model": r["model"], "attempts": sum(s["attempts"] for s in steps), "finish": r["finish"],
                "stop_reason": r["stop_reason"], "stop_details": r["stop_details"],
                "content_blocks": r["content_blocks"], "tokens": tokens, "usage": r["usage"]}
            if r.get("note"):
                record["response"]["note"] = r["note"]
            if r.get("cost_usd") is not None:
                record["response"]["cost_usd_reported"] = round(r["cost_usd"], 6)
            if r.get("server_tools") is not None:
                record["response"]["server_side_tools"] = r["server_tools"]
            kept_events = [bool(files or p["keep_stream"]) and s["aside"].get("events") is not None for s in steps]
            for n, s in enumerate(steps, 1):
                if kept_events[n - 1]:
                    write(folder / ("stream_events.jsonl" if n == 1 else f"stream_events_{n}.jsonl"),
                          "".join(json.dumps(ev, ensure_ascii=False) + "\n" for ev in s["aside"]["events"]))
            if len(steps) == 1 and kept_events[0]:
                record["response"]["stream_event_counts"] = aside["event_counts"]
            if len(steps) > 1:                  # what each request sent beyond the first one's body, and what it got back
                record["response"]["requests"] = [
                    dict({"request": n, "added_to_the_body": s["added"], "id": s["result"]["id"],
                          "attempts": s["attempts"], "stop_reason": s["result"]["stop_reason"],
                          "content_blocks": s["result"]["content_blocks"], "tokens": s["result"]["tokens"],
                          "usage": s["result"]["usage"]},
                         **({"stream_event_counts": s["aside"]["event_counts"]} if kept_events[n - 1] else {}))
                    for n, s in enumerate(steps, 1)]
            inside = tokens["output_includes_reasoning"]
            line = (f"[run {i}/{a.runs}] stop: {r['stop_reason']}"
                    + (f" after {len(steps)} requests" if len(steps) > 1 else "") + "; "
                    + ("token counts not reported" if tokens["input"] is None and tokens["output"] is None
                       else f"tokens in {tokens['input']}, out {tokens['output']}")
                    + ("" if tokens["reasoning"] is None
                       else f" (of which {p['thought']} {tokens['reasoning']})" if inside
                       else f" plus {p['thought']} {tokens['reasoning']}" if inside is False
                       else f"; {p['thought']} {tokens['reasoning']}")
                    + (f"; cost ${r['cost_usd']:.4f} by the API's count" if r.get("cost_usd") is not None else ""))
            if r.get("note"):
                line += f"\n  Note: {r['note']}"
            if len(steps) > 1:
                line += (f"\n  The reply took {len(steps)} requests. The prompt is {tokens['prompt']} tokens. \"tokens in\" adds "
                         f"up every request's input, and each later request counts the prompt and all before it again.")
            if r["finish"] == "max_tokens":
                line += (f"\n  The reply was cut off at the token cap ({p['thought']} {p['thought_in_cap']} toward it): "
                         f"raise --max-tokens or lower --effort.")
            elif r["finish"] != "complete":
                line += (f"\n  The reply did not finish normally ({r['finish']}); details: {r['stop_details']}"
                         + ("\n  If it is cut off, raise --max-tokens." if str(r["stop_reason"]).startswith("incomplete") else ""))
            try:
                scores, repairs = audit_scores.parse_reply(reply)
                report, summary = audit_scores.audit(scores, str(tpath), "reply.txt", label, repairs)
                write(folder / "scores.json", json.dumps(scores, indent=1, ensure_ascii=False) + "\n")
                write(folder / "audit.md", report)
                record["audit"] = summary
                q = summary["quotations"]
                cal = "not defined" if summary["CAL"] is None else f"{summary['CAL']:.3f}"
                line += (f"\n  {summary['claims']} claims ({summary['forecasts']} forecasts), CAL {cal}; "
                         f"quotations {q['found_on_page']}/{q['looked_up']} found on the page given; "
                         f"{summary['flags']} flag(s), {summary['to_read']} to read")
                if repairs:
                    line += (f"\n  The reply was not valid JSON as returned: {len(repairs)} stray comma(s) dropped to "
                             f"read it ({audit_scores.places(repairs)}). reply.txt is unchanged.")
                worst = max(worst, 1 if summary["flags"] or r["finish"] != "complete" or r.get("flag") else 0)
            except ValueError as err:
                record["audit"] = {"unreadable": str(err)}
                line += f"\n  The reply could not be read as JSON ({err}); see reply.txt."
                worst = 2
            if record.get("failed"):
                line += f"\n  FAILED: {record['failed']}"
                worst = 2
            write(folder / "run.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
            print(line + f"\n  -> {folder}")
            if unfinished and unfinished[0] == 130:
                sys.exit(130)
            if unfinished and isinstance(unfinished[0], Failed) and unfinished[0].stop:
                break
    finally:
        if stored is not None:
            print(f"deleting the upload {stored['id']} ...", file=sys.stderr)
            left = files["delete"](base, key, stored["id"], a.timeout)
            upload["deleted"] = left is None
            if left is not None:
                upload["delete_problem"] = left
                worst = max(worst, 1)
            for folder, record in kept:         # the records now say how the upload ended
                write(folder / "run.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
            if left is None:
                print(f"upload      {stored['id']} deleted from xAI's file store")
            else:
                ends = stored.get("expires_at")
                print(f"upload      NOT DELETED: {left}\n  It is file {stored['id']} in the team's xAI file store"
                      + (f", where it expires on its own at "
                         f"{datetime.datetime.fromtimestamp(ends, datetime.timezone.utc):%Y-%m-%d %H:%M} UTC"
                         if isinstance(ends, (int, float)) and not isinstance(ends, bool) else "")
                      + f". To delete it:\n  curl -X DELETE {base}/files/{stored['id']} "
                        f"-H \"Authorization: Bearer ${p['key_env']}\"")
    sys.exit(worst)


if __name__ == "__main__":
    main()
