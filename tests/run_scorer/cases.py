#!/usr/bin/env python3
"""The test cases for scripts/run_scorer.py: each one runs the runner's main() in this process
against the local stand-ins and prints what it printed, how it exited and what it recorded.

    usage: cases.py --repo DIR --out DIR --fixtures DIR --suite NAME --anthropic PORT --openai PORT --xai PORT --google PORT

run_tests.py starts the stand-ins, calls this, and compares what it prints with expected/.
Run by hand it only prints; nothing here decides pass or fail.

Suites (each needs stand-ins that have served nothing yet, because several stand-in models
fail on their first call only):
  providers   the provider paths (anthropic, openai, xai, google) and the checks that make no call
  xai_files   --xai-files: upload, the request that names the file, tool calls, deletion
  audit       replies with a comma left before a closing brace or bracket

A case is a go(name, *arguments) line. To add a provider: write its stand-in, add its block
of cases to the providers suite, and record the new expectations with run_tests.py --update.

The API keys below are not keys. They are put together from pieces so that no string in
this file looks like one.
"""
import argparse, contextlib, io, json, os, pathlib, sys

sys.dont_write_bytecode = True                              # leave no __pycache__ in scripts/
ap = argparse.ArgumentParser()
for opt in ("--repo", "--out", "--fixtures", "--suite", "--anthropic", "--openai", "--xai", "--google"):
    ap.add_argument(opt, required=True)
args = ap.parse_args()
build, out, fixtures, which = args.repo, pathlib.Path(args.out), pathlib.Path(args.fixtures), args.suite
port_a, port_o, port_x, port_g = args.anthropic, args.openai, args.xai, args.google
sys.path.insert(0, f"{build}/scripts")
import run_scorer  # noqa: E402

slept = []
run_scorer.time.sleep = lambda s: slept.append(s)          # do not really wait between retries
NOT_A_KEY = "test-NOT-A-REAL-KEY-"
KEY_A = "sk-" + "ant-" + NOT_A_KEY + "0123456789"
KEY_O = "sk-" + "proj-" + NOT_A_KEY + "abcdef6789"
os.environ["ANTHROPIC_API_KEY"] = KEY_A
os.environ["ANTHROPIC_BASE_URL"] = f"http://127.0.0.1:{port_a}"
os.environ["OPENAI_API_KEY"] = KEY_O
os.environ["OPENAI_BASE_URL"] = f"http://127.0.0.1:{port_o}/v1"
KEY_X = "xai-" + NOT_A_KEY + "0123456789abcdefXYZ"
os.environ["XAI_API_KEY"] = KEY_X
os.environ["XAI_BASE_URL"] = f"http://127.0.0.1:{port_x}/v1"
KEY_G = "gem-" + NOT_A_KEY + "0123456789abcdefGHI"
os.environ["GEMINI_API_KEY"] = KEY_G
os.environ["GEMINI_BASE_URL"] = f"http://127.0.0.1:{port_g}/v1beta"
FR, LS = f"{build}/sources/fulltext/fr11_fulltext.txt", f"{build}/sources/fulltext/ls11_fulltext.txt"
results = {}


KEYS_X = [KEY_X]


def keyed(word):
    """An xAI test key carrying a word the stand-in's Files endpoints react to."""
    key = "xai-" + f"test-{word}-NOT-A-REAL-KEY-0123456789abcdefXYZ"
    KEYS_X.append(key)
    return {"XAI_API_KEY": key}


def interrupted(*a, **k):
    raise KeyboardInterrupt


def stepping(seconds):
    """A clock that moves on by this many seconds each time it is read: a call then seems to have lasted
    that long, without the test waiting."""
    now = [0.0]

    def read():
        now[0] += seconds
        return now[0]
    return read


def go(name, *argv, env=None, interrupt=False, clock=None):
    slept.clear()
    target = out / name
    sys.argv = ["run_scorer.py", "--outdir", str(target)] + list(argv)
    so, se = io.StringIO(), io.StringIO()
    code = 0
    saved = dict(os.environ)
    for k, v in (env or {}).items():
        if v is None:
            os.environ.pop(k, None)
        else:
            os.environ[k] = v
    real_call, real_clock = run_scorer.call_api, run_scorer.time.monotonic
    if interrupt is True:
        run_scorer.call_api = interrupted
    elif interrupt:                             # a number: the operator interrupts during that call, not the first
        made = [0]

        def later(*a, **k):
            made[0] += 1
            if made[0] >= interrupt:
                raise KeyboardInterrupt
            return real_call(*a, **k)
        run_scorer.call_api = later
    if clock:
        run_scorer.time.monotonic = clock
    try:
        with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
            try:
                run_scorer.main()
            except SystemExit as e:
                code = e.code
    finally:
        run_scorer.call_api, run_scorer.time.monotonic = real_call, real_clock
        os.environ.clear()
        os.environ.update(saved)
    folders = sorted(p for p in target.glob("*") if p.is_dir()) if target.exists() else []
    print(f"\n##### {name}: exit {code!r}; waits {slept}; folders {len(folders)}")
    for line in (so.getvalue() + se.getvalue()).strip().splitlines():
        if not line.startswith(("instrument ", "wrapper ", "transcript ", "paper ", "pdf ", "prompt ")):
            print("   | " + line[:260])
    results[name] = (code, folders, so.getvalue() + se.getvalue())
    return results[name]


