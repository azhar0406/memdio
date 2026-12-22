# P5-C3-L21-54-CI-S26 — verbatim L21–L54 of c3-native-python-byte-parity-final-s24.txt

**Task:** Quote lines 21–54 verbatim (byte-exact) of
`phase5-results/c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C3 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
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
| Final byte | `0x0a` (newline — **NL-terminated**; 73 `\n` bytes = 73 physical lines) |
| Non-ASCII in file | **one** em-dash (U+2014) on **L1** (the title line — outside this window) |
| Non-ASCII in L21–L54 | **none** — all 34 lines are pure ASCII |
| Trailing-space lines in L21–L54 | **none** |

The file is **73 lines / 5,516 B**. **L21–L54** is a **34-line window** covering the
**tail of the native-extension/build-provenance block** (L21–L41), the **Versions
block** (L42–L49), the **Commands/Environment block** (L50–L52), the **`#` separator
comment** (L53), and the **opening 76-char `=` border** (L54) that opens the output
section (L55–L73, outside this window). The **only non-ASCII character** in the
entire file is the **em-dash on L1** (outside this window); L21–L54 is **pure ASCII**.

## 2. Lines 21–54 verbatim (byte-exact)

**`phase5-results/c3-native-python-byte-parity-final-s24.txt` L21–L54:**

| Line | Content (byte-exact) |
|---:|---|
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
| **L41** | `#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a` |
| **L42** | `# Versions:` |
| **L43** | `#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])` |
| **L44** | `#   Python executable: /home/node/work/memdio/.venv/bin/python` |
| **L45** | `#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)` |
| **L46** | `#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)` |
| **L47** | `#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` |
| **L48** | `#   maturin: maturin 1.16.0` |
| **L49** | `#   pytest: pytest 9.2.0` |
| **L50** | `# Commands to run:` |
| **L51** | `#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| **L52** | `# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)` |
| **L53** | `#` |
| **L54** | `===============================================================================` |

All 34 lines are **pure ASCII** with **no trailing whitespace**. Every line except
L54 (the border) carries a **`#`-comment prefix** (3-space indent under the
provenance block; 5-space indent under the `build_inputs_sha256:` sub-block).

## 3. Line-level reading

- **L21–L24** — **ELF details** of the native `.so` (continuation of the
  **Native extension / build provenance** block opened at L15):
  - **L21** — **`elf_file`**: the **`file(1)`** output for the `.so`: **ELF 64-bit LSB
    shared object**, **x86-64**, **SYSV**, **dynamically linked**,
    **`BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`**, **with debug_info**,
    **not stripped**. The **build-id** (`142fc95a…`) is the **ELF GSSA** build-id —
    a **different hash scheme** from the **sha256** `d70bd1e9…` (L17) of the same
    file (see §4).
  - **L22** — **`elf_build_id`**: **`Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`**
    — the **same build-id** as L21 (from `readelf --headers`), cross-confirming the
    GSSA build-id.
  - **L23** — **`dt_needed`**: the **`DT_NEEDED`** entries from the ELF dynamic
    section — **5 shared-library dependencies**: `libz.so.1`, `libgcc_s.so.1`,
    `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`. The wide internal padding
    (many spaces between the `(NEEDED)` tag and `Shared library:`) is the **readelf
    output format** (preserved verbatim, including the padding).
  - **L24** — **`undefined_cpython_symbols: 81`**: the `.so` has **81 undefined CPython
    symbols** (expected for a CPython extension module — the CPython API symbols are
    resolved at `dlopen` time, per the L20 note).
