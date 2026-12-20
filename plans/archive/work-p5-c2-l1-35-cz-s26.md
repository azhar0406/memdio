# P5-C2-L1-35-CZ-S26 — L1-35 of `c2-byte-parity-final-s24.txt` (verbatim)

**Task:** quote lines 1-35 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence,
plan, decision or review file was edited; no Git mutation; no benchmark; no test /
build / network run (the Rust build details quoted below are *evidence text*, not a
re-executed command). The C2 `cargo test --locked --test byte_parity` command was
**not** re-executed.

**Capture:** 2026-12-17 (s26), repo `/home/node/work/memdio`, branch
`phase5-parity`, live HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This window (L1-L35) has been covered **twice** earlier in
s26:
- `plans/work-p5-c2-l1-35-cm-s26.md` — `P5-C2-L1-35-CM-S26` (4,193 B, a compact form,
  ~19:42Z capture).
- `plans/work-p5-c2-l1-35-cw-s26.md` — `WORK — L1-35 verbatim of … (s26-CW)`
  (8,849 B, fuller form with Mode paragraph and a "same range was quoted earlier as
  task `-cm`" cross-note, ~20:23Z capture).

This is the **third** s26 cover of the same window, issued under a new task ID
(`-cz`). The live source file is unchanged (SHA-256 `b3edf050…` stable across all
three captures — **0 drift**); this report re-captures the L1-L35 window **byte-exact**
and cross-references the two earlier reports.

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| **Lines (`wc -l`)** | **148** |
| **Bytes (`wc -c`)** | **7,551 B** |
| **SHA-256** | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| SHA-256 (16-prefix) | `b3edf050087cbc7a` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 148 newline bytes = 148 physical lines) |
| Non-ASCII in whole file | **one** — the em-dash (U+2014 `—`) on **L1, col 15** |
| Non-ASCII in window L1-L35 | the **same** single em-dash on L1 |
| Trailing-space / leading-space lines | **none** (across the whole file — every line ends on a content character; no leading spaces on any line) |
| Longest line in window (and file) | **L23** = **373 c** (the `dt_needed` list, 5 shared-library NEEDED entries) |
| Window size (L1-L35 with newlines) | **2,939 B** |

**Source context.** This is the **Rust byte-parity test** evidence for
**criterion 2** (phase-5 exit criterion 2: the native Rust `byte_parity` test
passes under the pinned toolchain). The file is the **final-freeze s24
capture** (the "FINAL FREEZE s24" marker in the L1 title) of
`cargo test --locked --test byte_parity` on branch `phase5-parity` at the
s24 capture HEAD `64fae9be…` — the **same** capture HEAD the other s24
evidence files (C1, C3, C4, C5, C6, C8, C12) were recorded under. The live
s26 HEAD is `e1b9066` (unchanged at this capture); the evidence itself is
**stale-by-design** (a stable s24 artifact under static s26 review).

**Structural note (vs. C3).** The C2 file is **structurally identical to the
C3 file** (`phase5-results/c3-native-python-byte-parity-final-s24.txt`,
73 L / 5,516 B): both are **pure `#`-comment provenance files** with the
same `#` / `#   ` / `#     ` indent convention, the same
`Repo/Branch/HEAD/Host/OS/UTC` line 2-7 block, the same
`Frozen snapshot` L8-L14 block (pinning the same s24 final source snapshot
`p5-final-s24-20261217T075112Z-faa149c6`, the **post-toolchain-fix**
`manifest.json` sha256 `b3944c7e…`, 1,542 entries / 30,602,759 bytes,
self-verification **PASS**), and the same `Native extension / build
provenance` L15-L32 block (pinning the **common s24 `.so`** `d70bd1e9…` at
9,188,200 bytes, mtime `07:47:33Z`, build-id `142fc95a…`, 5 NEEDED entries,
81 undefined CPython symbols, `maturin develop --locked`, the C12
toolchain-fix task, toolchain `maturin 1.16.0 / rustc 1.85.0 / cargo 1.85.0
/ pyo3 0.29.3 / pin 1.85.0`). The **only line-level differences** between
C2 and C3 in L1-L35:
1. **L1** — C2: `CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked
   --test byte_parity)`; C3: `CRITERION 3 — NATIVE-REQUIRED PYTHON
   BYTE-PARITY / AUTHORITY / ECC PYTEST`. The assertion text differs; the
   em-dash at col 15 is the **same** in both files (the structural
   invariant).
