# P5-C2-L1-35-DH-S26

**Task:** Quote lines 1-35 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl`/`cat -A`, and an in-memory Python byte-level rescan
of the L1-L35 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **sixth** s26 cover of the C2 L1-L35 window (a fresh
report under the new task ID `DH`). Five earlier s26 reports already exist on disk for
the same range, cited in the cross-check:

- `plans/work-p5-c2-l1-35-cm-s26.md` — 4,193 B, SHA-256 `58f2afa4a661dd8bfc49ce66c7926c1db81af301d0fc0a5d0b71f98b01ff7005` (compact cover)
- `plans/work-p5-c2-l1-35-cw-s26.md` — 8,849 B, SHA-256 `5631d973a0458e59bae2f9aba4d9bbd3561675cf283ef02391b38e6242c368d6` (fuller cover; its Mode paragraph already notes the range was quoted earlier as task `-cm`)
- `plans/work-p5-c2-l1-35-cz-s26.md` — 26,149 B, SHA-256 `c6d9fc20389fe343667e9ff6c1c2f36886b0ba707d0571fc5298018d7f7a26a5` (the third cover; applied the manifest-census correction: only the three `-final-s24` files C1/C2/C3 pin the post-toolchain `b3944c7e…`)
- `plans/work-p5-c2-l1-35-db-s26.md` — 22,339 B, SHA-256 `b3656981b0c34db471c41dba3371b5c0b827e1b222ce45b2eb871da3cd3c2e4e` (the C14-window `-db` is a *different file*; this one is the C2-window `-db`)
- `plans/work-p5-c2-l1-35-de-s26.md` — 9,032 B, SHA-256 `fdc5591ae1ae254d998df8628cbd99b6e45d3d59e57bb43cf63393ec30b0fdb1` (the C1-window `-de` is a *different file*; this one is the C2-window `-de`)

All six covers (including this one) quote the same L1-L35 from the same stable s24
artifact. This report re-derives the table **fresh from the live source** (not re-used
from any earlier report) and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Lines (`wc -l`) | 148 |
| Bytes (`wc -c`) | 7,551 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **1 line** (L1 — the em-dash at col 15; the **only** non-ASCII character in the entire 148-line file) |
| **Trailing-space lines (whole file)** | **0** |
| **Whole-file structure** | pure `#`-comment provenance head (L1-L35+) followed further past L35 by the Rust `cargo test --locked --test byte_parity` output (the file is 148 lines total) |
| **Window size L1-L35 (incl. NL)** | 2,939 bytes |
| **Window non-ASCII** | **1** (L1 em-dash at col 15) |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **0** (every line in L1-L35 is non-empty) |
| **Longest line in window** | L23 = **373 c** (the 5-entry `DT_NEEDED` line — also the longest line in the whole file) |

## 2. L1-L35, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 35 lines; **every row is non-empty** (no `(empty line)` placeholder
appears in the table). The window is a **pure `#`-comment provenance block** — every
line begins with a single `#` (no line is blank, no line has leading spaces beyond the
`#` prefix + indent, and no line has trailing whitespace). The single non-ASCII
character in the window (and in the whole file) is the **em-dash** (U+2014) on L1 at
col 15, which separates `CRITERION 2` from the assertion text. Each row's
backtick-wrapped span is re-verified byte-for-byte against the live source (first and
last backtick indices extracted; the span between them compared to `lines[n-1]`).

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

All 35 lines are **single-`#` comment lines** (the C2 file is a **pure `#`-comment
provenance file**). The indent convention: **top-level** fields use `# ` (single `#` +
one space); **sub-fields** under a label use `#   ` (three spaces); the **build-input
SHA-256 pin list** (L34-L35) uses `#     ` (five spaces after the `#`). No line is
blank; no line has leading spaces beyond the `#` prefix and the indent spaces; **no
line has trailing whitespace** (the entire file is clean — 0 trailing-space
lines file-wide). The 1 em-dash (U+2014) on L1 col 15 is the **only** non-ASCII
character in the **entire** 148-line file.

### 3a. Block A — criterion title (L1)

