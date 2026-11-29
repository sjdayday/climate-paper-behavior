#!/usr/bin/env python3
"""Local stand-in for xAI's POST /v1/responses and its Files endpoints (POST /v1/files,
DELETE /v1/files/{id}), for testing scripts/run_scorer.py offline.

Follows the request and response shapes in xAI's documentation as read on 2026-11-28
(Responses API reference, streaming, reasoning, files, managing files, the file-upload
reference, chat with files, tool usage details, debugging, cost tracking). It is NOT the
API: it proves the script sends what the documentation asks for and reads what the
documentation shows. Where the documentation is silent (error bodies, error events, what
an account without credit gets, the keys of a tool-call item beyond its type and call_id,
the stream events that carry one), the shapes here are guesses and are marked so.

Requests are served on threads, so a reply that has gone silent does not hold up the
request that follows it (the deletion of an upload after a timed-out model call).

usage: standin_xai.py PORT REPLY_DIR LOG.jsonl   (run_tests.py starts it; REPLY_DIR holds the reply fixtures)
Behaviour is chosen by the model name in the request:
  grok-mock-ok            normal reply (reply_good.txt): a reasoning item with a summary and
                          encrypted content, then a message item; usage as on the cost page
  grok-mock-bad           reply_bad.txt
  grok-mock-comma         reply_good.txt with one comma left before a closing brace (reply_comma.txt)
  grok-mock-comma2        the same with a second one before a closing bracket (reply_comma2.txt)
  grok-mock-broken        one stray comma and a missing comma as well: not valid JSON (reply_broken.txt)
  grok-mock-usage2        normal reply; usage spelled prompt_tokens / completion_tokens, with
                          reasoning counted outside completion_tokens
  grok-mock-tools         normal reply; usage reports server-side tool calls and sources
  grok-mock-429           HTTP 429 on the first call, then normal
  grok-mock-credits       HTTP 429 every time with a message about credits (guessed shape)
  grok-mock-403           HTTP 403, every time
  grok-mock-badkey        HTTP 400 whose message echoes part of the key (guessed shape)
  grok-mock-404           HTTP 404 model not found
  grok-mock-422           HTTP 422
  grok-mock-cut           stream closed before response.completed on the first call, then normal
  grok-mock-incomplete    response.completed carrying status incomplete, reason max_output_tokens
  grok-mock-incomplete2   the same with incomplete_details null
  grok-mock-error-event   an error event mid-stream (guessed shape)
  grok-mock-failed        a response with status failed (guessed)
  grok-mock-slow          goes silent for 4 seconds
  grok-mock-html          HTTP 200 with a body that is not JSON

With a file named in the request (an input_file part after the text, by file_id):
  grok-mock-ok            the reply also holds three attachment-search calls (custom_tool_call items,
                          call_id "as_...", names pdf_search and pdf_browse, as on xAI's tool-usage page;
                          the other keys of the item and the stream events for it are guesses)
  grok-mock-nosearch      a file is attached and the model makes no tool call
  grok-mock-websearch     two attachment-search calls and one web_search_call
  grok-mock-xsearch       one attachment-search call and one custom_tool_call with call_id "xs_..."
  grok-mock-old           HTTP 400: the model does not support server-side tools (guessed shape)
  (the error models above behave as they do without a file)

Files endpoints. Behaviour is chosen by a word in the API key:
  UP403     upload refused with HTTP 403        UPNOID   upload reply has no id
  UPECHO    upload refused with HTTP 400 and a message that echoes part of the key (guessed shape)
  UPHTML    upload reply is not JSON            UPSIZE   upload reply reports one byte too many
  UPDROP    connection closed without a reply (the file IS stored)
  DEL500    delete always HTTP 500              DELFLAKY delete HTTP 503 once, then normal
  DELLOST   first delete works but the connection is closed without a reply; then HTTP 404
  DELNO     delete answers 200 with deleted: false      DEL403   delete refused with HTTP 403
An upload must be multipart/form-data with a file part that has a filename; expires_after, when sent,
must come before the file part (documented: HTTP 400 otherwise) and lie between 3600 and 2592000.
"""
import hashlib, json, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT, REPLY_DIR, LOG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
calls = {}
store = {}                                        # file id -> {"bytes", "sha256", "deleted"}
delete_calls = {}
ALLOWED_KEYS = {"model", "input", "max_output_tokens", "reasoning", "store", "stream"}
EFFORTS = ("low", "medium", "high", "xhigh")      # "none" is accepted by grok-4.3 only; no "max", no "minimal"


