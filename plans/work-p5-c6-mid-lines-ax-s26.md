# P5-C6-MID-LINES-AX-S26 — Lines 10–23 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** Quote lines 10–23 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A` (whitespace markers), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **24 lines / 1,895 bytes**, SHA-256 `f157e654…c08c0`, tracked and clean (HEAD blob
`cbcc1814…`). Lines 10–23 are the middle window: the interpreter/pytest/host metadata, the test-output block
open marker, the deprecation warning, the progress line, the pass summary, the output-close marker, a blank
line, and the `Exit code: 0` line.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size (bytes) | 1,895 |
| Lines (`wc -l`) | 24 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Tracked / clean | yes / 0 changes |

## Lines 10–23 (verbatim)

```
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
```

Notes on the window:

- **Lines 10–13** — aligned metadata: Python `3.11.2`, pytest `9.2.0`, Host OS (`Debian GNU/Linux 12
  (bookworm)`), and Host/uname (note the kernel build string contains "Ubuntu SMP" while the host distro is
  Debian).
- **Line 14** — blank line.
- **Line 15** — `FULL TEST OUTPUT` open marker.
- **Lines 16–17** — the pytest deprecation warning (two lines).
- **Line 18** — `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`.
- **Line 19** — progress line `............` padded to `[100%]`.
- **Line 20** — `12 passed in 11.59s`.
- **Line 21** — `END FULL TEST OUTPUT` close marker.
- **Line 22** — blank line.
- **Line 23** — `Exit code: 0`.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 10–23 of `c6-loader-pipeline-parity-s24.txt` (1,895 B / 24 L, tracked and clean, blob `cbcc1814…`) are
quoted verbatim above. This middle window carries the interpreter/pytest/host metadata, the full pytest output
block (deprecation warning, progress line, `12 passed in 11.59s`), and the trailing `Exit code: 0`.
