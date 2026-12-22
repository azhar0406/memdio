# P5-C8-GREEN-L1-11-BD-S26 — All 11 lines (verbatim) of `c8-native-green-run.txt` with SHA-256 / size

**Task:** Quote all 11 lines of `phase5-results/c8-native-green-run.txt` verbatim, with SHA-256 and size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`, `cat -A`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`c8-native-green-run.txt` is **11 lines / 1,212 bytes**, SHA-256 `49e12730…d057f`, tracked and clean
(HEAD blob `441bd6c8…`). It is a short, all-green native-run evidence record: a UTC stamp and full command
header (lines 1–3), the pytest-asyncio deprecation warning (lines 4–7), the two progress lines reaching
`[100%]` (lines 8–9), the `81 passed in 38.12s` summary (line 10), and `# exit: 0` (line 11). The file is
pure ASCII (no non-ASCII characters). All 11 lines are quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-native-green-run.txt` |
| Size (bytes) | 1,212 |
| Lines (`wc -l`) | 11 |
| SHA-256 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| Git blob | `441bd6c8e1c0a8465263fd37996988de96f41b47` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c8-native-green-run.txt` | 11 |
| Bytes | `wc -c c8-native-green-run.txt` | 1,212 |
| SHA-256 | `sha256sum c8-native-green-run.txt` | `49e12730…d057f` |

## All 11 lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `#UTC 2026-12-17T03:34:42Z` |
| 2 | `# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` |
| 3 | `# --- successful native run (memdio_rs wheel installed) ---` |
| 4 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 5 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 6 | *(blank)* |
| 7 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 8 | `........................................................................ [ 88%]` |
| 9 | `.........                                                                [100%]` |
| 10 | `81 passed in 38.12s` |
| 11 | `# exit: 0` |

Raw verbatim (no prefix):

```
#UTC 2026-12-17T03:34:42Z
# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py
# --- successful native run (memdio_rs wheel installed) ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
........................................................................ [ 88%]
.........                                                                [100%]
81 passed in 38.12s
# exit: 0
```

## Notes on the window

- **Lines 1–3** — header block: UTC stamp, the full command (native-required gate `MEMDIO_PARITY_REQUIRE=1`
  over five test modules), and the "successful native run" annotation.
- **Lines 4–5** — the pytest-asyncio deprecation warning (two lines).
- **Line 6** — blank line.
- **Line 7** — the `warnings.warn(...)` line that follows the deprecation text.
- **Lines 8–9** — the two pytest progress lines, reaching `[ 88%]` then `[100%]`.
- **Line 10** — `81 passed in 38.12s` (all-green summary).
- **Line 11** — `# exit: 0` (exit code comment).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

All 11 lines of `c8-native-green-run.txt` (1,212 B / 11 L, tracked and clean, blob `441bd6c8…`) are quoted
verbatim above. The evidence is an all-green native-run record: command header, the deprecation warning, the
progress lines to `[100%]`, `81 passed in 38.12s`, and `# exit: 0` — internally consistent for criterion 8's
green run.
