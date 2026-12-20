# P5-C6-HEADER-IDENTITY-W-S26 Verification Report

**Task:** Record first 14 lines of `c6-loader-pipeline-parity-s24.txt` verbatim and verify tool/host/UTC/HEAD.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Verbatim Header (First 14 Lines)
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
```

## 2. Field Verification
The metadata fields were audited against the live file content:

| Field | Live Value | Verdict |
| :--- | :--- | :---: |
| **Tool** | `Python 3.11.2`, `pytest 9.2.0` | ✅ Present |
| **Host** | `Debian GNU/Linux 12 (bookworm)`, `Linux a7yr9xquq7 ...` | ✅ Present |
| **UTC** | `2026-12-17T07:14:38Z` (start) / `2026-12-17T07:14:50Z` (end) | ✅ Present |
| **HEAD** | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` | ✅ Present |

## Conclusion
The first 14 lines of `c6-loader-pipeline-parity-s24.txt` have been recorded. All required identity markers (Tool, Host, UTC, and HEAD) are present and correctly specified.
