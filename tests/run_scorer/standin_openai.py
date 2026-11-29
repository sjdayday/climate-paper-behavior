#!/usr/bin/env python3
"""Local stand-in for OpenAI's POST /v1/responses, for testing scripts/run_scorer.py offline.

Follows the request and response shapes in OpenAI's documentation as read on 2026-11-28
(file inputs guide, reasoning guide, streaming-events reference, error-codes guide, the
create-a-response reference). It is NOT the API: it proves the script sends what the
documentation asks for and reads what the documentation shows.

usage: standin_openai.py PORT REPLY_DIR LOG.jsonl   (run_tests.py starts it; REPLY_DIR holds the reply fixtures)
Behaviour is chosen by the model name in the request:
  gpt-mock-ok            normal reply (reply_good.txt): a reasoning item, then a message item
  gpt-mock-bad           reply_bad.txt
  gpt-mock-503           HTTP 503 server_is_overloaded on the first call (Retry-After: 40), then normal
  gpt-mock-429           HTTP 429 rate_limit_exceeded on the first call (no Retry-After), then normal
  gpt-mock-quota         HTTP 429 with code insufficient_quota, every time
  gpt-mock-spend         HTTP 429 with code project_spend_limit_exceeded, every time
  gpt-mock-401           HTTP 401 whose message echoes part of the key, as the real API does
  gpt-mock-stream-error  error event (server_error) mid-stream on the first call, then normal
  gpt-mock-stream-quota  error event (insufficient_quota) mid-stream
  gpt-mock-cut           stream closed before a terminal event on the first call, then normal
  gpt-mock-failed        response.failed / status failed (server_error) on the first call, then normal
  gpt-mock-always-503    HTTP 503 every time
  gpt-mock-max           response.incomplete, reason max_output_tokens, partial text in output
  gpt-mock-max-empty     response.incomplete with output [] (as in the reference example); text only in deltas
  gpt-mock-filter        response.incomplete, reason content_filter
  gpt-mock-refusal       completed, message holds a refusal part and no output_text
  gpt-mock-400           HTTP 400 invalid_request_error
  gpt-mock-queued        HTTP 200 with status queued (not expected from an ordinary request)
  gpt-mock-html          HTTP 200 with a body that is not JSON
  gpt-mock-slow          goes silent for 4 seconds (before replying, or mid-stream)
  gpt-mock-noevent       normal reply, stream sent as bare data: lines, two-part text, [DONE] at the end
"""
import base64, hashlib, json, sys, time
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT, REPLY_DIR, LOG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
calls = {}
ALLOWED_KEYS = {"model", "input", "max_output_tokens", "reasoning", "store", "stream"}
EFFORTS = ("low", "medium", "high", "xhigh", "max")          # gpt-6.2-astra / -sol: "none" is rejected


