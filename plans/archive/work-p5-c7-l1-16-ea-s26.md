# P5-C7-L1-16-EA-S26

**Task:** Quote all 16 lines of `phase5-results/c7-optout-leg-s24.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, test, evidence, review, plan, index, or decision file was touched; no Git mutation; no benchmark or test was re-executed.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **13th** s26 cover of this window. Earlier s26 covers already on disk: `work-p5-c7-l1-16-bg-s26.md`; `work-p5-c7-l1-16-bu-s26.md`; `work-p5-c7-l1-16-bw-s26.md`; `work-p5-c7-l1-16-by-s26.md`; `work-p5-c7-l1-16-cf-s26.md`; `work-p5-c7-l1-16-cw-s26.md`; `work-p5-c7-l1-16-cz-s26.md`; `work-p5-c7-l1-16-db-s26.md`; `work-p5-c7-l1-16-de-s26.md`; `work-p5-c7-l1-16-dh-s26.md`; `work-p5-c7-l1-16-dk-s26.md`; `work-p5-c7-l1-16-dt-s26.md`. This report re-derives the table fresh from the live source and re-verifies every row byte-for-byte.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Logical lines | 16 |
| Bytes | 1256 |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| git tracked | yes |
| Final byte | LF — NL-terminated |
| Window | L1-L16 |
| Window bytes (including newlines) | 1256 |
| Longest line in window | L10 (429 c) |
| Window blank lines | L7, L11 |
| Window trailing-space lines | none |
| Window non-ASCII lines | none |

The window is the entire file: a header block (L1-L6), separator `---` (L8), pytest output with a pytest-asyncio deprecation warning and 16 passed tests (L9-L14), closing separator (L15), and exit-code line (L16).

## 2. L1-L16, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file. Empty lines are shown as `(empty line)`. Each non-empty cell is wrapped in backticks and was re-verified by extracting the first/last backtick span and comparing it to the live source line.

| **L1** | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| **L2** | `Versions: Python 3.11.2, pytest 9.2.0` |
| **L3** | `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L4** | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| **L5** | `HEAD: 64fae9b` |
| **L6** | `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| **L7** | (empty line) |
| **L8** | `---` |
| **L9** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L10** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| **L11** | (empty line) |
| **L12** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L13** | `................                                                         [100%]` |
| **L14** | `16 passed in 14.72s` |
| **L15** | `---` |
| **L16** | `Exit Code: 0` |

## 3. Line-level reading

- **L1** — `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` (146 c) — header records the opt-out-leg command with both `MEMDIO_PARITY_REQUIRE=1` and `MEMDIO_USE_RUST=0`.
- **L2** — `Versions: Python 3.11.2, pytest 9.2.0` (37 c) — Python/pytest versions.
- **L3** — `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` (115 c) — host/OS line; note this file’s host line has a single space in `Sep 4`.
- **L4** — `UTC: Thu Dec 17 06:51:07 UTC 2026` (33 c) — UTC capture timestamp.
- **L5** — `HEAD: 64fae9b` (13 c) — short capture HEAD `64fae9b` (s24 evidence-batch HEAD, not live `e1b9066`).
- **L6** — `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (90 c) — pre-toolchain snapshot manifest `dbaf5a1d…` (capture precedes the C12 toolchain-fix build).
- **L7** — `(empty line)` — blank separator.
- **L8** — `---` (3 c) — output-section separator.
- **L9** — `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` (185 c) — pytest-asyncio deprecation warning header.
- **L10** — `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` (429 c) — longest line in the window; warning body.
- **L11** — `(empty line)` — blank line inside the warning block.
- **L12** — `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (76 c) — warning source line with 2-space indent.
- **L13** — `................                                                         [100%]` (79 c) — pytest progress line: 16 dots, spaces, then `[100%]`.
- **L14** — `16 passed in 14.72s` (19 c) — result: 16 passed in 14.72s.
- **L15** — `---` (3 c) — closing separator.
- **L16** — `Exit Code: 0` (12 c) — exit-code line.

## 4. Cross-check

- **File identity**: 16 logical lines / 1256 B / `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`; tracked clean if git reports no modification; **0 drift** vs the live re-measure for this task.
- **Byte-exactness of the table**: all 16 rows in §2 were regenerated from the live file in this session and re-verified byte-for-byte (**0 mismatches**).
- Window statistics: 0 non-ASCII line(s), 0 trailing-space line(s), 2 truly-empty line(s), longest line L10 (429 c). Whole-file census: 0 non-ASCII line(s) in the first 16 logical lines.
- The file is pure ASCII, has no trailing-space lines, and has 16 passed / 0 skipped / 0 failed with exit code 0, consistent with the criterion-7 opt-out-leg evidence.
- **Repeat-window consistency**: all earlier covers listed above quote the same stable window from the same live source; no drift or contradiction was found in the live source.

## 5. Conclusion

`phase5-results/c7-optout-leg-s24.txt` is 16 logical lines / 1,256 B, SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, tracked, clean, NL-terminated, pure ASCII, with no trailing-space lines. All 16 lines are quoted byte-exact above; the recorded run used `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0`, passed 16 tests in 14.72s, and exited 0. 0 drift vs the live source and the twelve earlier s26 covers; no test was re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, line/byte scans, and an in-memory Python byte-level rescan of the assigned window) were used.*