def problem(body, headers):
    auth = headers.get("authorization", "")
    if not auth.startswith("Bearer ") or len(auth) < 12:
        return 401, "No authorization header or an invalid authorization token was provided."
    for k in ("x-api-key", "anthropic-version"):
        if k in headers:
            return 400, f"test expects no {k} header on an xAI call"
    if "python-urllib" in headers.get("user-agent", "").lower():
        return 403, "test expects a named user-agent"
    extra = sorted(set(body) - ALLOWED_KEYS)
    if extra:
        return 422, f"test expects no other fields; got {extra}"
    if not body.get("model") or not isinstance(body.get("max_output_tokens"), int):
        return 422, "model and an integer max_output_tokens expected"
    if body.get("store") is not False:
        return 422, "test expects store: false"
    if "reasoning" in body:
        eff = body["reasoning"].get("effort")
        if set(body["reasoning"]) != {"effort"}:
            return 422, "test expects reasoning to hold effort only"
        if eff == "none":
            return 400, "Reasoning cannot be disabled for this model."
        if eff not in EFFORTS:
            return 422, f"Invalid reasoning effort: {eff}"
    inp = body.get("input")
    if not (isinstance(inp, list) and len(inp) == 1 and inp[0].get("role") == "user" and set(inp[0]) == {"role", "content"}):
        return 422, "expected input to be exactly one user message"
    content = inp[0]["content"]
    if not (isinstance(content, list) and len(content) in (1, 2) and isinstance(content[0], dict)
            and content[0].get("type") == "input_text" and set(content[0]) == {"type", "text"} and content[0]["text"]):
        return 422, "test expects one input_text part first (no image)"
    if len(content) == 2:
        part = content[1]
        if not (isinstance(part, dict) and part.get("type") == "input_file" and set(part) == {"type", "file_id"}):
            return 422, "test expects the second part to be an input_file part holding a file_id and nothing else"
        held = store.get(part["file_id"])
        if held is None or held["deleted"]:
            return 404, f"File {part['file_id']} not found."                      # guessed
        if "old" in body.get("model", ""):
            return 400, "This model does not support server-side tools, which file attachments require."   # guessed
    return None