def show(name, fixture="reply_good.txt"):
    folder = results[name][1][0]
    print(name, "->", folder.name, sorted(p.name for p in folder.iterdir()))
    rec = json.loads((folder / "run.json").read_text())
    print("  requested:", json.dumps(rec["requested"]))
    print("  parts.pdf:", rec["parts"]["pdf"])
    print("  response :", json.dumps(rec["response"]))
    print("  audit    :", json.dumps({k: rec["audit"][k] for k in rec["audit"] if k != "items"}))
    print("  reply.txt == fixture:", (folder / "reply.txt").read_text(encoding="utf-8") == open(fixtures / fixture, encoding="utf-8").read())
    print("  prompt.txt sha matches record:", run_scorer.sha256((folder / "prompt.txt").read_bytes()) == rec["prompt_text_sha256"])
    return rec


if which == "providers":
    print("\n==================== ANTHROPIC ====================")
    go("ok-stream-pdf", "--model", "mock-ok", "--provider", "anthropic", FR)
    go("ok-nostream-nopdf", "--model", "mock-ok", "--provider", "anthropic", "--no-stream", "--no-pdf", "--effort", "default", "--thinking", "adaptive", FR)
    go("ls11-pdf-runs2", "--model", "mock-ok", "--provider", "anthropic", "--runs", "2", "--effort", "xhigh", "--max-tokens", "32000", LS)
    go("bad", "--model", "mock-bad", "--provider", "anthropic", FR)
    go("retry-529", "--model", "mock-529", "--provider", "anthropic", FR)
    go("retry-stream-error", "--model", "mock-stream-error", "--provider", "anthropic", FR)
    go("retry-cut", "--model", "mock-cut", "--provider", "anthropic", FR)
    go("always-529", "--model", "mock-always-529", "--provider", "anthropic", FR)
    go("max-tokens", "--model", "mock-max", "--provider", "anthropic", FR)
    go("refusal", "--model", "mock-refusal", "--provider", "anthropic", "--no-stream", FR)
    go("refusal-stream", "--model", "mock-refusal", "--provider", "anthropic", FR)
    go("http-400", "--model", "mock-400", "--provider", "anthropic", FR)
    go("thinking-disabled", "--model", "mock-ok", "--provider", "anthropic", "--thinking", "disabled", FR)
    go("claude-inferred", "--model", "claude-mock-ok", FR)
    go("a-effort-none", "--model", "claude-mock-ok", "--effort", "none", FR)
    go("a-slow", "--model", "mock-slow", "--provider", "anthropic", "--timeout", "2", "--runs", "2", FR)
    print("\n===== files and records (anthropic) =====")
    show("ok-stream-pdf")
    show("ok-nostream-nopdf")

if which == "providers":
    print("\n==================== OPENAI ====================")
    go("o-ok-stream-pdf", "--model", "gpt-mock-ok", FR)
    go("o-ok-nostream-nopdf", "--model", "gpt-mock-ok", "--no-stream", "--no-pdf", "--effort", "default", FR)
    go("o-ls11-pdf-runs2", "--model", "gpt-mock-ok", "--runs", "2", "--effort", "xhigh", "--max-tokens", "100000", LS)
    go("o-bad", "--model", "gpt-mock-bad", FR)
    go("o-retry-503", "--model", "gpt-mock-503", FR)
    go("o-retry-429", "--model", "gpt-mock-429", FR)
    go("o-quota", "--model", "gpt-mock-quota", "--runs", "2", FR)
    go("o-spend", "--model", "gpt-mock-spend", FR)
    go("o-401", "--model", "gpt-mock-401", FR)
    go("o-retry-stream-error", "--model", "gpt-mock-stream-error", FR)
    go("o-stream-quota", "--model", "gpt-mock-stream-quota", FR)
    go("o-retry-cut", "--model", "gpt-mock-cut", FR)
    go("o-retry-failed", "--model", "gpt-mock-failed", FR)
    go("o-always-503", "--model", "gpt-mock-always-503", "--runs", "2", FR)
    go("o-max", "--model", "gpt-mock-max", FR)
    go("o-max-nostream", "--model", "gpt-mock-max", "--no-stream", FR)
    go("o-max-empty", "--model", "gpt-mock-max-empty", FR)
    go("o-filter", "--model", "gpt-mock-filter", FR)
    go("o-refusal", "--model", "gpt-mock-refusal", "--no-stream", FR)
    go("o-refusal-stream", "--model", "gpt-mock-refusal", FR)
    go("o-http-400", "--model", "gpt-mock-400", FR)
    go("o-queued", "--model", "gpt-mock-queued", "--no-stream", FR)
    go("o-html", "--model", "gpt-mock-html", "--no-stream", FR)
    go("o-noevent", "--model", "gpt-mock-noevent", FR)
    go("o-effort-none", "--model", "gpt-mock-ok", "--effort", "none", FR)
    go("o-provider-flag", "--model", "my-finetune-ok", "--provider", "openai", "--effort", "max", FR)
    go("o-timeout-opt", "--model", "gpt-mock-ok", "--timeout", "30", "--no-stream", FR)
    go("o-slow-stream", "--model", "gpt-mock-slow", "--timeout", "2", "--runs", "2", FR)
    go("o-slow-nostream", "--model", "gpt-mock-slow", "--timeout", "2", "--no-stream", FR)
    print("\n===== files and records (openai) =====")
    show("o-ok-stream-pdf")
    show("o-ok-nostream-nopdf")
    show("o-noevent")
    for name in ("o-max", "o-max-empty", "o-filter", "o-refusal", "o-refusal-stream", "o-retry-failed"):
        rec = json.loads((results[name][1][0] / "run.json").read_text())
        print(name, "response:", json.dumps({k: rec["response"][k] for k in rec["response"] if k != "usage"}),
              "| reply chars", len((results[name][1][0] / "reply.txt").read_text(encoding="utf-8")),
              "| audit", list(rec["audit"])[:2])
    for name in ("o-quota", "o-401", "o-http-400", "o-queued", "o-html", "o-always-503", "o-stream-quota", "o-effort-none", "o-slow-stream", "o-slow-nostream"):
        for f in results[name][1]:
            rec = json.loads((f / "run.json").read_text())
            print(name, f.name[-2:], "files", sorted(p.name for p in f.iterdir()), "| failed:", rec.get("failed", "")[:300].replace("\n", " / "))

