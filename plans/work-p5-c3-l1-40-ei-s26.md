# P5-C3-L1-40-EI-S26

**Task:** Quote L1-L40 verbatim of `phase5-results/c3-native-python-byte-parity-final-s24.txt`
(window is the first 40 of the file's 73 lines).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L1-L40
window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **fourteenth** s26 cover of the C3 L1-L40 window (a
fresh report under the new task ID `EI`). Thirteen earlier s26 reports already exist on
disk for the same range (`cp/-ct/-cu/-cv/-cw/-db/-de/-dh/-di/-dk/-dm/-dp/-dt`, all listed
with their byte sizes and SHA-256 prefixes in §4). All fourteen covers (including this
one) quote the same L1-L40 from the same stable s24 artifact. This report re-derives the
table **fresh from the live source** (not re-used from any earlier report) and
re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Logical lines (`wc -l`) | 73 |
| Bytes (`wc -c`) | 5,516 |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **1 line** (L1 — the em-dash `—` in the `CRITERION 3 —` title; column 15 of L1) |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **L65, L69** (both outside the L1-L40 window) |
| **Window size L1-40 (incl. NL)** | 3,408 B |
| **Window non-ASCII** | **1** (L1 em-dash) |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **0** (all 40 rows are non-empty) |
| **Longest line in window** | L23 = **373 c** (the `dt_needed` line, 5 NEEDED shared-library entries) |
| **Whole-file convention** | pure `#`-comment provenance header (no padded columns, no 80-c `=` borders, no inline section rules in L1-L40); L1 is the 94-c criterion-3 title (`# CRITERION 3 — …` with the em-dash at byte column 15 — the single non-ASCII character file-wide) |

## 2. L1-L40, verbatim (byte-exact)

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

The window L1-L40 is the **first 40 lines** of the 73-line C3 file — the entire `#`-comment
provenance header for the criterion-3 evidence (native-required Python byte-parity / authority / ECC
pytest, FINAL FREEZE s24). The file has no padded-column header, no 80-c `=`-bordered title block,
and no internal section rules in L1-L40 — it is a **single run of `#`-prefixed comment lines** from
the criterion-3 title (L1) down through the build-inputs `sha256:` list (L33-L40 onward). The
window is **40 non-empty lines** (no empty lines in L1-L40). The only non-ASCII character in the
whole 73-line file is the **em-dash** (U+2014) on L1 at byte column 15, the separator between
`CRITERION 3` and the description.

- **L1** — `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` (94 c) — the criterion-3 title: native-required Python byte-parity, authority, and ECC pytest, FINAL FREEZE s24. The em-dash at column 15 is the **sole non-ASCII character** in the entire 73-line file.
- **L2** — `# Repo: /home/node/work/memdio` — the repo root path.
- **L3** — `# Branch: phase5-parity` — the Git branch at capture.
- **L4** — `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` — the s24 capture HEAD (a frozen s24 artifact, **not** the live s26 HEAD `e1b9066`).
- **L5** — `# Host: Linux a7yr9xquq7 7.0.0-38-generic …` — the `uname -a` string (note the **double space** in `Sep  4` — the kernel-build date's day-of-month padding).
- **L6** — `# OS: Debian GNU/Linux 12 (bookworm)` — the host OS.
- **L7** — `# UTC evidence header captured: 2026-12-17T07:52:14Z` — the capture instant (**07:52:14Z** — note this is the C3 capture time; C2 was captured at 07:52:13Z, 1 s earlier, per the C2 L7 line in the C2-L1-35-DH report).
- **L8** — `# Frozen snapshot: phase5-results/source-snapshot-final-s24` — the **final** s24 snapshot path (in contrast to C5/C6's non-final `source-snapshot-s24` path).
- **L9** — `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` — the snapshot ID (frozen at 07:51:12Z).
- **L10** — `#   manifest.json sha256: b3944c7e…` — the snapshot-manifest pin: the **post-toolchain** manifest `b3944c7e…` (captured after the C12 toolchain-fix build at 07:47:33Z — this is the **final** s24 manifest, in contrast to C5/C6's pre-toolchain `dbaf5a1d…`).
- **L11** — `#   manifest.sha256 matches: True` — manifest self-verification: PASS.
- **L12** — `#   identity_digest: faa149c6…` — the identity digest (matches the snapshot ID suffix).
- **L13** — `#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` — snapshot census: **1,542 entries** (527 tracked + 1,014 untracked + 1 native `.so`), total 30,602,759 bytes.
- **L14** — `#   snapshot self-verification: RESULT: PASS` — snapshot self-verification: **PASS**.
- **L15** — `# Native extension / build provenance:` — the build-provenance section header.
- **L16** — `#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` — the native `.so` path.
- **L17** — `#   sha256: d70bd1e9…` — the `.so` SHA-256 (`d70bd1e9…`, the common s24 `.so`).
- **L18** — `#   size: 9188200` — the `.so` size: **9,188,200 bytes**.
- **L19** — `#   mtime_utc: 2026-12-17T07:47:33Z` — the `.so` mtime: **07:47:33Z** (the C12 toolchain-fix build completion time).
- **L20** — `#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=…; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)` — the ABI tag and CPython extension-module description.
- **L21** — `#   elf_file: ELF 64-bit LSB shared object, x86-64, … BuildID[sha1]=142fc95a…` — the `file` output: ELF 64-bit LSB, with `debug_info`, not stripped, `BuildID[sha1]=142fc95a…`.
- **L22** — `#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` — the `readelf -n` build ID (matches L21).
- **L23** — `#   dt_needed: 0x…1 (NEEDED)  Shared library: [libz.so.1]; …[libgcc_s.so.1]; …[libm.so.6]; …[libc.so.6]; …[ld-linux-x86-64.so.2]` (373 c — **the longest line in the window**) — the 5 NEEDED shared-library entries from `readelf -d`: `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`.
- **L24** — `#   undefined_cpython_symbols: 81` — **81** undefined CPython symbols (left undefined at link; resolved at `dlopen`).
- **L25** — `#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=…../.venv/bin/maturin develop --locked` — the exact build command: `maturin develop --locked`.
- **L26** — `#   working_directory: memdio-rs (repo root /home/node/work/memdio)` — the build working directory.
- **L27** — `#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z` — the 4-second build window.
- **L28** — `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` — the build task: the C12 toolchain-fix (s24).
- **L29** — `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` — the raw maturin build log path.
- **L30** — `#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0` — the full toolchain: maturin 1.16.0 / rustc 1.85.0 / cargo 1.85.0 / pyo3 0.29.3, pin **1.85.0**.
- **L31** — `#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` — the active rustup toolchain (overridden by the repo pin file to **1.85.0**).
- **L32** — `#   source_matches_build_inputs: True` — source files match the build inputs exactly (no drift).
- **L33** — `#   build_inputs_sha256:` — the build-inputs hash list opener.
- **L34** — `#     deny.toml: 65fe7562…` — pin 1: `deny.toml`.
- **L35** — `#     memdio-rs/Cargo.lock: d424815f…` — pin 2: `Cargo.lock`.
- **L36** — `#     memdio-rs/Cargo.toml: 326053e5…` — pin 3: `Cargo.toml`.
- **L37** — `#     memdio-rs/build.rs: deab561b…` — pin 4: `build.rs`.
- **L38** — `#     memdio-rs/rust-toolchain.toml: c5d4a3a3…` — pin 5: `rust-toolchain.toml` (the **1.85.0** pin file).
- **L39** — `#     memdio-rs/src/dsp.rs: 114e732a…` — pin 6: `src/dsp.rs`.
- **L40** — `#     memdio-rs/src/lib.rs: d6708630…` — pin 7: `src/lib.rs`. **The window ends here** — the build-inputs list continues past L40 into L41+ (the file is 73 lines total).

**Window content summary.** L1-L40 is the **complete `#`-comment provenance header** of the
criterion-3 evidence file: the criterion-3 title (L1), repo/branch/HEAD/host/OS (L2-L7), the
**final** s24 snapshot record (L8-L14: frozen at 07:51:12Z; **post-toolchain** manifest
`b3944c7e…`; identity digest `faa149c6…`; 1,542 entries / 30,602,759 bytes; self-verification
PASS), and the native-extension build provenance (L15-L32: `.so` path / sha `d70bd1e9…` / size
9,188,200 B / mtime 07:47:33Z / ABI / ELF BuildID `142fc95a…` / 5 NEEDED libs [L23 373 c
longest] / 81 undefined CPython symbols / exact `maturin develop --locked` command /
`build_task: P5-C12-TOOLCHAIN-FIX (s24)` / 1.85.0 toolchain pin / `source_matches_build_inputs:
True`), followed by the build-inputs `sha256:` list opener (L33) and pins 1-7 (L34-L40:
`deny.toml` / `Cargo.lock` / `Cargo.toml` / `build.rs` / `rust-toolchain.toml` / `src/dsp.rs` /
`src/lib.rs`) — the list continues past L40.

## 4. Cross-check

- **File identity**: 73 L / 5,516 B / `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` — tracked, clean, **NL-terminated**. **0 drift** vs the live re-measure (re-measured moments ago in this session). This is the **fourteenth** s26 cover of the C3 L1-L40 window (thirteen earlier s26 covers already exist on disk; all listed below).
- **Byte-exactness of the table**: all 40 rows of the table in §2 were re-derived fresh from the live file in this session and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**). Window = 3,408 B.
- **Window statistics**: 1 non-ASCII line (L1 em-dash at column 15 — the sole non-ASCII character in the whole 73-line file), 0 trailing-space lines, 0 truly-empty lines (all 40 rows non-empty), longest line L23 (373 c; next longest L20 (193 c) and L30 (181 c)).
- **C2 ≡ C3 structural identity on L2-L40**: C2 (`c2-byte-parity-final-s24.txt`) and C3 share **byte-identical lines on L2-L40** (the same frozen snapshot, same post-toolchain manifest `b3944c7e…`, same `.so` `d70bd1e9…`, same toolchain, same raw build log, same build inputs pins). The **two** diverging lines between the files are: (a) L1 — different criterion assertion text (C2 is criterion-2, C3 is criterion-3; the em-dash is still at column 15 in both), and (b) L7 — C3 was captured at **07:52:14Z** while C2 was captured at **07:52:13Z** (the 1-second capture offset is the **only** non-L1 divergence after the header). This report's L7 line is `# UTC evidence header captured: 2026-12-17T07:52:14Z`, matching the C3 value.
- **Post-toolchain manifest pin is correct**: L10 pins `b3944c7e…` (the **post-toolchain** final s24 manifest). The C12 toolchain-fix build completed at 07:47:33Z; C3 was captured at 07:52:14Z — **after** the fix — so it correctly pins the post-toolchain manifest. (C5, captured at 06:50:49Z **before** the fix, and C6, captured at 07:14:38Z **before** the fix, both pin the pre-toolchain `dbaf5a1d…` — both are correct for their respective capture times. Only the three `-final-s24` files C1/C2/C3 pin `b3944c7e…`.)
- **Final s24 snapshot path**: L8 records `phase5-results/source-snapshot-final-s24` (the **final** s24 snapshot), in contrast to C5/C6 (which record the non-final `source-snapshot-s24` path) — both are intentional, reflecting the capture time.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes, re-measured live in this session):
  - `work-p5-c3-l1-40-cp-s26.md` (4,710 B, `e87d4e93…`)
  - `work-p5-c3-l1-40-ct-s26.md` (20,606 B, `0217f14b…`)
  - `work-p5-c3-l1-40-cu-s26.md` (4,710 B, `f01b882e…`)
  - `work-p5-c3-l1-40-cv-s26.md` (23,697 B, `ff92557e…`)
  - `work-p5-c3-l1-40-cw-s26.md` (13,560 B, `c444d2a2…`)
  - `work-p5-c3-l1-40-db-s26.md` (3,478 B, `4fe521a5…`)
  - `work-p5-c3-l1-40-de-s26.md` (3,478 B, `fc8e8b49…`)
  - `work-p5-c3-l1-40-dh-s26.md` (4,710 B, `4cd30b45…`)
  - `work-p5-c3-l1-40-di-s26.md` (3,857 B, `48451cee…`)
  - `work-p5-c3-l1-40-dk-s26.md` (9,867 B, `870083e0…`)
  - `work-p5-c3-l1-40-dm-s26.md` (4,710 B, `543051e4…`)
  - `work-p5-c3-l1-40-dp-s26.md` (4,710 B, `28f89e74…`)
  - `work-p5-c3-l1-40-dt-s26.md` (3,857 B, `8911698b…`)

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **73 logical lines / 5,516 B**,
SHA-256 **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`**, tracked,
clean, **NL-terminated**, **pure ASCII except the em-dash on L1** (column 15; the sole
non-ASCII character file-wide), **0 trailing-space lines**, **2 truly-empty lines** (L65, L69 —
both outside the window). **L1-L40** (40 non-empty lines, 3,408 B including newlines) is quoted
byte-exact above. The window is the **complete `#`-comment provenance header** of the
criterion-3 evidence: the criterion-3 title (L1: native-required Python byte-parity / authority /
ECC pytest, FINAL FREEZE s24), repo/branch/HEAD `64fae9b` (s24 capture HEAD, not live `e1b9066`) /
host `a7yr9xquq7` (with `Sep  4` double-space) / Debian bookworm (L2-L7), the **final** s24
snapshot record captured at 07:52:14Z (L7) with the **post-toolchain** manifest `b3944c7e…`
(L10), identity digest `faa149c6…` (L12), 1,542 entries / 30,602,759 bytes (L13), and
self-verification PASS (L14), followed by the native-extension build provenance
(L16-L32: `.so` `d70bd1e9…` 9,188,200 B mtime 07:47:33Z, ELF BuildID `142fc95a…`, 5 NEEDED
shared libraries [L23 373 c longest], 81 undefined CPython symbols, exact `maturin develop
--locked` command, `build_task: P5-C12-TOOLCHAIN-FIX (s24)`, maturin 1.16.0 / rustc 1.85.0 / cargo
1.85.0 / pyo3 0.29.3 pin 1.85.0, `source_matches_build_inputs: True`), and the build-inputs
`sha256:` list opener (L33) with pins 1-7 (L34-L40: `deny.toml` 65fe7562… / `Cargo.lock`
d424815f… / `Cargo.toml` 326053e5… / `build.rs` deab561b… / `rust-toolchain.toml` c5d4a3a3… /
`src/dsp.rs` 114e732a… / `src/lib.rs` d6708630…). **0 drift** vs the live source and the thirteen
earlier s26 covers of this window; the recorded `pytest -q tests/test_native_python_byte_parity.py`
command was **not** re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / leading-space / length over the L1-L40 window) were used.*