def multipart(raw, content_type):
    """[(name, filename or None, part content type or None, bytes)] in the order sent, or None."""
    if not content_type.startswith("multipart/form-data") or "boundary=" not in content_type:
        return None
    boundary = content_type.split("boundary=", 1)[1].strip().strip('"').encode("ascii")
    pieces = raw.split(b"--" + boundary)
    if len(pieces) < 3 or pieces[0] not in (b"", b"\r\n") or not pieces[-1].startswith(b"--"):
        return None
    out = []
    for piece in pieces[1:-1]:
        if not (piece.startswith(b"\r\n") and piece.endswith(b"\r\n") and b"\r\n\r\n" in piece):
            return None
        head, data = piece[2:-2].split(b"\r\n\r\n", 1)
        name = filename = ctype = None
        for line in head.decode("utf-8").split("\r\n"):
            key, _, value = line.partition(":")
            if key.lower() == "content-disposition":
                for bit in value.split(";")[1:]:
                    k, _, v = bit.strip().partition("=")
                    if k == "name":
                        name = v.strip('"')
                    elif k == "filename":
                        filename = v.strip('"')
            elif key.lower() == "content-type":
                ctype = value.strip()
        out.append((name, filename, ctype, data))
    return out


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def chunk(self, text):
        data = text.encode("utf-8")
        self.wfile.write(b"%x\r\n" % len(data) + data + b"\r\n")
        self.wfile.flush()

    def event(self, kind, payload):
        self.seq += 1
        payload = dict(sequence_number=self.seq, type=kind, **payload)
        self.chunk(f"event: {kind}\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n")

    def send_json(self, code, obj, headers=()):
        data = (obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False)).encode("utf-8")
        self.send_response(code)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        for k, v in headers:
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def err(self, code, message, kind="Client specified an invalid argument"):
        return self.send_json(code, {"code": kind, "error": message})        # guessed body shape

    def note(self, entry):
        with open(LOG, "a") as fh:
            fh.write(json.dumps(dict(entry, headers=sorted(k.lower() for k in self.headers.keys()),
                                     user_agent=self.headers.get("user-agent"))) + "\n")

    def authorised(self):
        auth = self.headers.get("authorization", "")
        if not auth.startswith("Bearer ") or len(auth) < 12:
            self.err(401, "No authorization header or an invalid authorization token was provided.")
            return None
        if "python-urllib" in self.headers.get("user-agent", "").lower():
            self.err(403, "test expects a named user-agent")
            return None
        return auth[7:]

    def drop(self):
        """Close the connection without sending a reply."""
        self.close_connection = True
        try:
            self.connection.shutdown(2)
        except OSError:
            pass

    def upload(self, raw):
        parts = multipart(raw, self.headers.get("content-type", ""))
        order = [name for name, _, _, _ in parts] if parts else None
        file_part = next((x for x in parts or [] if x[0] == "file"), None)
        fields = {name: data.decode("utf-8", "replace") for name, filename, _, data in parts or [] if filename is None}
        self.note({"path": self.path, "method": "POST", "content_type": self.headers.get("content-type", "").split(";")[0],
                   "fields_in_order": order, "expires_after": fields.get("expires_after"), "purpose": fields.get("purpose"),
                   "filename": file_part[1] if file_part else None, "part_content_type": file_part[2] if file_part else None,
                   "file_bytes": len(file_part[3]) if file_part else None,
                   "file_sha256": hashlib.sha256(file_part[3]).hexdigest() if file_part else None, "body_bytes": len(raw)})
        key = self.authorised()
        if key is None:
            return
        if parts is None:
            return self.err(415, "test expects multipart/form-data with a boundary")
        if file_part is None or not file_part[1]:
            return self.err(400, "test expects a file part with a filename")
        if set(order) - {"expires_after", "purpose", "file"} or len(order) != len(set(order)):
            return self.err(400, f"test expects only expires_after, purpose and file, once each; got {order}")
        if "expires_after" in order and order.index("expires_after") > order.index("file"):
            return self.err(400, "expires_after must appear before the file field in the multipart body.")
        expires_at = None
        if "expires_after" in fields:
            if not fields["expires_after"].isdigit() or not 3600 <= int(fields["expires_after"]) <= 2592000:
                return self.err(400, "expires_after must be between 3600 and 2592000 seconds.")      # guessed
            expires_at = 1795920000 + int(fields["expires_after"])
        if "UPECHO" in key:
            return self.err(400, f"Incorrect API key provided: {key[:8]}***********************{key[-4:]}. You can obtain an API key from https://console.x.ai.")
        if "UP403" in key:
            return self.err(403, "Your team does not have access to the Files API.", "The caller does not have permission to execute the specified operation")
        fid = f"file_mock{len(store) + 1:04d}-9c1e-4b7a"
        store[fid] = {"bytes": len(file_part[3]), "sha256": hashlib.sha256(file_part[3]).hexdigest(), "deleted": False}
        if "UPDROP" in key:
            return self.drop()
        if "UPHTML" in key:
            return self.send_json(200, "<html><body>gateway says hello</body></html>")
        obj = {"id": fid, "object": "file", "bytes": len(file_part[3]) + (1 if "UPSIZE" in key else 0),
               "created_at": 1795920000, "expires_at": expires_at, "filename": file_part[1], "purpose": fields.get("purpose", "")}
        if "UPNOID" in key:
            del obj["id"]
        return self.send_json(200, obj)

    def do_DELETE(self):
        n = delete_calls[self.path] = delete_calls.get(self.path, 0) + 1
        fid = self.path.rsplit("/", 1)[-1]
        held = store.get(fid)
        self.note({"path": self.path, "method": "DELETE", "call": n, "known": held is not None,
                   "already_deleted": bool(held and held["deleted"])})
        key = self.authorised()
        if key is None:
            return
        if not self.path.startswith("/v1/files/"):
            return self.err(404, f"The requested resource was not found: {self.path}", "Some requested entity was not found")
        if "DELECHO" in key:
            return self.err(400, f"Incorrect API key provided: {key[:8]}***********************{key[-4:]}. You can obtain an API key from https://console.x.ai.")
        if "DEL500" in key:
            return self.err(500, "Internal error.", "Internal server error")
        if "DEL403" in key:
            return self.err(403, "Your API key is not allowed to delete files.", "The caller does not have permission to execute the specified operation")
        if "DELFLAKY" in key and n == 1:
            return self.err(503, "The service is temporarily unavailable.", "Service unavailable")
        if held is None or held["deleted"]:
            return self.err(404, f"File {fid} not found.", "Some requested entity was not found")
        if "DELNO" in key:
            return self.send_json(200, {"id": fid, "object": "file", "deleted": False})
        held["deleted"] = True
        if "DELLOST" in key and n == 1:
            return self.drop()
        return self.send_json(200, {"id": fid, "object": "file", "deleted": True})

    def do_POST(self):
        raw = self.rfile.read(int(self.headers["content-length"]))
        self.seq = -1
        if self.path == "/v1/files":
            return self.upload(raw)
        body = json.loads(raw)
        model = body.get("model", "")
        n = calls[model] = calls.get(model, 0) + 1
        try:
            content = body["input"][0]["content"]
        except (KeyError, IndexError, TypeError):
            content = []
        text = next((p.get("text", "") for p in content if isinstance(p, dict) and p.get("type") == "input_text"), "")
        with open(LOG, "a") as fh:
            fh.write(json.dumps({
                "path": self.path, "model": model, "call": n, "keys": sorted(body),
                "headers": sorted(k.lower() for k in self.headers.keys()), "user_agent": self.headers.get("user-agent"),
                "parts": [p.get("type") for p in content if isinstance(p, dict)], "stream": body.get("stream"),
                "file_ids": [p.get("file_id") for p in content if isinstance(p, dict) and p.get("type") == "input_file"],
                "reasoning": body.get("reasoning"), "store": body.get("store"),
                "max_output_tokens": body.get("max_output_tokens"),
                "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), "text_chars": len(text),
                "body_sha256": hashlib.sha256(raw).hexdigest(), "body_bytes": len(raw),
            }) + "\n")
        if self.path != "/v1/responses":
            return self.err(404, f"The requested resource was not found: {self.path}", "Some requested entity was not found")
        bad = problem(body, {k.lower(): v for k, v in self.headers.items()})
        if bad:
            return self.err(*bad)
        if model == "grok-mock-badkey":
            return self.err(400, "Incorrect API key provided: xai-test***********************fXYZ. You can obtain an API key from https://console.x.ai.")
        if model == "grok-mock-404":
            return self.err(404, "The model grok-mock-404 does not exist or your team does not have access to it.", "Some requested entity was not found")
        if model == "grok-mock-403":
            return self.err(403, "Your API key or team is blocked.", "The caller does not have permission to execute the specified operation")
        if model == "grok-mock-422":
            return self.err(422, "Failed to deserialize the JSON body into the target type")
        if model == "grok-mock-credits":
            return self.err(429, "Your team has either used all available credits or reached its monthly spending limit.", "Some resource has been exhausted")
        if model == "grok-mock-429" and n == 1:
            return self.err(429, "You are sending requests too frequently and have reached the rate limit.", "Some resource has been exhausted")
        if model == "grok-mock-slow" and not body.get("stream"):
            time.sleep(4)
        if model == "grok-mock-html":
            return self.send_json(200, "<html><body>gateway says hello</body></html>")

        fixture = {"grok-mock-bad": "reply_bad.txt", "grok-mock-comma": "reply_comma.txt", "grok-mock-comma2": "reply_comma2.txt",
                   "grok-mock-broken": "reply_broken.txt"}.get(model, "reply_good.txt")
        reply = open(f"{REPLY_DIR}/{fixture}", encoding="utf-8").read()
        status, details, error = "completed", None, None
        if model == "grok-mock-incomplete":
            reply, status, details = reply[:3000], "incomplete", {"reason": "max_output_tokens"}
        if model == "grok-mock-incomplete2":
            reply, status = reply[:3000], "incomplete"
        if model == "grok-mock-failed":
            status, error = "failed", {"code": "internal_error", "message": "The model failed to generate a response."}
        usage = {"input_tokens": 13011, "input_tokens_details": {"cached_tokens": 0}, "output_tokens": 19400,
                 "output_tokens_details": {"reasoning_tokens": 12950}, "total_tokens": 32411,
                 "num_sources_used": 0, "num_server_side_tools_used": 0, "cost_in_usd_ticks": 1424220000}
        if model == "grok-mock-usage2":
            usage = {"prompt_tokens": 13011, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens": 6450,
                     "completion_tokens_details": {"reasoning_tokens": 12950}, "total_tokens": 32411, "num_sources_used": 0}
        if model == "grok-mock-tools":
            usage = dict(usage, num_sources_used=5, num_server_side_tools_used=2)
        tool_items = []
        if len(content) == 2 and status != "failed":          # a file is attached: xAI adds attachment_search
            plan = {"grok-mock-nosearch": [],
                    "grok-mock-websearch": [("as", "pdf_search"), ("web", None), ("as", "pdf_browse")],
                    "grok-mock-xsearch": [("as", "pdf_search"), ("xs", "x_keyword_search")],
                    }.get(model, [("as", "pdf_search"), ("as", "pdf_browse"), ("as", "pdf_search")])
            for k, (kind, name) in enumerate(plan):
                if kind == "web":
                    tool_items.append({"id": f"ws_mock{k}", "type": "web_search_call", "status": "completed",
                                       "action": {"type": "search", "query": "criticism of the paper"}})
                else:                                         # keys other than type and call_id are guesses
                    query = "uncertainty of the trend estimate" if k < 2 else "long query " + "word " * 300
                    tool_items.append({"id": f"ctc_mock{k}", "type": "custom_tool_call", "call_id": f"{kind}_mock{k:02d}",
                                       "name": name, "input": json.dumps({"query": query, "page": k + 1}), "status": "completed"})
            searches = sum(1 for kind, _ in plan if kind == "as")
            usage = dict(usage, num_server_side_tools_used=len(plan),
                         server_side_tool_usage=dict({"SERVER_SIDE_TOOL_ATTACHMENT_SEARCH": searches} if searches else {},
                                                     **({"SERVER_SIDE_TOOL_WEB_SEARCH": 1} if ("web", None) in plan else {}),
                                                     **({"SERVER_SIDE_TOOL_X_SEARCH": 1} if ("xs", "x_keyword_search") in plan else {})))
        eff = (body.get("reasoning") or {}).get("effort")
        base = {"id": "resp_mockx01", "object": "response", "created_at": 1795920000, "completed_at": None, "status": "in_progress",
                "background": False, "error": None, "incomplete_details": None, "instructions": None,
                "max_output_tokens": body.get("max_output_tokens"), "metadata": {}, "model": model + "-1107", "output": [],
                "parallel_tool_calls": True, "previous_response_id": None, "reasoning": {"effort": eff, "summary": None},
                "service_tier": "default", "store": False, "temperature": 1.0, "text": {"format": {"type": "text"}},
                "tool_choice": "auto", "tools": [], "top_logprobs": 0, "top_p": 0.95, "truncation": "disabled", "usage": None, "user": None}
        summary = "Reading the abstract and conclusions, then tracing each claim to its support."
        reasoning_item = {"id": "", "type": "reasoning", "status": "completed",
                          "summary": [{"type": "summary_text", "text": summary}], "encrypted_content": "gAAAA" + "x" * 4000}
        message_item = {"id": "msg_mockx01", "type": "message", "role": "assistant",
                        "status": "completed" if status == "completed" else "incomplete",
                        "content": [{"type": "output_text", "text": reply, "logprobs": [], "annotations": []}]}
        final = dict(base, status=status, incomplete_details=details, error=error, completed_at=1795920555,
                     output=[] if status == "failed" else [reasoning_item] + tool_items + [message_item],
                     usage=None if status == "failed" else usage)

        if not body.get("stream"):
            return self.send_json(200, final)

        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.send_header("transfer-encoding", "chunked")
        self.end_headers()
        self.event("response.created", {"response": base})
        self.event("response.in_progress", {"response": base})
        if model == "grok-mock-slow":
            time.sleep(4)
        if status == "failed":
            self.event("response.failed", {"response": final})
            self.wfile.write(b"0\r\n\r\n")
            return
        self.event("response.output_item.added", {"output_index": 0, "item": dict(reasoning_item, summary=[], status="in_progress")})
        self.event("response.reasoning_summary_part.added", {"item_id": "", "output_index": 0, "summary_index": 0, "part": {"type": "summary_text", "text": ""}})
        for i in range(0, len(summary), 23):
            self.event("response.reasoning_summary_text.delta", {"delta": summary[i:i + 23], "item_id": "", "output_index": 0, "summary_index": 0})
        self.event("response.reasoning_summary_text.done", {"text": summary, "item_id": "", "output_index": 0, "summary_index": 0})
        self.event("response.reasoning_summary_part.done", {"item_id": "", "output_index": 0, "summary_index": 0, "part": {"type": "summary_text", "text": summary}})
        self.event("response.output_item.done", {"output_index": 0, "item": reasoning_item})
        for k, item in enumerate(tool_items):                 # event names for tool calls are guesses (OpenAI's)
            self.event("response.output_item.added", {"output_index": 1 + k, "item": dict(item, status="in_progress")})
            if item["type"] == "custom_tool_call":
                self.event("response.custom_tool_call_input.delta", {"item_id": item["id"], "output_index": 1 + k, "delta": item["input"]})
                self.event("response.custom_tool_call_input.done", {"item_id": item["id"], "output_index": 1 + k, "input": item["input"]})
            self.event("response.output_item.done", {"output_index": 1 + k, "item": item})
        mi = 1 + len(tool_items)
        self.event("response.output_item.added", {"output_index": mi, "item": dict(message_item, status="in_progress", content=[])})
        self.event("response.content_part.added", {"item_id": "msg_mockx01", "output_index": mi, "content_index": 0,
                                                   "part": {"type": "output_text", "text": "", "logprobs": [], "annotations": []}})
        step = 89
        for i in range(0, len(reply), step):
            self.event("response.output_text.delta", {"delta": reply[i:i + step], "item_id": "msg_mockx01", "output_index": mi,
                                                      "content_index": 0, "logprobs": []})
            if i == step * 7 and n == 1 and model == "grok-mock-error-event":
                self.event("error", {"code": "internal_error", "message": "mock stream error", "param": None})
                self.wfile.write(b"0\r\n\r\n")
                return
            if i == step * 7 and n == 1 and model == "grok-mock-cut":
                self.wfile.write(b"0\r\n\r\n")
                return
        self.event("response.output_text.done", {"text": reply, "item_id": "msg_mockx01", "output_index": mi, "content_index": 0, "logprobs": []})
        self.event("response.content_part.done", {"item_id": "msg_mockx01", "output_index": mi, "content_index": 0, "part": message_item["content"][0]})
        self.event("response.output_item.done", {"output_index": mi, "item": message_item})
        self.event("response.completed", {"response": final})        # no [DONE]: this event ends the stream
        self.wfile.write(b"0\r\n\r\n")


ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
