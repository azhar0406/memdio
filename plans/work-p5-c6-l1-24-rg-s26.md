# Work Plan — P5 C6 L1-24 RG-S26 Verification Report

**Task:** Verify `c6-loader-pipeline-parity-s24.txt` SHA-256, size, line count, and quote lines 1-24 verbatim.
**Mode:** READ-ONLY. Only this report was written. No source edits, no git mutations, no benchmarks.

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | 1,895 bytes |
| Line Count | 24 lines |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |

## Verbatim Content (Lines 1-24)

```text
================================================================================
Criterion 6 evidence: loader pipeline parity passes in required native parity mode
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
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default to keep the current behavior.
  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 11.59s
=========================== END FULL TEST OUTPUT ===========================

Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```

## Result

L1-24 quoted above: the tail of the mac2/short round-doc list (r01-r05), `workload: short`, `n_round_docs: 5`, and the start of the `checks` array with four complete PASS checks (python.status, rust.status, wrong_fraction_max, known_divergences) and the opening of a fifth. File: 9,403 B, SHA-256 `8828a0f0…efcb`, valid JSON, 276 lines with an unterminated last line.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-24-rg-s26.md` | created (this report) |