def problem(body, headers):
    """Mirror the documented reasons for a 400/401 that matter to this script."""
    auth = headers.get("authorization", "")
    if not auth.startswith("Bearer ") or len(auth) < 12:
        return 401, "invalid_request_error", "invalid_api_key", "Incorrect API key provided."
    for k in ("x-api-key", "anthropic-version"):
        if k in headers:
            return 400, "invalid_request_error", None, f"test expects no {k} header on an OpenAI call"
    for k in ("temperature", "top_p", "top_logprobs"):
        if k in body:
            return 400, "invalid_request_error", "unsupported_parameter", f"Unsupported parameter: '{k}' is not supported with this model."
    extra = sorted(set(body) - ALLOWED_KEYS)
    if extra:
        return 400, "invalid_request_error", None, f"test expects no other fields; got {extra}"
    if not body.get("model") or not isinstance(body.get("max_output_tokens"), int):
        return 400, "invalid_request_error", None, "model and an integer max_output_tokens expected"
    if body.get("store") is not False:
        return 400, "invalid_request_error", None, "test expects store: false"
    eff = (body.get("reasoning") or {}).get("effort")
    if "reasoning" in body and (set(body["reasoning"]) != {"effort"} or eff not in EFFORTS):
        return 400, "invalid_request_error", "unsupported_value", f"Unsupported value: 'reasoning.effort' does not support '{eff}' with this model."
    inp = body.get("input")
    if not (isinstance(inp, list) and len(inp) == 1 and inp[0].get("role") == "user" and set(inp[0]) == {"role", "content"}):
        return 400, "invalid_request_error", None, "expected input to be exactly one user message"
    content = inp[0]["content"]
    if not isinstance(content, list) or not content or content[-1].get("type") != "input_text" \
            or set(content[-1]) != {"type", "text"} or not content[-1]["text"]:
        return 400, "invalid_request_error", None, "content must be a list ending in an input_text part"
    for part in content[:-1]:
        if part.get("type") != "input_file" or set(part) != {"type", "filename", "file_data"}:
            return 400, "invalid_request_error", None, "input_file part malformed (want type, filename, file_data)"
        head, _, data = part["file_data"].partition(",")
        if head != "data:application/pdf;base64" or not part["filename"].lower().endswith(".pdf"):
            return 400, "invalid_request_error", None, "file_data must be a data:application/pdf;base64, URL with a .pdf filename"
        if not base64.b64decode(data, validate=True).startswith(b"%PDF"):
            return 400, "invalid_request_error", None, "file is not a PDF"
    if len(content) > 2:
        return 400, "invalid_request_error", None, "test expects at most one file"
    return None


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def chunk(self, text):
        data = text.encode("utf-8")
        self.wfile.write(b"%x\r\n" % len(data) + data + b"\r\n")
        self.wfile.flush()

    def event(self, kind, payload, bare=False):
        self.seq += 1
        payload = dict(type=kind, **payload, sequence_number=self.seq)
        self.chunk(("" if bare else f"event: {kind}\n") + f"data: {json.dumps(payload, ensure_ascii=False)}\n\n")

    def send_json(self, code, obj, headers=()):
        data = (obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False)).encode("utf-8")
        self.send_response(code)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        for k, v in headers:
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def err(self, code, kind, ecode, message, headers=()):
        return self.send_json(code, {"error": {"message": message, "type": kind, "param": None, "code": ecode}}, headers)

    def do_POST(self):
        raw = self.rfile.read(int(self.headers["content-length"]))
        body = json.loads(raw)
        model = body.get("model", "")
        n = calls[model] = calls.get(model, 0) + 1
        self.seq = -1
        try:
            content = body["input"][0]["content"]
        except (KeyError, IndexError, TypeError):
            content = []
        files = [p for p in content if isinstance(p, dict) and p.get("type") == "input_file"]
        text = content[-1].get("text", "") if content and isinstance(content[-1], dict) else ""
        with open(LOG, "a") as fh:
            fh.write(json.dumps({
                "path": self.path, "model": model, "call": n, "keys": sorted(body),
                "headers": sorted(k.lower() for k in self.headers.keys()),
                "parts": [p.get("type") for p in content], "stream": body.get("stream"),
                "reasoning": body.get("reasoning"), "store": body.get("store"),
                "max_output_tokens": body.get("max_output_tokens"),
                "filenames": [p.get("filename") for p in files],
                "pdf_sha256": [hashlib.sha256(base64.b64decode(p["file_data"].partition(",")[2])).hexdigest() for p in files],
                "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), "text_chars": len(text),
                "body_sha256": hashlib.sha256(raw).hexdigest(),
            }) + "\n")
        if self.path != "/v1/responses":
            return self.err(404, "invalid_request_error", None, f"Invalid URL (POST {self.path})")
        if model == "gpt-mock-401":
            return self.err(401, "invalid_request_error", "invalid_api_key",
                            "Incorrect API key provided: sk-proj-********************************6789. "
                            "You can find your API key at https://platform.openai.com/account/api-keys.")
        bad = problem(body, {k.lower(): v for k, v in self.headers.items()})
        if bad:
            return self.err(*bad)
        if model == "gpt-mock-400":
            return self.err(400, "invalid_request_error", "model_not_found", "The model 'gpt-mock-400' does not exist or you do not have access to it.")
        if model == "gpt-mock-always-503" or (model == "gpt-mock-503" and n == 1):
            return self.err(503, "service_unavailable_error", "server_is_overloaded", "The engine is currently overloaded, please try again later.",
                            [("retry-after", "40")] if model == "gpt-mock-503" else [])
        if model == "gpt-mock-429" and n == 1:
            return self.err(429, "rate_limit_error", "rate_limit_exceeded", "Rate limit reached for requests. You are sending requests too quickly.")
        if model == "gpt-mock-quota":
            return self.err(429, "insufficient_quota", "insufficient_quota", "You exceeded your current quota, please check your plan and billing details.",
                            [("retry-after", "5")])
        if model == "gpt-mock-spend":
            return self.err(429, "rate_limit_error", "project_spend_limit_exceeded", "This project has reached its spend limit.")
        if model == "gpt-mock-slow" and not body.get("stream"):
            time.sleep(4)                                    # nothing at all for longer than the test's --timeout
        if model == "gpt-mock-html":
            return self.send_json(200, "<html><body>gateway says hello</body></html>")

        reply = open(f"{REPLY_DIR}/{'reply_bad.txt' if model == 'gpt-mock-bad' else 'reply_good.txt'}", encoding="utf-8").read()
        status, details, error = "completed", None, None
        if model in ("gpt-mock-max", "gpt-mock-max-empty"):
            reply, status, details = reply[:3000], "incomplete", {"reason": "max_output_tokens"}
        if model == "gpt-mock-filter":
            reply, status, details = reply[:500], "incomplete", {"reason": "content_filter"}
        failed = model == "gpt-mock-failed" and n == 1
        if failed:
            status, error = "failed", {"code": "server_error", "message": "The model failed to generate a response."}
        if model == "gpt-mock-queued":
            status = "queued"
        usage = {"input_tokens": 61234, "input_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0},
                 "output_tokens": 15432, "output_tokens_details": {"reasoning_tokens": 11008}, "total_tokens": 76666}
        base = {"id": "resp_mock01", "object": "response", "created_at": 1795910400, "status": "in_progress",
                "background": False, "error": None, "incomplete_details": None, "instructions": None,
                "max_output_tokens": body.get("max_output_tokens"), "model": model + "-2026-11-01", "output": [],
                "parallel_tool_calls": True, "previous_response_id": None,
                "reasoning": {"effort": (body.get("reasoning") or {}).get("effort", "medium"), "summary": None},
                "service_tier": "default", "store": False, "temperature": 1.0, "text": {"format": {"type": "text"}},
                "tool_choice": "auto", "tools": [], "top_p": 1.0, "truncation": "disabled", "usage": None, "metadata": {}}
        reasoning_item = {"id": "rs_mock01", "type": "reasoning", "summary": []}
        if model == "gpt-mock-refusal":
            parts = [{"type": "refusal", "refusal": "I can't help with that."}]
        elif model == "gpt-mock-noevent":
            half = len(reply) // 2
            parts = [{"type": "output_text", "annotations": [], "logprobs": [], "text": reply[:half]},
                     {"type": "output_text", "annotations": [], "logprobs": [], "text": reply[half:]}]
        else:
            parts = [{"type": "output_text", "annotations": [], "logprobs": [], "text": reply}]
        message_item = {"id": "msg_mock01", "type": "message", "status": "completed" if status == "completed" else "incomplete",
                        "role": "assistant", "content": parts}
        final = dict(base, status=status, incomplete_details=details, error=error,
                     output=[] if (failed or model in ("gpt-mock-max-empty", "gpt-mock-queued")) else [reasoning_item, message_item],
                     usage=None if (failed or model == "gpt-mock-max-empty") else usage)

        if not body.get("stream"):
            return self.send_json(200, final)

        bare = model == "gpt-mock-noevent"
        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.send_header("transfer-encoding", "chunked")
        self.end_headers()
        self.event("response.created", {"response": base}, bare)
        self.event("response.in_progress", {"response": base}, bare)
        if model == "gpt-mock-slow":
            time.sleep(4)                                    # headers and two events sent, then silence
        if model == "gpt-mock-queued":
            self.event("response.queued", {"response": dict(base, status="queued")}, bare)
            self.wfile.write(b"0\r\n\r\n")
            return
        if failed:
            self.event("response.failed", {"response": final}, bare)
            self.wfile.write(b"0\r\n\r\n")
            return
        self.event("response.output_item.added", {"output_index": 0, "item": reasoning_item}, bare)
        self.chunk(": keep-alive comment\n\n")
        self.event("response.output_item.done", {"output_index": 0, "item": reasoning_item}, bare)
        self.event("response.output_item.added", {"output_index": 1, "item": dict(message_item, status="in_progress", content=[])}, bare)
        for ci, part in enumerate(parts):
            self.event("response.content_part.added", {"item_id": "msg_mock01", "output_index": 1, "content_index": ci,
                                                       "part": dict(part, **({"text": ""} if "text" in part else {"refusal": ""}))}, bare)
            if part["type"] == "refusal":
                self.event("response.refusal.delta", {"item_id": "msg_mock01", "output_index": 1, "content_index": ci, "delta": part["refusal"]}, bare)
                self.event("response.refusal.done", {"item_id": "msg_mock01", "output_index": 1, "content_index": ci, "refusal": part["refusal"]}, bare)
                continue
            step = 97                                        # odd size: splits words and non-ASCII runs anywhere
            for i in range(0, len(part["text"]), step):
                self.event("response.output_text.delta", {"item_id": "msg_mock01", "output_index": 1, "content_index": ci,
                                                          "delta": part["text"][i:i + step], "logprobs": []}, bare)
                if i == step * 5:
                    self.event("response.some_future_event", {"note": "unknown event types must be ignored"}, bare)
                if i == step * 8 and n == 1 and model in ("gpt-mock-stream-error", "gpt-mock-stream-quota"):
                    code = "server_error" if model == "gpt-mock-stream-error" else "insufficient_quota"
                    self.event("error", {"code": code, "message": f"mock {code}", "param": None}, bare)
                    self.wfile.write(b"0\r\n\r\n")
                    return
                if i == step * 8 and model == "gpt-mock-cut" and n == 1:
                    self.wfile.write(b"0\r\n\r\n")
                    return
            self.event("response.output_text.done", {"item_id": "msg_mock01", "output_index": 1, "content_index": ci,
                                                     "text": part["text"], "logprobs": []}, bare)
            self.event("response.content_part.done", {"item_id": "msg_mock01", "output_index": 1, "content_index": ci, "part": part}, bare)
        self.event("response.output_item.done", {"output_index": 1, "item": message_item}, bare)
        self.event({"completed": "response.completed", "incomplete": "response.incomplete"}[status], {"response": final}, bare)
        if bare:
            self.chunk("data: [DONE]\n\n")
        self.wfile.write(b"0\r\n\r\n")


HTTPServer(("127.0.0.1", PORT), H).serve_forever()
