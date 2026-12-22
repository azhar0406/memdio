# P5-C6-L1-24-SE-S26 — Lines 1–24 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** Quote lines 1–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **24 lines / 1,895 bytes**, SHA-256 `f157e654…c08c0`, tracked and clean (HEAD blob
`cbcc1814…`). Lines 1–24 (24 lines) are the **entire head-through-footer block** of the criterion-6
"loader pipeline parity passes in required native parity mode" evidence record. Line 1 is a `=`-rule
banner; line 2 the title (`Criterion 6 evidence: loader pipeline parity passes in required native parity
mode`); line 3 another `=`-rule banner. Lines 4–13 are the aligned metadata block: `Command`
(`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`),
`Working directory`, `UTC start` / `UTC end` (2026-12-17T07:14:38Z → 07:14:50Z), `HEAD`
(`64fae9be…062e`), `Snapshot manifest sha256`, `Python` (3.11.2), `Pytest` (9.2.0), `Host OS`
(Debian GNU/Linux 12 bookworm), and `Host/uname` (Linux `a7yr9xquq7 7.0.0-38-generic …`). After a blank
line (14) the `=== FULL TEST OUTPUT ===` banner (15) frames the pytest output (16–20): the
`pytest_asyncio` deprecation warning about `asyncio_default_fixture_loop_scope` (16), its continuation
(17), the `warnings.warn(...)` source line (18), the `............ [100%]` progress line (19), and
`12 passed in 11.59s` (20). The `=== END FULL TEST OUTPUT ===` banner (21) closes the output; a blank
line (22) precedes the footer: `Exit code: 0` (23) and `Skip/failure check : 0 skipped, 0 failed` (24).
The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`) and carries no
trailing whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size (bytes) | 1,895 |
| Lines (`wc -l`) | 24 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c6-loader-pipeline-parity-s24.txt` | 24 |
| Bytes | `wc -c c6-loader-pipeline-parity-s24.txt` | 1,895 |
| SHA-256 | `sha256sum c6-loader-pipeline-parity-s24.txt` | `f157e654…c08c0` |

## Lines 1–24 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `================================================================================` |
| 2 | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| 3 | `================================================================================` |
| 4 | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| 5 | `Working directory        : /home/node/work/memdio` |
| 6 | `UTC start                : 2026-12-17T07:14:38Z` |
| 7 | `UTC end                  : 2026-12-17T07:14:50Z` |
| 8 | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 9 | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 10 | `Python                   : Python 3.11.2` |
| 11 | `Pytest                   : pytest 9.2.0` |
| 12 | `Host OS                  : Debian GNU/Linux 12 (bookworm)` |
| 13 | `Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 14 | `` |
| 15 | `============================= FULL TEST OUTPUT =============================` |
| 16 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 17 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".` |
| 18 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 19 | `............                                                             [100%]` |
| 20 | `12 passed in 11.59s` |
| 21 | `=========================== END FULL TEST OUTPUT ===========================` |
| 22 | `` |
| 23 | `Exit code: 0` |
| 24 | `Skip/failure check       : 0 skipped, 0 failed` |

Raw verbatim (no prefix):

```
================================================================================
Criterion 6 evidence: loader pipeline parity passes in required native parity mode
================================================================================
Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
Working directory        : /home/node/work/memdio
UTC start                : 2026-12-17T07:14:38Z
UTC end                  : 2026-12-17T07:14:50Z
HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
Python                   : Python 3.11.2
Pytest                   : pytest 9.2.0
Host OS                  : Debian GNU/Linux 12 (bookworm)
Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux

============================= FULL TEST OUTPUT =============================
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".
  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 11.59s
=========================== END FULL TEST OUTPUT ===========================

Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```
