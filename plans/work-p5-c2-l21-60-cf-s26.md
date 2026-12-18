# P5-C2-L21-60-CF-S26 — Lines 21–60 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** Quote lines 21–60 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), `python3` (`repr` byte check + trailing-whitespace scan), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **148 lines / 7,551 bytes**, SHA-256 `b3edf050…d757`, tracked and clean (HEAD blob
`bf78e7d4…`). Lines 21–60 (40 lines) are the **toolchain/build-metadata block** and the **start of RUN 1**
of the Rust byte-parity evidence record. Lines 21–32 are build provenance (ELF file description, ELF
build ID, DT_NEEDED shared libraries, undefined CPython symbol count, exact build command, working
directory, build window, build task, raw-build-log path, toolchain, active toolchain, and the
`source_matches_build_inputs` flag); lines 33–41 are the `build_inputs_sha256:` enumeration of per-file
SHA-256 sums; lines 42–49 are the versions block (Python, Python executable, rustc, cargo, rustup active
toolchain, maturin, pytest); lines 50–52 are the commands-to-run block (the `cargo test` line and a lone
`#`); line 53 is the `=` rule; and lines 54–60 open **RUN 1** (`command`, `cwd`, `env_extra`, UTC
start/end, and `exit code: 0`). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and
`cat -A`).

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

## Lines 21–60 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 21 | `#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped` |
| 22 | `#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| 23 | `#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]` |
| 24 | `#   undefined_cpython_symbols: 81` |
| 25 | `#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |
| 26 | `#   working_directory: memdio-rs (repo root /home/node/work/memdio)` |
| 27 | `#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z` |
| 28 | `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` |
| 29 | `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` |
| 30 | `#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0` |
| 31 | `#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` |
| 32 | `#   source_matches_build_inputs: True` |
| 33 | `#   build_inputs_sha256:` |
| 34 | `#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8` |
| 35 | `#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` |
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

Raw verbatim (no prefix):

```
#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped
#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]
#   undefined_cpython_symbols: 81
#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked
#   working_directory: memdio-rs (repo root /home/node/work/memdio)
#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z
#   build_task: P5-C12-TOOLCHAIN-FIX (s24)
#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log
#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0
#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   source_matches_build_inputs: True
#   build_inputs_sha256:
#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8
#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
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
```

## Notes on the window

- **Lines 21–32** — build provenance. Line 21 records the ELF file description (64-bit LSB shared
  object, x86-64, dynamically linked, `BuildID[sha1]=142fc95a…`, `debug_info`, not stripped); line 22
  the ELF build ID; line 23 the `DT_NEEDED` shared libraries (`libz.so.1`, `libgcc_s.so.1`, `libm.so.6`,
  `libc.so.6`, `ld-linux-x86-64.so.2`) — the `0x0000000000000001 (NEEDED)` alignment columns are separated
  by multiple spaces (readelf output); line 24 the undefined CPython symbol count (81); line 25 the exact
  build command (maturin develop with `VIRTUAL_ENV`); lines 26–32 the working directory, build window,
  build task (`P5-C12-TOOLCHAIN-FIX (s24)`), raw-build-log path, toolchain string, active toolchain, and
  `source_matches_build_inputs: True`.
- **Lines 33–41** — the `build_inputs_sha256:` enumeration with per-file SHA-256 sums (indentation 5
  spaces under the label), covering `deny.toml`, `Cargo.lock`, `Cargo.toml`, `build.rs`,
  `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, and `src/multichannel.rs`.
- **Lines 42–49** — the versions block: Python 3.11.2 (note `Oct  7` with two spaces in the build
  timestamp), Python executable path, rustc, cargo, rustup active toolchain, maturin, and pytest.
- **Lines 50–52** — the commands-to-run block: the `cargo test --locked --test byte_parity` line and a
  lone `#`.
- **Line 53** — the `=` rule.
- **Lines 54–60** — the opening of **RUN 1**: `command`, `cwd`, `env_extra` (no extra env), UTC
  start/end, and `exit code: 0`.

## Non-ASCII check

`sed -n '21,60p' c2-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window is
pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-`
escape sequences). Notably line 23 contains many internal alignment spaces and line 43 contains
`Oct  7` (two spaces), all of which are ASCII and are preserved verbatim.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 21–60 of `c2-byte-parity-final-s24.txt` (7,551 B / 148 L, tracked and clean, blob `bf78e7d4…`) are
quoted verbatim above. This 40-line window is the toolchain/build-metadata block (ELF provenance,
`DT_NEEDED` libraries, undefined CPython symbols, exact build command, build inputs SHA-256 enumeration,
and versions) followed by the start of RUN 1 (the `cargo test --locked --test byte_parity` command, cwd,
env, UTC window, and `exit code: 0`). The window is pure ASCII.