- **L25–L31** — **build provenance**:
  - **L25** — **`exact_build_command`**: `cd memdio-rs && VIRTUAL_ENV=/home/node/work/
    memdio/.venv ../.venv/bin/maturin develop --locked` — the **exact maturin command**
    that built the `.so` (from the **`memdio-rs`** directory, with
    **`VIRTUAL_ENV`** set to the project venv, using **`maturin develop --locked`**).
  - **L26** — **`working_directory`**: `memdio-rs (repo root /home/node/work/memdio)`.
  - **L27** — **`build_window_utc`**: `2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z`
    — the **4-second** build window (start .. end). The **`07:47:33Z`** end matches
    the **`mtime_utc`** on L19.
  - **L28** — **`build_task`**: `P5-C12-TOOLCHAIN-FIX (s24)` — the **C12 toolchain-fix**
    task (s24) that produced this build.
  - **L29** — **`raw_build_log`**: `phase5-results/c12-raw-final-s24-toolchain-fix/
    maturin-build.log` — the **raw maturin build log** (the **actual** directory
    `c12-raw-final-s24-toolchain-fix/`, **not** the CHIMERA-cited non-existent
    `c12-raw-final-s24/` — a known standing finding).
  - **L30** — **`toolchain`**: the full toolchain summary — **maturin 1.16.0**,
    **rustc 1.85.0** (`4d91de4e4 2025-02-17`), **cargo 1.85.0** (`d73d2caf9
    2024-12-31`), **target x86_64-unknown-linux-gnu**, **pyo3 0.29.3**, **pin
    1.85.0**. The **1.85.0** pin is the **post-toolchain-fix** toolchain (the
    toolchain bump from 1.79.0 to 1.85.0).
  - **L31** — **`rustup_active_toolchain`**: `1.85.0-x86_64-unknown-linux-gnu
    (overridden by '…/memdio-rs/rust-toolchain.toml')` — the **active** rustup
    toolchain, overridden by the **`rust-toolchain.toml`** file.
- **L32–L41** — **build-input provenance** (the **8 input files** whose SHA-256 are
  pinned, proving the build was reproducible from exactly these inputs):
  - **L32** — **`source_matches_build_inputs: True`** — the **source at capture time**
    **matches** the build inputs (the `.so` was built from exactly these files).
  - **L33** — **`build_inputs_sha256:`** — opens the **8-file** SHA-256 sub-block.
  - **L34** — **`deny.toml`**: `65fe7562…` — the cargo-deny config.
  - **L35** — **`memdio-rs/Cargo.lock`**: `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`
    — the **Cargo.lock** sha (matches the C12 canonical L21 `Cargo.lock sha d424815f…`).
  - **L36** — **`memdio-rs/Cargo.toml`**: `326053e5…`.
  - **L37** — **`memdio-rs/build.rs`**: `deab561b…`.
  - **L38** — **`memdio-rs/rust-toolchain.toml`**: `c5d4a3a3…` — the **toolchain pin**
    file (contains `channel = "1.85.0"`).
  - **L39** — **`memdio-rs/src/dsp.rs`**: `114e732a…`.
  - **L40** — **`memdio-rs/src/lib.rs`**: `d6708630…`.
  - **L41** — **`memdio-rs/src/multichannel.rs`**: `bfa3b2f1…`.
- **L42–L49** — **`Versions:` block** (the runtime/toolchain versions at capture):
  - **L43** — **Python 3.11.2** (build date Oct 7 2026, GCC 12.2.0).
  - **L44** — **Python executable**: `/home/node/work/memdio/.venv/bin/python`.
  - **L45** — **rustc 1.85.0** (`4d91de4e4 2025-02-17`).
  - **L46** — **cargo 1.85.0** (`d73d2caf9 2024-12-31`).
  - **L47** — **rustup active toolchain**: `1.85.0-x86_64-unknown-linux-gnu` (overridden
    by `rust-toolchain.toml`) — **duplicates** L31.
  - **L48** — **maturin 1.16.0**.
  - **L49** — **pytest 9.2.0**.
- **L50–L52** — **Commands/Environment**:
  - **L50** — **`Commands to run:`** (section header).
  - **L51** — the **exact C3 command**: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m
    pytest -q tests/test_native_python_byte_parity.py` — the **native-required
    parity gate** on the byte-parity test module.
  - **L52** — **`Environment:`**: `MEMDIO_PARITY_REQUIRE=1 (native-required gate;
    missing .so fails hard)` — the **required-native** mode (a missing extension →
    **error**, not skip).
- **L53** — a **`#` comment line** (an empty comment — a **blank separator** in the
  `#`-comment convention).
