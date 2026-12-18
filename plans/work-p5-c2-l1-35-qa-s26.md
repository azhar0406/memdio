# P5-C2-L1-35-QA-S26

**Task:** Quote L1-L35 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`
(window is the leading 35 of the file's 148 lines — the **entire** `#`-comment
provenance header up through the start of the INPUT-HASHES block, before the
`# Versions:` section).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (the recorded `cargo test --locked --test
byte_parity` run stands as quoted in later lines of the file). Reads used `wc -lc`,
`sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python byte-level rescan
of the L1-L35 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **sixty-third** s26 cover of the C2 L1-L35 window (a
fresh report under the new task ID `QA`). Sixty-two earlier s26 reports already exist on
disk for the same range (all listed with their byte sizes and SHA-256 prefixes in §4).
All sixty-three covers (including this one) quote the same L1-L35 from the same stable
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
| **Non-ASCII in window L1-L35** | **1 line** (L1 — the sole `—` em-dash (U+2014, 3 B) in the criterion-2 title at byte offset 14) |
| **Non-ASCII in whole file** | **1 line** (L1 only — identical to the window count) |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **4** (L67, L141, L143, L144) / **0** |
| **Window size L1-L35 (incl. per-line trailing NL as counted)** | **2,941 bytes** = 2,939-character tally + 2 bytes of UTF-8 multi-byte excess from the single em-dash (1 char, 3 UTF-8 bytes → +2 B) |
| **Longest line in window** | L23 = **373 c** (the `#   dt_needed: …` line listing the five `NEEDED` shared libraries); next L20 (193 c — the abi/comment line), L30 (181 c — the toolchain line), L21 (175 c — the `elf_file:` line), L31 (131 c — the `rustup_active_toolchain` line), L25 (119 c — the `exact_build_command` line) |
| **Whole-file convention** | a `#`-comment provenance header (L1-L66) + the captured raw `cargo test` stdout (L68-L142) + blank region (L141-L144) + the `VERIFY` block (L145-L148); **not** a `key=value` file, **not** JSON, **not** Markdown |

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
The window is the leading 35 lines of the file (L1-L35); **0 rows are empty and every
row is a non-empty `#`-comment line.** **0 rows carry a trailing space.** **1 row
contains a non-ASCII character** (L1 — the em-dash `—`, U+2014). Each row's
backtick-wrapped span was re-verified byte-for-byte against the live source (first/last
backtick indices extracted; the span compared to `lines[n-1]`).

## 3. Line-level reading

The window L1-L35 is the **opening provenance header** of the criterion-2
final-freeze s24 evidence — every line a `#`-comment pinning one capture fact.
Structure:

- **L1** — `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test
  byte_parity) (FINAL FREEZE s24)` (97 c) — the file title; the `—` is the sole
  non-ASCII character of the whole file (em-dash, U+2014, byte offset 14).
- **L2** — `# Repo: /home/node/work/memdio` (30 c) — the repo root.
- **L3** — `# Branch: phase5-parity` (23 c) — the branch.
- **L4** — `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` (58 c) — the
  **frozen s24 capture HEAD** (expected vs the live repo HEAD `e1b9066`; preserved
  evidence, not drift).
- **L5** — `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC
  Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` (118 c) — the capture host
  (hostname `a7yr9xquq7`, kernel 7.0.0-38-generic).
- **L6** — `# OS: Debian GNU/Linux 12 (bookworm)` (36 c).
- **L7** — `# UTC evidence header captured: 2026-12-17T07:52:13Z` (58 c) — the capture
  moment.
- **L8-L14** — the **snapshot identity block**:
  - L8 `# Frozen snapshot: phase5-results/source-snapshot-final-s24` (59 c)
  - L9 `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` (55 c)
  - L10 `#   manifest.json sha256: b3944c7e…5808` (90 c)
  - L11 `#   manifest.sha256 matches: True` (33 c)
  - L12 `#   identity_digest: faa149c6…8e88` (85 c)
  - L13 `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so),
    total_bytes=30602759` (83 c)
  - L14 `#   snapshot self-verification: RESULT: PASS` (44 c)