- **L1** — the **criterion-2 proof title** (97 c; the **only non-ASCII line in the
  file**): `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)`.
  The **em-dash** (U+2014, col 15) separates `CRITERION 2` from the assertion text
  (`RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity)`). The
  **`(FINAL FREEZE s24)`** suffix marks this as the **final-freeze s24** capture (the
  same marker C1, C3, C4, C5, C6, C8, C12 evidence files use in their L1 titles). The
  assertion names **criterion 2** (the Rust byte-parity test), the **command**
  (`cargo test --locked --test byte_parity`), and the **s24 freeze status**.

### 3b. Block B — repo / branch / HEAD (L2-L4)

- **L2** — `# Repo: /home/node/work/memdio` (30 c) — the **repo root**.
- **L3** — `# Branch: phase5-parity` (23 c) — the **git branch**.
- **L4** — `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` (58 c) — the
  **capture HEAD** (full 40-char SHA + 7-char short form). **Note**: the **capture
  HEAD** `64fae9be…` (`64fae9b`) is the s24 evidence-batch HEAD — **not** the live s26
  HEAD `e1b9066`. The evidence is a **stale-by-design** stable s24 artifact under
  static s26 review (the source file has not changed since the s24 batch).

### 3c. Block C — host / OS / UTC (L5-L7)

