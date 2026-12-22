# P5-C7-L1-16-SE-S26 — c7-optout-leg-s24.txt 16-Line Verbatim Quote

**Task:** Quote all 16 lines verbatim of `phase5-results/c7-optout-leg-s24.txt`; write `plans/work-p5-c7-l1-16-se-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- `phase5-results/c7-optout-leg-s24.txt` — tracked (`git ls-files --error-unmatch` succeeded)
- File sha256: `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`
- 16 lines, 1256 bytes, plain LF, no CR, no trailing spaces (verified with `cat -A`: plain `$` endings)
- All bytes are pure ASCII (no non-ASCII bytes)
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git log -1 --format='%H %s'` on the file: `dfdef82edec067880cca8b6592adbfaa01eddc3f wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`
- `git status --porcelain --untracked-files=no -- phase5-results/c7-optout-leg-s24.txt`: empty (clean)

## Line Identification

The source file contains exactly 16 LF-terminated lines (last LF at offset 1255; total 1256 bytes). Per-line byte counts:

| Line | Bytes | Offset start |
|------|--------|-------------|
| 1    | 146    | 0           |
| 2    | 37     | 147        |
| 3    | 115    | 185        |
| 4    | 33     | 301        |
| 5    | 13     | 335        |
| 6    | 90     | 349        |
| 7    | 0      | 440        |
| 8    | 3      | 441        |
| 9    | 185    | 445        |
| 10   | 429    | 631        |
| 11   | 0      | 1061       |
| 12   | 76     | 1062       |
| 13   | 79     | 1139       |
| 14   | 19     | 1219       |
| 15   | 3      | 1239       |
| 16   | 12     | 1243       |

(content bytes: 146+37+115+33+13+90+0+3+185+429+0+76+79+19+3+12 = 1251, plus 16 LF bytes = 1256 total bytes.)

## Exact Text — every line, verbatim

Line-numbered view:

```
1: Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
2: Versions: Python 3.11.2, pytest 9.2.0
3: Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
4: UTC: Thu Dec 17 06:51:07 UTC 2026
5: HEAD: 64fae9b
6: Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
7: (empty line)
8: ---
9: /home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
10: The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
11: (empty line)
12:   warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
13: ................                                                         [100%]
14: 16 passed in 14.72s
15: ---
16: Exit Code: 0
```

Byte-exact verbatim block (byte-identical to the source content — verified with `cmp` after extracting):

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

## Exact Match Check

- `git ls-files --error-unmatch phase5-results/c7-optout-leg-s24.txt` → `phase5-results/c7-optout-leg-s24.txt` (tracked)
- `git status --porcelain --untracked-files=no -- phase5-results/c7-optout-leg-s24.txt` → empty (clean)
- File sha256: `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` (matches `wc -l` = 16 and `wc -c` = 1256)
- `cat -A` line-by-line: plain LF `$` endings, lines 7 and 11 empty (`$`), no trailing spaces, no CR
- No non-ASCII bytes anywhere in the file (pure ASCII)
- Verbatim block extracted from the report and compared to the live file with `cmp` → byte-identical (0 differences)

## Status

- The 16 lines of `c7-optout-leg-s24.txt` are quoted verbatim and verified byte-exact against the live source.
- No source files were modified.
