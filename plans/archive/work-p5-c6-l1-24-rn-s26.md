# P5-C6-L1-24-RN-S26 — Verbatim Quote of c6-loader-pipeline-parity-s24.txt Lines 1–24

**Task:** Quote L1–24 verbatim of `phase5-results/c6-loader-pipeline-parity-s24.txt`.

**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no benchmark ran.

## Source

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size (bytes) | 1,895 |
| Lines (`wc -l`) | 24 (NL-terminated; final byte `\n`) |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob (HEAD) | `cbcc1814…ebe` (tracked, clean status) |
| Non-ASCII in L1–24 | none — pure ASCII throughout |
| Empty lines in window | L14, L22 |

Lines 1–24 (verbatim, live source)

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

## Per-line byte annotations (live)

### L1 (80 bytes)

```
================================================================================
```

### L2 (82 bytes)

```
Criterion 6 evidence: loader pipeline parity passes in required native parity mode
```

### L3 (80 bytes)

```
================================================================================
```

### L4 (117 bytes)

```
Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
```

### L5 (49 bytes)

```
Working directory        : /home/node/work/memdio
```

### L6 (47 bytes)

```
UTC start                : 2026-12-17T07:14:38Z
```

### L7 (47 bytes)

```
UTC end                  : 2026-12-17T07:14:50Z
```

### L8 (67 bytes)

```
HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
```

### L9 (91 bytes)

```
Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
```

### L10 (40 bytes)

```
Python                   : Python 3.11.2
```

### L11 (39 bytes)

```
Pytest                   : pytest 9.2.0
```

### L12 (57 bytes)

```
Host OS                  : Debian GNU/Linux 12 (bookworm)
```

### L13 (137 bytes)

```
Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
```

### L14 (0 bytes)

```

```

### L15 (76 bytes)

```
============================= FULL TEST OUTPUT =============================
```

### L16 (185 bytes)

```
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
```

### L17 (369 bytes)

```
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".
```

### L18 (76 bytes)

```
  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
```

### L19 (79 bytes)

```
............                                                             [100%]
```

### L20 (19 bytes)

```
12 passed in 11.59s
```

### L21 (76 bytes)

```
=========================== END FULL TEST OUTPUT ===========================
```

### L22 (0 bytes)

```

```

### L23 (12 bytes)

```
Exit code: 0
```

### L24 (46 bytes)

```
Skip/failure check       : 0 skipped, 0 failed
```
## Read-only confirmation

`git status --porcelain --` on the source file returned nothing (tracked, unmodified); reads only, no edit, no mutation, no benchmark. The single quote block above is extracted from the live source bytes and was compared for exact equality, line by line, against the same bytes.

## Verdict

All 24 lines of L1–24 (1,895-byte file; window 1,894 bytes) quoted verbatim, byte-for-byte exact against the live source at capture time (2026-12-18, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`). No source, plan, decision, evidence or fixture file was edited; no Git mutation; no benchmark ran. Only this report file was written.
