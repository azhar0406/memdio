# P5-C3-L1-40-CW-S26 — Lines 1–40 (verbatim) of `c3-native-python-byte-parity-final-s24.txt`

**Task:** Quote lines 1–40 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **73 lines / 5,516 bytes**, SHA-256 `7dbc44e7…ce75`, tracked and clean (HEAD blob
`c26f0384…`). Lines 1–40 (40 lines) form the **header and native-extension/build-provenance block** of
the criterion-3 native-python byte-parity evidence record — every line begins with `#`. They cover: the
title line (line 1, carrying an em dash and the `FINAL FREEZE s24` marker); repo, branch, and HEAD (lines
2–4); host and OS lines (lines 5–6); the evidence-header timestamp and frozen-snapshot identity block
(lines 7–14, including the manifest SHA-256, the `manifest.sha256 matches: True` line, the `identity_digest`,
the `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` line, and the
`snapshot self-verification: RESULT: PASS` line); the **native extension / build provenance** section
(lines 15–33: the `.so` path, its SHA-256, size, mtime, ABI, ELF header, ELF build-id, `dt_needed` shared
libraries, the undefined-CPython-symbol count `81`, the exact build command, working directory, build
window, build task, raw build-log path, toolchain line, rustup-active-toolchain, and
`source_matches_build_inputs: True`); the `build_inputs_sha256:` label (line 33); and the enumerated build
inputs indented five spaces under the label with their SHA-256 sums: `deny.toml`, `Cargo.lock`,
`Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, and `src/lib.rs` (lines 34–40). The window
**is not pure ASCII**: line 1 carries a single em dash (—, U+2014, shown `M-bM-^@M-^T` under `cat -A`).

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

## Lines 1–40 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` |
| 2 | `# Repo: /home/node/work/memdio` |
| 3 | `# Branch: phase5-parity` |
| 4 | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| 5 | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 6 | `# OS: Debian GNU/Linux 12 (bookworm)` |
| 7 | `# UTC evidence header captured: 2026-12-17T07:52:14Z` |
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
| 36 | `#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` |
| 37 | `#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` |
| 38 | `#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` |
| 39 | `#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` |
| 40 | `#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` |

Raw verbatim (no prefix):

```
# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:14Z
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
#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223
#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379
#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd
#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10
#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461
```

## Notes on the window

- **Line 1** — the criterion-3 title; the dash between `CRITERION 3` and `NATIVE-REQUIRED` is an em
  dash (U+2014, shown `M-bM-^@M-^T` under `cat -A`); the `(FINAL FREEZE s24)` suffix marks this as the
  final frozen snapshot.
- **Lines 2–4** — repo, branch, and HEAD (`64fae9be3e4e729893fcbe87dc66d3e42e71062e`, short `64fae9b`).
- **Lines 5–6** — host (`Linux a7yr9xquq7 … Fri Sep  4 …`, two spaces after `Sep`) and OS
  (`Debian GNU/Linux 12 (bookworm)`).
- **Lines 7–14** — the UTC evidence-header timestamp and the frozen-snapshot identity block:
  `snapshot_id`, `manifest.json sha256`, `manifest.sha256 matches: True`, `identity_digest`, the
  `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` line, and
  `snapshot self-verification: RESULT: PASS`.
- **Lines 15–32** — the native extension / build provenance section: `.so` path, SHA-256, size
  (`9188200`), mtime, ABI (with the `EXT_SUFFIX` and cdylib note), ELF header, ELF build-id,
  `dt_needed` (NEEDED shared libraries `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`,
  `ld-linux-x86-64.so.2`), `undefined_cpython_symbols: 81`, the exact maturin build command, working
  directory, build window, build task (`P5-C12-TOOLCHAIN-FIX (s24)`), raw build-log path, toolchain
  line (maturin 1.16.0, rustc/cargo 1.85.0, pyo3 0.29.3, pin 1.85.0), the rustup active toolchain, and
  `source_matches_build_inputs: True`.
- **Line 33** — the `build_inputs_sha256:` label.
- **Lines 34–40** — the first seven enumerated build inputs (indented five spaces under the label),
  each `<path>: <sha256>`: `deny.toml` (34), `Cargo.lock` (35), `Cargo.toml` (36), `build.rs` (37),
  `rust-toolchain.toml` (38), `src/dsp.rs` (39), and `src/lib.rs` (40).
- **Line 40** — the end of the requested window (40 lines total), `src/lib.rs`.
- Every line begins with `# ` and none carries trailing whitespace (confirmed via `cat -A`).

## Non-ASCII inventory (window L1–40)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 1 |

Under `cat -A` the em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–40 of `c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 L, tracked and clean, blob
`c26f0384…`) are quoted verbatim above. This 40-line window is the record's header and native-extension/
build-provenance block: the title (em dash, `FINAL FREEZE s24`), repo/branch/HEAD, host/OS (with the
`Fri Sep  4` kernel banner), the frozen-snapshot identity block (manifest SHA-256, identity digest,
1542 entries, `RESULT: PASS`), and the full `.so` provenance section (path, SHA-256, size, ABI, ELF
details, `dt_needed`, `undefined_cpython_symbols: 81`, exact maturin build command, toolchain,
`source_matches_build_inputs: True`), closing with the `build_inputs_sha256:` label and its first six
enumerated inputs. The only non-ASCII character in the window is an em dash (U+2014) on line 1.