- **L5** — `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux`
  (118 c, the **full `uname -a`** string). Note the **double space** in `Sep  4`
  (two spaces between `Sep` and `4` — the kernel-build date's day-of-month padding).
  The host is `a7yr9xquq7` (the protected instance name; used for the s24 batch
  capture).
- **L6** — `# OS: Debian GNU/Linux 12 (bookworm)` (36 c) — the **host OS**.
- **L7** — `# UTC evidence header captured: 2026-12-17T07:52:13Z` (52 c) — the **capture
  UTC instant** for the C2 header. The **1-second-diff vs. C3** (C2 = 07:52:13Z;
  C3 = 07:52:14Z) places C2's header 1 s *before* C3's header — consistent with the
  s24 final-freeze batch capturing C2 and C3 headers back-to-back.

### 3d. Block D — frozen snapshot (L8-L14)

- **L8** — `# Frozen snapshot: phase5-results/source-snapshot-final-s24` (59 c) — the
  **frozen snapshot path**.
- **L9** — `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` (55 c) — the
  **snapshot id** (3-space sub-field indent), encoding the capture instant
  `20261217T075112Z` and the short digest `faa149c6`.
- **L10** — `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`
  (90 c) — the **post-toolchain manifest** SHA-256 `b3944c7e…` (the same digest the
  C1 and C3 `-final-s24` files pin; only these three `-final-s24` files pin
  `b3944c7e…` — the non-final C5/C6 pin the pre-toolchain `dbaf5a1d…`, and C8/C12 pin
  no `manifest.json` at all). The C2 capture at 07:52:13Z is **after** the C12
  toolchain-fix build at 07:47:33Z, so it correctly pins the **post-toolchain**
  manifest.
- **L11** — `#   manifest.sha256 matches: True` (33 c) — the snapshot's
  `manifest.sha256` self-check **passed**.
- **L12** — `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`
  (85 c) — the **snapshot identity digest** (full 64-hex; the 8-char prefix
  `faa149c6` is reused in the `snapshot_id` on L9).
- **L13** — `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`
  (83 c) — the snapshot **entry census**: 1,542 entries (527 tracked / 1,014
  untracked / 1 native `.so`), 30,602,759 bytes total.
- **L14** — `#   snapshot self-verification: RESULT: PASS` (44 c) — the snapshot's
  self-verification **passed**.

### 3e. Block E — native extension / build provenance (L15-L32)

- **L15** — `# Native extension / build provenance:` (38 c) — the **section opener**
  for the native-extension / build block (L16-L32).
- **L16** — `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
  (110 c) — the **`.so` path** (the compiled RPython extension in the project venv).
- **L17** — `#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`
  (76 c) — the **`.so` SHA-256**: the **common s24 native extension digest**
  `d70bd1e9…` (the same binary consumed by C3, C5, C6, C8, and C12 evidence).
- **L18** — `#   size: 9188200` (17 c) — the **`.so` size** (9,188,200 bytes ≈ 8.8 MiB).
- **L19** — `#   mtime_utc: 2026-12-17T07:47:33Z` (35 c) — the **`.so` mtime** (the
  **C12 toolchain-fix build** instant — the build that produced this `.so`).
- **L20** — `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)`
  (193 c) — the **ABI** line: extension ABI tag, Python version, `EXT_SUFFIX`, and the
  note that **CPython symbols are left undefined** (resolved at `dlopen` — the
  standard cdylib model).
- **L21** — `#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped`
  (175 c) — the **`file` output** of the `.so`: 64-bit LSB shared object, x86-64,
  dynamically linked, the **`BuildID[sha1]=142fc95a…`** (the ELF build id),
  **with debug_info**, **not stripped**.
- **L22** — `#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` (68 c)
  — the **`readelf -n` build id** (matches the ELF BuildID on L21).
- **L23** — `#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; ... [libc.so.6]; ... [ld-linux-x86-64.so.2]`
  (**373 c, the longest line in the window and the file**) — the **DT_NEEDED
  entries** (5 shared-library dependencies: `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`,
  `libc.so.6`, `ld-linux-x86-64.so.2`).
- **L24** — `#   undefined_cpython_symbols: 81` (33 c) — the **count of undefined
  CPython symbols** (81) left for `dlopen` resolution.
- **L25** — `#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked`
  (119 c) — the **exact build command**: `cd memdio-rs` then `VIRTUAL_ENV=…/.venv
  ../.venv/bin/maturin develop --locked` (maturin building into the project venv;
  `--locked` = pinned `Cargo.lock`).
- **L26** — `#   working_directory: memdio-rs (repo root /home/node/work/memdio)` (67 c)
  — the build **working directory** (`memdio-rs`), with the repo root noted in
  parentheses.
- **L27** — `#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z` (66 c)
  — the **build window** (07:47:29Z → 07:47:33Z, a 4-second build).
- **L28** — `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` (42 c) — the **build task id**:
  this `.so` is the output of the **C12 toolchain-fix** build in s24.
- **L29** — `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`
  (83 c) — the **raw build log** path (the C12 maturin build log).
- **L30** — `#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0`
  (181 c) — the **toolchain versions**: maturin 1.16.0, rustc 1.85.0 (2025-02-17),
  cargo 1.85.0 (2024-12-31), target `x86_64-unknown-linux-gnu`, pyo3 0.29.3, and the
  **toolchain pin = 1.85.0** (the **post-toolchain-fix** pin — C12 bumped the pin from
  1.79.0 → 1.85.0; the original C1 evidence at L30 of its own file carries the
  *original* 1.79.0 pin).
- **L31** — `#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`
  (131 c) — the **rustup active toolchain** (1.85.0), noting it is **overridden** by
  the repo's `rust-toolchain.toml` pin file.
- **L32** — `#   source_matches_build_inputs: True` (37 c) — the build
  **source-match** check: the built `.so` **was built from the current source** (the
  provenance is **auditable** — no stale-binary mismatch).

### 3f. Block F — build-input SHA-256 pins (L33-L35, the opening of a longer list)

- **L33** — `#   build_inputs_sha256:` (24 c) — the **section opener** for the
  **build-input SHA-256 pin list** (L34-L35 are the first two pins; **the list continues
  past L35** — outside this window).
- **L34** — `#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8`
  (81 c) — **pin 1**: the **cargo-deny** config `deny.toml` (5-space sub-field indent).
- **L35** — `#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`
  (92 c) — **pin 2**: the **`Cargo.lock`** (the pinned dependency lockfile). The pin
  list **continues past L35** with `Cargo.toml`, `build.rs`, `rust-toolchain.toml`,
  `src/*.rs`, and more (outside this window). **The window ends here** — L36 begins
  the next pin and is outside this window.

## 4. Cross-check

- **File identity**: 148 L / 7,551 B / `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`
  — tracked, clean, **NL-terminated**. **0 drift** vs the live measure and vs all five
  earlier s26 covers (`-cm`, `-cw`, `-cz`, `-db`, `-de`), all of which quote the same
  L1-L35 from the same stable s24 artifact.
- **Byte-exactness of the table**: all 35 rows of the table in §2 were re-derived from
  the live file in this session and re-verified byte-for-byte (first/last backtick
  extraction; **0 mismatches**). Window = 2,939 B including newlines.
- **Window statistics**: 1 non-ASCII line (L1 em-dash at col 15), 0 trailing-space
  lines, 0 empty lines, longest = L23 (373 c).
- **Structural identity vs. C3 L1-L35**: **byte-identical on L2-L35; L1 differs only
  in the assertion text and L7 differs by 1 second** (C2's 07:52:13Z vs. C3's
  07:52:14Z). The 1 em-dash (L1 col 15) is the **only non-ASCII character in either
  file**. This is a strong **structural-convention** invariant across the s24 evidence
  batch: same templated header, same snapshot, same `.so`, same toolchain, same build
  task — only the L1 assertion text and the L7 1-second-diff capture timestamp vary per
  criterion.
- **Repeat-window consistency**: this is the **sixth** s26 cover of L1-L35. The five
  earlier covers on disk are:
  - `work-p5-c2-l1-35-cm-s26.md` (4,193 B, `58f2afa4…`) — compact
  - `work-p5-c2-l1-35-cw-s26.md` (8,849 B, `5631d973…`) — fuller (its Mode paragraph already notes the range was quoted earlier as `-cm`)
  - `work-p5-c2-l1-35-cz-s26.md` (26,149 B, `c6d9fc20…`) — the third cover; applied the **manifest-census correction** (only the three `-final-s24` files C1/C2/C3 pin `b3944c7e…`)
  - `work-p5-c2-l1-35-db-s26.md` (22,339 B, `b3656981…`) — the C2-window `-db` (a *different* file from the C14-window `-db`)
  - `work-p5-c2-l1-35-de-s26.md` (9,032 B, `fdc5591a…`) — the C2-window `-de` (a *different* file from the C1-window `-de`)
  
  All six covers are consistent with the live source (0 drift, no contradiction, no
  correction needed — the source has not moved). This report (the first `-dh` cover of
  this range) follows the **established** correct readings from `-cz` (manifest census)
  and the `-cw`/`-cn` corrections (80-c borders, sub-field indents).

## 5. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 lines / 7,551 B**, SHA-256
**`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**, tracked,
clean, **newline-terminated**, **pure `#`-comment provenance file**, **1 non-ASCII
character in the whole file** (the em-dash on L1 col 15), **0 trailing-space lines in
the whole file**, **0 empty lines in the window**. **Lines 1-35** (a 35-line window,
2,939 B including newlines) are quoted byte-exact above; the window is the
**criterion-2 L1-L35** = criterion title (L1) + repo/branch/HEAD (L2-L4) + host/OS/UTC
(L5-L7) + frozen-snapshot block (L8-L14) + native-extension/build provenance
(L15-L32) + the opening of the build-input SHA-256 pin list (L33-L35, continuing past
L35). The window is **structurally byte-identical to C3's L1-L35** on L2-L35
(differing only in L1's assertion text and L7's 1-second-diff capture timestamp),
confirming the **s24 final-freeze provenance-header template** invariant across the
s24 evidence batch (same snapshot `p5-final-s24-20261217T075112Z-faa149c6`, same
post-toolchain manifest `b3944c7e…`, same `.so` `d70bd1e9…` / 9,188,200 B / mtime
`07:47:33Z` / build-id `142fc95a…` / 5 NEEDED / 81 undefined CPython symbols, same
`maturin develop --locked` build command, same C12 toolchain-fix task, same toolchain
maturin 1.16.0 / rustc 1.85.0 / cargo 1.85.0 / pyo3 0.29.3 / pin 1.85.0; same first two
build-input pins `deny.toml: 65fe7562…` and `Cargo.lock: d424815f…`). The
**1-second-diff** between C2's L7 (`07:52:13Z`) and C3's L7 (`07:52:14Z`) shows the
two files' headers were captured **back-to-back** within the s24 final-freeze window.
**0 drift** vs the live measure and the five earlier s26 L1-L35 covers; the C2
`cargo test --locked --test byte_parity` command was **not** re-executed; the source
file is a stable s24 artifact under static s26 review.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. The C2 command
(`cargo test --locked --test byte_parity`) was **not** re-executed. Only static reads
(`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed -n '1,35p'`, and an
in-memory Python byte-level scan for non-ASCII / trailing-space / leading-space /
length over the L1-L35 window) were used.*