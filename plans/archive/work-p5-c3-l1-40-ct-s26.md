# P5-C3-L1-40-CT-S26 — verbatim L1–L40 of c3-native-python-byte-parity-final-s24.txt

**Task:** Quote lines 1–40 verbatim (byte-exact) of
`phase5-results/c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C3 command was **not** re-executed (the recorded run is a stable s24 final
artifact captured at `2026-12-17T07:52:14Z`).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, live HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| **Lines (`wc -l`)** | **73** |
| **Bytes (`wc -c`)** | **5,516 B** |
| **SHA-256** | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| SHA-256 (16-prefix) | `7dbc44e7dc1db1c0` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 73 newline bytes = 73 physical lines) |
| Non-ASCII in L1–L40 | **one** — an em-dash (U+2014 `—`) on **L1** (col 15) |
| Trailing-space lines in L1–L40 | **none** — every one of the 40 lines ends on a content character |

The file is **73 lines / 5,516 B**. **L1–L40** (a 40-line window) is the file's
entire **`#`-comment provenance header** — a 40-line block of single-`#`
comment lines documenting, in order: the **criterion-3 title** (L1, with the
file's only non-ASCII char, an em-dash), the **repo/branch/HEAD/host/OS/UTC**
provenance (L2–L7), the **frozen snapshot** record (L8–L14: `snapshot_id`,
`manifest.json` sha256, match, identity digest, entry count, self-verification),
the **native-extension / build provenance** (L15–L32: path, sha256, size, mtime,
ABI, ELF file + build id, DT_NEEDED list, undefined CPython-symbol count, build
command, working dir, build window, build task, raw build log, toolchain
versions + pin, rustup active toolchain, source-match), and the **opening of the
`build_inputs_sha256` block** (L33–L40: the label + the first 7 of the SHA-256
pins). Every line is a single-`#` comment (no blank lines); the value column is
fixed-width `: ` after the label. **L20** (193 c) and **L23** (373 c) are the
longest lines in the window.

## 2. Lines 1–40 verbatim (byte-exact)

**`phase5-results/c3-native-python-byte-parity-final-s24.txt` L1–L40:**

| **L1** | `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` |
| **L2** | `# Repo: /home/node/work/memdio` |
| **L3** | `# Branch: phase5-parity` |
| **L4** | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| **L5** | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L6** | `# OS: Debian GNU/Linux 12 (bookworm)` |
| **L7** | `# UTC evidence header captured: 2026-12-17T07:52:14Z` |
| **L8** | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| **L9** | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` |
| **L10** | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| **L11** | `#   manifest.sha256 matches: True` |
| **L12** | `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| **L13** | `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` |
| **L14** | `#   snapshot self-verification: RESULT: PASS` |
| **L15** | `# Native extension / build provenance:` |
| **L16** | `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| **L17** | `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| **L18** | `#   size: 9188200` |
| **L19** | `#   mtime_utc: 2026-12-17T07:47:33Z` |
| **L20** | `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)` |
| **L21** | `#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped` |
| **L22** | `#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| **L23** | `#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]` |
| **L24** | `#   undefined_cpython_symbols: 81` |
| **L25** | `#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |
| **L26** | `#   working_directory: memdio-rs (repo root /home/node/work/memdio)` |
| **L27** | `#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z` |
| **L28** | `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` |
| **L29** | `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` |
| **L30** | `#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0` |
| **L31** | `#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` |
| **L32** | `#   source_matches_build_inputs: True` |
| **L33** | `#   build_inputs_sha256:` |
| **L34** | `#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8` |
| **L35** | `#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` |
| **L36** | `#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` |
| **L37** | `#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` |
| **L38** | `#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` |
| **L39** | `#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` |
| **L40** | `#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` |

## 3. Line-level reading

All 40 lines are single-`#` comment lines (the C3 **hybrid convention's
`#`-comment header**; no blank lines in this window). The label is a fixed-
width `label : value` form (colon surrounded by spaces). Indentation marks
nesting (a leading `#   ` means the value is a sub-field of the preceding
label).

- **L1** — the **file title** (94 c): `# CRITERION 3 — NATIVE-REQUIRED
  PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)`. The
  **em-dash** (U+2014, the window's only non-ASCII char, col 15) separates
  `CRITERION 3` from the description. Names the criterion (3), the three
  guard families (**native-required python byte-parity**, **authority**,
  **ecc**), and the **final-freeze s24** status.
- **L2** — `# Repo: /home/node/work/memdio` — the repo root.
- **L3** — `# Branch: phase5-parity` — the git branch.
- **L4** — `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` — the
  **capture HEAD** (full 40-char + 7-char short form).
- **L5** — `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP
  PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` (118 c, the
  full `uname -a`; note the double space before "4" in "Sep  4").
- **L6** — `# OS: Debian GNU/Linux 12 (bookworm)`.
- **L7** — `# UTC evidence header captured: 2026-12-17T07:52:14Z` — when the
  evidence header was captured (the s24 evidence-batch UTC instant).
- **L8** — `# Frozen snapshot: phase5-results/source-snapshot-final-s24` — the
  **frozen snapshot** path (the s24 final source snapshot).
- **L9** — `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` — the
  **snapshot id** (2-space sub-field indent), encoding the capture instant
  (20261217T075112Z) and the short digest `faa149c6`.
- **L10** — `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907
  e71b4f2b302c378eb11dc435808` — the **`manifest.json` SHA-256**: the
  **post-toolchain** snapshot manifest (from the C12 toolchain-fix rebuild
  at `07:47:33Z`). This differs from the **pre-toolchain** `dbaf5a1d…`
  manifest used by C5/C6 (both point at the *manifest* artifact; C3 uses
  the post-toolchain one because it was captured after the toolchain fix).
- **L11** — `#   manifest.sha256 matches: True` — the snapshot's `manifest.
  sha256` self-check **passed**.
- **L12** — `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702
  b7d1a6d3a2b0b4f2df802e88` — the **snapshot identity digest** (the full
  64-hex digest; its 8-char prefix `faa149c6` is reused in the snapshot_id).
- **L13** — `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so),
  total_bytes=30602759` — the snapshot **entry census**: 1,542 entries
  (527 tracked, 1,014 untracked, 1 native `.so`), 30,602,759 bytes total.
- **L14** — `#   snapshot self-verification: RESULT: PASS` — the snapshot's
  self-verification **passed**.
- **L15** — `# Native extension / build provenance:` — the **section opener**
  for the native-extension / build block (L16–L32).
- **L16** — `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/
  memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (110 c) — the **`.so`
  path** (the compiled RPython extension in the project venv).
- **L17** — `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f303
  1f4668b8bfd6a5` — the **`.so` SHA-256** (the **common** s24 `.so` digest —
  the *same* `d70bd1e9…` used across C5, C6, and other s24 evidence; note C12
  reports the ELF **build-id** `142fc95a…` instead, which is a different
  scheme for the same binary).
- **L18** — `#   size: 9188200` — the **`.so` size** (9,188,200 bytes ≈ 8.8 MiB).
- **L19** — `#   mtime_utc: 2026-12-17T07:47:33Z` — the **`.so` mtime** (the
  build completion time — the **toolchain-fix** build instant).
- **L20** — `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2,
  EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module
  (cdylib); CPython symbols left undefined and resolved at dlopen)` (193 c) —
  the **ABI** line: the extension's ABI tag, the Python version, the
  `EXT_SUFFIX`, and a note that CPython symbols are left **undefined**
  (resolved at `dlopen` — the standard cdylib model).
- **L21** — `#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1
  (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58
  426d1da6, with debug_info, not stripped` (175 c) — the **`file` output** of
  the `.so`: 64-bit LSB shared object, x86-64, dynamically linked, with the
  **`BuildID[sha1]=142fc95a…`** (the ELF build id, matching the C12 report),
  **with debug_info**, **not stripped**.
- **L22** — `#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58
  426d1da6` — the **`readelf` build id** (the `readelf -n` `Build ID:` line,
  matching the ELF BuildID on L21 and the C12 report).
- **L23** — `#   dt_needed: 0x0000000000000001 (NEEDED) Shared library:
  [libz.so.1]; … [libgcc_s.so.1]; … [libm.so.6]; … [libc.so.6]; …
  [ld-linux-x86-64.so.2]` (373 c, the **longest line** in the window) — the
  **DT_NEEDED entries** (the dynamic-linker **shared-library dependencies**):
  `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, and
  `ld-linux-x86-64.so.2` (5 NEEDED entries, each with its `0x1 (NEEDED)`
  tag).
- **L24** — `#   undefined_cpython_symbols: 81` — the count of **undefined
  CPython symbols** (81) in the `.so` — the CPython API symbols left
  undefined for `dlopen` resolution (matches the ABI note on L20).
- **L25** — `#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/
  work/memdio/.venv ../.venv/bin/maturin develop --locked` (119 c) — the
  **exact build command**: `cd memdio-rs` and then
  `VIRTUAL_ENV=/…/.venv ../.venv/bin/maturin develop --locked` (maturin
  building into the project venv, `--locked` = pinned `Cargo.lock`).
- **L26** — `#   working_directory: memdio-rs (repo root /home/node/work/
  memdio)` — the build **working directory** (`memdio-rs`, with the repo
  root in parentheses).
- **L27** — `#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:
  33Z` — the **build window** (07:47:29Z → 07:47:33Z, a 4-second build).
- **L28** — `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` — the **build task id**
  (this `.so` is the output of the **C12 toolchain-fix** build in s24).
- **L29** — `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-
  fix/maturin-build.log` — the **raw build log** path (the C12 build log).
- **L30** — `#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0
  (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31);
  target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0` (181 c) — the
  **toolchain versions**: maturin 1.16.0, rustc 1.85.0 (2025-02-17), cargo
  1.85.0 (2024-12-31), target `x86_64-unknown-linux-gnu`, pyo3 0.29.3, and the
  **toolchain pin = 1.85.0**. (This is the **post-toolchain-fix** pin — the
  C1 command L30 of its own evidence cites the *original* 1.79.0 pin; C12
  bumped it to 1.85.0.)
- **L31** — `#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu
  (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`
  (131 c) — the **rustup active toolchain** (1.85.0), noting it is
  **overridden** by the repo's `rust-toolchain.toml` (the pin file).
- **L32** — `#   source_matches_build_inputs: True` — the build **source-
  match** check (the built `.so` was built from the current source — the
  provenance is **auditable**).
- **L33** — `#   build_inputs_sha256:` — the **section opener** for the
  **build-input SHA-256 pins** (L34–L40, continuing past this window).
- **L34** — `#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d3
  74cc7589bb2f72ebdff8` — pin 1: the **cargo-deny** config `deny.toml` (4-space
  sub-field indent, marking the build-input list).
- **L35** — `#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf
  8404f88d8bed0fc2f687bbc06cea95` — pin 2: the **`Cargo.lock`** (the pinned
  dependency lockfile; this `d424815f…` matches the C3 final report's build-
  input list).
- **L36** — `#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378
  f701c1e74c7cab7db6c1e94da3cc223` — pin 3: the **`Cargo.toml`** manifest.
- **L37** — `#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783
  fcf8d5a0b7085f61c99e689919c379` — pin 4: the **`build.rs`** build script.
- **L38** — `#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670
  eda393de2266a1a8cbe192a793d413fe7a43b9bd` (101 c) — pin 5: the **`rust-
  toolchain.toml`** (the toolchain pin file; its digest is `c5d4a3a3…`).
- **L39** — `#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f422
  9a35f1838e6b995af4a41dc76e2fa10` — pin 6: the **`dsp.rs`** source (the DSP
  module).
- **L40** — `#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a712
  12e26fd5959f2921ce3b1f714b12461` — pin 7: the **`lib.rs`** crate root. The
  build-input pin list **continues** past L40 (outside this window).

## 4. Cross-check

- **File identity** (73 L / 5,516 B / `7dbc44e7dc1db1c0`): tracked, clean,
  NL-terminated. **0 drift** vs the live measure and the earlier s26 C3
  captures (the header B fix re-verified the same file/lines; the L49–L73
  run block was captured in the C3 evidence-header-B fix).
- **L1 is the window's only non-ASCII line** (em-dash U+2014 at col 15);
  L2–L40 (39 lines) are pure ASCII. **No trailing whitespace** on any line
  in the window.
- **Indentation convention**: top-level fields use `# ` (single `#` + one
  space); sub-fields under a label use `#   ` (three spaces); the build-input
  pin list (L34–L40) uses `#     ` (five spaces + the label). This is the C3
  **`#`-comment provenance** convention.
- **The snapshot (L8–L14) is the s24 final source snapshot**: `p5-final-
  s24-20261217T075112Z-faa149c6`, 1,542 entries (527 tracked / 1,014
  untracked / 1 native `.so`), 30,602,759 bytes, self-verification **PASS**.
  Its `manifest.json` sha256 (`b3944c7e…`) is the **post-toolchain** manifest
  — this C3 file was captured **after** the C12 toolchain-fix build
  (07:47:33Z), so it uses the post-toolchain manifest; C5/C6 (captured
  earlier, 07:14:38–07:14:50Z) use the **pre-toolchain** manifest
  `dbaf5a1d…`. **Both point at valid s24 manifests**; the difference is
  the capture time relative to the toolchain fix.
- **The `.so` (L16–L24) is the common s24 native extension**:
  `d70bd1e9…` (sha256), 9,188,200 bytes, mtime 07:47:33Z (the toolchain-fix
  build), ABI `cpython-311-x86_64-linux-gnu`, ELF build-id `142fc95a…`
  (matching the C12 report's scheme), 5 NEEDED entries, 81 undefined CPython
  symbols. This is the **same binary** as C12's report (the C12 report cites
  the **build-id** `142fc95a…`; C3 cites both the sha256 `d70bd1e9…` *and*
  the build-id `142fc95a…`).
- **The build provenance (L25–L32)** nails the build: `maturin develop
  --locked` in `memdio-rs`, 4-second window 07:47:29–07:47:33Z, under the
  **C12 toolchain-fix** task, with the raw build log at
  `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`.
  The toolchain (L30) is maturin 1.16.0 / rustc 1.85.0 / cargo 1.85.0 /
  pyo3 0.29.3, pinned at **1.85.0** (the post-fix pin — the C1 file cited
  the original 1.79.0 pin; C12 bumped it). `source_matches_build_inputs:
  True` (L32) means the provenance is auditable.
- **The build-input pins (L33–L40)** open the SHA-256 pin list of the 7
  named build inputs (deny.toml, Cargo.lock, Cargo.toml, build.rs, rust-
  toolchain.toml, dsp.rs, lib.rs) — **continuing past L40** (the list is
  longer; the C3 final report's "8 build-input SHA-256s" count includes the
  pins that fall on L41+, outside this window).
- **L35 (`d424815f…`) and the C3 final report's build-input list** agree on
  the `Cargo.lock` digest — the provenance is internally consistent with the
  earlier s24 C3 capture.
- **All 40 lines are `#`-comment lines** — the C3 file uses the **`#`-comment
  provenance convention** (single `#` per line, no `key : value` table, no
  `=== FULL OUTPUT ===` frame in the header). The output block (with the
  `=== FULL TEST OUTPUT ===` frame) begins at L46 (outside this window).

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **73 lines /
5,516 B**, SHA-256 **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad
29b046ce75`**, tracked, clean, **newline-terminated**. **Lines 1–40** (a
40-line window) are quoted byte-exact above; it is the file's **entire
`#`-comment provenance header** (40 single-`#` comment lines, no blank lines,
no trailing whitespace). The window covers, in order: the **criterion-3
title** (L1, the file's only em-dash), **repo/branch/HEAD/host/OS/UTC**
provenance (L2–L7), the **frozen-snapshot record** (L8–L14: s24 final
snapshot `p5-final-s24-20261217T075112Z-faa149c6`, post-toolchain manifest
`b3944c7e…`, 1,542 entries, self-verification PASS), the **native-extension
/ build provenance** (L15–L32: `.so` path, sha256 `d70bd1e9…`, 9,188,200
bytes, mtime 07:47:33Z, ABI `cpython-311-x86_64-linux-gnu`, ELF build-id
`142fc95a…`, 5 NEEDED entries, 81 undefined CPython symbols, the
`maturin develop --locked` build command, 4-second build window, the
**C12 toolchain-fix** task, and the toolchain maturin 1.16.0 / rustc 1.85.0
/ cargo 1.85.0 / pyo3 0.29.3 pinned at 1.85.0), and the **opening of the
build-input SHA-256 pins** (L33–L40: the label + the first 7 pins, deny.
toml → lib.rs, continuing past L40). **0 drift** vs the live measure and
the earlier s26 C3 captures; no file was modified; the C3 command was not
re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git
mutation; no network; no benchmark. The C3 command was not re-executed.
Only static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
`sed | cat -A`, and a Python byte-level non-ASCII/trailing-space/length
scan over the L1–L40 window) were used.*