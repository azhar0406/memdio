# P5-C3-L21-54-BJ-S26 — Lines 21–54 (verbatim) of `c3-native-python-byte-parity-final-s24.txt`

**Task:** Quote lines 21–54 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **73 lines / 5,516 bytes**, SHA-256 `7dbc44e7…ce75`, tracked and clean (HEAD blob
`c26f0384…`). Lines 21–54 (34 lines) continue the native-extension build-metadata comment block from
the L21–29 capture: the ELF identity and build ID, the `dt_needed` NEEDED libraries, the undefined
cpython-symbol count, the exact build command, working directory, UTC build window, build-task id, the
raw build-log path, the toolchain/rustup lines, the `source_matches_build_inputs: True` flag, the
7-file `build_inputs_sha256` block, the `Versions:` block (Python / rustc / cargo / rustup / maturin /
pytest), the `Commands to run:` block, the environment note, and the closing `=` divider. The window is
**pure ASCII** (verified with `grep -P '[^\x00-\x7F]'`).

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

## Lines 21–54 (verbatim, with line numbers)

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
| 51 | `#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 52 | `# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)` |
| 53 | *(blank)* |
| 54 | `================================================================================` |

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
#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)

================================================================================
```

## Notes on the window

- **Lines 21–22** — ELF identity (`elf_file`) and build ID (`elf_build_id`); both carry build
  `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`.
- **Line 23** — `dt_needed`: the NEEDED shared libraries `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`,
  `libc.so.6`, `ld-linux-x86-64.so.2`.
- **Line 24** — `undefined_cpython_symbols: 81`.
- **Lines 25–29** — build provenance: exact `maturin develop --locked` command, working directory
  (`memdio-rs`), UTC build window (07:47:29Z .. 07:47:33Z), build-task id (`P5-C12-TOOLCHAIN-FIX`),
  and raw build-log path.
- **Lines 30–32** — toolchain summary (maturin 1.16.0, rustc/cargo 1.85.0, pyo3 0.29.3, pin 1.85.0),
  the rustup active toolchain, and `source_matches_build_inputs: True`.
- **Lines 33–41** — the `build_inputs_sha256` block: 7 files (deny.toml, Cargo.lock, Cargo.toml,
  build.rs, rust-toolchain.toml, src/dsp.rs, src/lib.rs, src/multichannel.rs) each with a 64-hex SHA-256.
- **Lines 42–49** — the `Versions:` block: Python 3.11.2, executable, rustc 1.85.0, cargo 1.85.0,
  rustup active toolchain, maturin 1.16.0, pytest 9.2.0.
- **Lines 50–52** — the `Commands to run:` block, the native-required pytest command, and the
  `MEMDIO_PARITY_REQUIRE=1` environment note.
- **Line 53** — blank.
- **Line 54** — an 80-character `=` divider.

## Non-ASCII check

`sed -n '21,54p' c3-native-python-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing —
the window is pure ASCII (standard comment text, hex digests, and ASCII punctuation).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 21–54 of `c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 L, tracked and clean, blob
`c26f0384…`) are quoted verbatim above. This 34-line window continues the native-extension build-metadata
comment block: ELF identity/build ID, NEEDED libraries, 81 undefined cpython symbols, the exact maturin
build command, working directory, UTC build window, build-task id, raw build-log path, the toolchain and
rustup lines, `source_matches_build_inputs: True`, the 7-file `build_inputs_sha256` block, the full
`Versions:` block, the `Commands to run:` block, and the closing `=` divider. The window is pure ASCII.