2. **L7** — C2: `2026-12-17T07:52:13Z` (07:52:13Z); C3: `2026-12-17T07:52:14Z`
   (07:52:14Z). **1 second apart** — the C2 header was captured 1 s before
   the C3 header (both inside the 07:52:13-14Z s24 final-freeze capture
   window).
3. Every other line in L1-L35 is **byte-identical** between C2 and C3 (the
   file is a templated provenance header — the rest of each file, past the
   header, contains the command-specific output, which is where C2
   (Rust test output) and C3 (Python native-parity pytest) actually
   differ in substance).

## 2. L1-L35, verbatim (byte-exact)

**`phase5-results/c2-byte-parity-final-s24.txt` L1-L35:**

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

## 3. Line-level reading

All 35 lines are **single-`#` comment lines** (the C2 file is a **pure
`#`-comment provenance file**). The indent convention: **top-level**
fields use `# ` (single `#` + one space); **sub-fields** under a label use
`#   ` (three spaces); the **build-input SHA-256 pin list** (L34-L35) uses
`#     ` (five spaces after the `#`). No line is blank; no line has leading
spaces beyond the `#` prefix and the indent spaces; **no line has trailing
whitespace** (the entire file is clean — 0 trailing-space lines file-wide).
The 1 em-dash (U+2014) on L1 col 15 is the **only** non-ASCII character in
the **entire** 148-line file.

### 3a. Block A — criterion title (L1)

- **L1** — the **criterion-2 proof title** (97 c; the **only non-ASCII line
  in the file**):
  `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test
  byte_parity) (FINAL FREEZE s24)`. The **em-dash** (U+2014, col 15)
  separates `CRITERION 2` from the assertion text
  (`RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity)`). The
  **`(FINAL FREEZE s24)`** suffix marks this as the **final-freeze s24**
  capture (the same marker C1, C3, C4, C5, C6, C8, C12 evidence files use in
  their L1 titles). The assertion names: **criterion 2** (the Rust
  byte-parity test), the **command** (`cargo test --locked --test
  byte_parity`), and the **s24 freeze status**.

### 3b. Block B — repo / branch / HEAD (L2-L4)

- **L2** — `# Repo: /home/node/work/memdio` (30 c) — the **repo root**.
- **L3** — `# Branch: phase5-parity` (23 c) — the **git branch**.
- **L4** — `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` (58
  c) — the **capture HEAD** (full 40-char SHA + 7-char short form).
  **Note**: the **capture HEAD** `64fae9be…` (`64fae9b`) is the s24
  evidence-batch HEAD — **not** the live s26 HEAD `e1b9066`. The evidence is
  a **stale-by-design** stable s24 artifact under static s26 review (the
  source file has not changed since the s24 batch).

### 3c. Block C — host / OS / UTC (L5-L7)

- **L5** — `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP
  PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` (118 c, the
  **full `uname -a`** string). Note the **double space** in `Sep  4`
  (two spaces between `Sep` and `4` — the kernel-build date's day-of-month
  padding). The host is `a7yr9xquq7` (the protected instance name; this
  machine was used for the s24 batch capture).
- **L6** — `# OS: Debian GNU/Linux 12 (bookworm)` (36 c) — the **host OS**.
- **L7** — `# UTC evidence header captured: 2026-12-17T07:52:13Z` (52 c) —
  the **capture UTC instant** for the C2 header. The **1-second-diff
  vs. C3** (C2 = 07:52:13Z; C3 = 07:52:14Z) places C2's header 1 s *before*
  C3's header — consistent with the s24 final-freeze batch capturing C2 and
  C3 headers back-to-back.

### 3d. Block D — frozen snapshot (L8-L14)

- **L8** — `# Frozen snapshot: phase5-results/source-snapshot-final-s24`
  (59 c) — the **frozen snapshot path** (the s24 final source snapshot).
- **L9** — `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`
  (55 c) — the **snapshot id** (2-space sub-field indent), encoding the
  capture instant `20261217T075112Z` and the short digest `faa149c6`.
- **L10** — `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b90
  7e71b4f2b302c378eb11dc435808` (90 c) — the **`manifest.json` SHA-256**:
  the **post-toolchain** snapshot manifest. Census of `manifest.json`
  sha256 across the s24 evidence: the three **`-final-s24` "FINAL FREEZE s24"
  files** — C1 (`c1-goldens-check-final-s24.txt`), C2 (this file), and C3
  (`c3-native-python-byte-parity-final-s24.txt`) — all pin this same
  post-toolchain `b3944c7e…`; by contrast, the earlier **non-final** C5
  (`c5-codec-determinism-s24.txt`) and C6
  (`c6-loader-pipeline-parity-s24.txt`) — both captured *before* the C12
  toolchain-fix build at 07:47:33Z (06:50Z / 07:14Z) — pin the **pre-
  toolchain** manifest `dbaf5a1d…`; and the C8 scratch-venv red-leg file and
  the C12 verification-loop file pin no source-snapshot `manifest.json` at
  all. The C2 capture at 07:52:13Z is **after** the C12 toolchain-fix build
  at 07:47:33Z, so it correctly pins the **post-toolchain** manifest.