- **L15-L35** — the **native-extension / build-provenance block**:
  - L15 `# Native extension / build provenance:` (38 c) — the block heading.
  - L16 `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/
    memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (110 c) — the shipped `.so`.
  - L17 `#   sha256: d70bd1e9…f4668b8bfd6a5` (76 c) — its hash.
  - L18 `#   size: 9188200` (17 c).
  - L19 `#   mtime_utc: 2026-12-17T07:47:33Z` (35 c).
  - L20 `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=…; CPython
    3.11 extension module (cdylib); CPython symbols left undefined and resolved at
    dlopen)` (193 c).
  - L21 `#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV),
    dynamically linked, BuildID[sha1]=142fc95a…, with debug_info, not stripped`
    (175 c).
  - L22 `#   elf_build_id: Build ID: 142fc95a…426d1da6` (68 c).
  - L23 `#   dt_needed: … [libz.so.1]; … [libgcc_s.so.1]; … [libm.so.6]; …
    [libc.so.6]; … [ld-linux-x86-64.so.2]` (**373 c — the longest line in the
    file**; the five `NEEDED` shared libraries).
  - L24 `#   undefined_cpython_symbols: 81` (33 c).
  - L25 `#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/
    .venv ../.venv/bin/maturin develop --locked` (119 c) — the exact maturin
    develop command.
  - L26 `#   working_directory: memdio-rs (repo root /home/node/work/memdio)` (67 c).
  - L27 `#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z` (66 c).
  - L28 `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` (42 c) — which task built it.
  - L29 `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/
    maturin-build.log` (83 c) — the raw log location.
  - L30 `#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4
    2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-
    linux-gnu; pyo3=0.29.3; pin=1.85.0` (181 c).
  - L31 `#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by
    '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` (131 c) — the pinned
    override.
  - L32 `#   source_matches_build_inputs: True` (37 c).
  - L33 `#   build_inputs_sha256:` (24 c) — the input-hash block heading.
  - L34 `#     deny.toml: 65fe7562…ebdff8` (81 c) — first input hash.
  - L35 `#     memdio-rs/Cargo.lock: d424815f…cea95` (92 c) — second input hash;
    the remaining six input-hash lines (including the ones quoted by the next
    overlapping window L36-L41), `# Versions:`, the command note, and then the
    captured run begin after L35.

**Window content summary.** L1-L35 is the **first 35 of the `#`-comment provenance
header**: title (L1), repo / branch / frozen-HEAD / host / OS / UTC header (L2-L7),
the snapshot identity block incl. `RESULT: PASS` self-verification (L8-L14), and the
native-extension / build-provenance block (L15-L35) — the `.so` path / sha256 / size /
mtime, abi, ELF header, build ID, the five `NEEDED` libraries (373 c longest line),
81 undefined CPython symbols, the exact `maturin develop --locked` command, working
directory, the 07:47:29Z→07:47:33Z build window, task label `P5-C12-TOOLCHAIN-FIX
(s24)`, raw-log pointer, toolchain (maturin 1.16.0 / rustc 1.85.0 / cargo 1.85.0 / pyo3
0.29.3 / pin 1.85.0), the rustup override line, and the first two `build_inputs_sha256`
entries (`deny.toml`, `memdio-rs/Cargo.lock`). 0 empty lines, 0 trailing-space lines,
1 non-ASCII line (the em-dash in the title, L1).

## 4. Cross-check

