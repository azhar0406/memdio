# P5-C6-EVIDENCE-COMMAND-LINES-AV-S26 — Lines 1–24 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** Quote lines 1–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A` (whitespace markers), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **24 lines / 1,895 bytes**, SHA-256 `f157e654…c08c0`, tracked and clean (HEAD blob
`cbcc1814…`). It contains exactly 24 lines, so quoting lines 1–24 reproduces the entire file. Line 14 is a
blank line; the remaining lines carry leading-column metadata aligned by padding.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size (bytes) | 1,895 |
| Lines (`wc -l`) | 24 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Tracked / clean | yes / 0 changes |

## Lines 1–24 (verbatim)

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

Notes on the verbatim content (from `cat -A`):

- Lines 1 and 3 are `=` divider lines.
- Lines 4–13 are aligned metadata (command, working directory, UTC start/end, HEAD, snapshot manifest
  sha256, Python, pytest, Host OS, Host/uname).
- Line 14 is blank.
- Line 15 opens the test-output block (`FULL TEST OUTPUT`); lines 16–18 are the pytest deprecation warning
  text; line 19 shows the progress line `............` padding to `[100%]`; line 20 is `12 passed in
  11.59s`; line 21 closes the output block.
- Line 22 is blank; lines 23–24 are the exit code (`0`) and the skip/failure check (`0 skipped, 0 failed`).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 1–24 of `c6-loader-pipeline-parity-s24.txt` (1,895 B / 24 L, tracked and clean, blob `cbcc1814…`) are
quoted verbatim above. This reproduces the whole file: the criterion-6 loader-pipeline-parity evidence header,
the run metadata (native parity mode `MEMDIO_PARITY_REQUIRE=1`, working directory, timestamps, HEAD, snapshot
manifest sha256, Python 3.11.2, pytest 9.2.0, host), a blank line, the full pytest output block (12 passed in
11.59s), and the closing exit code `0` / skip-failure check `0 skipped, 0 failed`.
