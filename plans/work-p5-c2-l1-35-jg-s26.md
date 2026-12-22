# P5-C2-L1-35-JG-S26

**Task:** Quote L1-L35 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`
(window is the first 35 of the file's 148 lines — the front matter: the criterion-2
final-freeze s24 provenance header, the frozen-snapshot block, and the native-extension
build provenance through the first 2 of the 12 `build_inputs_sha256` pins).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (the recorded snapshot self-verification and
`cargo test` results stand as quoted). Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L1-L35
window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **thirty-first** s26 cover of the C2 L1-L35 window
(a fresh report under the new task ID `JG`). Thirty earlier s26 reports already exist on
disk for the same range (all listed with their byte sizes and SHA-256 prefixes in §4).
All thirty-one covers (including this one) quote the same L1-L35 from the same stable
s24 artifact. This report re-derives the table **fresh from the live source** (not
re-used from any earlier report) and re-verifies every row byte-for-byte against the
live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Logical lines (`wc -l`) | 148 |
| Bytes (`wc -c`) | 7,551 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L1-35** | **1 line** (L1 — the em-dash `—` (U+2014) in the criterion-2 title at byte col 15; the sole non-ASCII character in the whole file) |
| **Non-ASCII in whole file** | **1 line** (L1) |
| **Trailing-space lines (whole file / window)** | **0** / **0** (all 35 window rows are non-empty `#`-comment lines) |
| **Truly-empty lines (whole file / window)** | **4** (L67, L141, L143, L144 — all outside the L1-L35 window) / **0** |
| **Window size L1-35 (incl. per-line trailing NL as counted)** | **2,941 bytes** (2,939-character tally + 2 extra bytes from the single 3-byte UTF-8 em-dash on L1) |
| **Longest line in window** | L23 = **373 c** (the `dt_needed` line, 5 NEEDED shared-library entries: `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`); next L20 (193 c), L30 (181 c), L21 (175 c) |
| **Whole-file convention** | a pure `#`-comment provenance header (L1-L66) + the captured raw `cargo test` stdout (L68-L142) + blank region + `VERIFY` block; **not** a `key=value` file, **not** JSON, **not** Markdown |

| **L1** | `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)` |
| **L2** | `# Repo: /home/node/work/memdio` |
| **L3** | `# Branch: phase5-parity` |
| **L4** | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| **L5** | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L6** | `# OS: Debian GNU/Linux 12 (bookworm)` |
| **L7** | `# UTC evidence header captured: 2026-12-17T07:52:13Z` |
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

## 2. L1-L35, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 35 lines; **35 rows are all non-empty** `#`-comment lines (0 empty rows).
The file is pure ASCII except the single em-dash on L1 at byte col 15. Each row's
backtick-wrapped span was re-verified byte-for-byte against the live source (first and
last backtick indices extracted; the span between them compared to `lines[n-1]`).

## 3. Line-level reading

All 35 lines are part of the criterion-2 final-freeze s24 evidence file — specifically
the provenance header, the frozen-snapshot block, and the native-extension build
provenance continuation. The window is the front matter (L1-L35).

- **L1** — `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity)
  (FINAL FREEZE s24)` (em-dash at byte col 15) — the criterion-2 title.
