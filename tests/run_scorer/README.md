# Offline tests for the runner and the audit

These test `scripts/run_scorer.py` and `scripts/audit_scores.py` without calling any API. No key is needed, and nothing is written into the repo.

```
python3 tests/run_scorer/run_tests.py
```

It takes about 20 seconds and ends with `RESULT: all as expected`, or with a diff of what changed. It needs only Python's standard library. The expectations are the same under Python 3.9, 3.10 and 3.13.

**Not for a scorer prompt.** `make_fixtures.py` and `expected/` hold scores for FR11 taken from Pilot Exhibit 2. Like the exhibits, they never go into a scorer prompt.

## What is here

| File | What it is |
|---|---|
| `run_tests.py` | The one command. Starts the stand-ins, runs the cases, compares with `expected/`, runs the unit checks. |
| `cases.py` | The cases: 149 for the four provider paths and the checks that make no call (66 of them for Google), 39 for `--xai-files`, 6 for replies with a stray comma. Each case is one `go(name, arguments…)` line. |
| `standin_anthropic.py`, `standin_openai.py`, `standin_xai.py`, `standin_google.py` | Local stand-ins for the four APIs. The model name in a request chooses the behaviour: a normal reply, an overload, a cut stream, a refusal, a reply that goes silent, and so on. Each file's header lists them. |
| `make_fixtures.py` | Writes the six replies the stand-ins send back: one that audits clean, one with 18 planted errors, one cut short, three with stray commas. |
| `unit_parse_reply.py` | 34 checks of the rule for a comma left before a closing brace or bracket. |
| `expected/` | What the cases printed and what each stand-in received, as last recorded. |

## What a pass shows, and what it does not

Each stand-in was written from the provider's own documentation, as read on the date in its header. Where the documentation is silent the shapes are guesses, and the header says which. The Google stand-in's header also says what the live replies showed, and the stand-in follows them.

A pass shows two things. The runner sends what that documentation asks for and reads what it shows. And nothing the tests cover has changed since the expectations were recorded.

A pass does not show that a live API behaves as its stand-in does. Only a live run shows that, and study collaborators make those.

## After changing the runner or the audit

1. Run the tests. If the result is `all as expected`, the change altered nothing the tests cover.
2. If something differs and you meant it: `python3 tests/run_scorer/run_tests.py --update`, then read `git diff tests/run_scorer/expected`. Every changed line should be one you meant.
3. Commit the expectations with the change that caused them.

`expected/SUITE.requests_PROVIDER.jsonl` lists every request a stand-in received, with the sha256 of the body, the prompt and the PDF. A change to one provider's code must leave the other providers' request files untouched. That is how "the other requests did not change" is shown.

Those hashes also change when the instrument, the wrapper, a transcript or a PDF changes. That is intended: a change of payload shows up here.

## Adding a provider

The OpenAI, xAI and Google paths were added this way.

1. Read the provider's API documentation. Record the pages and the date in the stand-in's header and in `sources/running-a-scorer.md` under "Settings". Advice from another model about an API is a starting point to check against the documentation.
2. Write `standin_PROVIDER.py`. It should refuse what the documentation says the API refuses (a missing header, an unknown field, a setting the model does not take) and reply in the documented shapes, including the failures: overload, rate limit, out of credit, a cut stream, a refusal, a reply cut off at the token cap.
3. Add it to `STANDINS` in `run_tests.py` and give `cases.py` its port.
4. Add its block of cases to the `providers` suite in `cases.py`. The existing blocks are the pattern.
5. Run with `--update` and read the diff. The request files of the other providers must not change.

## Options

- `--suite NAME` runs one of `providers`, `xai_files`, `audit`, `unit`. It can be repeated.
- `--keep DIR` leaves the working files (run folders, stand-in logs) in a new folder outside the repo. Without it they go to a temporary folder, which is removed unless something differed.
- `--repo DIR` tests another copy of the repo with these cases.
