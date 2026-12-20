# P5-C2-L1-35-MQ-S26 — Lines 1–35 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** Quote lines 1–35 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **148 lines / 7,551 bytes**, SHA-256 `b3edf050…d757`, tracked and clean (HEAD blob
`bf78e7d4…`). Lines 1–35 (35 lines) are the **head** of this criterion-2 byte-parity evidence record — the
full `#`-comment header block. Every line begins with `#`. It covers: the title (line 1, `CRITERION 2`
followed by an em dash — U+2014, then `RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity)
(FINAL FREEZE s24)`); the repo/branch/HEAD host/OS/UTC header (lines 2–7, with `HEAD: 64fae9be… (64fae9b)`,
the `a7yr9xquq7` host, `Fri Sep  4 09:10:14 UTC` on line 5 carrying two spaces before `4`, and
`Debian GNU/Linux 12 (bookworm)`); the frozen-snapshot block (lines 8–16: `phase5-results/source-snapshot-
final-s24`, `snapshot_id`, manifest sha256, `manifest.sha256 matches: True`, `identity_digest`,
`entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, and
`snapshot self-verification: RESULT: PASS`); the native-extension / build-provenance block (lines 17–35:
the `.so` path on line 18, sha256 `d70bd1e9…` on line 19, `size: 9188200` on line 20, mtime, the `abi`
line 21, ELF identification line 22, `elf_build_id` line 23, the `dt_needed` shared-library list on line
24, `undefined_cpython_symbols: 81` on line 25, the exact `maturin develop` build command on line 26,
working directory, build window, `build_task: P5-C12-TOOLCHAIN-FIX (s24)`, the raw build-log path, the
toolchain line, the `rustup_active_toolchain` override, `source_matches_build_inputs: True`, the opening
`build_inputs_sha256:` label, and the first two enumeration entries (`deny.toml`, `memdio-rs/Cargo.lock`
indented five spaces on lines 34–35). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'`
and `cat -A`) with no trailing whitespace on any line.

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

## Lines 1–35 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)` |
| 2 | `# Repo: /home/node/work/memdio` |
| 3 | `# Branch: phase5-parity` |
| 4 | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| 5 | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 6 | `# OS: Debian GNU/Linux 12 (bookworm)` |
| 7 | `# UTC evidence header captured: 2026-12-17T07:52:13Z` |
| 8 | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| 9 | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` |
| 10 | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| 11 | `#   manifest.sha256 matches: True` |
| 12 | `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| 13 | `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` |
| 14 | `#   snapshot self-verification: RESULT: PASS` |
| 15 | `# Native extension / build provenance:` |
| 16 | `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| 17 | `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| 18 | `#   size: 9188200` |
| 19 | `#   mtime_utc: 2026-12-17T07:47:33Z` |
| 20 | `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)` |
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

Raw verbatim (no prefix):

```
# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:13Z
# Frozen snapshot: phase5-results/source-snapshot-final-s24
#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
#   manifest.sha256 matches: True
#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759
#   snapshot self-verification: RESULT: PASS
# Native extension / build provenance:
#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
#   size: 9188200
#   mtime_utc: 2026-12-17T07:47:33Z
#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)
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
```
