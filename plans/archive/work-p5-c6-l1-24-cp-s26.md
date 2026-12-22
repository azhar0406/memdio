# P5-C6-L1-24-CP-S26 — All 24 lines (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** Quote all 24 lines of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **24 lines / 1,895 bytes**, SHA-256 `f157e654…c08c0`, tracked and clean (HEAD blob
`cbcc1814…`). All 24 lines are quoted verbatim below. The record splits into three parts: the
**header/metadata block** (lines 1–13) — an `=` rule (line 1), the criterion title (line 2), a second
`=` rule (line 3), and a column-aligned `label : value` set of ten metadata entries covering command,
working directory, UTC start/end, HEAD, snapshot manifest SHA-256, Python version, pytest version,
host OS, and host/uname (lines 4–13, line 13 carrying the kernel banner `… Fri Sep  4 …`); a blank
line (line 14); and the **full test output block** (lines 15–24) — the `FULL TEST OUTPUT` banner
(line 15), a two-line `pytest_asyncio` deprecation warning (lines 16–17) plus its `warnings.warn(...)`
source line (line 18), the progress dots padded to `[100%]` (line 19), the `12 passed in 11.59s`
summary (line 20), the `END FULL TEST OUTPUT` banner (line 21), a blank line (line 22), `Exit code: 0`
(line 23), and the `Skip/failure check` verdict (line 24). The whole file is **pure ASCII** (verified
with `grep -P '[^\x00-\x7F]'` over the entire file and `cat -A`), with no trailing whitespace on any
line.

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

## All 24 lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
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
| 14 | *(blank)* |
| 15 | `============================= FULL TEST OUTPUT =============================` |
| 16 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 17 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".` |
| 18 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 19 | `............                                                             [100%]` |
| 20 | `12 passed in 11.59s` |
| 21 | `=========================== END FULL TEST OUTPUT ===========================` |
| 22 | *(blank)* |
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

## Notes on the window

- **Lines 1–3** — the opening `=` rule, the criterion title, and a closing `=` rule.
- **Lines 4–13** — the column-aligned metadata block. Each line is `label` padded with spaces to a
  column, then ` : ` then `value`: `Command`, `Working directory`, `UTC start`, `UTC end`, `HEAD`,
  `Snapshot manifest sha256`, `Python`, `Pytest`, `Host OS`, and `Host/uname`. Line 4's command carries
  the `MEMDIO_PARITY_REQUIRE=1` env prefix; line 8 carries the full HEAD SHA; line 9 the snapshot
  manifest SHA-256; line 13 the kernel banner with `Fri Sep  4` (two spaces after `Sep`).
- **Line 14** — blank separator between header and test output.
- **Line 15** — the `FULL TEST OUTPUT` banner (`=`-padded).
- **Lines 16–17** — a `pytest_asyncio` deprecation warning: line 16 the file/line source
  (`plugin.py:306`) and the "unset `asyncio_default_fixture_loop_scope`" message; line 17 its
  continuation describing future "function" scope and the valid loop scopes (`function`, `class`,
  `module`, `package`, `session`).
- **Line 18** — the source line raising the warning: `  warnings.warn(PytestDeprecationWarning(
  _DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (two-space indent).
- **Line 19** — twelve test-progress dots padded with spaces to `[100%]`.
- **Line 20** — the summary `12 passed in 11.59s`.
- **Line 21** — the `END FULL TEST OUTPUT` banner (`=`-padded).
- **Line 22** — blank.
- **Line 23** — `Exit code: 0`.
- **Line 24** — the `Skip/failure check` verdict: `0 skipped, 0 failed` (label padded before the
  colon).

## Non-ASCII check

`grep -P '[^\x00-\x7F]'` over the entire file matched nothing — the file (and therefore the whole
24-line window) is pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per
line and no `M-` escape sequences). No line carries trailing whitespace or tabs.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

All 24 lines of `c6-loader-pipeline-parity-s24.txt` (1,895 B / 24 L, tracked and clean, blob
`cbcc1814…`) are quoted verbatim above. The file is the criterion-6 loader-pipeline-parity evidence:
the header/metadata block (two `=` rules framing the criterion title, then ten column-aligned
metadata entries for command, cwd, UTC start/end, HEAD, snapshot manifest SHA-256, Python 3.11.2,
pytest 9.2.0, host OS, and host/uname), a blank line, and the full test output block (the
`FULL TEST OUTPUT` banner, a two-line `pytest_asyncio` deprecation warning plus its `warnings.warn`
source line, twelve dots padded to `[100%]`, the `12 passed in 11.59s` summary, the END banner, a
blank, `Exit code: 0`, and the `Skip/failure check: 0 skipped, 0 failed` verdict). The whole file is
pure ASCII with no trailing whitespace.
