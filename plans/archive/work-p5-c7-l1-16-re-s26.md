# P5-C7-L1-16-RE-S26 — All 16 lines (verbatim) of `c7-optout-leg-s24.txt`

**Task:** Quote all 16 lines of `phase5-results/c7-optout-leg-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **16 lines / 1,256 bytes**, SHA-256 `7cf06505…ca58`, tracked and clean (HEAD blob
`55287bf8…`). All 16 lines are quoted verbatim below. The record is the criterion-7 **opt-out leg** of the
Rust/Python parity evidence: a pytest run with `MEMDIO_USE_RUST=0` (the native Rust extension is forced
off, so the Python fallback is exercised) over two test modules
(`tests/test_codec_parity_matrix.py` and `tests/test_codec_determinism.py`), which collected and passed
16 tests with exit code 0. The window covers: the `Command:` line (1, `MEMDIO_PARITY_REQUIRE=1
MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q ...`), `Versions:` (2, Python 3.11.2, pytest 9.2.0),
`Host:` (3, `Linux a7yr9xquq7 … x86_64 GNU/Linux`), `UTC:` (4), `HEAD:` (5, `64fae9b`), the
`Snapshot Manifest SHA256:` line (6), a blank line (7), a `---` rule (8), the
`pytest_asyncio/plugin.py:306` `PytestDeprecationWarning` banner (9, with the multi-line message on
10), the `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` source line
(11, indented two spaces), a blank line (12), the test progress dots line `................  [100%]`
(13, indented two spaces), the `16 passed in 14.72s` summary (14), a `---` rule (15), and `Exit Code: 0`
(16). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`) and carries no
trailing whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size (bytes) | 1,256 |
| Lines (`wc -l`) | 16 |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c7-optout-leg-s24.txt` | 16 |
| Bytes | `wc -c c7-optout-leg-s24.txt` | 1,256 |
| SHA-256 | `sha256sum c7-optout-leg-s24.txt` | `7cf06505…ca58` |

## All 16 lines (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 2 | `Versions: Python 3.11.2, pytest 9.2.0` |
| 3 | `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 4 | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| 5 | `HEAD: 64fae9b` |
| 6 | `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 7 | `` |
| 8 | `---` |
| 9 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 10 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 11 | `` |
| 12 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 13 | `................                                                         [100%]` |
| 14 | `16 passed in 14.72s` |
| 15 | `---` |
| 16 | `Exit Code: 0` |

Raw verbatim (no prefix):

```
Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
Versions: Python 3.11.2, pytest 9.2.0
Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
UTC: Thu Dec 17 06:51:07 UTC 2026
HEAD: 64fae9b
Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91

---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
................                                                         [100%]
16 passed in 14.72s
---
Exit Code: 0
```