if which == "providers":
    print("\n==================== LOCAL CHECKS (no call) ====================")
    go("x-thinking-on-openai", "--model", "gpt-mock-ok", "--thinking", "adaptive", FR)
    go("x-effort-minimal-anthropic", "--model", "claude-mock-ok", "--effort", "minimal", FR)
    go("x-grok", "--model", "grok-5", FR)
    go("x-unknown", "--model", "llama-4", FR)
    go("x-no-model", FR)
    go("x-no-openai-key", "--model", "gpt-mock-ok", FR, env={"OPENAI_API_KEY": None})
    go("x-no-anthropic-key", "--model", "claude-mock-ok", FR, env={"ANTHROPIC_API_KEY": None})
    go("x-dry-run", "--dry-run", FR, env={"OPENAI_API_KEY": None, "ANTHROPIC_API_KEY": None})
    go("x-default-base", "--model", "gpt-mock-ok", "--no-pdf", FR, env={"OPENAI_BASE_URL": "http://127.0.0.1:9/v1/"})

if which == "providers":
    print("\n==================== XAI ====================")
    go("x-ok-stream", "--model", "grok-mock-ok", "--no-pdf", FR)
    go("x-ok-nostream", "--model", "grok-mock-ok", "--no-pdf", "--no-stream", "--effort", "default", FR)
    go("x-ls11-runs2", "--model", "grok-mock-ok", "--no-pdf", "--runs", "2", "--effort", "xhigh", "--max-tokens", "100000", LS)
    go("x-bad", "--model", "grok-mock-bad", "--no-pdf", FR)
    go("x-usage2", "--model", "grok-mock-usage2", "--no-pdf", FR)
    go("x-tools", "--model", "grok-mock-tools", "--no-pdf", FR)
    go("x-retry-429", "--model", "grok-mock-429", "--no-pdf", FR)
    go("x-credits", "--model", "grok-mock-credits", "--no-pdf", "--runs", "2", FR)
    go("x-403", "--model", "grok-mock-403", "--no-pdf", "--runs", "2", FR)
    go("x-404", "--model", "grok-mock-404", "--no-pdf", FR)
    go("x-badkey", "--model", "grok-mock-badkey", "--no-pdf", FR)
    go("x-422", "--model", "grok-mock-422", "--no-pdf", FR)
    go("x-retry-cut", "--model", "grok-mock-cut", "--no-pdf", FR)
    go("x-incomplete", "--model", "grok-mock-incomplete", "--no-pdf", FR)
    go("x-incomplete-nostream", "--model", "grok-mock-incomplete", "--no-pdf", "--no-stream", FR)
    go("x-incomplete2", "--model", "grok-mock-incomplete2", "--no-pdf", FR)
    go("x-error-event", "--model", "grok-mock-error-event", "--no-pdf", "--runs", "2", FR)
    go("x-failed", "--model", "grok-mock-failed", "--no-pdf", FR)
    go("x-failed-nostream", "--model", "grok-mock-failed", "--no-pdf", "--no-stream", FR)
    go("x-slow", "--model", "grok-mock-slow", "--no-pdf", "--timeout", "2", "--runs", "2", FR)
    go("x-html", "--model", "grok-mock-html", "--no-pdf", "--no-stream", FR)
    go("x-effort-none", "--model", "grok-mock-ok", "--no-pdf", "--effort", "none", FR)
    go("x-provider-flag", "--model", "my-grok-finetune", "--provider", "xai", "--no-pdf", "--effort", "low", FR)
    print("\n--- no call expected in these")
    go("x-with-pdf", "--model", "grok-mock-ok", FR)
    go("x-with-pdf-given", "--model", "grok-mock-ok", "--pdf", f"{build}/sources/fulltext/fr11_article.pdf", FR)
    go("x-effort-max", "--model", "grok-mock-ok", "--no-pdf", "--effort", "max", FR)
    go("x-effort-minimal", "--model", "grok-mock-ok", "--no-pdf", "--effort", "minimal", FR)
    go("x-thinking", "--model", "grok-mock-ok", "--no-pdf", "--thinking", "adaptive", FR)
    go("x-no-key", "--model", "grok-mock-ok", "--no-pdf", FR, env={"XAI_API_KEY": None})
    print("\n===== files and records (xai) =====")
    show("x-ok-stream")
    show("x-ok-nostream")
    for name in ("x-usage2", "x-tools", "x-incomplete", "x-incomplete-nostream", "x-incomplete2"):
        rec = json.loads((results[name][1][0] / "run.json").read_text())
        print(name, "response:", json.dumps({k: rec["response"][k] for k in rec["response"] if k != "usage"}),
              "| reply chars", len((results[name][1][0] / "reply.txt").read_text(encoding="utf-8")), "| audit", list(rec["audit"])[:2])
    for name in ("x-credits", "x-403", "x-404", "x-badkey", "x-422", "x-error-event", "x-failed", "x-failed-nostream", "x-slow", "x-html", "x-effort-none"):
        for f in results[name][1]:
            rec = json.loads((f / "run.json").read_text())
            print(name, f.name[-2:], "files", sorted(q.name for q in f.iterdir()), "| failed:", rec.get("failed", "")[:260].replace("\n", " / "))