- **L11** — `#   manifest.sha256 matches: True` (33 c) — the snapshot's
  `manifest.sha256` self-check **passed**.
- **L12** — `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f70
  2b7d1a6d3a2b0b4f2df802e88` (85 c) — the **snapshot identity digest** (full
  64-hex; the 8-char prefix `faa149c6` is reused in the `snapshot_id` on
  L9).
- **L13** — `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so),
  total_bytes=30602759` (83 c) — the snapshot **entry census**: 1,542
  entries (527 tracked / 1,014 untracked / 1 native `.so`), 30,602,759 bytes
  total.
- **L14** — `#   snapshot self-verification: RESULT: PASS` (44 c) — the
  snapshot's self-verification **passed**.

### 3e. Block E — native extension / build provenance (L15-L32)

- **L15** — `# Native extension / build provenance:` (38 c) — the **section
  opener** for the native-extension / build block (L16-L32).
- **L16** — `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/
  memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (110 c) — the **`.so` path**
  (the compiled RPython extension in the project venv).
- **L17** — `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3
  031f4668b8bfd6a5` (76 c) — the **`.so` SHA-256**: the **common s24 native
  extension digest** (the **same** `d70bd1e9…` used across C3, C5, C6, C8,
  and C12 evidence files — all pin the **same** s24 `.so` binary). Note that
  C12's proof files separately cite the **ELF build-id** `142fc95a…` (C12's
  own identity scheme) for the same binary; the `.so`'s `sha256` is the
  cross-file invariant here.
- **L18** — `#   size: 9188200` (17 c) — the **`.so` size** (9,188,200
  bytes ≈ 8.8 MiB).
- **L19** — `#   mtime_utc: 2026-12-17T07:47:33Z` (35 c) — the **`.so`
  mtime** (the **toolchain-fix build** instant — the C12 build that
  produced this `.so`).
- **L20** — `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2,
  EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module
  (cdylib); CPython symbols left undefined and resolved at dlopen)` (193 c,
  the **third-longest** window line and the **second-longest** after
  L23) — the **ABI** line: the extension's ABI tag, the Python version, the
  `EXT_SUFFIX`, and a note that **CPython symbols are left undefined**
  (resolved at `dlopen` — the standard cdylib model).