- **L54** — the **opening 76-char `=` border** (76 × `=`) — the **section-open border**
  for the **output section** (L55–L73, outside this window; the pytest output, exit
  code, and skip/failure check).

## 4. Cross-check

- **File identity** (73 L / 5,516 B / `7dbc44e7dc1db1c0`): tracked, clean, NL-
  terminated. **One em-dash** in the entire file (L1, outside this window); L21–L54
  is **pure ASCII**.
- **Two hash schemes for the same `.so`**: L17 = **sha256** `d70bd1e9…`
  (cryptographic), L21/L22 = **ELF build-id (GSSA)** `142fc95a…` (ELF
  `BuildID[sha1]`). **Different schemes, same binary** — both byte-stable. This
  matches the C12 canonical record's build-id `142fc95a…`.
- **The `Cargo.lock` sha** (L35: `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`)
  is **identical** to the C12 canonical record's `Cargo.lock sha d424815f…` (L21 of
  C12) — the **same** lockfile was used for both the C3 build and the C12 verification.
- **The toolchain** (L30, L45, L46, L47, L48): **rustc/cargo 1.85.0**, **maturin
  1.16.0**, **pyo3 0.29.3** — the **post-toolchain-fix** toolchain (the 1.79.0 →
  1.85.0 bump). This is the **`final-freeze`** build (after the toolchain fix), as
  opposed to the C6 pre-toolchain build.
- **The `build_task: P5-C12-TOOLCHAIN-FIX (s24)`** (L28) identifies the **C12
  toolchain-fix task** as the source of this build — consistent with the C3 file
  being the **final-freeze** (post-toolchain) evidence.
- **The `raw_build_log: …/c12-raw-final-s24-toolchain-fix/maturin-build.log`** (L29)
  references the **actual** directory `c12-raw-final-s24-toolchain-fix/` — **not**
  the CHIMERA-cited non-existent `c12-raw-final-s24/` (a standing finding).
- **The `MEMDIO_PARITY_REQUIRE=1`** gate (L51, L52) is the **same** required-native-
  parity gate as in C5 (L1 of C5) and C6 (L4 of C6).
- **The Python 3.11.2 / pytest 9.2.0** (L43, L49) are **identical** to all s24
  evidence (C1–C15).
- **The 76-char `=` border** (L54) **opens** the output section (L55–L73). The C3 file
  uses the **`#`-comment** header convention (L1–L53) followed by a **`=`-border**
  output section (L54–L73) — a **hybrid** convention (the `#`-comment header of
  C3/C4/C8, plus the `=`-border output frame of C1).

## 5. Conclusion

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **73 lines / 5,516 B**,
SHA-256 **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`**,
tracked, clean, **newline-terminated** (73 `\n` bytes = 73 physical lines). **Lines
21–54** (a 34-line window) are quoted byte-exact above: the **tail of the native-
extension/build-provenance block** (L21–L41: ELF file details with build-id
`142fc95a…`, 5 DT_NEEDED shared libraries, 81 undefined CPython symbols, exact build
command, 4-second build window `07:47:29Z–07:47:33Z`, build task
`P5-C12-TOOLCHAIN-FIX (s24)`, raw build log path, toolchain summary, 8 pinned
build-input SHA-256s including `Cargo.lock` `d424815f…`), the **Versions block**
(L42–L49: Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0), the
**Commands/Environment block** (L50–L52: the `MEMDIO_PARITY_REQUIRE=1` native-
required gate on `test_native_python_byte_parity.py`), the **`#` separator** (L53),
and the **opening 76-char `=` border** (L54). All 34 lines are **pure ASCII** with
**no trailing whitespace**. The **Cargo.lock sha** matches the C12 canonical record;
the **toolchain 1.85.0** is the post-toolchain-fix (final-freeze) build. **0 drift**
vs the live measure above; no file was modified; the C3 command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C3 command (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m
pytest -q tests/test_native_python_byte_parity.py`) was not re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`, and a
Python byte-level non-ASCII/trailing-space scan) were used.*