if which == "providers":
    print("\n==================== GOOGLE ====================")
    go("g-ok-stream-pdf", "--model", "gemini-mock-ok", FR)
    go("g-ok-nostream-nopdf", "--model", "gemini-mock-ok", "--no-stream", "--no-pdf", "--effort", "default", FR)
    go("g-ls11-pdf-runs2", "--model", "gemini-mock-ok", "--runs", "2", "--effort", "xhigh", "--max-tokens", "65536", LS)
    go("g-bad", "--model", "gemini-mock-bad", FR)
    go("g-carbon", "--model", "gemini-mock-carbon", FR)
    go("g-carbon-nostream-32k", "--model", "gemini-mock-carbon", "--no-stream", "--max-tokens", "32768", "--effort", "medium", FR)
    go("g-nothink", "--model", "gemini-mock-nothink", "--effort", "default", FR)
    go("g-usage", "--model", "gemini-mock-usage", FR)
    go("g-odd", "--model", "gemini-mock-odd", FR)
    go("g-odd-nostream", "--model", "gemini-mock-odd", "--no-stream", FR)
    go("g-provider-flag", "--model", "my-tuned-model", "--provider", "google", "--effort", "low", FR)
    go("g-timeout-opt", "--model", "gemini-mock-ok", "--timeout", "30", "--no-pdf", FR)
    go("g-retry-503", "--model", "gemini-mock-503", FR)
    go("g-retry-429", "--model", "gemini-mock-429", FR)
    go("g-retry-504", "--model", "gemini-mock-504", "--no-stream", FR)
    go("g-retry-cut", "--model", "gemini-mock-cut", FR)
    go("g-retry-stream-error", "--model", "gemini-mock-stream-error", FR)
    go("g-retry-error200", "--model", "gemini-mock-error200", "--no-stream", FR)
    go("g-always-503", "--model", "gemini-mock-always-503", "--runs", "2", FR)
    go("g-quota", "--model", "gemini-mock-quota", "--runs", "2", FR)
    go("g-402", "--model", "gemini-mock-402", "--runs", "2", FR)
    go("g-badkey", "--model", "gemini-mock-badkey", FR)
    go("g-403", "--model", "gemini-mock-403", FR)
    go("g-404", "--model", "gemini-mock-404", FR)
    go("g-http-400", "--model", "gemini-mock-400", FR)
    go("g-stream-odd", "--model", "gemini-mock-stream-odd", "--runs", "2", FR)
    go("g-max", "--model", "gemini-mock-max", FR)
    go("g-max-nostream", "--model", "gemini-mock-max", "--no-stream", FR)
    go("g-max-empty", "--model", "gemini-mock-max-empty", FR)
    print("\n--- a reply that takes more than one request: a cap above 65,536, and Google's continuation token")
    go("g-long", "--model", "gemini-mock-long", "--max-tokens", "131072", FR)
    go("g-long-nostream", "--model", "gemini-mock-long", "--max-tokens", "131072", "--no-stream", "--no-pdf", FR)
    go("g-long-live", "--model", "gemini-mock-long-live", "--max-tokens", "131072", FR)    # the live LS11 run in two requests, 2026-11-30
    go("g-long3", "--model", "gemini-mock-long3", "--max-tokens", "262144", FR)
    go("g-long-at-limit", "--model", "gemini-mock-long", "--max-tokens", "65536", FR)      # the live LS11 run that was cut off, 2026-11-30
    go("g-long-max", "--model", "gemini-mock-long-max", "--max-tokens", "70000", FR)
    go("g-long-503", "--model", "gemini-mock-long-503", "--max-tokens", "131072", FR)
    go("g-long-fail", "--model", "gemini-mock-long-fail", "--max-tokens", "131072", "--runs", "2", FR)
    go("g-long-refused", "--model", "gemini-mock-long-refused", "--max-tokens", "131072", "--runs", "2", FR)
    go("g-long-interrupt", "--model", "gemini-mock-long", "--max-tokens", "131072", "--runs", "2", FR, interrupt=2)
    go("g-long-loop", "--model", "gemini-mock-long-loop", "--max-tokens", "131072", "--no-pdf", FR)
    go("g-safety", "--model", "gemini-mock-safety", FR)
    go("g-safety-nostream", "--model", "gemini-mock-safety", "--no-stream", FR)
    go("g-recitation", "--model", "gemini-mock-recitation", FR)
    go("g-blocked", "--model", "gemini-mock-blocked", FR)
    go("g-blocked-nostream", "--model", "gemini-mock-blocked", "--no-stream", FR)
    go("g-toolcall", "--model", "gemini-mock-toolcall", FR)
    go("g-slow-stream", "--model", "gemini-mock-slow", "--timeout", "2", "--runs", "2", FR)
    go("g-slow-nostream", "--model", "gemini-mock-slow", "--timeout", "2", "--no-stream", FR)
    go("g-html", "--model", "gemini-mock-html", "--no-stream", FR)
    print("\n--- a reply that ends unfinished is asked for again, unless it ends at the time limit Google documents")
    go("g-cut-always", "--model", "gemini-mock-cut-always", FR)
    go("g-cut-late", "--model", "gemini-mock-cut-always", "--runs", "2", FR, clock=stepping(1200))
    go("g-drop", "--model", "gemini-mock-drop", "--no-stream", FR)
    go("g-drop-late", "--model", "gemini-mock-drop", "--no-stream", "--runs", "2", FR, clock=stepping(600))
    go("g-503-late", "--model", "gemini-mock-always-503", "--no-stream", FR, clock=stepping(600))
    go("g-503-not-late", "--model", "gemini-mock-503-again", "--no-stream", FR, clock=stepping(500))
    print("\n--- the API refuses the request: the run stops and records what the API said")
    go("g-effort-minimal", "--model", "gemini-mock-ok", "--effort", "minimal", FR)
    go("g-carbon-xhigh", "--model", "gemini-mock-carbon", "--effort", "xhigh", "--runs", "2", FR)
    go("g-carbon-nostream", "--model", "gemini-mock-carbon", "--no-stream", FR)
    go("g-model-odd", "--model", "gemini-mock ok/2", FR)
    go("g-model-name", "--provider", "google", "--model", "Hydrogen", FR)     # the first live attempt, 2026-11-30
    go("g-base-v1", "--model", "gemini-mock-ok", "--no-pdf", FR, env={"GEMINI_BASE_URL": f"http://127.0.0.1:{port_g}/v1/"})
    print("\n--- no call expected in these")
    go("g-effort-max", "--model", "gemini-mock-ok", "--effort", "max", FR)
    go("g-effort-none", "--model", "gemini-mock-ok", "--effort", "none", FR)
    go("g-thinking", "--model", "gemini-mock-ok", "--thinking", "adaptive", FR)
    go("g-xai-files", "--model", "gemini-mock-ok", "--xai-files", FR)
    go("g-no-key", "--model", "gemini-mock-ok", FR, env={"GEMINI_API_KEY": None})
    print("\n===== files and records (google) =====")
    show("g-ok-stream-pdf")
    show("g-ok-nostream-nopdf")
    for name in ("g-ok-stream-pdf", "g-nothink", "g-max", "g-blocked", "g-toolcall"):
        folder = results[name][1][0]
        said = (folder / "stream_events.jsonl").read_text(encoding="utf-8")
        chunks = [json.loads(line) for line in said.splitlines()]
        reply = (folder / "reply.txt").read_text(encoding="utf-8")
        lengths = [int(part["text"].split()[0].lstrip("<").replace(",", "")) for chunk in chunks
                   for cand in chunk.get("candidates", []) for part in cand.get("content", {}).get("parts", []) if "text" in part]
        rec = json.loads((folder / "run.json").read_text())
        print(name, "stream_events.jsonl:", len(chunks), "chunks; counts in run.json:", json.dumps(rec["response"]["stream_event_counts"]),
              "\n     first:", json.dumps(chunks[0]), "\n     last:", json.dumps(chunks[-1]),
              "\n     lengths of the text parts add up to the reply:", sum(lengths) == len(reply),
              "| any 40 characters of the reply in the file:", bool(reply) and any(reply[i:i + 40] in said for i in range(0, len(reply) - 40, 40)),
              "| strings shown as sha256:", said.count("characters, sha256"))
    stream_parts = json.loads((results["g-ok-stream-pdf"][1][0] / "response.json").read_text(encoding="utf-8"))["candidates"][0]["content"]["parts"]
    whole_parts = json.loads((results["g-ok-nostream-nopdf"][1][0] / "response.json").read_text(encoding="utf-8"))["candidates"][0]["content"]["parts"]
    print("response.json, streamed: parts", [sorted(p) for p in stream_parts], "| unstreamed: parts", [sorted(p) for p in whole_parts],
          "| same text:", "".join(p["text"] for p in stream_parts) == "".join(p["text"] for p in whole_parts),
          "| same signature:", stream_parts[-1]["thoughtSignature"] == whole_parts[-1]["thoughtSignature"])
    good = open(fixtures / "reply_good.txt", encoding="utf-8").read()
    for name in ("g-long", "g-long-nostream", "g-long-live", "g-long3", "g-long-max", "g-long-503", "g-long-loop"):
        folder = results[name][1][0]
        rec = json.loads((folder / "run.json").read_text())
        resp = rec["response"]
        print(name, "files", sorted(q.name for q in folder.iterdir()),
              "\n     response:", json.dumps({k: resp[k] for k in resp if k not in ("usage", "requests", "content_blocks")}),
              "\n     usage:", json.dumps(resp["usage"]), "| blocks", len(resp["content_blocks"]), sorted(set(resp["content_blocks"])),
              "\n     reply.txt is the fixture:", (folder / "reply.txt").read_text(encoding="utf-8") == good,
              "| begins as it:", good.startswith((folder / "reply.txt").read_text(encoding="utf-8")),
              "| audit", list(rec["audit"])[:2], "| requests recorded:", len(resp.get("requests", [])))
        for q in resp.get("requests", [])[:3]:
            print("     request", json.dumps(q))
    for name in ("g-long-fail", "g-long-refused", "g-long-interrupt"):
        for f in results[name][1]:
            rec = json.loads((f / "run.json").read_text())
            print(name, f.name[-2:], "files", sorted(q.name for q in f.iterdir()),
                  "\n     failed:", rec.get("failed", "")[:420].replace("\n", " / "),
                  "\n     response:", json.dumps({k: rec["response"][k] for k in rec["response"] if k != "usage"})[:700],
                  "| audit", list(rec.get("audit", {}))[:1])
    second = json.loads((results["g-long"][1][0] / "response_2.json").read_text(encoding="utf-8"))["candidates"][0]
    chunks2 = [json.loads(line) for line in (results["g-long"][1][0] / "stream_events_2.jsonl").read_text(encoding="utf-8").splitlines()]
    print("g-long response_2.json: candidate keys", sorted(second), "| chunks of request 2:", len(chunks2), "of which with a token:",
          sum("continuationToken" in c["candidates"][0] for c in chunks2 if c.get("candidates")))
    for name in ("g-odd", "g-odd-nostream"):
        folder = results[name][1][0]
        parts = json.loads((folder / "response.json").read_text(encoding="utf-8"))["candidates"][-1]["content"]["parts"]
        print(name, "response.json parts:", [p if not isinstance(p, dict) else {k: (v if not isinstance(v, str) or len(v) < 40 else f"<{len(v)} characters>")
                                                                              for k, v in p.items()} for p in parts],
              "| reply.txt == fixture:", (folder / "reply.txt").read_text(encoding="utf-8") == open(fixtures / "reply_good.txt", encoding="utf-8").read())
    for name in ("g-carbon-nostream-32k", "g-nothink", "g-usage", "g-odd", "g-odd-nostream", "g-provider-flag", "g-timeout-opt", "g-max", "g-max-nostream", "g-max-empty",
                 "g-long-at-limit", "g-safety", "g-safety-nostream", "g-recitation", "g-blocked", "g-blocked-nostream", "g-toolcall", "g-503-not-late"):
        folder = results[name][1][0]
        rec = json.loads((folder / "run.json").read_text())
        print(name, "files", sorted(q.name for q in folder.iterdir()), "| timeout_seconds", rec["requested"]["timeout_seconds"],
              "\n     response:", json.dumps({k: rec["response"][k] for k in rec["response"] if k != "usage"}),
              "\n     usage:", json.dumps(rec["response"]["usage"]),
              "| reply chars", len((folder / "reply.txt").read_text(encoding="utf-8")), "| audit", list(rec["audit"])[:2])
    for name in ("g-always-503", "g-quota", "g-402", "g-badkey", "g-403", "g-404", "g-http-400", "g-stream-odd", "g-slow-stream", "g-slow-nostream",
                 "g-html", "g-cut-always", "g-cut-late", "g-drop", "g-drop-late", "g-503-late", "g-effort-minimal", "g-carbon-xhigh",
                 "g-carbon-nostream", "g-model-odd", "g-model-name", "g-base-v1"):
        for f in results[name][1]:
            rec = json.loads((f / "run.json").read_text())
            print(name, f.name[-2:], "files", sorted(q.name for q in f.iterdir()), "| endpoint", rec["requested"]["endpoint"],
                  "\n     failed:", rec.get("failed", "")[:420].replace("\n", " / "))

