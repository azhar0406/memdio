# P5-C2-L36-70-ME-S26 — Lines 36–70 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** Quote lines 36–70 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **148 lines / 7,551 bytes**, SHA-256 `b3edf050…d757`, tracked and clean (HEAD blob
`bf78e7d4…`). Lines 36–70 (35 lines) span the tail of the frozen-snapshot build-inputs hash block, the
Versions block, and the opening of the first recorded test run. Lines 36–41 are the tail of the
`build_inputs_sha256:` enumeration — six `#`-prefixed file-hash entries indented five spaces (`memdio-rs/`
`Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs`, each
followed by its 64-hex SHA-256). Line 42 is the `# Versions:` label; lines 43–49 the versions block
(Python 3.11.2 with the `(main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` build string and the double space in
`Oct  7`, the venv python executable path, `rustc 1.85.0 (4d91de4e… 2025-02-17)`, `cargo 1.85.0 (d73d2caf…
2024-12-31)`, the `rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by …/rust-toolchain.
toml)` line, `maturin 1.16.0`, and `pytest 9.2.0`); lines 50–52 the "Commands to run" header
(`cd memdio-rs && cargo test --locked --test byte_parity`) plus a blank line; line 53 the full-width `=`
divider; line 54 the `RUN 1` section marker; lines 55–60 the RUN 1 metadata (`command: cargo test --locked
--test byte_parity`, `cwd: /home/node/work/memdio/memdio-rs`, `env_extra: <none> (MEMDIO_PARITY_REQUIRE
removed unless set here)`, `UTC start: 2026-12-17T07:52:11Z`, `UTC end: 2026-12-17T07:52:13Z`,
`exit code: 0`); line 61 the `stdout+stderr (verbatim, merged; complete):` label; lines 62–66 the cargo
build output (`Compiling pyo3-ffi v0.29.3`, `Compiling pyo3 v0.29.3`, `Compiling memdio-rs v0.1.0
(/home/node/work/memdio/memdio-rs)`, `Finished \`test\` profile [unoptimized + debuginfo] target(s) in
1.55s`, `Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)`); a blank line
(67); line 68 `running 72 tests`; and lines 69–70 the first two passing test lines
(`s1_header_1b_matches_golden_c1_a`, `crc32_computed_correctly_for_test_payloads`, each ending `... ok`).
The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`) with no leading or
trailing whitespace on any line.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size (bytes) | 7,551 |
| Lines (`wc -l`) | 148 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c2-byte-parity-final-s24.txt` | 148 |
| Bytes | `wc -c c2-byte-parity-final-s24.txt` | 7,551 |
| SHA-256 | `sha256sum c2-byte-parity-final-s24.txt` | `b3edf050…d757` |

## Lines 36–70 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 36 | `#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` |
| 37 | `#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` |
| 38 | `#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` |
| 39 | `#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` |
| 40 | `#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` |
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
| 51 | `#   cd memdio-rs && cargo test --locked --test byte_parity` |
| 52 | `#` |
| 53 | `================================================================================` |
| 54 | `RUN 1` |
| 55 | `command: cargo test --locked --test byte_parity` |
| 56 | `cwd: /home/node/work/memdio/memdio-rs` |
| 57 | `env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)` |
| 58 | `UTC start: 2026-12-17T07:52:11Z` |
| 59 | `UTC end: 2026-12-17T07:52:13Z` |
| 60 | `exit code: 0` |
| 61 | `stdout+stderr (verbatim, merged; complete):` |
| 62 | `   Compiling pyo3-ffi v0.29.3` |
| 63 | `   Compiling pyo3 v0.29.3` |
| 64 | `   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)` |
| 65 | `    Finished \`test\` profile [unoptimized + debuginfo] target(s) in 1.55s` |
| 66 | `     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)` |
| 67 | `` |
| 68 | `running 72 tests` |
| 69 | `test s1_header_1b_matches_golden_c1_a ... ok` |
| 70 | `test crc32_computed_correctly_for_test_payloads ... ok` |

Raw verbatim (no prefix):

```
#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223
#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379
#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd
#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10
#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461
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
#   cd memdio-rs && cargo test --locked --test byte_parity
#
================================================================================
RUN 1
command: cargo test --locked --test byte_parity
cwd: /home/node/work/memdio/memdio-rs
env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:11Z
UTC end: 2026-12-17T07:52:13Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
   Compiling pyo3-ffi v0.29.3
   Compiling pyo3 v0.29.3
   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s
     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)

running 72 tests
test s1_header_1b_matches_golden_c1_a ... ok
test crc32_computed_correctly_for_test_payloads ... ok
```
