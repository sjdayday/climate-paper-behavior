#!/usr/bin/env python3
"""Run the offline tests of scripts/run_scorer.py and scripts/audit_scores.py.

    usage: run_tests.py [--suite NAME ...] [--update] [--keep DIR] [--repo DIR]

Nothing here calls a real API or needs a key, and nothing is written into the repo
(except by --update, which rewrites the files in expected/).

What a run does, for each suite of cases.py (providers, xai_files, audit):
  1. writes the reply fixtures to a temporary folder (make_fixtures.py);
  2. starts the stand-in servers, one for each provider, on free local ports;
  3. runs the suite's cases against them with this Python;
  4. compares, with what is recorded in expected/:
       SUITE.txt                      everything the cases printed: the runner's own output
                                      for each case, its exit status and what it recorded
       SUITE.requests_PROVIDER.jsonl  every request each stand-in received, in order: path,
                                      headers sent, sha256 of the body, of the prompt and of
                                      the PDF
Then it runs the unit checks (unit_parse_reply.py).

Port numbers, run stamps, temporary paths, errno values and the sha256 of the audit script
are replaced by placeholders before comparing, so the expectations do not depend on the
machine or the minute. They do depend on the instrument, the wrapper, the transcripts and
the PDFs: the request files hold the sha256 of what was sent, so a change to any of those
shows up here, as it should.

After changing the runner or the audit on purpose: run with --update, then read `git diff
tests/run_scorer/expected`. Every changed line should be a change you meant. A change to one
provider's code must leave the other providers' request files untouched.

Exit status: 0 everything matched, 1 something differed or a unit check failed.
"""
import argparse
import difflib
import os
import pathlib
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_fixtures  # noqa: E402

SUITES = ("providers", "xai_files", "audit")
STANDINS = (("anthropic", "standin_anthropic.py"), ("openai", "standin_openai.py"), ("xai", "standin_xai.py"),
            ("google", "standin_google.py"))


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def normalise(text, work, repo):
    """Take out what differs from one run or machine to the next."""
    for path, word in sorted(((str(work), "<OUT>"), (str(repo), "<REPO>")), key=lambda x: -len(x[0])):
        text = text.replace(path, word)
    text = re.sub(r"\d{8}T\d{6}Z", "<STAMP>", text)
    text = re.sub(r"127\.0\.0\.1:\d+", "127.0.0.1:<PORT>", text)
    text = re.sub(r"\[Errno \d+\]", "[Errno <N>]", text)
    text = re.sub(r"(`scripts/audit_scores\.py` \(sha256 `)[0-9a-f]{16}", r"\1<AUDIT-SCRIPT>", text)
    return text


