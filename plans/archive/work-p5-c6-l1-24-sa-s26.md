# P5-C6-L1-24-SA-S26 — Criterion 6 Evidence Verbatim Quote (L1-24)

**Task:** Quote L1-24 verbatim of c6-loader-pipeline-parity-s24.txt
**Mode:** Read-only verification (report file only)
**Source:** phase5-results/c6-loader-pipeline-parity-s24.txt
**Capture:** 2026-12-18 (session 26)

## Source Facts

- Path: phase5-results/c6-loader-pipeline-parity-s24.txt
- Size: 1895 bytes
- Line count: 24 (including final LF)
- SHA-256: f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0
- LF: 24 (all 24 lines LF-terminated)
- CR: 0
- Non-ASCII bytes: 0 (pure ASCII / Latin-1 range, all bytes <= 127)
- Line 15: 76 chars + LF (banner line, 77 bytes)
- Line 21: 76 chars + LF (banner line, 77 bytes)
- Lines 14 and 22: 0-char empty lines (1 byte each incl LF)
- Lines 1, 2, 3, 15, 18, 21: 76/82/80/76/76/76 chars (see line table)
- git HEAD at capture: e1b9066412d4eb7e9ed3dc483d6f527803f186cb (wip(s24): final worker outputs and status before close)
- File tracked: yes (committed dfdef82 wip(s24)); working tree clean for this file (git status shows only decisions.md, memdio-issues.md, status.md modified)

## Line Identification

All 24 lines are LF-terminated plain-text evidence lines. The only empty lines are 14 and 22 (both 0-char lines, present as a bare blank line in the file). The two banner lines are 15 and 21 (both exactly 76 chars).

Full per-line byte table (chars + 1 LF each):

| Line | Chars | Bytes (incl LF) | Content |
|---:|---:|---:|---|
| 1 | 80 | 81 | `================================================================================` (80 equals signs) |
| 2 | 82 | 83 | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| 3 | 80 | 81 | `================================================================================` (80 equals signs) |
| 4 | 117 | 118 | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| 5 | 49 | 50 | `Working directory        : /home/node/work/memdio` |
| 6 | 47 | 48 | `UTC start                : 2026-12-17T07:14:38Z` |
| 7 | 47 | 48 | `UTC end                  : 2026-12-17T07:14:50Z` |
| 8 | 67 | 68 | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 9 | 91 | 92 | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 10 | 40 | 41 | `Python                   : Python 3.11.2` |
| 11 | 39 | 40 | `Pytest                   : pytest 9.2.0` |
| 12 | 57 | 58 | `Host OS                  : Debian GNU/Linux 12 (bookworm)` |
| 13 | 137 | 138 | `Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 14 | 0 | 1 | (empty) |
| 15 | 76 | 77 | `============================= FULL TEST OUTPUT =================================` (76 equal signs, 38 `=`, 33 spaces, `FULL TEST OUTPUT`, 35 `=`) |
| 16 | 185 | 186 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 17 | 369 | 370 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".` |
| 18 | 76 | 77 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 19 | 79 | 80 | `............                                                             [100%]` |
| 20 | 19 | 20 | `12 passed in 11.59s` |
| 21 | 76 | 77 | `=========================== END FULL TEST OUTPUT ===============================` (76 equal signs) |
| 22 | 0 | 1 | (empty) |
| 23 | 12 | 13 | `Exit code: 0` |
| 24 | 46 | 47 | `Skip/failure check       : 0 skipped, 0 failed` |

## Exact Text (L1-24) — verbatim, byte-exact

```text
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

## Non-ASCII Bytes

None. All bytes are in the ASCII range (0x00-0x7F). No non-ASCII characters require hex/UTF-8 annotation.

## Exact Match Check

Byte-for-byte comparison of the 24-line quoted block against the live source passed (each line compared and verified identical; the embedded fenced block re-read from the report file matches the live file byte-for-byte). Report SHA-256 of the 24-line quoted section equals the live source SHA-256: f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0.

## Status

**VERIFIED** — all 24 lines (L1-L24) quoted byte-exact against the live source; no mismatches, no non-ASCII bytes, no trailing-whitespace anomalies (line 14 and 22 are genuine empty lines, not whitespace-only lines).
