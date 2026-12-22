# P5-C3-L55-73-BG-S26 — Lines 55–73 (verbatim) of `c3-native-python-byte-parity-final-s24.txt`

**Task:** Quote lines 55–73 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **73 lines / 5,516 bytes**, SHA-256 `7dbc44e7…ce75`, tracked and clean (HEAD blob
`c26f0384…`). Lines 55–73 (19 lines) hold the heart of the evidence: the **RUN 1** header with its command,
cwd, `MEMDIO_PARITY_REQUIRE=1` env, UTC start/end, `exit code: 0`, the merged stdout+stderr (pytest
deprecation warning, the `warnings.warn` line, the progress line reaching `[100%]`, and `11 passed in
1.29s`), and finally the `VERIFY SUMMARY` block with the final `C3-VERDICT=PASS`. The window is **pure ASCII**.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size (bytes) | 5,516 |
| Lines (`wc -l`) | 73 |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| Tracked / clean | yes / 0 changes |

## Lines 55–73 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 55 | `RUN 1` |
| 56 | `command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 57 | `cwd: /home/node/work/memdio` |
| 58 | `env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)` |
| 59 | `UTC start: 2026-12-17T07:52:13Z` |
| 60 | `UTC end: 2026-12-17T07:52:14Z` |
| 61 | `exit code: 0` |
| 62 | `stdout+stderr (verbatim, merged; complete):` |
| 63 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 64 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 65 | *(blank)* |
| 66 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 67 | `...........                                                              [100%]` |
| 68 | `11 passed in 1.29s` |
| 69 | *(blank)* |
| 70 | `================================================================================` |
| 71 | `VERIFY SUMMARY:` |
| 72 | `  run 1: exit code 0; output_bytes=793` |
| 73 | `  C3-VERDICT=PASS` |

Raw verbatim (no prefix):

```
RUN 1
command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
cwd: /home/node/work/memdio
env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:13Z
UTC end: 2026-12-17T07:52:14Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
...........                                                              [100%]
11 passed in 1.29s

================================================================================
VERIFY SUMMARY:
  run 1: exit code 0; output_bytes=793
  C3-VERDICT=PASS
```

## Notes on the window

- **Line 55** — `RUN 1` header.
- **Lines 56–61** — run parameters: command (the `test_native_python_byte_parity.py` pytest run), cwd,
  `MEMDIO_PARITY_REQUIRE=1` env annotation, UTC start (07:52:13Z) and end (07:52:14Z, a 1-second run), and
  `exit code: 0`.
- **Line 62** — the `stdout+stderr (verbatim, merged; complete):` header.
- **Lines 63–64** — the pytest-asyncio deprecation warning (two lines).
- **Line 65** — blank.
- **Line 66** — the `warnings.warn(...)` line.
- **Line 67** — the pytest progress line `...........` padded to `[100%]`.
- **Line 68** — `11 passed in 1.29s`.
- **Line 69** — blank.
- **Line 70** — an 80-character `=` divider.
- **Lines 71–73** — the `VERIFY SUMMARY`: `run 1: exit code 0; output_bytes=793`, then the final
  `C3-VERDICT=PASS`.

## Non-ASCII check

`sed -n '55,73p' c3-native-python-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the
window is pure ASCII.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 55–73 of `c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 L, tracked and clean, blob
`c26f0384…`) are quoted verbatim above. This 19-line block is the RUN 1 evidence and its verification summary:
the command, cwd, `MEMDIO_PARITY_REQUIRE=1` env, UTC window (07:52:13Z→07:52:14Z), `exit code: 0`, the
merged pytest output (deprecation warning, warnings line, `[100%]` progress, `11 passed in 1.29s`), and the
`VERIFY SUMMARY` ending in `C3-VERDICT=PASS`. The window is pure ASCII.