def run_suite(suite, repo, work):
    """Run one suite. Returns {file name in expected/: text}."""
    out = work / suite
    out.mkdir()
    env = dict(os.environ, NO_PROXY="127.0.0.1,localhost", no_proxy="127.0.0.1,localhost")
    ports, servers, logs = {}, [], []
    try:
        for tag, script in STANDINS:
            ports[tag] = free_port()
            logs.append(open(out / f"standin_{tag}.out", "w"))
            servers.append(subprocess.Popen(
                [sys.executable, "-B", str(HERE / script), str(ports[tag]), str(work / "fixtures"), str(out / f"requests_{tag}.jsonl")],
                stdout=logs[-1], stderr=subprocess.STDOUT, env=env))
        for tag, port in ports.items():
            for _ in range(200):
                try:
                    socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
                    break
                except OSError:
                    time.sleep(0.05)
            else:
                sys.exit(f"the {tag} stand-in did not start; see {out}/standin_{tag}.out")
        done = subprocess.run(
            [sys.executable, "-B", str(HERE / "cases.py"), "--repo", str(repo), "--out", str(out / "runs"),
             "--fixtures", str(work / "fixtures"), "--suite", suite,
             "--anthropic", str(ports["anthropic"]), "--openai", str(ports["openai"]), "--xai", str(ports["xai"]),
             "--google", str(ports["google"])],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd=str(repo))
    finally:
        for s in servers:
            s.terminate()
        for s in servers:
            s.wait()
        for fh in logs:
            fh.close()
    printed = done.stdout.decode("utf-8", "replace")
    if done.returncode:
        printed += f"\ncases.py stopped with exit status {done.returncode}\n"
    got = {f"{suite}.txt": normalise(printed, work, repo)}
    for tag, _ in STANDINS:
        log = out / f"requests_{tag}.jsonl"
        if log.exists() and log.stat().st_size:
            got[f"{suite}.requests_{tag}.jsonl"] = normalise(log.read_text(encoding="utf-8"), work, repo)
    return got


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--suite", action="append", choices=SUITES + ("unit",), help="run only this (may be repeated)")
    ap.add_argument("--update", action="store_true", help="record what the runs give as the new expectations")
    ap.add_argument("--keep", metavar="DIR", help="put the working files in DIR and leave them (it must not exist)")
    ap.add_argument("--repo", default=str(HERE.parents[1]), help="the repo whose scripts/ and sources/ are tested")
    a = ap.parse_args()
    repo = pathlib.Path(a.repo).resolve()
    chosen = a.suite or list(SUITES) + ["unit"]
    if a.keep:
        work = pathlib.Path(a.keep).resolve()
        if work.exists():
            sys.exit(f"{work} exists already")
        if repo in work.parents or work == repo:
            sys.exit("keep the working files outside the repo")
        work.mkdir(parents=True)
    else:
        work = pathlib.Path(tempfile.mkdtemp(prefix="run_scorer_tests_")).resolve()
    expected = HERE / "expected"
    bad = []
    try:
        make_fixtures.write_all(work / "fixtures")
        print(f"Python {sys.version.split()[0]}; repo {repo}; working files in {work}")
        for suite in [s for s in SUITES if s in chosen]:
            started = time.time()
            got = run_suite(suite, repo, work)
            recorded = sorted(p.name for p in expected.glob(f"{suite}.*"))
            for name in sorted(set(got) | set(recorded)):
                have = got.get(name)
                want = (expected / name).read_text(encoding="utf-8") if (expected / name).exists() else None
                if a.update:
                    if have is None:
                        (expected / name).unlink()
                        print(f"  removed   expected/{name}")
                    elif have != want:
                        with open(expected / name, "w", encoding="utf-8", newline="") as fh:
                            fh.write(have)
                        print(f"  recorded  expected/{name}")
                    continue
                if have == want:
                    continue
                bad.append(name)
                print(f"  DIFFERS   expected/{name}")
                lines = list(difflib.unified_diff((want or "").splitlines(), (have or "").splitlines(),
                                                  "expected", "this run", lineterm="", n=1))
                for line in lines[:60]:
                    print("    " + line[:240])
                if len(lines) > 60:
                    print(f"    ... {len(lines) - 60} more lines")
                if have is not None:
                    (work / suite / ("got_" + name)).write_text(have, encoding="utf-8")
            cases = got[f"{suite}.txt"].count("\n##### ")
            print(f"{suite}: {cases} cases in {time.time() - started:.0f} s"
                  + ("" if a.update else "; " + ("as expected" if not any(n.startswith(suite + ".") for n in bad) else "NOT as expected")))
        if "unit" in chosen:
            done = subprocess.run([sys.executable, "-B", str(HERE / "unit_parse_reply.py"), str(repo)],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            tail = done.stdout.decode("utf-8", "replace").strip().splitlines()
            print("unit: " + (tail[-1] if tail else "no output"))
            if done.returncode:
                bad.append("unit")
                for line in tail:
                    if line.startswith("FAIL"):
                        print("    " + line[:240])
    finally:
        if a.keep or bad:
            print(f"working files left in {work}")
        else:
            shutil.rmtree(work, ignore_errors=True)
    if a.update:
        print("Expectations recorded. Read `git diff tests/run_scorer/expected` before committing them.")
    print("RESULT: " + ("FAILED: " + ", ".join(bad) if bad else "updated" if a.update else "all as expected"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