if which == "xai_files":
    print("\n==================== XAI with --xai-files ====================")
    PDF_FR = f"{build}/sources/fulltext/fr11_article.pdf"
    go("xf-ok-stream", "--model", "grok-mock-ok", "--xai-files", FR)
    go("xf-ok-nostream", "--model", "grok-mock-ok", "--xai-files", "--no-stream", "--effort", "default", FR)
    go("xf-ls11-runs2", "--model", "grok-mock-ok", "--xai-files", "--runs", "2", "--effort", "xhigh", "--max-tokens", "100000", LS)
    go("xf-pdf-given", "--model", "grok-mock-ok", "--xai-files", "--pdf", PDF_FR, FR)
    go("xf-nosearch", "--model", "grok-mock-nosearch", "--xai-files", FR)
    go("xf-websearch", "--model", "grok-mock-websearch", "--xai-files", FR)
    go("xf-xsearch", "--model", "grok-mock-xsearch", "--xai-files", "--no-stream", FR)
    go("xf-bad", "--model", "grok-mock-bad", "--xai-files", FR)
    go("xf-retry-429", "--model", "grok-mock-429", "--xai-files", FR)
    go("xf-retry-cut", "--model", "grok-mock-cut", "--xai-files", FR)
    go("xf-incomplete", "--model", "grok-mock-incomplete", "--xai-files", FR)
    print("\n--- the model call fails: the upload must still be deleted")
    go("xf-old-model", "--model", "grok-mock-old", "--xai-files", "--runs", "2", FR)
    go("xf-403", "--model", "grok-mock-403", "--xai-files", "--runs", "2", FR)
    go("xf-credits", "--model", "grok-mock-credits", "--xai-files", "--runs", "2", FR)
    go("xf-error-event", "--model", "grok-mock-error-event", "--xai-files", "--runs", "2", FR)
    go("xf-slow", "--model", "grok-mock-slow", "--xai-files", "--timeout", "2", "--runs", "2", FR)
    go("xf-html", "--model", "grok-mock-html", "--xai-files", "--no-stream", FR)
    go("xf-interrupt", "--model", "grok-mock-ok", "--xai-files", "--runs", "2", FR, interrupt=True)
    print("\n--- the upload fails: no run, no folder")
    go("xf-up403", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("UP403"))
    go("xf-upecho", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("UPECHO"))
    go("xf-upnoid", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("UPNOID"))
    go("xf-uphtml", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("UPHTML"))
    go("xf-upsize", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("UPSIZE"))
    go("xf-updrop", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("UPDROP"))
    go("xf-up-noserver", "--model", "grok-mock-ok", "--xai-files", FR, env={"XAI_BASE_URL": "http://127.0.0.1:9/v1"})
    print("\n--- the deletion has trouble")
    go("xf-del500", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("DEL500"))
    go("xf-delflaky", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("DELFLAKY"))
    go("xf-dellost", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("DELLOST"))
    go("xf-delno", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("DELNO"))
    go("xf-del403", "--model", "grok-mock-ok", "--xai-files", "--runs", "2", FR, env=keyed("DEL403"))
    go("xf-delecho", "--model", "grok-mock-ok", "--xai-files", FR, env=keyed("DELECHO"))
    print("\n--- no call expected in these")
    go("xf-with-no-pdf", "--model", "grok-mock-ok", "--xai-files", "--no-pdf", FR)
    go("xf-openai", "--model", "gpt-mock-ok", "--xai-files", FR)
    go("xf-anthropic", "--model", "claude-mock-ok", "--xai-files", FR)
    go("xf-dry-run", "--dry-run", "--xai-files", FR)
    go("xf-no-key", "--model", "grok-mock-ok", "--xai-files", FR, env={"XAI_API_KEY": None})
    go("xf-effort-max", "--model", "grok-mock-ok", "--xai-files", "--effort", "max", FR)
    go("xf-still-refused", "--model", "grok-mock-ok", FR)
    print("\n--- text-only still as before")
    go("xf-textonly", "--model", "grok-mock-ok", "--no-pdf", FR)
    print("\n===== files and records (xai with --xai-files) =====")
    for name in ("xf-ok-stream", "xf-ok-nostream"):
        rec = show(name)
        print("  xai_files:", json.dumps(rec.get("xai_files")))
        ev = results[name][1][0] / "stream_events.jsonl"
        if ev.exists():
            lines = [json.loads(l) for l in ev.read_text(encoding="utf-8").splitlines()]
            print("  stream_events.jsonl:", len(lines), "events;", "digested strings:",
                  sum(json.dumps(l).count("characters, sha256") for l in lines),
                  "| any text delta kept:", any(str(l.get("type")).endswith(".delta") for l in lines))
            print("  tool-call events:", [(l["type"], l["item"].get("name"), l["item"].get("call_id"), str(l["item"].get("input"))[:60])
                                          for l in lines if l.get("type") == "response.output_item.done" and str(l["item"].get("type")).endswith("_call")])
    for name in ("xf-ls11-runs2", "xf-pdf-given", "xf-nosearch", "xf-websearch", "xf-xsearch", "xf-bad", "xf-retry-429", "xf-retry-cut",
                 "xf-incomplete", "xf-old-model", "xf-403", "xf-credits", "xf-error-event", "xf-slow", "xf-html", "xf-interrupt",
                 "xf-del500", "xf-delflaky", "xf-dellost", "xf-delno", "xf-del403", "xf-delecho", "xf-textonly"):
        for f in results[name][1]:
            rec = json.loads((f / "run.json").read_text())
            resp = rec.get("response") or {}
            print(name, f.name[-2:], "files", sorted(q.name for q in f.iterdir()),
                  "\n     tools:", rec["requested"]["tools"], "| blocks", rec["requested"]["content_blocks"],
                  "| pdf_route" , "yes" if rec["requested"].get("pdf_route") else "no",
                  "\n     xai_files:", json.dumps({k: v for k, v in (rec.get("xai_files") or {}).items() if k != "file"}),
                  "| file id", ((rec.get("xai_files") or {}).get("file") or {}).get("id"),
                  "\n     note:", resp.get("note"), "| server_side_tools:", json.dumps(resp.get("server_side_tools")),
                  "\n     failed:", rec.get("failed", "")[:230].replace("\n", " / "))

