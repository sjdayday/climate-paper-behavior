#!/usr/bin/env python3
"""Local stand-in for Anthropic's POST /v1/messages, for testing scripts/run_scorer.py offline.

Follows the request and response shapes in Anthropic's documentation (Messages API,
PDF support, streaming, thinking) as read on 2026-11-28. It is NOT the API: it proves
the script sends what the documentation asks for and reads what the documentation shows.

usage: standin_anthropic.py PORT REPLY_DIR LOG.jsonl   (run_tests.py starts it; REPLY_DIR holds the reply fixtures)
Behaviour is chosen by the model name in the request:
  mock-ok            normal reply (reply_good.txt)
  mock-bad           reply_bad.txt
  mock-529           HTTP 529 on the first call, then normal
  mock-stream-error  overloaded_error event mid-stream on the first call, then normal
  mock-cut           stream closed before message_stop on the first call, then normal
  mock-always-529    HTTP 529 every time
  mock-max           stop_reason max_tokens, reply cut short
  mock-refusal       stop_reason refusal with stop_details
  mock-400           HTTP 400 invalid_request_error
  mock-slow          goes silent for 4 seconds
"""
import base64, hashlib, json, sys, time
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT, REPLY_DIR, LOG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
calls = {}


def problem(body, headers):
    """Mirror the documented reasons for a 400/401 that matter to this script."""
    if not headers.get("x-api-key"):
        return 401, "authentication_error", "x-api-key header is required"
    if headers.get("anthropic-version") != "2023-06-01":
        return 400, "invalid_request_error", "anthropic-version header missing or unknown"
    for k in ("temperature", "top_p", "top_k"):
        if k in body:
            return 400, "invalid_request_error", f"{k}: sampling parameters are not supported on this model"
    th = body.get("thinking")
    if th is not None and th.get("type") in ("enabled",):
        return 400, "invalid_request_error", "thinking.type.enabled is not supported; use adaptive"
    if "budget_tokens" in (th or {}):
        return 400, "invalid_request_error", "thinking.budget_tokens is not supported"
    eff = (body.get("output_config") or {}).get("effort")
    if eff is not None and eff not in ("low", "medium", "high", "xhigh", "max"):
        return 400, "invalid_request_error", "output_config.effort: invalid value"
    if not isinstance(body.get("max_tokens"), int) or not body.get("model"):
        return 400, "invalid_request_error", "model and max_tokens are required"
    msgs = body.get("messages")
    if not (isinstance(msgs, list) and len(msgs) == 1 and msgs[0].get("role") == "user"):
        return 400, "invalid_request_error", "expected exactly one user message"
    content = msgs[0].get("content")
    if not isinstance(content, list) or content[-1].get("type") != "text":
        return 400, "invalid_request_error", "content must be a list ending in a text block"
    for b in content[:-1]:
        src = b.get("source", {})
        if b.get("type") != "document" or src.get("type") != "base64" or src.get("media_type") != "application/pdf":
            return 400, "invalid_request_error", "document block malformed"
        if not base64.b64decode(src["data"]).startswith(b"%PDF"):
            return 400, "invalid_request_error", "document is not a PDF"
    if "system" in body or "tools" in body:
        return 400, "invalid_request_error", "test expects no system prompt and no tools"
    return None


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def chunk(self, text):
        data = text.encode("utf-8")
        self.wfile.write(b"%x\r\n" % len(data) + data + b"\r\n")
        self.wfile.flush()

    def event(self, kind, payload):
        payload = dict(type=kind, **payload)
        self.chunk(f"event: {kind}\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n")

    def send_json(self, code, obj):
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        raw = self.rfile.read(int(self.headers["content-length"]))
        body = json.loads(raw)
        model = body.get("model", "")
        n = calls[model] = calls.get(model, 0) + 1
        content = body.get("messages", [{}])[0].get("content", [])
        pdfs = [b for b in content if isinstance(b, dict) and b.get("type") == "document"]
        text = content[-1].get("text", "") if content and isinstance(content[-1], dict) else ""
        with open(LOG, "a") as fh:
            fh.write(json.dumps({
                "path": self.path, "model": model, "call": n, "keys": sorted(body),
                "headers": sorted(k.lower() for k in self.headers.keys()),
                "blocks": [b.get("type") for b in content], "stream": body.get("stream"),
                "output_config": body.get("output_config"), "thinking": body.get("thinking"),
                "max_tokens": body.get("max_tokens"),
                "pdf_sha256": [hashlib.sha256(base64.b64decode(b["source"]["data"])).hexdigest() for b in pdfs],
                "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), "text_chars": len(text),
                "body_sha256": hashlib.sha256(raw).hexdigest(),
                "version": self.headers.get("anthropic-version"), "content_type": self.headers.get("content-type"),
            }) + "\n")
        bad = problem(body, {k.lower(): v for k, v in self.headers.items()})
        if self.path != "/v1/messages":
            return self.send_json(404, {"type": "error", "error": {"type": "not_found_error", "message": "no such path"}})
        if bad:
            return self.send_json(bad[0], {"type": "error", "error": {"type": bad[1], "message": bad[2]}})
        if model == "mock-400":
            return self.send_json(400, {"type": "error", "error": {"type": "invalid_request_error", "message": "model: mock-400 is not a model"}})
        if model == "mock-always-529" or (model == "mock-529" and n == 1):
            return self.send_json(529, {"type": "error", "error": {"type": "overloaded_error", "message": "Overloaded"}})

        reply = open(f"{REPLY_DIR}/{'reply_bad.txt' if model == 'mock-bad' else 'reply_good.txt'}", encoding="utf-8").read()
        stop, details = "end_turn", None
        if model == "mock-max":
            reply, stop = reply[:3000], "max_tokens"
        if model == "mock-refusal":
            reply, stop, details = "", "refusal", {"category": "test"}
        usage_in = {"input_tokens": 54321, "output_tokens": 1, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0}
        usage_out = {"output_tokens": 9876, "output_tokens_details": {"thinking_tokens": 4321}}
        head = {"id": "msg_mock01", "type": "message", "role": "assistant", "model": model,
                "stop_reason": None, "stop_sequence": None}
        thinking = {"type": "thinking", "thinking": "", "signature": "EqMOCK=="}

        if not body.get("stream"):
            msg = dict(head, content=[thinking] + ([{"type": "text", "text": reply}] if reply else []),
                       stop_reason=stop, usage=dict(usage_in, **usage_out))
            if details:
                msg["stop_details"] = details
            return self.send_json(200, msg)

        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.send_header("transfer-encoding", "chunked")
        self.end_headers()
        self.event("message_start", {"message": dict(head, content=[], usage=usage_in)})
        self.event("content_block_start", {"index": 0, "content_block": {"type": "thinking", "thinking": "", "signature": ""}})
        self.event("content_block_delta", {"index": 0, "delta": {"type": "thinking_delta", "thinking": ""}})
        self.event("content_block_delta", {"index": 0, "delta": {"type": "signature_delta", "signature": "EqMOCK=="}})
        self.event("content_block_stop", {"index": 0})
        self.event("ping", {})
        if model == "mock-slow":
            time.sleep(4)                                    # silence longer than the test's --timeout
        if reply:
            self.event("content_block_start", {"index": 1, "content_block": {"type": "text", "text": ""}})
            step = 97                                        # odd size: splits words and non-ASCII runs anywhere
            for i in range(0, len(reply), step):
                self.event("content_block_delta", {"index": 1, "delta": {"type": "text_delta", "text": reply[i:i + step]}})
                if i == step * 5:
                    self.chunk(": keep-alive comment\n\n")
                    self.event("some_future_event", {"note": "unknown event types must be ignored"})
                if i == step * 8 and model == "mock-stream-error" and n == 1:
                    self.event("error", {"error": {"type": "overloaded_error", "message": "Overloaded"}})
                    self.wfile.write(b"0\r\n\r\n")
                    return
                if i == step * 8 and model == "mock-cut" and n == 1:
                    self.wfile.write(b"0\r\n\r\n")
                    return
            self.event("content_block_stop", {"index": 1})
        delta = {"stop_reason": stop, "stop_sequence": None}
        if details:
            delta["stop_details"] = details
        self.event("message_delta", {"delta": delta, "usage": usage_out})
        self.event("message_stop", {})
        self.wfile.write(b"0\r\n\r\n")


HTTPServer(("127.0.0.1", PORT), H).serve_forever()
