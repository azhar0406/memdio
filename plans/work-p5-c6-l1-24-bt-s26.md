# P5-C6-L1-24-BT-S26 — all 24 lines of `c6-loader-pipeline-parity-s24.txt`

**Task:** quote all 24 lines of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size / lines | 1,895 B / 24 lines |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |

## All 24 lines (verbatim)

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

L1, L2, L13, L14, L22 are as shown: L1-2 are the 80-char `=` banner and the criterion line; L13-14 open the FULL TEST OUTPUT block (`L14` is empty); L22 is empty. All lines end with a single LF.

## Result

All 24 lines quoted above: the criterion-6 banner, the run metadata (command, working directory, UTC start/end, HEAD `64fae9b`, snapshot manifest sha256, Python 3.11.2, pytest 9.2.0, host OS and uname), the FULL TEST OUTPUT block (pytest-asyncio warning, 12 dots, `12 passed in 11.59s`), and the summary (`Exit code: 0`, `0 skipped, 0 failed`). Whole file: 1,895 B, 24 lines, SHA-256 `f157e654…08c0`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-24-bt-s26.md` | created (this report) |
