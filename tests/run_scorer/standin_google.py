#!/usr/bin/env python3
"""Local stand-in for the Gemini API's generateContent (POST /v1beta/models/MODEL:generateContent and
POST /v1beta/models/MODEL:streamGenerateContent?alt=sse), for testing scripts/run_scorer.py offline.

Follows the request and response shapes in Google's documentation as read on 2026-11-29 (the
generateContent and streamGenerateContent reference, document processing, thinking, thought signatures,
long decode, the guide to gemini-4-carbon, token counting, API errors, troubleshooting, billing, logs,
safety settings). It is NOT the API: it proves the script sends what the documentation asks for and reads
what the documentation shows.

Where the documentation is silent, the shapes here are guesses:
  - the bytes of a streamed reply. The reference says only that the reply is streamed and lists for it the
    fields of an unstreamed reply, and Google's examples ask for it with ?alt=sse. Here each chunk is one
    "data:" line holding a whole response object, followed by an empty line; lines end in CR LF, and
    nothing marks the end;
  - which chunk carries what. Here usageMetadata, modelVersion and responseId come in every chunk, the
    counts grow, the responseId stays the same, and finishReason comes in the last. (Documented: a thought
    signature may come "in a part with an empty text content part".)
  - an error in the middle of a stream: here a "data:" line holding the body of an HTTP error;
  - an error body under HTTP 200;
  - the reply to a request that has no key, and the wording of every error message except those for an
    invalid key and for a key reported as leaked, which are documented, and that for a malformed model
    name, which is as the API sent it (below);
  - what a candidate holds when its text is withheld, or when every token went to thinking and the reply
    ended with MAX_TOKENS: here, no content. (A request that is all thinking and ends with CONTINUATION
    holds one part with empty text: documented, and so it was live.)

What a live reply has shown since. Steve's first run was a streamed reply from gemini-4-neon (run stamp
20261130T010434Z), and an attempt before it was refused over the model name (20261130T005429Z).
  - The stream was as guessed above in everything the script reads: 295 chunks, each with candidates,
    usageMetadata, modelVersion and responseId; counts that are running totals, with thoughtsTokenCount
    whole from the first chunk on; one responseId throughout; and a last chunk with the finishReason and one
    part holding empty text and the thought signature. Each candidate had "index": 0.
  - usageMetadata also held candidatesTokensDetails and serviceTier, which the reference lists. They are
    sent here now, in the order they came.
  - The thought signature was 207,988 characters long. The one here is now as long.
  - modelVersion was the id that was sent. Here "-001" is still added to it, so that the tests can tell the
    reply's value from the request's.
  - The name "Hydrogen" got HTTP 400 INVALID_ARGUMENT, with no details and the message sent here for a
    malformed name. Which names the API finds malformed is not documented. Here: any name with a
    character other than a lower-case letter, a digit, ".", "_" or "-".
  - A second reply, for LS11 (20261130T012126Z), ended at the cap of 65,536 tokens with MAX_TOKENS. Its
    last chunk was as gemini-mock-max has it: the finishReason, a continuationToken beside it, and the
    part with empty text and the thought signature. The token was 349,708 characters long, and the
    tokens here are now as long.
  - A third reply, LS11 again with a cap of 131,072 (20261130T021303Z), took two requests, and the
    gemini-mock-long models now follow it where they can.
    The first request was all thinking. Its stream was two chunks, each with one part of empty text and a
    continuationToken; the second had the finishReason CONTINUATION and a token of its own, the one to
    send. usageMetadata had no candidatesTokenCount (Google's guide shows one of 0), thoughtsTokenCount
    was 65,536, and no thought signature came.
    The second request, sent with that token, had a responseId of its own. Its stream was five chunks:
    one with empty text, three with the reply's text in pieces of some 5,000 tokens, each of those four
    with a continuationToken of its own, longer each time (checkpoints); and a last one with the
    finishReason STOP, no token, and the part with empty text and the thought signature (670,592
    characters). Its promptTokenCount was the first request's, plus the first request's thinking, plus
    17. It reported no cachedContentTokenCount.
Not seen live, and still as guessed or as documented: an unstreamed reply, the bytes around the chunks
(the script does not keep them), every other error, every ending but STOP, MAX_TOKENS and CONTINUATION, a
request that ends with CONTINUATION after part of the reply's text, a reply in three requests or more, and
a further request that fails.

A reply that takes more than one request ("long decode": the gemini-mock-long models) follows Google's
long-decode guide as read on 2026-11-29 and the loop in Google's SDK (google-genai 2.30.1), which the guide
gives as the reference, and since 2026-11-30 the live reply in two requests described above. Documented:
with a cap above 65,536 a reply that reaches that limit ends with CONTINUATION and a token; the next
request is the same one with the token added; each request reports its own counts, and a later one counts
the prompt and all generated before it as its input; a request that is all thinking returns one part with
empty text; a stream may carry a token before its end (a checkpoint), on gemini-4-neon from 65,536 tokens
on and then every 5,000. As the live reply had it, with a cap above 65,536: a token in every chunk of a
stream but the last, and in the last only when the request ends with CONTINUATION (or MAX_TOKENS, as in
the reply before it); the text in a few large chunks after a first chunk with none; no
candidatesTokenCount for a request that is all thinking; a responseId for each request; 17 tokens more in
a later request's input than the prompt and all before it; and no cachedContentTokenCount, though the
guide says the repeated input is billed at the cached rate. Guessed: what a request holds that ends with
CONTINUATION after part of the reply's text (here the text, then a part with empty text and a thought
signature, as the live reply that ended with MAX_TOKENS had), an unstreamed reply in more than one
request, and the answer to a token the API did not give. A checkpoint's token gets that answer here too,
because the script has no business sending one; the API takes one, to take a dropped stream up again.
That a further request must be the first one with nothing but the token added is a rule of Google's guide,
and here a request that breaks it is refused.

Requests are served on threads, so a reply that has gone silent does not hold up the request after it.

usage: standin_google.py PORT REPLY_DIR LOG.jsonl   (run_tests.py starts it; REPLY_DIR holds the reply fixtures)
Behaviour is chosen by the model name in the URL:
  gemini-mock-ok            normal reply (reply_good.txt), finishReason STOP. Streamed: the text in pieces, then
                            a part with empty text and a thought signature. Unstreamed: one part with both
  gemini-mock-bad           reply_bad.txt
  gemini-mock-carbon        normal reply from a model with two documented limits of gemini-4-carbon: no "xhigh",
                            and HTTP 400 for an unstreamed request whose maxOutputTokens is above 32,768
  gemini-mock-nothink       normal reply with no thoughtsTokenCount and no thought signature
  gemini-mock-usage         normal reply whose candidatesTokenCount includes the thinking, which is not as documented
  gemini-mock-odd           normal reply with things around it that are not as documented, and with a thought
                            summary, which the script did not ask for. Streamed: chunks whose candidates, content
                            or parts are not what they should be. Unstreamed: a candidate that is not an object
                            before the real one, and usageMetadata that is not an object
  gemini-mock-503           HTTP 503 UNAVAILABLE on the first call, then normal (so is gemini-mock-503-again)
  gemini-mock-429           HTTP 429 RESOURCE_EXHAUSTED on the first call, then normal
  gemini-mock-504           HTTP 504 DEADLINE_EXCEEDED on the first call, then normal
  gemini-mock-always-503    HTTP 503 every time
  gemini-mock-quota         HTTP 429 RESOURCE_EXHAUSTED every time: a daily quota or a spend limit, which the
                            documentation gives the same code as a rate limit
  gemini-mock-402           HTTP 402 every time: the prepaid credit is used up
  gemini-mock-badkey        HTTP 400 INVALID_ARGUMENT with reason API_KEY_INVALID (the documented example)
  gemini-mock-403           HTTP 403 PERMISSION_DENIED: the key was reported as leaked (documented message)
  gemini-mock-404           HTTP 404 NOT_FOUND
  gemini-mock-400           HTTP 400 INVALID_ARGUMENT
  gemini-mock-cut           stream closed before any chunk has a finishReason on the first call, then normal
  gemini-mock-cut-always    the same, every time
  gemini-mock-drop          unstreamed: the connection closed without a reply, every time
  gemini-mock-stream-error  an error (503) in the middle of the stream on the first call, then normal
  gemini-mock-stream-odd    something under "error" in the middle of the stream that is not an error object
  gemini-mock-error200      unstreamed: HTTP 200 with an error body (500) on the first call, then normal
  gemini-mock-max           finishReason MAX_TOKENS, the text cut short, with a continuationToken (as documented)
  gemini-mock-max-empty     finishReason MAX_TOKENS and no text: every token went to thinking
  gemini-mock-long          a reply that takes two requests when maxOutputTokens is above 65,536: the first
                            ends with CONTINUATION and a token, and the second, sent with that token, gives
                            the rest and ends with STOP. Each stream is as the live ones of 20261130T021303Z,
                            with a checkpoint's token in every chunk before the last. With a cap of 65,536
                            or less the one request ends with MAX_TOKENS at the cap, as the live LS11 reply
                            of 20261130T012126Z did
  gemini-mock-long-live     two requests, as the live reply of 20261130T021303Z: the first is all thinking
                            and returns empty text, and the second gives the whole reply and ends with STOP
  gemini-mock-long3         three requests: the first is all thinking, and the next two share the reply
  gemini-mock-long-max      two requests: the cap is used up in the second, which ends with MAX_TOKENS
  gemini-mock-long-503      two requests: HTTP 503 for the second the first time it comes, then the rest
  gemini-mock-long-fail     HTTP 503 for the second request every time
  gemini-mock-long-refused  HTTP 400 for the second request
  gemini-mock-long-loop     never done: every request is all thinking and ends with CONTINUATION
  gemini-mock-safety        finishReason SAFETY, the text withheld, safetyRatings
  gemini-mock-recitation    finishReason RECITATION after the first 500 characters
  gemini-mock-blocked       promptFeedback.blockReason PROHIBITED_CONTENT and no candidates
  gemini-mock-toolcall      finishReason UNEXPECTED_TOOL_CALL and a functionCall part
  gemini-mock-slow          goes silent for 4 seconds (before replying, or after the first chunk)
  gemini-mock-html          HTTP 200 with a body that is not JSON
  any other name            normal reply; HTTP 400 "unexpected model name format", as the API answered the
                            name "Hydrogen", if the name has a character other than a lower-case letter, a
                            digit, ".", "_" or "-"
"""
import base64, hashlib, json, re, sys, time, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT, REPLY_DIR, LOG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
calls = {}
ALLOWED_KEYS = {"contents", "generationConfig", "store", "continuationToken"}
ONE_REQUEST = 65536                               # documented: the most one request to a Gemini 4 model can use
LEVELS = ("low", "medium", "high", "xhigh")       # gemini-4-neon and -hydrogen; no Gemini 4 model takes "minimal"
SIGNATURE = base64.b64encode(b"".join(hashlib.sha256(b"thought signature %d" % i).digest() for i in range(4875))
                             ).decode("ascii")[:207988]         # 207,988 characters, as in the first live reply



