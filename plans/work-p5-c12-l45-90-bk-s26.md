# P5-C12-L45-90-BK-S26 — Lines 45–90 (verbatim) of `c12-rust-verification-loop.txt`

**Task:** Quote lines 45–90 of `phase5-results/c12-rust-verification-loop.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **107 lines / 6,875 bytes**, SHA-256 `743c2444…fe79`, tracked and clean (HEAD blob
`4bc8a784…`). Lines 45–90 (46 lines) hold the middle of the verification-loop record: the tail of the
`Versions:` block, the `HOST` section, the sequential `COMMANDS` list (fmt, clippy, test, machete,
deny, maturin, pytest), the `RESULTS` table (all seven steps exit 0 over the 07:46:04Z–07:46:11Z
window), the `Output detail` block (fmt clean; clippy's seven `test result: ok` lines; machete "no
unused dependencies"; deny "advisories ok, bans ok, licenses ok, sources ok" plus three non-fatal
license-not-encountered warnings), and the start of the `NATIVE BINDING` section (so_path, blob sha,
size, build_id, wheel). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'`).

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

## Lines 45–90 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 45 | `#   cargo-deny 0.22.3` |
| 46 | `#   maturin 1.16.0` |
| 47 | *(blank)* |
| 48 | `# HOST` |
| 49 | `#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux` |
| 50 | `#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| 51 | `#   VERSION_ID="12"` |
| 52 | *(blank)* |
| 53 | `# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):` |
| 54 | `#   1) cargo fmt --check` |
| 55 | `#   2) cargo clippy --all-targets -- -D warnings` |
| 56 | `#   3) cargo test --locked` |
| 57 | `#   4) cargo machete` |
| 58 | `#   5) cargo deny check` |
| 59 | `#   then: ../.venv/bin/maturin develop --locked` |
| 60 | `#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 61 | *(blank)* |
| 62 | `# RESULTS (UTC window, exit code)` |
| 63 | `#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0` |
| 64 | `#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0` |
| 65 | `#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0` |
| 66 | `#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0` |
| 67 | `#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0` |
| 68 | `#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0` |
| 69 | `#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0` |
| 70 | *(blank)* |
| 71 | `# Output detail:` |
| 72 | `#   fmt:      no output (clean).` |
| 73 | `#   clippy:   0 warnings, 0 errors;     Finished \`dev\` profile [unoptimized + debuginfo] target(s) in 2.41s` |
| 74 | `#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests` |
| 75 | `#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s` |
| 76 | `#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| 77 | `#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s` |
| 78 | `#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s` |
| 79 | `#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s` |
| 80 | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| 81 | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| 82 | `#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!` |
| 83 | `#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)` |
| 84 | *(blank)* |
| 85 | `# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)` |
| 86 | `#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| 87 | `#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| 88 | `#   size_bytes=9188200 mtime=Dec 17 07:46` |
| 89 | `#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| 90 | `#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)` |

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
# Output detail:
#   fmt:      no output (clean).
#   clippy:   0 warnings, 0 errors;     Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.41s
#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests
#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s
#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s
#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!
#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)
#
# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)
#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   size_bytes=9188200 mtime=Dec 17 07:46
#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)
```

## Notes on the window

- **Lines 45–46** — tail of the `Versions:` block: `cargo-deny 0.22.3` and `maturin 1.16.0`.
- **Lines 48–51** — the `HOST` section (kernel, `Debian GNU/Linux 12 (bookworm)`).
- **Lines 53–60** — the sequential `COMMANDS` list: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`, then `maturin develop --locked`, then the `MEMDIO_PARITY_REQUIRE=1` pytest gate — all under the pinned 1.85.0 toolchain.
- **Lines 62–69** — the `RESULTS` table: seven steps (`fmt`, `clippy`, `test`, `machete`, `deny`, `maturin`, `pytest`) spanning 07:46:04Z → 07:46:11Z, each `exit 0`.
- **Lines 71–83** — the `Output detail` block: fmt clean; clippy's summary line and seven `test result: ok` lines (29/72/5/8/1/0/0 passed); machete "no unused dependencies"; deny "advisories ok, bans ok, licenses ok, sources ok" with three non-fatal license-not-encountered warnings (0BSD/Unlicense/Zlib).
- **Lines 85–90** — the start of the `NATIVE BINDING` section: so_path, the `.so` blob sha (`d70bd1e9…`), size (9,188,200 B), build ID, and the wheel name.

## Non-ASCII check

`sed -n '45,90p' c12-rust-verification-loop.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window
is pure ASCII.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 45–90 of `c12-rust-verification-loop.txt` (6,875 B / 107 L, tracked and clean, blob `4bc8a784…`)
are quoted verbatim above. This 46-line window is the middle of the verification-loop record: the tail
of `Versions`, the `HOST` block, the sequential `COMMANDS` list, the all-zero-exit `RESULTS` table over
the 07:46:04Z–07:46:11Z window, the `Output detail` block (fmt/clippy's seven test results/machete/deny),
and the opening of the `NATIVE BINDING` section. The window is pure ASCII.
