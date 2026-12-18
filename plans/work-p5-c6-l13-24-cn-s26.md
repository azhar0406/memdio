# P5-C6-L13-24-CN-S26 — Lines 13–24 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** Quote lines 13–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **24 lines / 1,895 bytes**, SHA-256 `f157e654…c08c0`, tracked and clean (HEAD blob
`cbcc1814…`). Lines 13–24 (12 lines) are the **host/uname line, the FULL TEST OUTPUT banner block,
and the closing pass/exit line**. Line 13 is the `Host/uname` entry (with the kernel banner `… Fri
Sep  4 …`, note the two spaces after `Sep`); line 14 is blank; lines 15–21 are the `FULL TEST OUTPUT`
section — the banner (line 15), a two-line `pytest_asyncio` deprecation warning (lines 16–17) plus its
`warnings.warn(...)` source line (line 18), the progress dots padded to `[100%]` (line 19), the
`12 passed in 11.59s` summary (line 20), and the `END FULL TEST OUTPUT` banner (line 21); line 22 is
blank; line 23 is `Exit code: 0`; and line 24 is the `Skip/failure check` verdict (`0 skipped, 0
failed`). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`).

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

## Lines 13–24 (verbatim, with line numbers)

| Line | Content |
|---:|---|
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

- **Line 13** — the `Host/uname` line; the label is padded with spaces to a column before the `:`.
  The value is the full `uname` string, including the kernel banner `Linux a7yr9xquq7 7.0.0-38-generic
  #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` (note the two spaces
  after `Sep`).
- **Line 14** — blank separator.
- **Line 15** — the `FULL TEST OUTPUT` banner (an `=`-padded rule with the title centered).
- **Lines 16–17** — a `pytest_asyncio` deprecation warning: line 16 carries the file/line source
  (`plugin.py:306`) and the "unset `asyncio_default_fixture_loop_scope`" message; line 17 is its
  continuation describing future "function" scope and the valid loop scopes (`function`, `class`,
  `module`, `package`, `session`).
- **Line 18** — the source line that raises the warning: `  warnings.warn(PytestDeprecationWarning(
  _DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (two-space indent).
- **Line 19** — the test-progress line: twelve dots then spaces padding to `[100%]`.
- **Line 20** — the summary `12 passed in 11.59s`.
- **Line 21** — the `END FULL TEST OUTPUT` banner (`=`-padded).
- **Line 22** — blank.
- **Line 23** — `Exit code: 0`.
- **Line 24** — the `Skip/failure check` verdict: `0 skipped, 0 failed` (label padded before the
  colon).

## Non-ASCII check

`sed -n '13,24p' c6-loader-pipeline-parity-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the
window is pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and
no `M-` escape sequences).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 13–24 of `c6-loader-pipeline-parity-s24.txt` (1,895 B / 24 L, tracked and clean, blob
`cbcc1814…`) are quoted verbatim above. This 12-line window is the host/uname line (with the kernel
banner `Fri Sep  4`), the FULL TEST OUTPUT section — the banner, a two-line `pytest_asyncio`
deprecation warning plus its `warnings.warn(...)` source line, the progress dots padded to `[100%]`,
the `12 passed in 11.59s` summary, and the END banner — and the closing `Exit code: 0` and
`Skip/failure check: 0 skipped, 0 failed` verdict. The window is pure ASCII.