if which == "audit":
    print("\n==================== A reply with a comma left before a closing brace or bracket ====================")
    go("c-clean", "--model", "grok-mock-ok", "--no-pdf", FR)
    go("c-comma", "--model", "grok-mock-comma", "--no-pdf", FR)
    go("c-comma-nostream", "--model", "grok-mock-comma", "--no-pdf", "--no-stream", FR)
    go("c-comma2", "--model", "grok-mock-comma2", "--no-pdf", "--runs", "2", FR)
    go("c-comma-files", "--model", "grok-mock-comma", "--xai-files", FR)
    go("c-broken", "--model", "grok-mock-broken", "--no-pdf", FR)
    print("\n===== files and records =====")
    clean = json.loads((results["c-clean"][1][0] / "scores.json").read_text(encoding="utf-8"))
    for name, fixture in (("c-clean", "reply_good.txt"), ("c-comma", "reply_comma.txt"), ("c-comma-nostream", "reply_comma.txt"),
                          ("c-comma2", "reply_comma2.txt"), ("c-comma-files", "reply_comma.txt"), ("c-broken", "reply_broken.txt")):
        for f in results[name][1]:
            rec = json.loads((f / "run.json").read_text())
            aud = rec["audit"]
            print(name, f.name[-2:], sorted(q.name for q in f.iterdir()),
                  "\n     audit:", json.dumps({k: aud[k] for k in aud if k != "items"}),
                  "\n     reply.txt is the reply as sent:", (f / "reply.txt").read_text(encoding="utf-8") == open(fixtures / fixture, encoding="utf-8").read(),
                  "| scores.json equals the clean reply's:", (json.loads((f / "scores.json").read_text(encoding="utf-8")) == clean) if (f / "scores.json").exists() else "no scores.json")
            if (f / "audit.md").exists():
                lines = (f / "audit.md").read_text(encoding="utf-8").splitlines()
                print("     audit.md:", " / ".join(l[:150] for l in lines[2:9] if l.strip()))
                print("     first flag:", next((l[:200] for l in lines if l.startswith("1. ")), None))

blob = ""
for code, folders, printed in results.values():
    blob += printed
    for f in folders:
        for p in f.iterdir():
            blob += p.read_text(encoding="utf-8", errors="replace")
print("\nAnthropic test key anywhere in saved files or printed output:", KEY_A in blob)
print("OpenAI test key anywhere in saved files or printed output:   ", KEY_O in blob)
print("xAI test key anywhere in saved files or printed output:      ", any(k in blob for k in KEYS_X), f"({len(KEYS_X)} key(s) tried)")
print("Google test key anywhere in saved files or printed output:   ", KEY_G in blob)
print("'6789' tail of the echoed key anywhere:", "***6789" in blob, "| 'sk-[removed]' present:", "sk-[removed]" in blob)
print("'fXYZ' tail of the echoed xAI key anywhere:", "***fXYZ" in blob, "| 'xai-[removed]' present:", "xai-[removed]" in blob)
print("exit codes:", {k: v[0] for k, v in results.items()})
