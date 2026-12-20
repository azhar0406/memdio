# P5-C6-L1-24-RI-S26 — Verbatim Quote of c6-loader-pipeline-parity-s24.txt Lines 1–24

**Task:** Quote L1–24 verbatim of `phase5-results/c6-loader-pipeline-parity-s24.txt`; write `plans/work-p5-c6-l1-24-ri-s26.md`.

## Source

- File: `phase5-results/c6-loader-pipeline-parity-s24.txt`
- Size: 1,895 bytes; 24 LF-terminated lines (file ends with a trailing newline)
- sha256sum: `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`
- Git: tracked (`git ls-files` shows it); `git status --porcelain --untracked-files=no -- phase5-results/c6-loader-pipeline-parity-s24.txt` → empty (tracked-clean)
- HEAD at capture: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- File is plain LF (no CRLF, no tabs, no trailing-space lines); the only empty lines are L14 and L22

## Line-by-Line Verbatim Quote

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

### L14 (0 bytes — empty line)

```

```

### L15 (76 bytes)

```
============================= FULL TEST OUTPUT =================================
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
=========================== END FULL TEST OUTPUT ==============================
```

### L22 (0 bytes — empty line)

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

## Byte Count Summary

- Total: 1,895 bytes; 24 LF-terminated lines
- Pure ASCII lines: L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14 (empty), L15, L16, L17, L18, L19, L20, L21, L22 (empty), L23, L24 — no bytes ≥ 0x80 in the file
- Line byte counts: L1=80, L2=82, L3=80, L4=117, L5=49, L6=47, L7=47, L8=67, L9=91, L10=40, L11=39, L12=57, L13=137, L14=0, L15=76, L16=185, L17=369, L18=76, L19=79, L20=19, L21=76, L22=0, L23=12, L24=46

## Status

- All 24 lines quoted verbatim and verified byte-for-byte against the live source.
- No source files were modified.
