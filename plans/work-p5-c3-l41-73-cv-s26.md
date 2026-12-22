# P5-C3-L41-73-CV-S26 — Lines 41–73 (verbatim) of `c3-native-python-byte-parity-final-s24.txt`

**Task:** Quote lines 41–73 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **73 lines / 5,516 bytes**, SHA-256 `7dbc44e7…ce75`, tracked and clean (HEAD blob
`c26f0384…`). Lines 41–73 (33 lines) are the **tail** of the criterion-3 native-python byte-parity
evidence record. They comprise: the final entry of the `build_inputs_sha256:` enumeration
(line 41, `src/multichannel.rs` with its SHA-256, indented five spaces under the label); the **versions
block** (lines 42–49: `# Versions:` header plus Python, Python executable, rustc, cargo, `rustup active
toolchain`, maturin, and pytest); the **commands-to-run block** (lines 50–52: `# Commands to run:` plus
the pytest line with the `MEMDIO_PARITY_REQUIRE=1` prefix, and an Environment note); a lone `#` (line
53); the `=` rule (line 54); the **RUN 1** header and metadata (lines 55–62: `RUN 1`, `command`, `cwd`,
`env_extra`, UTC start/end, `exit code: 0`, and the `stdout+stderr (verbatim, merged; complete):`
header); the merged pytest stdout+stderr (lines 63–68: a two-line `pytest_asyncio` deprecation warning,
a blank line, its `warnings.warn(...)` source line, twelve dots padded to `[100%]`, and the
`11 passed in 1.29s` summary — the blank line 65 sits between the warning continuation and the source
line); a second `=` rule (line 70); and the **VERIFY SUMMARY** block (lines 71–73: the `VERIFY SUMMARY:`
title, the `run 1` line reporting `exit code 0` and `output_bytes=793`, and the `C3-VERDICT=PASS`
line). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size (bytes) | 5,516 |
| Lines (`wc -l`) | 73 |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c3-native-python-byte-parity-final-s24.txt` | 73 |
| Bytes | `wc -c c3-native-python-byte-parity-final-s24.txt` | 5,516 |
| SHA-256 | `sha256sum c3-native-python-byte-parity-final-s24.txt` | `7dbc44e7…ce75` |

## Lines 41–73 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 41 | `#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a` |
| 42 | `# Versions:` |
| 43 | `#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])` |
| 44 | `#   Python executable: /home/node/work/memdio/.venv/bin/python` |
| 45 | `#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)` |
| 46 | `#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)` |
| 47 | `#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` |
| 48 | `#   maturin: maturin 1.16.0` |
| 49 | `#   pytest: pytest 9.2.0` |
| 50 | `# Commands to run:` |
| 51 | `#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 52 | `# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)` |
| 53 | `#` |
| 54 | `================================================================================` |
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
#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a
# Versions:
#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])
#   Python executable: /home/node/work/memdio/.venv/bin/python
#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)
#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)
#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   maturin: maturin 1.16.0
#   pytest: pytest 9.2.0
# Commands to run:
#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)
#
================================================================================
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

- **Line 41** — the last entry of the `build_inputs_sha256:` enumeration: `src/multichannel.rs`
  indented five spaces under the label, followed by its file-specific SHA-256 (`bfa3b2f1…f987a`).
- **Lines 42–49** — the versions block. Line 42 is the `# Versions:` header; lines 43–49 give
  `Python` (note `Oct  7` with two spaces in the build timestamp), the Python executable path, `rustc`,
  `cargo`, the `rustup active toolchain` (with its absolute `rust-toolchain.toml` override), `maturin`,
  and `pytest`.
- **Lines 50–52** — the commands-to-run block: the `#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m
  pytest -q tests/test_native_python_byte_parity.py` line and the `# Environment:` note that the
  native-required gate means a missing `.so` fails hard.
- **Line 53** — a lone `#`.
- **Line 54** — the `=` rule.
- **Lines 55–62** — the opening of **RUN 1**: `RUN 1`, `command`, `cwd`, `env_extra`
  (`MEMDIO_PARITY_REQUIRE=1` with the note that it was removed unless set here), UTC start/end,
  `exit code: 0`, and the `stdout+stderr (verbatim, merged; complete):` header.
- **Lines 63–68** — the merged pytest stdout+stderr: the `pytest_asyncio` deprecation warning across
  lines 63–64, a blank line 65, its `warnings.warn(...)` source line (line 66), twelve dots padded to
  `[100%]` (line 67), and the `11 passed in 1.29s` summary (line 68).
- **Line 69** — blank.
- **Line 70** — the second `=` rule.
- **Lines 71–73** — the **VERIFY SUMMARY**: the title, the `run 1` line reporting `exit code 0` and
  `output_bytes=793`, and the `C3-VERDICT=PASS` verdict line (each bullet indented two spaces).
- Every `#`-prefixed line in the header portion begins with `# `; the RUN 1/summary lines are bare
  key/value lines. No line carries trailing whitespace (confirmed via `cat -A`).

## Non-ASCII check

`sed -n '41,73p' c3-native-python-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing —
the window is pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and
no `M-` escape sequences). Notably line 43 contains `Oct  7` (two spaces), which is ASCII and is
preserved verbatim.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 41–73 of `c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 L, tracked and clean, blob
`c26f0384…`) are quoted verbatim above. This 33-line window is the tail of the criterion-3 evidence: the
last `build_inputs_sha256:` entry (`src/multichannel.rs`), the versions block (Python 3.11.2 with
`Oct  7`, rustc 1.85.0, cargo 1.85.0, maturin 1.16.0, pytest 9.2.0, etc.), the commands-to-run block,
the `=` rule, the start of RUN 1 (`command`, `cwd`, `env_extra`, UTC start/end, `exit code: 0`,
stdout/stderr header), the merged pytest output (`pytest_asyncio` deprecation warning, `warnings.warn`
line, twelve dots padded to `[100%]`, `11 passed in 1.29s`), and the VERIFY SUMMARY (`run 1: exit code 0;
output_bytes=793`, `C3-VERDICT=PASS`). The window is pure ASCII.