def token(k):                                     # 349,708 characters, as the token in the second live reply
    return base64.b64encode(b"".join(hashlib.sha256(b"continuation token %d.%d" % (k, i)).digest() for i in range(8197))
                            ).decode("ascii")[:349708]


TOKENS = [token(k) for k in range(4)]             # TOKENS[k] ends request k of a reply; TOKENS[0] is a checkpoint's
firsts, arrivals = {}, {}                         # by model: the body of a reply's first request; how often each later one came
INVALID = "INVALID_ARGUMENT"


def problem(model, stream, query, body, headers):
    """(HTTP code, status, message) for a request the API is documented to refuse, or that these tests do
    not expect from the script. None if the request is as it should be."""
    if len(headers.get("x-goog-api-key", "")) < 12:                                # guessed
        return 403, "PERMISSION_DENIED", "Method doesn't allow unregistered callers. Please use an API key."
    for k in ("authorization", "x-api-key", "anthropic-version"):
        if k in headers:
            return 400, INVALID, f"test expects no {k} header on a Google call"
    if "python-urllib" in headers.get("user-agent", "").lower():
        return 400, INVALID, "test expects a named user-agent"
    if "key" in query:
        return 400, INVALID, "test expects the key in the x-goog-api-key header, not in the URL"
    if query != ({"alt": ["sse"]} if stream else {}):
        return 400, INVALID, "test expects ?alt=sse on streamGenerateContent and no query on generateContent"
    if not isinstance(body, dict):
        return 400, INVALID, "Invalid JSON payload received."
    extra = sorted(set(body) - ALLOWED_KEYS)      # the reference lists more fields, "model" among them, though
    if extra:                                     # Google's REST examples give the model in the URL alone
        return 400, INVALID, f"test expects contents, generationConfig and store in the body and nothing else; got {extra}"
    if "continuationToken" in body and not (isinstance(body["continuationToken"], str) and body["continuationToken"]):
        return 400, INVALID, "test expects a continuationToken, when one is sent, to be a string that is not empty"
    if body.get("store") is not False:
        return 400, INVALID, "test expects store: false"
    contents = body.get("contents")
    if not (isinstance(contents, list) and len(contents) == 1 and isinstance(contents[0], dict)
            and set(contents[0]) == {"role", "parts"} and contents[0]["role"] == "user"):
        return 400, INVALID, "test expects contents to be exactly one entry, with role user and parts"
    parts = contents[0]["parts"]
    if not (isinstance(parts, list) and len(parts) in (1, 2) and all(isinstance(p, dict) for p in parts)):
        return 400, INVALID, "test expects one text part, with at most one part before it"
    if set(parts[-1]) != {"text"} or not isinstance(parts[-1]["text"], str) or not parts[-1]["text"]:
        return 400, INVALID, "test expects the last part to be a text part and nothing else"
    if len(parts) == 2:                           # the reference spells the keys inlineData and mimeType; the
        blob = parts[0].get("inlineData", parts[0].get("inline_data"))     # document guide's example, inline_data and mime_type
        if len(parts[0]) != 1 or not isinstance(blob, dict) or set(blob) not in ({"mimeType", "data"}, {"mime_type", "data"}):
            return 400, INVALID, "test expects the first part to be inline data and nothing else: a MIME type and data"
        if blob.get("mimeType", blob.get("mime_type")) != "application/pdf":
            return 400, INVALID, "test expects the inline data to be application/pdf"
        try:
            pdf = base64.b64decode(blob["data"], validate=True)
        except (ValueError, TypeError):
            return 400, INVALID, "Invalid value at 'contents[0].parts[0].inline_data.data' (TYPE_BYTES), Base64 decoding failed"
        if not pdf.startswith(b"%PDF"):
            return 400, INVALID, "The document has no pages."
        if len(pdf) > 50 * 1024 * 1024:           # documented: up to 50 MB per file
            return 400, INVALID, "The document exceeds the 50 MB limit."
    config = body.get("generationConfig")
    if not isinstance(config, dict):
        return 400, INVALID, "test expects a generationConfig"
    extra = sorted(set(config) - {"maxOutputTokens", "thinkingConfig"})
    if extra:                                     # the API ignores sampling parameters on current models and warns
        return 400, INVALID, f"test expects generationConfig to hold maxOutputTokens and thinkingConfig only; got {extra}"
    cap = config.get("maxOutputTokens")
    if not isinstance(cap, int) or isinstance(cap, bool) or cap < 1:
        return 400, INVALID, "test expects an integer maxOutputTokens"
    if "thinkingConfig" in config:
        think = config["thinkingConfig"]
        if not isinstance(think, dict) or set(think) != {"thinkingLevel"}:      # with a thinkingBudget too: a documented 400
            return 400, INVALID, "test expects thinkingConfig to hold thinkingLevel and nothing else"
        level = str(think["thinkingLevel"]).lower()                               # examples: "low"; reference: LOW
        if level not in (LEVELS[:3] if "carbon" in model else LEVELS):           # documented as unsupported; wording guessed
            return 400, INVALID, f"Thinking level {level} is not supported for this model."
    if "carbon" in model and not stream and cap > 32768:                          # a documented 400; wording guessed
        return 400, INVALID, ("max_output_tokens above 32768 on a non-streaming request needs a continuation_token. "
                              "Use streaming, or lower max_output_tokens.")
    return None


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def chunk(self, text):
        data = text.encode("utf-8")
        self.wfile.write(b"%x\r\n" % len(data) + data + b"\r\n")
        self.wfile.flush()

    def data(self, obj):
        self.chunk("data: " + json.dumps(obj, ensure_ascii=False) + "\r\n\r\n")

    def send_json(self, code, obj):
        data = (obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, indent=2)).encode("utf-8")
        self.send_response(code)
        self.send_header("content-type", "application/json; charset=UTF-8")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def err(self, code, status, message, details=None):
        """The documented body of an HTTP error: code, message, status, and details where there are any."""
        error = {"code": code, "message": message, "status": status}
        if details:
            error["details"] = details
        return self.send_json(code, {"error": error})

    def do_POST(self):
        try:
            self.answer()
        except OSError:                           # the script stopped waiting and closed the connection
            pass

    def answer(self):
        raw = self.rfile.read(int(self.headers["content-length"]))
        url = urllib.parse.urlsplit(self.path)
        query = urllib.parse.parse_qs(url.query, keep_blank_values=True)
        found = re.fullmatch(r"/v1beta/models/([^/:]+):(generateContent|streamGenerateContent)", url.path)
        model = urllib.parse.unquote(found.group(1)) if found else ""
        stream = bool(found) and found.group(2) == "streamGenerateContent"
        try:
            body = json.loads(raw)
        except ValueError:
            body = None
        n = calls[model] = calls.get(model, 0) + 1
        try:
            parts = [p for p in body["contents"][0]["parts"] if isinstance(p, dict)]
        except (KeyError, IndexError, TypeError):
            parts = []
        blobs = [p.get("inlineData", p.get("inline_data")) for p in parts if "inlineData" in p or "inline_data" in p]
        text = parts[-1].get("text", "") if parts else ""
        shown = body if isinstance(body, dict) else {}
        with open(LOG, "a") as fh:
            fh.write(json.dumps({
                "path": self.path, "model": model, "call": n, "keys": sorted(shown),
                "headers": sorted(k.lower() for k in self.headers.keys()),
                "roles": [c.get("role") for c in shown.get("contents") or [] if isinstance(c, dict)],
                "parts": ["+".join(p) for p in parts], "blob_keys": [sorted(b) for b in blobs if isinstance(b, dict)],
                "stream": stream, "generationConfig": shown.get("generationConfig"), "store": shown.get("store"),
                **({"continuation_token": f"<{len(shown['continuationToken']):,} characters, sha256 "
                                          f"{hashlib.sha256(shown['continuationToken'].encode('utf-8')).hexdigest()}>"}
                   if isinstance(shown.get("continuationToken"), str) else {}),
                "pdf_sha256": [hashlib.sha256(base64.b64decode(b["data"])).hexdigest() for b in blobs if isinstance(b, dict)],
                "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(), "text_chars": len(text),
                "body_sha256": hashlib.sha256(raw).hexdigest(),
            }) + "\n")
        if not found:
            return self.err(404, "NOT_FOUND", f"Requested entity was not found (POST {url.path}).")
        if model == "gemini-mock-badkey":         # the example in the API errors page, as it stands there
            return self.err(400, INVALID, "API key not valid. Please pass a valid API key.", [
                {"@type": "type.googleapis.com/google.rpc.ErrorInfo", "reason": "API_KEY_INVALID", "domain": "googleapis.com",
                 "metadata": {"service": "generativelanguage.googleapis.com"}},
                {"@type": "type.googleapis.com/google.rpc.LocalizedMessage", "locale": "en-US",
                 "message": "API key not valid. Please pass a valid API key."}])
        bad = problem(model, stream, query, body, {k.lower(): v for k, v in self.headers.items()})
        if bad:
            return self.err(*bad)
        if not re.fullmatch(r"[a-z0-9._-]+", model):                # the body is the API's answer to "Hydrogen", 2026-11-30
            return self.err(400, INVALID, "* GenerateContentRequest.model: unexpected model name format\n")
        if model == "gemini-mock-404":
            return self.err(404, "NOT_FOUND", f"models/{model} is not found for API version v1beta, or is not supported for "
                                              f"generateContent. Call ListModels to see the list of available models.")
        if model == "gemini-mock-400":
            return self.err(400, INVALID, "Request contains an invalid argument.")
        if model == "gemini-mock-403":
            return self.err(403, "PERMISSION_DENIED", "Your API key was reported as leaked. Please use another API key.")
        if model == "gemini-mock-402":
            return self.err(402, "RESOURCE_EXHAUSTED", "Your Prepay credit balance is depleted.")
        if model == "gemini-mock-quota" or (model == "gemini-mock-429" and n == 1):
            return self.err(429, "RESOURCE_EXHAUSTED", "You exceeded your current quota, please check your plan and billing details.")
        if model == "gemini-mock-always-503" or (model in ("gemini-mock-503", "gemini-mock-503-again") and n == 1):
            return self.err(503, "UNAVAILABLE", "The model is overloaded. Please try again later.")
        if model == "gemini-mock-504" and n == 1:
            return self.err(504, "DEADLINE_EXCEEDED", "Deadline expired before operation could complete.")
        if model == "gemini-mock-slow" and not stream:
            time.sleep(4)                         # nothing at all for longer than the test's --timeout
        if model == "gemini-mock-html":
            return self.send_json(200, "<html><body>gateway says hello</body></html>")
        if model == "gemini-mock-drop" and not stream:
            self.close_connection = True          # nothing is sent: the script sees the connection close
            return
        if model == "gemini-mock-error200" and not stream and n == 1:
            return self.send_json(200, {"error": {"code": 500, "message": "An internal error has occurred.", "status": "INTERNAL"}})

        sent, long = body.get("continuationToken"), model.startswith("gemini-mock-long")
        hop = 1 if sent is None else TOKENS.index(sent) + 1 if sent in TOKENS[1:] else 0      # the request's number in its reply
        if sent is not None and not (long and hop):               # guessed: the answer to a token the API did not give
            return self.err(400, INVALID, "The continuation token is not valid for this request.")
        if long:
            rest = json.dumps({k: v for k, v in body.items() if k != "continuationToken"}, sort_keys=True)
            if hop == 1:
                firsts[model], arrivals[model] = rest, {}
            elif firsts.get(model) != rest:
                return self.err(400, INVALID, "test expects a further request to be the first one with the token added and nothing else changed")
            if hop > 1:
                came = arrivals[model][hop] = arrivals[model].get(hop, 0) + 1
                if model == "gemini-mock-long-fail" or (model == "gemini-mock-long-503" and came == 1):
                    return self.err(503, "UNAVAILABLE", "The model is overloaded. Please try again later.")
                if model == "gemini-mock-long-refused":           # guessed
                    return self.err(400, INVALID, "The continuation token is not valid for this request.")

        reply = open(f"{REPLY_DIR}/{'reply_bad.txt' if model == 'gemini-mock-bad' else 'reply_good.txt'}", encoding="utf-8").read()
        finish, more, signature = "STOP", {}, SIGNATURE
        thoughts, spoken = 9876, 4321
        if model == "gemini-mock-max":
            reply, finish, more = reply[:3000], "MAX_TOKENS", {"continuationToken": TOKENS[1]}
        if model == "gemini-mock-max-empty":
            reply, finish, more, signature = None, "MAX_TOKENS", {"continuationToken": TOKENS[1]}, None
            thoughts, spoken = body["generationConfig"]["maxOutputTokens"], 0
        before, deep = 0, False                   # tokens generated by this reply's earlier requests; a stream as long decode sends it
        if long:
            cap, cut = body["generationConfig"]["maxOutputTokens"], 3000
            deep = cap > ONE_REQUEST              # live: above 65,536 the stream came in another shape (below)
            if model == "gemini-mock-long-loop":  # never done: every request is all thinking and calls for another
                reply, finish, more, signature = "", "CONTINUATION", {"continuationToken": TOKENS[1]}, None
                thoughts, spoken, before = ONE_REQUEST, 0, ONE_REQUEST * (hop - 1)
            elif cap <= ONE_REQUEST:              # no more was asked for than one request allows: the reply ends at the cap
                reply, finish, more = reply[:cut], "MAX_TOKENS", {"continuationToken": TOKENS[1]}
                thoughts, spoken = cap - 8174, 8174
            else:
                texts = (["", reply] if model == "gemini-mock-long-live" else ["", reply[:cut], reply[cut:]]
                         if model == "gemini-mock-long3" else [reply[:cut], reply[cut:]])
                if hop > len(texts):
                    return self.err(400, INVALID, "The continuation token is not valid for this request.")
                reply, before = texts[hop - 1], ONE_REQUEST * (hop - 1)
                if hop < len(texts):              # the limit for one request reached, with tokens left under the cap
                    finish, more = "CONTINUATION", {"continuationToken": TOKENS[hop]}
                    thoughts, spoken, signature = (ONE_REQUEST - 8174, 8174, signature) if reply else (ONE_REQUEST, 0, None)
                elif model == "gemini-mock-long-max":            # the cap is used up in the last request
                    reply, finish, more = reply[:cut], "MAX_TOKENS", {"continuationToken": TOKENS[hop]}
                    thoughts, spoken = 0, cap - before
                else:
                    thoughts, spoken = 1200, 4321
        if model == "gemini-mock-safety":
            reply, finish, signature, spoken = None, "SAFETY", None, 0
            more = {"safetyRatings": [{"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "probability": "HIGH", "blocked": True},
                                      {"category": "HARM_CATEGORY_HARASSMENT", "probability": "NEGLIGIBLE"}]}
        if model == "gemini-mock-recitation":
            reply, finish, signature = reply[:500], "RECITATION", None
        if model in ("gemini-mock-nothink", "gemini-mock-blocked"):
            signature, thoughts = None, None
        if model == "gemini-mock-toolcall":
            spoken = 12
        again = before + 17 if before else 0      # live: a later request's input was the prompt, all generated before it, and 17 more
        modalities = [{"modality": "TEXT", "tokenCount": 37314 + again}] + ([{"modality": "IMAGE", "tokenCount": 3920}] if blobs else [])
        asked = sum(m["tokenCount"] for m in modalities)

        def usage(said):                          # the keys of the first live reply, in its order
            u = {"promptTokenCount": asked}
            if said:                              # all thinking: Google's guide shows candidatesTokenCount 0; the live reply had none
                u["candidatesTokenCount"] = said + (thoughts if model == "gemini-mock-usage" else 0)
            u.update({"totalTokenCount": asked + said + (thoughts or 0), "promptTokensDetails": modalities})
            if said:
                u["candidatesTokensDetails"] = [{"modality": "TEXT", "tokenCount": u["candidatesTokenCount"]}]
            if thoughts is not None:
                u["thoughtsTokenCount"] = thoughts
            # no cachedContentTokenCount: the live reply's second request reported none for the input it repeated
            u["serviceTier"] = "standard"
            return u

        top = {"modelVersion": model + "-001", "responseId": f"mock-response-{hop if long else 1:02d}"}
        if model == "gemini-mock-blocked":
            whole = dict({"promptFeedback": {"blockReason": "PROHIBITED_CONTENT"}, "usageMetadata": usage(0)}, **top)
        else:
            candidate = dict({"finishReason": finish, "index": 0}, **more)
            if model == "gemini-mock-toolcall":
                candidate = {"content": {"parts": [{"functionCall": {"name": "google_search", "args": {"queries": ["Foster Rahmstorf 2011"]}}}],
                                         "role": "model"},
                             "finishReason": "UNEXPECTED_TOOL_CALL", "finishMessage": "Unexpected tool call: google_search", "index": 0}
            elif reply is not None:
                candidate = dict({"content": {"parts": [dict({"text": reply}, **({"thoughtSignature": signature} if signature else {}))],
                                              "role": "model"}}, **candidate)
            whole = dict({"candidates": [candidate], "usageMetadata": usage(spoken)}, **top)

        thought = {"text": "Weighing the tier of claim C6. ", "thought": True}
        if model == "gemini-mock-odd" and not stream:
            whole["candidates"][0]["content"]["parts"].insert(0, thought)
            whole = dict(whole, candidates=["not an object"] + whole["candidates"], usageMetadata="not an object")
        if not stream:
            return self.send_json(200, whole)

        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.send_header("transfer-encoding", "chunked")
        self.end_headers()
        pieces = [] if reply is None or model in ("gemini-mock-blocked", "gemini-mock-toolcall") else \
            [reply[i:i + 97] for i in range(0, len(reply), 97)]     # odd size: splits words and non-ASCII runs anywhere
        if deep:                                  # as the live streams of 20261130T021303Z: a first chunk with empty text,
            size = -(-len(reply) // 3)            # then the text in three pieces, and a checkpoint's token in each of them
            pieces = [reply[i:i + size] for i in range(0, len(reply), size)] if reply else []
            self.data(dict({"candidates": [{"content": {"parts": [{"text": ""}], "role": "model"}, "index": 0,
                                            "continuationToken": TOKENS[0]}], "usageMetadata": usage(0)}, **top))
        if model == "gemini-mock-odd":
            self.data(dict({"candidates": None, "usageMetadata": "not an object"}, **top))
            self.data(dict({"candidates": ["not an object", {"content": "not an object", "index": 0},
                                           {"content": {"parts": "not a list", "role": "model"}, "index": 0}]}, **top))
            self.data(dict({"candidates": [{"content": {"parts": [7, {"text": 7}, dict(thought, text=thought["text"][:9]),
                                                                  dict(thought, text=thought["text"][9:])], "role": "model"},
                                            "index": "zero"}]}, **top))
        for k, piece in enumerate(pieces):
            one = dict({"candidates": [{"content": {"parts": [{"text": piece}], "role": "model"}, "index": 0}],
                        "usageMetadata": usage(max(1, spoken * (k + 1) // len(pieces)))}, **top)
            if k == 5:
                one["someFutureField"] = {"note": "unknown fields must be passed over"}
            if deep:                              # a token before the end of the stream is a checkpoint's, not the ending's
                one["candidates"][0]["continuationToken"] = TOKENS[0]
            self.data(one)
            if k == 0 and model == "gemini-mock-slow":
                time.sleep(4)                     # headers and one chunk sent, then silence
            if k == 8 and n == 1 and model == "gemini-mock-stream-error":
                self.data({"error": {"code": 503, "message": "The model is overloaded. Please try again later.", "status": "UNAVAILABLE"}})
                return self.wfile.write(b"0\r\n\r\n")
            if k == 8 and model == "gemini-mock-stream-odd":
                self.data({"error": "the stream broke"})
                return self.wfile.write(b"0\r\n\r\n")
            if k == 8 and (model == "gemini-mock-cut-always" or (n == 1 and model == "gemini-mock-cut")):
                return self.wfile.write(b"0\r\n\r\n")
        if pieces:                                # the last chunk: no more text, the finish reason, the final counts
            last = dict({"finishReason": finish, "index": 0}, **more)
            if finish in ("STOP", "MAX_TOKENS", "CONTINUATION"):
                last = dict({"content": {"parts": [dict({"text": ""}, **({"thoughtSignature": signature} if signature else {}))],
                                         "role": "model"}}, **last)
            whole = dict({"candidates": [last], "usageMetadata": usage(spoken)}, **top)
        self.data(whole)
        self.wfile.write(b"0\r\n\r\n")


server = ThreadingHTTPServer(("127.0.0.1", PORT), H)
server.daemon_threads = True
server.serve_forever()