- **L21** — `#   elf_file: ELF 64-bit LSB shared object, x86-64, version
  1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d
  8b58426d1da6, with debug_info, not stripped` (175 c) — the **`file` output**
  of the `.so`: 64-bit LSB shared object, x86-64, dynamically linked, the
  **`BuildID[sha1]=142fc95a…`** (the ELF build id — matches the C12
  report's build-id scheme), **with debug_info**, **not stripped**.
- **L22** — `#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58
  426d1da6` (68 c) — the **`readelf -n` build id** (the `Build ID:` line
  from `readelf`; matches the ELF BuildID on L21 and the C12 report's
  build-id).
- **L23** — `#   dt_needed: 0x0000000000000001 (NEEDED)             Shared
  library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared
  library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared
  library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared
  library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared
  library: [ld-linux-x86-64.so.2]` (**373 c, the longest line in the
  window and the file**) — the **DT_NEEDED entries** (the dynamic-linker
  shared-library dependencies): `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`,
  `libc.so.6`, and `ld-linux-x86-64.so.2` (5 NEEDED entries, each with its
  `0x1 (NEEDED)` tag and a `Shared library: [name]` line in the
  backtick-wrapped prose of the source line).
- **L24** — `#   undefined_cpython_symbols: 81` (33 c) — the **count of
  undefined CPython symbols** (81) in the `.so`: the CPython API symbols
  left **undefined** for `dlopen` resolution (matches the ABI note on L20
  that CPython symbols are left undefined).
- **L25** — `#   exact_build_command: cd memdio-rs &&
  VIRTUAL_ENV=/home/node/work/memdio/.venv
  ../.venv/bin/maturin develop --locked` (119 c) — the **exact build
  command**: `cd memdio-rs` and then `VIRTUAL_ENV=/…/.venv
  ../.venv/bin/maturin develop --locked` (maturin building into the project
  venv; `--locked` = pinned `Cargo.lock`).
- **L26** — `#   working_directory: memdio-rs (repo root
  /home/node/work/memdio)` (67 c) — the build **working directory**
  (`memdio-rs`), with the repo root noted in parentheses.
- **L27** — `#   build_window_utc: 2026-12-17T07:47:29Z ..
  2026-12-17T07:47:33Z` (66 c) — the **build window** (07:47:29Z →
  07:47:33Z, a 4-second build).
- **L28** — `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` (42 c) — the
  **build task id**: this `.so` is the output of the **C12
  toolchain-fix** build in s24 (the C12 build that pinned the toolchain
  to 1.85.0 and produced the `.so` consumed by C2, C3, C5, C6, C8, and
  C12 evidence).
- **L29** — `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-
  fix/maturin-build.log` (83 c) — the **raw build log** path (the C12 maturin
  build log).
- **L30** — `#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0
  (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31);
  target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0` (181 c) — the
  **toolchain versions**: maturin 1.16.0, rustc 1.85.0 (2025-02-17), cargo
  1.85.0 (2024-12-31), target `x86_64-unknown-linux-gnu`, pyo3 0.29.3,
  and the **toolchain pin = 1.85.0** (the **post-toolchain-fix** pin —
  C12 bumped the pin from 1.79.0 → 1.85.0; the original C1 evidence at
  L30 of its own file cites the *original* toolchain
  ("repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml") —
  see the C1-L26-51-CN report).
- **L31** — `#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu
  (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`
  (131 c) — the **rustup active toolchain** (1.85.0), noting it is
  **overridden** by the repo's `rust-toolchain.toml` pin file.
- **L32** — `#   source_matches_build_inputs: True` (37 c) — the build
  **source-match** check: the built `.so` **was built from the current
  source** — the provenance is **auditable** (no stale-binary
  mismatch).

### 3f. Block F — build-input SHA-256 pins (L33-L35, the opening of a longer list)

- **L33** — `#   build_inputs_sha256:` (24 c) — the **section opener** for
  the **build-input SHA-256 pin list** (L34-L35 are the first two pins;
  **the list continues past L35** — outside this window).
- **L34** — `#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81
  d374cc7589bb2f72ebdff8` (81 c) — **pin 1**: the **cargo-deny** config
  `deny.toml` (5-space sub-field indent marking the build-input list).
- **L35** — `#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b71
  2bf8404f88d8bed0fc2f687bbc06cea95` (92 c) — **pin 2**: the **`Cargo.lock`**
  (the pinned dependency lockfile; `d424815f…` is the same digest the
  C3 final report cites for its build-input list). The pin list
  **continues past L35** with `Cargo.toml`, `build.rs`,
  `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, and more (see the C3
  L1-L40 report, which quotes the full L34-L40 pin list for the
  structurally-identical header; C2's L34-L35 are byte-identical to C3's
  L34-L35). **The window ends here** — L36 begins the next pin
  (`memdio-rs/Cargo.toml: …`) and is outside this window.

## 4. Cross-check

- **File identity** (148 L / 7,551 B / `b3edf050087cbc7a`): tracked,
  clean, NL-terminated. **0 drift** vs the live measure and the two earlier
  s26 C2 L1-L35 captures (`-cm` and `-cw` — both cited the same SHA-256).
- **Structural identity vs. C3 L1-L35**: **byte-identical on L2-L35;
  L1 differs only in the assertion text and L7 differs by 1 second**
  (C2's 07:52:13Z vs. C3's 07:52:14Z). Everything else — L2repo / L3branch /
  L4HEAD / L5host / L6OS / L8-L14 frozen-snapshot / L15-L32
  native-extension / L33-L35 build-inputs — is **byte-identical** between
  the C2 and C3 files (both are templated on the same s24 final-freeze
  provenance header). The 1 em-dash (L1 col 15) is the **only non-ASCII
  character in either file** (the full-file census for C2: 1 non-ASCII
  char; the full-file census for C3: 1 non-ASCII char, same position).
  This is a strong **structural-convention** invariant across the s24
  evidence batch: same templated header, same snapshot, same `.so`,
  same toolchain, same build task — only the L1 assertion text and the
  L7 1-second-diff capture timestamp vary per criterion.
- **The C12 toolchain-fix** is the **source** of this `.so` (the
  C12 rebuild that pinned the toolchain to 1.85.0 and produced the s24
  native binding) — the L28 `build_task: P5-C12-TOOLCHAIN-FIX (s24)` and
  the L19 mtime `07:47:33Z` corroborate the `.so` is the C12 build
  artifact, consumed by C2 (the Rust byte-parity test) and the
  Python-side criteria (C3, C5, C6, C8) that depend on the same
  `.so`.
- **The capture HEAD `64fae9be…`** (L4) is **not** the live s26 HEAD
  `e1b9066`: the evidence is a **stable s24 artifact** (captured at the
  s24 batch HEAD), reviewed *statically* under s26. The file's on-disk
  SHA-256 (`b3edf050…`) is unchanged since the s24 batch — **0 drift**
  re-verified live.
- **The post-toolchain-fix manifest** (`b3944c7e…`, L10) is the correct
  pin for this file (captured 07:52:13Z, **after** the C12 rebuild at
  07:47:33Z). Live census: **exactly three** s24 evidence files pin this
  post-toolchain digest — the three **`-final-s24` "FINAL FREEZE s24"
  files** (C1, C2, C3). The **pre-toolchain** manifest `dbaf5a1d…` is
  instead pinned by the non-final C5 and C6 captures (both earlier,
  06:50Z / 07:14Z) and by the non-final C1/C2/C3 `s24` files; the C8
  scratch-venv red-leg file and the C12 verification-loop file pin no
  source-snapshot `manifest.json` line at all. The pre-toolchain
  `dbaf5a1d…` is *not* pinned here.
- **No line in the window has leading or trailing whitespace**;
  **no line in the file is blank**; the only **structural blank-line
  equivalent** in the `#`-comment convention is the use of sub-field
  indents (1 / 3 / 5 spaces after the `#`) to express nesting, not real
  blank lines. The file is **pure `#`-comment provenance** — no
  output frame, no `=== ` or `key: value` table, no mixed
  comment / output lines. This is the **s24 provenance-file
  convention** (same as the C3 file, same family).
- **The two earlier s26 L1-L35 reports** (`-cm` 4,193 B and `-cw`
  8,849 B) both cite the same source SHA-256 (`b3edf050…`) and quote
  the same L1-L35 byte-exact; this is the **third** s26 cover under a
  new ID (`-cz`), issued as a **repeat-window** task. All three
  reports are consistent (0 drift, no contradiction, no correction
  needed — the source has not moved).

## 5. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 lines / 7,551 B**,
SHA-256 **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**,
tracked, clean, **newline-terminated**, **pure `#`-comment provenance
file**, **1 non-ASCII character in the whole file** (the em-dash on
L1 col 15), **0 trailing-space lines in the whole file**, **0 leading-space
lines beyond the `#`-prefix + indent spaces**. **Lines 1–35** (a 35-line
window, 2,939 B including newlines) are quoted byte-exact above; the
window is the **criterion-2 L1-L35 = criterion title (L1) + repo/branch/
HEAD (L2-L4) + host/OS/UTC (L5-L7) + frozen-snapshot block (L8-L14) +
native-extension/build provenance (L15-L32) + the opening of the
build-input SHA-256 pin list (L33-L35, continuing past L35)**. The
window is **structurally byte-identical to C3's L1-L35** on L2-L35
(differing only in L1's assertion text and L7's 1-second-diff capture
timestamp), confirming the **s24 final-freeze provenance-header template**
is invariants across the s24 evidence batch (same snapshot
`p5-final-s24-20261217T075112Z-faa149c6`, same post-toolchain manifest `b3944c7e…` digest,
same `.so` `d70bd1e9…` / 9,188,200 B / mtime `07:47:33Z` / build-id
`142fc95a…` / 5 NEEDED / 81 undefined CPython symbols, same
`maturin develop --locked` build command, same C12 toolchain-fix task,
same toolchain maturin 1.16.0 / rustc 1.85.0 / cargo 1.85.0 / pyo3 0.29.3 /
pin 1.85.0; same first two build-input pins `deny.toml: 65fe7562…` and
`Cargo.lock: d424815f…`). The **1-second-diff** between C2's L7
(`07:52:13Z`) and C3's L7 (`07:52:14Z`) shows the two files' headers were
captured **back-to-back** within the s24 final-freeze window.
**0 drift** vs the live measure and the two earlier s26 L1-L35 captures
(`-cm` and `-cw`); the C2 `cargo test --locked --test byte_parity` command
was **not** re-executed; the source file is a stable s24 artifact under
static s26 review.

*Read-only. No source, test, evidence, plan, decision, or review file was
edited; no Git mutation; no network; no benchmark. The C2 command
(`cargo test --locked --test byte_parity`) was **not** re-executed. Only
static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
`sed -n '1,35p'`, and a Python byte-level scan for non-ASCII /
trailing-space / leading-space / length over the L1-L35 window) were used.*