- **File identity**: 148 L / 7,551 B /
  `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — tracked, clean,
  **NL-terminated**, pure ASCII except the single em-dash on L1 (byte offset 14), 0
  trailing-space lines file-wide, 4 empty lines file-wide (L67, L141, L143, L144 — none
  in this window). **0 drift** vs the live re-measure (minutes ago). This is the
  **sixty-third** s26 cover of C2 L1-L35 (sixty-two earlier covers on disk).
- **Capture HEAD vs live**: the header pins HEAD `64fae9b…` (L4) while the live repo
  HEAD is `e1b9066…`; expected **frozen-s24-evidence** behaviour, not a drift.
- **Byte-exactness of the table**: all 35 rows in §2 were re-derived fresh from the
  live file and re-verified byte-for-byte (first/last backtick extraction;
  **0 mismatches**). Window L1-L35 = 2,941 bytes (2,939-character tally + 2 bytes of
  UTF-8 multi-byte excess from the single em-dash).
- **Window statistics**: 1 non-ASCII line (L1 — `—`), 0 trailing-space lines, 0 empty
  lines; longest = L23 (373 c — the five-`NEEDED`-libraries line); next L20 (193 c),
  L30 (181 c), L21 (175 c), L31 (131 c), L25 (119 c).
- **Snapshot facts (L9-L14) verified live, read-only**:
  `phase5-results/source-snapshot-final-s24/` exists (`manifest.json`,
  `manifest.sha256`, …); the live `manifest.sha256` file content
  `b3944c7e…manifest.json` **matches the recorded L10 hash**; snapshot entries /
  self-verification are quoted as-recorded (`RESULT: PASS`, not re-run).
- **Build-provenance facts (L15-L35) quoted as-recorded, NOT re-executed**: the `.so`
  hash / size / ABI, the `maturin develop --locked` command, and the pinned toolchain
  are static quotes (no maturin, no `cargo`, no benchmark re-run).
- **Referenced raw log (L29) exists on disk**:
  `phase5-results/c12-raw-final-s24-toolchain-fix/` is present (a distinct directory
  from the CHIMERA record's missing-`c12-raw-final-s24/` citation in
  `plans/review-p5-c12-approvals-s24.md`; that defect remains open and untouched).
- **The recorded header is NOT re-executed or re-adjudicated** — quoting task only.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c2-l1-35-cm-s26.md` (4,193 B, `58f2afa4a661…`)
  - `work-p5-c2-l1-35-cw-s26.md` (8,849 B, `5631d973a045…`)
  - `work-p5-c2-l1-35-cz-s26.md` (26,149 B, `c6d9fc20389f…`)
  - `work-p5-c2-l1-35-db-s26.md` (22,339 B, `b3656981b0c3…`)
  - `work-p5-c2-l1-35-de-s26.md` (9,032 B, `fdc5591ae1ae…`)
  - `work-p5-c2-l1-35-dh-s26.md` (22,038 B, `1a394569de06…`)
  - `work-p5-c2-l1-35-di-s26.md` (9,046 B, `3a2d17b8e045…`)
  - `work-p5-c2-l1-35-dk-s26.md` (3,346 B, `b00db3f386a6…`)
  - `work-p5-c2-l1-35-dm-s26.md` (9,060 B, `b5e2555ed8f8…`)
  - `work-p5-c2-l1-35-dp-s26.md` (8,973 B, `663d142a076f…`)
  - `work-p5-c2-l1-35-ds-s26.md` (3,346 B, `e268dfa5b82e…`)
  - `work-p5-c2-l1-35-dt-s26.md` (4,211 B, `f82b84da6b04…`)
  - `work-p5-c2-l1-35-eg-s26.md` (4,211 B, `3a6417e14e08…`)
  - `work-p5-c2-l1-35-ek-s26.md` (16,728 B, `c9c815d46ef9…`)
  - `work-p5-c2-l1-35-eq-s26.md` (4,211 B, `1859b38ccf81…`)
  - `work-p5-c2-l1-35-eu-s26.md` (4,211 B, `a17425aac6d6…`)
  - `work-p5-c2-l1-35-fh-s26.md` (3,346 B, `5f1faa00b8a1…`)
  - `work-p5-c2-l1-35-fq-s26.md` (3,346 B, `956f3d7da0e6…`)
  - `work-p5-c2-l1-35-gf-s26.md` (21,074 B, `6044abf8c6ea…`)
  - `work-p5-c2-l1-35-gx-s26.md` (4,211 B, `aec8309f40f3…`)
  - `work-p5-c2-l1-35-hg-s26.md` (3,346 B, `9005b1248401…`)
  - `work-p5-c2-l1-35-ia-s26.md` (21,323 B, `fb58e46eb538…`)
  - `work-p5-c2-l1-35-id-s26.md` (4,211 B, `5833e25c574b…`)
  - `work-p5-c2-l1-35-if-s26.md` (3,346 B, `e0e7e93c9624…`)
  - `work-p5-c2-l1-35-im-s26.md` (21,512 B, `a0da7dd634b3…`)
  - `work-p5-c2-l1-35-in-s26.md` (4,211 B, `3ab766e2db06…`)
  - `work-p5-c2-l1-35-iq-s26.md` (9,201 B, `1b6eb1f64141…`)
  - `work-p5-c2-l1-35-it-s26.md` (21,701 B, `30e380bef647…`)
  - `work-p5-c2-l1-35-iv-s26.md` (15,854 B, `a4b821af6a04…`)
  - `work-p5-c2-l1-35-jb-s26.md` (16,560 B, `565088fad740…`)
  - `work-p5-c2-l1-35-jg-s26.md` (16,710 B, `7bed5595bf28…`)
  - `work-p5-c2-l1-35-jl-s26.md` (21,764 B, `8af69aac4663…`)
  - `work-p5-c2-l1-35-jo-s26.md` (3,346 B, `e93b8cbe038b…`)
  - `work-p5-c2-l1-35-jv-s26.md` (9,201 B, `9c26dc015623…`)
  - `work-p5-c2-l1-35-jz-s26.md` (4,211 B, `3a29dbcf241c…`)
  - `work-p5-c2-l1-35-kb-s26.md` (3,346 B, `d5383d6f5e8b…`)
  - `work-p5-c2-l1-35-ku-s26.md` (22,079 B, `9915be8c9b00…`)
  - `work-p5-c2-l1-35-lj-s26.md` (3,346 B, `0d178a9d4f0d…`)
  - `work-p5-c2-l1-35-lm-s26.md` (4,211 B, `ac89a1d196bb…`)
  - `work-p5-c2-l1-35-lq-s26.md` (4,211 B, `2e1e2bcbc2a0…`)
  - `work-p5-c2-l1-35-lu-s26.md` (22,331 B, `52255ce8497c…`)
  - `work-p5-c2-l1-35-mb-s26.md` (18,807 B, `afdd4fff0d9a…`)
  - `work-p5-c2-l1-35-me-s26.md` (22,394 B, `8b13ac3b5409…`)
  - `work-p5-c2-l1-35-mf-s26.md` (18,937 B, `158c39ffc51f…`)
  - `work-p5-c2-l1-35-mm-s26.md` (18,997 B, `d2cd51d863bf…`)
  - `work-p5-c2-l1-35-mq-s26.md` (9,403 B, `05089cf8767b…`)
  - `work-p5-c2-l1-35-mt-s26.md` (19,122 B, `16df6712c342…`)
  - `work-p5-c2-l1-35-mx-s26.md` (19,188 B, `4e641c08b1d8…`)
  - `work-p5-c2-l1-35-nf-s26.md` (22,520 B, `3b570a4db1dc…`)
  - `work-p5-c2-l1-35-nm-s26.md` (22,583 B, `f7ce13585980…`)
  - `work-p5-c2-l1-35-nn-s26.md` (19,374 B, `8bdce44bea79…`)
  - `work-p5-c2-l1-35-os-s26.md` (4,211 B, `132a73d30916…`)
  - `work-p5-c2-l1-35-ow-s26.md` (4,546 B, `d978ec732840…`)
  - `work-p5-c2-l1-35-pd-s26.md` (9,185 B, `91f0f3af4eaf…`)
  - `work-p5-c2-l1-35-pf-s26.md` (19,640 B, `46f42ea4e14a…`)
  - `work-p5-c2-l1-35-pg-s26.md` (19,702 B, `71cc2aa3c208…`)
  - `work-p5-c2-l1-35-pk-s26.md` (3,346 B, `77d1fef398ee…`)
  - `work-p5-c2-l1-35-pn-s26.md` (3,346 B, `7de8f8e037a6…`)
  - `work-p5-c2-l1-35-pp-s26.md` (3,346 B, `996435e68c17…`)
  - `work-p5-c2-l1-35-ps-s26.md` (3,346 B, `069950e8c088…`)
  - `work-p5-c2-l1-35-py-s26.md` (3,346 B, `b81add4ccafc…`)
  - `work-p5-c2-l1-35-pz-s26.md` (4,573 B, `3cfc600d98b9…`)

