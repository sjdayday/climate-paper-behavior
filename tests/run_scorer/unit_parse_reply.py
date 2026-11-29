#!/usr/bin/env python3
"""Unit checks of audit_scores.parse_reply: what counts as a comma to drop, where it is
reported, and what is left alone.

    usage: unit_parse_reply.py [REPO_DIR]      (default: the repo this file is in)

Exit status 0 if every check passes, 1 otherwise.
"""
import json, pathlib, sys

sys.dont_write_bytecode = True                              # leave no __pycache__ in scripts/
repo = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parents[2])
sys.path.insert(0, repo + "/scripts")
import audit_scores as A  # noqa: E402

ok = bad = 0


def expect(name, text, want=None, repairs=None, error=False):
    global ok, bad
    try:
        got, reps = A.parse_reply(text)
    except ValueError as err:
        good = error
        shown = f"ValueError: {err}"
    else:
        good = (not error) and got == want and [(r["line"], r["column"], r["before"]) for r in reps] == (repairs or [])
        shown = f"{got!r} repairs {[(r['line'], r['column'], r['before']) for r in reps]}"
    ok, bad = ok + good, bad + (not good)
    print(("ok   " if good else "FAIL ") + name + ("" if good else f"\n       got {shown}\n       want {want!r} repairs {repairs} error={error}"))


def positions_point_at_commas(text):
    """Every reported line and column is a comma in the text as given."""
    _, reps = A.parse_reply(text)
    lines = text.split("\n")
    return all(lines[r["line"] - 1][r["column"] - 1] == "," for r in reps) and bool(reps)


# valid replies: nothing is touched, nothing is reported
expect("valid object", '{"a": 1, "b": [1, 2]}', {"a": 1, "b": [1, 2]})
expect("valid, comma and brace inside a string", '{"a": "x, }", "b": "y,]"}', {"a": "x, }", "b": "y,]"})
expect("valid, in a json fence", '```json\n{"a": 1}\n```', {"a": 1})
expect("valid, with text around it", 'Here it is:\n{"a": [1]}\nDone.', {"a": [1]})
expect("valid, escaped quote then comma-brace inside a string", '{"a": "he said \\"hi\\", }"}', {"a": 'he said "hi", }'})
expect("valid, backslash at the end of a string", '{"a": "c:\\\\", "b": 2}', {"a": "c:\\", "b": 2})
# one stray comma
expect("comma before }", '{"a": 1,}', {"a": 1}, [(1, 8, "}")])
expect("comma before ]", '{"a": [1, 2,]}', {"a": [1, 2]}, [(1, 12, "]")])
expect("comma, newline, }", '{\n  "a": 1,\n}', {"a": 1}, [(2, 9, "}")])
expect("comma, tab and CRLF, }", '{\r\n\t"a": 1,\t\r\n}', {"a": 1}, [(2, 8, "}")])
expect("nested", '{"a": {"b": [1, {"c": 2,}]}}', {"a": {"b": [1, {"c": 2}]}}, [(1, 24, "}")])
expect("stray comma after a string that holds comma-brace", '{"a": "x, }",}', {"a": "x, }"}, [(1, 13, "}")])
expect("stray comma after a string with an escaped quote", '{"a": "q\\", ]",\n}', {"a": 'q", ]'}, [(1, 15, "}")])
# more than one
expect("two stray commas", '{"a": [1,],\n "b": 2,\n}', {"a": [1], "b": 2}, [(1, 9, "]"), (2, 8, "}")])
# positions are in the reply as given, even behind a fence or leading text
expect("fence on the first line", '```json\n{"a": 1,\n}\n```', {"a": 1}, [(2, 8, "}")])
expect("fence and object on one line", '```json {"a": 1,}```', {"a": 1}, [(1, 16, "}")])
expect("leading prose", 'My reply follows.\n\n{"a": [1,]}', {"a": [1]}, [(3, 9, "]")])
for name, text in (("fence", '```json\n{"a": 1,\n}\n```'), ("one line fence", '```json {"a": 1,}```'), ("prose", 'x\n\n{"a": [1,]}'),
                   ("crlf", '{\r\n\t"a": 1,\t\r\n}'), ("two", '{"a": [1,],\n "b": 2,\n}')):
    good = positions_point_at_commas(text)
    ok, bad = ok + good, bad + (not good)
    print(("ok   " if good else "FAIL ") + f"reported positions are commas in the text as given ({name})")
# not mended: anything else
expect("doubled comma", '{"a": [1,,]}', error=True)
expect("comma then nothing", '{"a": [,]}', {"a": []}, [(1, 8, "]")])          # a lone comma is a stray comma too
expect("missing comma", '{"a": 1 "b": 2}', error=True)
expect("missing comma and a stray one", '{"a": 1 "b": 2,}', error=True)
expect("single quotes", "{'a': 1,}", error=True)
expect("cut off", '{"a": [1, 2', error=True)
expect("no object", "I cannot do that.", error=True)
expect("unescaped quote in a string", '{"a": "he said "hi"",}', error=True)
expect("no-break space between comma and brace", '{"a": 1,\u00a0}', error=True)
expect("comment", '{"a": 1, // note\n}', error=True)
expect("leading comma", '{,"a": 1}', error=True)
# the error raised for an unmendable reply is the one for the reply as it stood
try:
    A.parse_reply('{"a": 1 "b": 2,}')
except ValueError as err:
    try:
        json.loads('{"a": 1 "b": 2,}')
    except ValueError as plain:
        same = str(err) == str(plain)
    ok, bad = ok + same, bad + (not same)
    print(("ok   " if same else "FAIL ") + f"error for an unmendable reply is the strict parser's own: {err}")
print(f"\n{ok} passed, {bad} failed under Python {sys.version.split()[0]}")
sys.exit(1 if bad else 0)
