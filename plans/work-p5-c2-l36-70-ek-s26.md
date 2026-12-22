# P5-C2-L36-70-EK-S26 — Lines 36–70 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** Quote lines 36–70 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **148 lines / 7,551 bytes**, SHA-256 `b3edf050…d757`, tracked and clean (HEAD blob
`bf78e7d4…`). Lines 36–70 (35 lines) are the **tail of the build-inputs SHA-256 enumeration, the
versions block, and the start of RUN 1's compiled output**. Lines 36–41 are the final six entries of
the `build_inputs_sha256:` block (`Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`,
`src/lib.rs`, `src/multichannel.rs`), each indented five spaces under the label. Lines 42–49 are the
versions block (`# Versions:` header plus Python, Python executable, rustc, cargo, rustup active
toolchain, maturin, and pytest). Lines 50–52 are the commands-to-run block (the
`#   cd memdio-rs && cargo test --locked --test byte_parity` line and a lone `#`). Line 53 is the
`=` rule; lines 54–60 open **RUN 1** (`command`, `cwd`, `env_extra`, UTC start/end, `exit code: 0`);
line 61 is the
`stdout+stderr (verbatim, merged; complete):` header; and lines 62–70 are the cargo compile output
(`Compiling` lines for `pyo3-ffi`, `pyo3`, `memdio-rs`, the `Finished` and `Running` lines, a blank
line, `running 72 tests`, and the first two `test ... ... ok` results). The window is **pure ASCII**
(verified with `grep -P '[^\x00-\x7F]'` and `cat -A`).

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
|---:|---|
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
| 67 | *(blank)* |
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

## Notes on the window

- **Lines 36–41** — the final six entries of the `build_inputs_sha256:` enumeration, each indented
  five spaces under the label: `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`,
  `src/lib.rs`, and `src/multichannel.rs`, each followed by its file-specific SHA-256.
- **Lines 42–49** — the versions block. Line 42 is the `# Versions:` header; lines 43–49 give
  `Python` (note `Oct  7` with two spaces in the build timestamp), the Python executable path,
  `rustc`, `cargo`, the `rustup active toolchain` (with its absolute `rust-toolchain.toml` override),
  `maturin`, and `pytest`.
- **Lines 50–52** — the commands-to-run block: the `#   cd memdio-rs && cargo test --locked
  --test byte_parity` line and a lone `#` on line 52.
- **Line 53** — the `=` rule.
- **Lines 54–60** — the opening of **RUN 1**: `RUN 1`, `command`, `cwd`, `env_extra`
  (`<none>` with the note that `MEMDIO_PARITY_REQUIRE` was removed), UTC start/end, and
  `exit code: 0`.
- **Line 61** — the `stdout+stderr (verbatim, merged; complete):` header.
- **Lines 62–64** — the cargo `Compiling` output for `pyo3-ffi v0.29.3`, `pyo3 v0.29.3`, and
  `memdio-rs v0.1.0` (three-space indent, line 64 carrying the local crate path).
- **Line 65** — the `Finished` line, carrying backticks around `test` (`   Compiling `test` profile
  …`).
- **Line 66** — the `Running` line, carrying backticks around the test binary path
  (`target/debug/deps/byte_parity-b0eef8420fb18c3e`).
- **Line 67** — blank separator.
- **Line 68** — `running 72 tests`.
- **Lines 69–70** — the first two `test ... ... ok` results of the run:
  `test s1_header_1b_matches_golden_c1_a` and `test crc32_computed_correctly_for_test_payloads`.
- Every line begins with either `# `, a leading space (cargo output), or is blank; the window has no
  trailing whitespace (confirmed via `cat -A`).

## Non-ASCII check

`sed -n '36,70p' c2-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window
is pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no
`M-` escape sequences). Notably line 43 contains `Oct  7` (two spaces) and lines 65–66 contain literal
backticks, all of which are ASCII and are preserved verbatim.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 36–70 of `c2-byte-parity-final-s24.txt` (7,551 B / 148 L, tracked and clean, blob `bf78e7d4…`)
are quoted verbatim above. This 35-line window is the tail of the build-inputs SHA-256 enumeration
(`Cargo.toml`→`multichannel.rs`), the versions block (Python 3.11.2 with `Oct  7`, rustc/cargo 1.85.0, maturin
1.16.0, pytest 9.2.0, etc.), the commands-to-run block, the `=` rule, the start of RUN 1
(`cargo test --locked --test byte_parity`, exit code 0), the stdout/stderr header, and the initial
cargo compile output (`Compiling pyo3-ffi/pyo3/memdio-rs`, the `Finished` and `Running` lines with backticks,
`running 72 tests`, and the first two `test … … ok` results). The window is pure ASCII.