- **L2-L6** — repo path `/home/node/work/memdio` (L2), branch `phase5-parity` (L3),
  HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` (L4 — the s24 capture HEAD,
  **not** the live s26 HEAD `e1b9066`), host `Linux a7yr9xquq7 7.0.0-38-generic` (L5),
  OS `Debian GNU/Linux 12 (bookworm)` (L6).
- **L7** — `# UTC evidence header captured: 2026-12-17T07:52:13Z` — the capture
  timestamp (1 s **before** the C3 twin's 07:52:14Z).
- **L8-L14** — the frozen snapshot block: `source-snapshot-final-s24` (L8) with
  `snapshot_id p5-final-s24-20261217T075112Z-faa149c6` (L9), `manifest.json` sha256
  **`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`** (L10 — the
  post-toolchain manifest pin), `manifest.sha256 matches: True` (L11),
  `identity_digest faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`
  (L12), `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`
  (L13 — the 30,602,759-byte snapshot), and `snapshot self-verification: RESULT: PASS`
  (L14).
- **L15-L23** — the native-extension / build provenance: the `.so` path under
  `.venv/lib/python3.11/site-packages/memdio_rs_native/` (L16), its sha256
  **`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a…`** (L17),
  `size: 9188200` (L18), `mtime_utc: 2026-12-17T07:47:33Z` (L19), the CPython-3.11 cdylib
  ABI line (L20, 193 c — second-longest in window), the ELF header line (L21, 175 c —
  fourth-longest), the `BuildID[sha1]=142fc95a…` line (L22), and the 5-entry `dt_needed`
  NEEDED library list (L23, the 373-c longest line in the window: `libz.so.1`,
  `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`).
- **L24-L32** — build provenance continued: `undefined_cpython_symbols: 81` (L24),
  `exact_build_command cd memdio-rs && VIRTUAL_ENV=…/../.venv/bin/maturin develop --locked`
  (L25), `working_directory: memdio-rs` (L26), `build_window_utc: 07:47:29Z .. 07:47:33Z`
  (L27), `build_task: P5-C12-TOOLCHAIN-FIX (s24)` (L28), the
  `raw_build_log: …/c12-raw-final-s24-toolchain-fix/maturin-build.log` (L29), the
  `toolchain:` line (maturin 1.16.0, rustc 1.85.0, cargo 1.85.0, pyo3 0.29.3, pin 1.85.0)
  (L30, 181 c — third-longest in window), the
  `rustup_active_toolchain: 1.85.0-x86_64…` overridden by `rust-toolchain.toml` (L31),
  and `source_matches_build_inputs: True` (L32).
- **L33-L35** — the `build_inputs_sha256:` list header (L33) and the first 2 pinned
  build-input files: `deny.toml` `65fe7562…` (L34), `memdio-rs/Cargo.lock`
  `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` (L35 — the full
  64-hex pin for the `Cargo.lock`). **The window ends here** — the remaining 10
  build-input files continue past L35.

**Window content summary.** L1-L35 is the criterion-2 final-freeze s24 provenance
header: title + repo/branch/HEAD/host/OS/capture-time lines (L1-L7, capture 07:52:13Z),
the frozen `source-snapshot-final-s24` block (L8-L14: snapshot id, post-toolchain
manifest `b3944c7e…`, 1542 entries / 30,602,759 bytes, self-verification PASS), the
native `.so` build provenance (L15-L32: sha `d70bd1e9…`, 9,188,200 B, build-id
`142fc95a…`, CPython-3.11 cdylib, 5 NEEDED libs, maturin-1.16.0 / rustc-1.85.0 toolchain,
`P5-C12-TOOLCHAIN-FIX (s24)`, `source_matches_build_inputs: True`), and the first 2 of
the 12 pinned `build_inputs_sha256` entries (L33-L35: the list header, `deny.toml` pin,
`Cargo.lock` pin). The window ends mid build-inputs list; the remaining 10 inputs fall
after L35.

## 4. Cross-check

- **File identity**: 148 L / 7,551 B / `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`
  — tracked, clean, **NL-terminated**, pure ASCII except the single em-dash on L1 (byte
  col 15), 0 trailing-space lines, 4 empty lines whole-file (L67, L141, L143, L144 —
  all outside the window). **0 drift** vs the live re-measure (minutes ago). This is the
  **thirty-first** s26 cover of C2 L1-L35 (thirty earlier covers on disk).
- **Byte-exactness of the table**: all 35 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 2,941 B (2,939-character tally + 2 bytes of multi-byte UTF-8 from the em-dash
  on L1).
- **Window statistics**: 1 non-ASCII line (L1 em-dash), 0 trailing-space lines, 0
  truly-empty lines, longest = L23 (373 c; next L20 (193 c), L30 (181 c), L21 (175 c)).
- **C2/C3 structural identity (re-confirmed)**: the C2 twin of
  `c3-native-python-byte-parity-final-s24.txt`; within L1-L35 the two files are
  byte-identical except at L1 (different criterion-title text; the em-dash is at byte
  col 15 in both) and at L7 (C2 07:52:13Z vs C3 07:52:14Z, 1 s apart). Same frozen
  snapshot (`source-snapshot-final-s24`), same post-toolchain manifest `b3944c7e…`, same
  1542 entries / 30,602,759 bytes, same `.so` `d70bd1e9…`, same toolchain, same build
  task, same raw build log.
- **Consistency with the s24 native-provenance corpus**: the `.so` sha256 `d70bd1e9…`,
  size 9,188,200 B, and build-id `142fc95a…` recorded here match the native-binding
  provenance in the C3 final-s24 evidence and the C12 loop record; the `Cargo.lock`
  pin `d424815f…` and the build-inputs pins (`deny.toml` `65fe7562…`) match the
  post-toolchain manifest corpus.
- **The recorded snapshot self-verification (L14 `RESULT: PASS`) and the build
  provenance are quoted as-recorded and NOT re-executed** — this is a read-only quoting
  task (no snapshot self-verification re-run, no `cargo test` re-run, no `maturin`
  re-run).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c2-l1-35-cm-s26.md` (4,193 B, `58f2afa4…`)
  - `work-p5-c2-l1-35-cw-s26.md` (8,849 B, `5631d973…`)
  - `work-p5-c2-l1-35-cz-s26.md` (26,149 B, `c6d9fc20…`)
  - `work-p5-c2-l1-35-db-s26.md` (22,339 B, `b3656981…`)
  - `work-p5-c2-l1-35-de-s26.md` (9,032 B, `fdc5591a…`)
  - `work-p5-c2-l1-35-dh-s26.md` (22,038 B, `1a394569…`)
  - `work-p5-c2-l1-35-di-s26.md` (9,046 B, `3a2d17b8…`)
  - `work-p5-c2-l1-35-dk-s26.md` (3,346 B, `b00db3f3…`)
  - `work-p5-c2-l1-35-dm-s26.md` (9,060 B, `b5e2555e…`)
  - `work-p5-c2-l1-35-dp-s26.md` (8,973 B, `663d142a…`)
  - `work-p5-c2-l1-35-ds-s26.md` (3,346 B, `e268dfa5…`)
  - `work-p5-c2-l1-35-dt-s26.md` (4,211 B, `f82b84da…`)
  - `work-p5-c2-l1-35-eg-s26.md` (4,211 B, `3a6417e1…`)
  - `work-p5-c2-l1-35-ek-s26.md` (16,728 B, `c9c815d4…`)
  - `work-p5-c2-l1-35-eq-s26.md` (4,211 B, `1859b38c…`)
  - `work-p5-c2-l1-35-eu-s26.md` (4,211 B, `a17425aa…`)
  - `work-p5-c2-l1-35-fh-s26.md` (3,346 B, `5f1faa00…`)
  - `work-p5-c2-l1-35-fq-s26.md` (3,346 B, `956f3d7d…`)
  - `work-p5-c2-l1-35-gf-s26.md` (21,074 B, `6044abf8…`)
  - `work-p5-c2-l1-35-gx-s26.md` (4,211 B, `aec8309f…`)
  - `work-p5-c2-l1-35-hg-s26.md` (3,346 B, `9005b124…`)
  - `work-p5-c2-l1-35-ia-s26.md` (21,323 B, `fb58e46e…`)
  - `work-p5-c2-l1-35-id-s26.md` (4,211 B, `5833e25c…`)
  - `work-p5-c2-l1-35-if-s26.md` (3,346 B, `e0e7e93c…`)
  - `work-p5-c2-l1-35-im-s26.md` (21,512 B, `a0da7dd6…`)
  - `work-p5-c2-l1-35-in-s26.md` (4,211 B, `3ab766e2…`)
  - `work-p5-c2-l1-35-iq-s26.md` (9,201 B, `1b6eb1f6…`)
  - `work-p5-c2-l1-35-it-s26.md` (21,701 B, `30e380be…`)
  - `work-p5-c2-l1-35-iv-s26.md` (15,854 B, `a4b821af…`)
  - `work-p5-c2-l1-35-jb-s26.md` (16,560 B, `565088fa…`)

## 5. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 logical lines / 7,551 B**,
SHA-256 **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**,
tracked, clean, **NL-terminated**, pure ASCII except one em-dash (L1 byte col 15), with
4 blank lines file-wide (L67/L141/L143/L144 — all outside the quoted range) and
0 trailing-space lines file-wide. All 35 lines of the L1-L35 window are quoted
verbatim and byte-exact in §2 above (regenerated fresh from the live file, re-verified
row-by-row, 0 mismatches). The window is the criterion-2 final-freeze s24 provenance
header: title + repo/branch/HEAD/host/OS/capture-time lines (L1-L7, capture 07:52:13Z),
the frozen `source-snapshot-final-s24` block (L8-L14: snapshot id, post-toolchain
manifest `b3944c7e…`, 1542 entries / 30,602,759 bytes, self-verification PASS), the
native `.so` build provenance (L15-L32: sha `d70bd1e9…`, 9,188,200 B, build-id
`142fc95a…`, CPython-3.11 cdylib, 5 NEEDED libs, maturin-1.16.0 / rustc-1.85.0
toolchain, `P5-C12-TOOLCHAIN-FIX (s24)`, `source_matches_build_inputs: True`), and the
first 2 of the 12 pinned `build_inputs_sha256` entries (L33-L35: list header,
`deny.toml`, `Cargo.lock`). Within L1-L35 the C2/C3 files differ only at L1 (title
text) and L7 (1-second capture offset). This is a re-run of the same window (task
`JG`); every quoted line is consistent across this cover and the thirty earlier s26
covers, and the underlying source file is unchanged (0 drift). No snapshot
self-verification or cargo test was re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / empty / length over the L1-L35 window) were used.*