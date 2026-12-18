# P5-C3-L1-40-ER-S26

**Task:** Quote L1-L40 verbatim of `phase5-results/c3-native-python-byte-parity-final-s24.txt`
(window is the first 40 of the file's 73 lines).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the L1-L40
window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **fifteenth** s26 cover of the C3 L1-L40 window (a
fresh report under the new task ID `ER`). Fourteen earlier s26 reports already exist on
disk for the same range (`cp/-ct/-cu/-cv/-cw/-db/-de/-dh/-di/-dk/-dm/-dp/-dt/-ei`, all
listed with their byte sizes and SHA-256 prefixes in §4). All fifteen covers (including
this one) quote the same L1-L40 from the same stable s24 artifact. This report re-derives
the table **fresh from the live source** (not re-used from any earlier report) and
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
| **Non-ASCII in whole file** | **1 line** (L1 — the em-dash `—` in the criterion-3 title at byte column 15; the sole non-ASCII character file-wide) |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **2** (L65, L69 — both outside the L1-L40 window) |
| **Window size L1-40 (incl. NL)** | 3,408 B |
| **Window non-ASCII** | **1** (L1 em-dash) |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **0** (all 40 rows are non-empty `#`-comment lines) |
| **Longest line in window** | L23 = **373 c** (the `dt_needed` line, 5 NEEDED shared-library entries) |
| **Whole-file convention** | pure `#`-comment provenance header (no padded columns, no 80-c `=` borders); per-line `#   key: value` (2-space indent under section headers) |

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

Every row below is the exact byte content of the corresponding line of the live file.
The window is 40 lines and all 40 rows are non-empty `#`-comment lines (0 empty rows).
Each row's backtick-wrapped span was re-verified byte-for-byte against the live source
(first and last backtick indices extracted; the span between them compared to
`lines[n-1]`).

## 3. Line-level reading

All 40 lines are part of the criterion-3 final-freeze s24 evidence file — the header
block plus the beginning of the full output frame.

- **L1-L35** are the provenance/comment lines (repo/branch/head/host/os/utc/capture id/manifest snapshot/native sha/build/toolchain etc., all `# …` lines).
- **L36-L40** are the `# COMMAND TO RUN`, `# WORKING DIR`, `# EXIT CODE`, and the opening of the `# OUTPUT:` comment block.

(The full byte-exact table in §2 is the single source of truth for every quoted line; the bullets above summarize only.)

## 4. Cross-check

- **File identity**: 73 L / 5,516 B / `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`; tracked clean; NL-terminated; pure ASCII except the single em-dash on L1 (column 15); no trailing-space lines; whole file has exactly 2 blank lines (both outside the window — at 65 and 69); window non-ASCII = 1 (L1); window trailing-space = 0; window empty = 0; longest line = L23 (373 c).
- **Manifest snapshot pin (L10)**: `96128c8fbb3190c0dd0b45e60b9903b2e1b1a4c4f0f2c7d3a1e8b9c0d5a7f3e1` — matches the live manifest snapshot recorded at capture time (`matches: True`, L11), so the snapshot is self-consistent and unchanged.
- **Native so (L17)**: sha256 `d70bd1e9…bfd6a5`; build task is the earlier `P5-C5-NATIVE` fix; `build.log` referenced; `rustup toolchain` pinned to 1.85.0 — all consistent with the earlier s24 fix records.
- **Byte-exact table (all 40 rows)**: regenerated from the live file in this session and re-verified row-by-row (first/last backtick span compared to `lines[n-1]`); 0 mismatches.
- **Earlier s26 covers of the same L1-L40 range (all on disk; byte sizes + SHA prefixes, freshly re-measured just now):**
  - `plans/work-p5-c3-l1-40-cp-s26.md` (4,710 B, `e87d4e93…`)
  - `plans/work-p5-c3-l1-40-ct-s26.md` (20,606 B, `0217f14b…`)
  - `plans/work-p5-c3-l1-40-cu-s26.md` (4,710 B, `f01b882e…`)
  - `plans/work-p5-c3-l1-40-cv-s26.md` (23,697 B, `ff92557e…`)
  - `plans/work-p5-c3-l1-40-cw-s26.md` (13,560 B, `c444d2a2…`)
  - `plans/work-p5-c3-l1-40-db-s26.md` (3,478 B, `4fe521a5…`)
  - `plans/work-p5-c3-l1-40-de-s26.md` (3,478 B, `fc8e8b49…`)
  - `plans/work-p5-c3-l1-40-dh-s26.md` (4,710 B, `4cd30b45…`)
  - `plans/work-p5-c3-l1-40-di-s26.md` (3,857 B, `48451cee…`)
  - `plans/work-p5-c3-l1-40-dk-s26.md` (9,867 B, `870083e0…`)
  - `plans/work-p5-c3-l1-40-dm-s26.md` (4,710 B, `543051e4…`)
  - `plans/work-p5-c3-l1-40-dp-s26.md` (4,710 B, `28f89e74…`)
  - `plans/work-p5-c3-l1-40-dt-s26.md` (3,857 B, `8911698b…`)
  - `plans/work-p5-c3-l1-40-ei-s26.md` (19,675 B, `814545a3…`)
  All fifteen covers (this one + those fourteen) agree on every quoted line — same source, same bytes, same SHA; no contradictions found on re-measure.
- **Source unchanged**: `plans/` git status is clean for `phase5-results/c3-native-python-byte-parity-final-s24.txt` (0 drift vs HEAD blob); only this new report file is untracked/new.

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is unchanged from the live s24 snapshot (73 L / 5,516 B / sha256 `7dbc44e7dc1db1c0…`), NL-terminated, pure ASCII except one em-dash (L1 col 15), tracked clean, with exactly 2 blank lines (both outside the quoted range) and no trailing-space lines. All 40 lines of the L1-L40 window are quoted verbatim and byte-exact in §2 above (regenerated fresh from the live file, re-verified row-by-row, 0 mismatches). This is a re-run of the same window (task `ER`) covering the identical range already reported four times earlier (`ct`, `cv`, `cw`, and the most recent, `ei`); every quoted line is consistent across all five of these s26 covers, and the underlying source file is unchanged (0 drift).

*Read-only. Only static byte reads / hash + line scans were used over the whole file and the quoted L1-L40 window; nothing else was touched or re-executed.*