## 5. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 logical lines / 7,551 B**,
SHA-256 **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**,
tracked, clean, **NL-terminated**, pure ASCII except the single em-dash (L1), with 0
trailing-space lines file-wide and 4 blank lines file-wide (none in this range).
**L1-L35** (2,941 B, 2,939 chars + 1 em-dash excess byte) is the **opening
`#`-provenance-header third of the criterion-2 final-freeze s24 evidence**: title,
repo / branch / **frozen s24 HEAD `64fae9b…`** / host `a7yr9xquq7` / OS / UTC header
`2026-12-17T07:52:13Z`, the snapshot-identity block (`source-snapshot-final-s24`,
manifest sha256 cross-verified live, `RESULT: PASS`), and the build-provenance block
(the `.so` path / hash / size / mtime, abi, ELF, build ID, five-`NEEDED`-libraries line
— the file's longest at 373 c —, 81 undefined CPython symbols, the exact
`maturin develop --locked` command, cwd, build window 07:47:29Z→07:47:33Z, task label
`P5-C12-TOOLCHAIN-FIX (s24)`, raw-log pointer to the existing
`c12-raw-final-s24-toolchain-fix/` directory, pinned maturin 1.16.0 / rustc 1.85.0 /
cargo 1.85.0 / pyo3 0.29.3, the rustup override, and the first two
`build_inputs_sha256` entries). All 35 lines quoted byte-exact above (fresh from the
live file, re-verified row-by-row, 0 mismatches). **0 drift** vs the live source and
the sixty-two earlier s26 L1-L35 covers; nothing re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or recorded command re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `ls`/`head` of the
snapshot `manifest.sha256`, and an in-memory Python byte-level rescan over the
L1-L35 window) were used.*
