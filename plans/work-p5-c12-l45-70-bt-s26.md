# P5-C12-L45-70-BT-S26 — Lines 45–70 (verbatim) of `c12-rust-verification-loop.txt`

**Task:** Quote lines 45–70 of `phase5-results/c12-rust-verification-loop.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers), a
Python UTF-8 scan for non-ASCII code points, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **107 lines / 6,875 bytes**, SHA-256 `743c2444…fe79`, tracked and clean (HEAD blob
`4bc8a784…`). Lines 45–70 (26 lines) are all comment lines (`# …`) at the tail of the tool-version block
and the full **COMMANDS** and **RESULTS** sections of the Rust verification-loop evidence record. Line 45
closes the tool list with `cargo-deny 0.22.3`, line 46 the last tool `maturin 1.16.0`, and line 47 closes
the tool block with `#`. Lines 48–51 are the **HOST** section (kernel, `PRETTY_NAME`, `VERSION_ID`);
lines 53–60 the **COMMANDS** section (the five `cargo` subcommands — `fmt --check`, `clippy`, `test`,
`machete`, `deny check` — followed by `maturin develop --locked` and the parity pytest); lines 62–69 the
**RESULTS** section (one line each for `fmt`, `clippy`, `test`, `machete`, `deny`, `maturin`, `pytest`,
all `exit 0` with UTC timestamps); and line 70 closes with a blank `#` comment. The window is **pure
ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`, which shows only a trailing `$` per line —
no trailing whitespace, no tabs, no non-ASCII).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size (bytes) | 6,875 |
| Lines (`wc -l`) | 107 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c12-rust-verification-loop.txt` | 107 |
| Bytes | `wc -c c12-rust-verification-loop.txt` | 6,875 |
| SHA-256 | `sha256sum c12-rust-verification-loop.txt` | `743c2444…fe79` |

## Lines 45–70 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 45 | `#   cargo-deny 0.22.3` |
| 46 | `#   maturin 1.16.0` |
| 47 | `#` |
| 48 | `# HOST` |
| 49 | `#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux` |
| 50 | `#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| 51 | `#   VERSION_ID="12"` |
| 52 | `#` |
| 53 | `# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):` |
| 54 | `#   1) cargo fmt --check` |
| 55 | `#   2) cargo clippy --all-targets -- -D warnings` |
| 56 | `#   3) cargo test --locked` |
| 57 | `#   4) cargo machete` |
| 58 | `#   5) cargo deny check` |
| 59 | `#   then: ../.venv/bin/maturin develop --locked` |
| 60 | `#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 61 | `#` |
| 62 | `# RESULTS (UTC window, exit code)` |
| 63 | `#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0` |
| 64 | `#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0` |
| 65 | `#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0` |
| 66 | `#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0` |
| 67 | `#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0` |
| 68 | `#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0` |
| 69 | `#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0` |
| 70 | `#` |

Raw verbatim (no prefix):

```
#   cargo-deny 0.22.3
#   maturin 1.16.0
#
# HOST
#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux
#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
#   VERSION_ID="12"
#
# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):
#   1) cargo fmt --check
#   2) cargo clippy --all-targets -- -D warnings
#   3) cargo test --locked
#   4) cargo machete
#   5) cargo deny check
#   then: ../.venv/bin/maturin develop --locked
#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
#
# RESULTS (UTC window, exit code)
#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0
#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0
#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0
#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0
#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0
#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0
#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0
#
```

## Notes on the window

- **Lines 45–47** — the tail of the tool list and its closing `#` line: `cargo-deny 0.22.3` and
  `maturin 1.16.0`.
- **Lines 48–51** — the **HOST** section: the kernel string (`Linux a7yr9xquq7 7.0.0-38-generic
  x86_64 GNU/Linux`), the `PRETTY_NAME` (`Debian GNU/Linux 12 (bookworm)`), and `VERSION_ID="12"`.
- **Line 53** — the **COMMANDS** header: sequential commands run from `memdio-rs/` with the pinned
  `1.85.0` toolchain.
- **Lines 54–58** — the five `cargo` subcommands in order: `fmt --check`, `clippy --all-targets -- -D
  warnings`, `test --locked`, `machete`, `deny check`.
- **Lines 59–60** — the two post-cargo steps: `maturin develop --locked` and the parity pytest under
  `MEMDIO_PARITY_REQUIRE=1` over `tests/test_native_python_byte_parity.py`.
- **Line 62** — the **RESULTS** header.
- **Lines 63–69** — one result line per command (`fmt`, `clippy`, `test`, `machete`, `deny`, `maturin`,
  `pytest`), each with a UTC window and `exit 0`.
- **Line 70** — a blank `#` comment closing the results section.

## Non-ASCII check

`sed -n '45,70p' c12-rust-verification-loop.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window is
pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-`
escape sequences, no trailing whitespace, and no tabs).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 45–70 of `c12-rust-verification-loop.txt` (6,875 B / 107 L, tracked and clean, blob `4bc8a784…`)
are quoted verbatim above. This 26-line window is all comment (`#`) lines: the tail of the tool list
(`cargo-deny 0.22.3`, `maturin 1.16.0`), the **HOST** section (kernel, `PRETTY_NAME`, `VERSION_ID`), the
full **COMMANDS** section (the five `cargo` subcommands followed by `maturin develop --locked` and the
parity pytest), and the full **RESULTS** section (one `exit 0` line each for `fmt`, `clippy`, `test`,
`machete`, `deny`, `maturin`, `pytest` with UTC windows). The window is pure ASCII.
