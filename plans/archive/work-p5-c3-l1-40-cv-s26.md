# P5-C3-L1-40-CV-S26 — L1–40 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–40 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Answer:** the window is **40 lines**, **3,409 bytes** at byte offsets **0–3,408** — the file's **head**: the
criteria header (repo, branch, HEAD, host, OS, capture time), the frozen-snapshot identity block, the native
extension / build provenance block through `source_matches_build_inputs: True`, and the opening of the
`build_inputs_sha256` list (the label plus **7 of its 8 pins**, stopping at `src/lib.rs`). The eighth pin
(`src/multichannel.rs`) is **L41, outside the window**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call. The
recorded C3 run was **not** re-executed and the native extension was not rebuilt.
**Capture:** **2026-12-17T20:21Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The target resolves to exactly one live path:
**`phase5-results/c3-native-python-byte-parity-final-s24.txt`**. Two shorter-named siblings are **different
documents**, so the name may not be shortened:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c3-native-python-byte-parity-final-s24.txt`** | **5,516 B** | **73** | **`7dbc44e7dc1d…ce75`** | **this file**: the 07:52:14Z final-freeze record (the target) |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B | 30 | `30b2458797a0…` | an earlier s24 record; **this is the one copied into the final snapshot tree** |
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B | 71 | `e4b223e60651…` | the pre-freeze record — and the name `phase5-results/INDEX.md` row 3 actually cites |

Snapshot binding is **absent by construction, and expected**: the target was **born
`2026-12-17T07:52:14.895Z`**, i.e. **62.9 s after** the final snapshot capture closed (`07:51:12Z`), so it is
listed in **neither** manifest (`source-snapshot-s24`, 691 entries, `04:34:00Z`; `source-snapshot-final-s24`,
1,542 entries, `07:51:12Z`) and has **no `tree/` copy**. The final tree instead carries the **earlier**
`c3-native-python-byte-parity-s24.txt`. The file's own header (`L8–L14`) describes that same snapshot, which
predates it: the evidence quotes the identity it was written against, not a snapshot that contains it. No file
was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (`wc -l` = 73; 73 LF; **L73 is terminated**, final byte `0x0a`) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `c26f0384ac698f46b40b2020ae26d190a78fc58f`; only commit `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Charset | **1** non-ASCII code point in the whole file: one em dash (U+2014 `—`) on **L1**; the window is otherwise pure ASCII |
| Blanks / tabs / CR / trailing spaces | **no blank line in L1–L40** (the file's only blanks are L65 and L69, both outside); 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest line | in the window **373 B (L23)**; in the whole file **429 B (L64**, the pytest-asyncio advice line, outside) |
| Leading spaces | **none in the window** — all 40 lines begin with `#`; the deep indents are after the `#` |
| Structure | header L1–L32, build-input label L33, pins L34–L41, versions/commands L42–L53, RUN 1 output L54–L73 |

Arithmetic that must close: **5,443 content bytes = 5,441 characters + 2** (the L1 em dash is 3 B for 1 char)
and **5,443 + 73 newlines = 5,516 B** total.

## 2. L1–40, verbatim (byte-exact block)

Line numbers are **1 through 40**. The block is the file's own bytes, with no line-number prefixes and no
re-wrapping; it starts at byte 0 and does **not** include the LF that follows L40.

```text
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

## 3. Line map

- **L1** the title: `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` (94 chars / 96 B, em dash).
- **L2–L4** repo, branch and the **HEAD** the record was produced from: `64fae9be3e4e…` (`64fae9b`).
- **L5** the full `uname -a` line, whose hostname field is the string `a7yr9xquq7` (118 B); **L6** the true distro, `Debian GNU/Linux 12 (bookworm)`.
- **L7** `UTC evidence header captured: 2026-12-17T07:52:14Z`.
- **L8–L14** the frozen-snapshot identity block: path, `snapshot_id`, `manifest.json` SHA-256, “`manifest.sha256` matches: True”, `identity_digest`, entry/byte counts, and `snapshot self-verification: RESULT: PASS`.
- **L15–L24** the native extension / build provenance block: `.so` path, SHA-256, size, mtime, ABI sentence, `elf_file` description, build ID, `dt_needed` (five libraries, **373 B**), and `undefined_cpython_symbols: 81`.
- **L25–L32** the build block: exact maturin command, working directory, build window, task name, raw-log path, toolchain line, `rustup_active_toolchain`, `source_matches_build_inputs: True`.
- **L33** the `build_inputs_sha256:` label; **L34–L40** seven pins — `deny.toml`, `memdio-rs/Cargo.lock`, `memdio-rs/Cargo.toml`, `memdio-rs/build.rs`, `memdio-rs/rust-toolchain.toml`, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`. The **eighth** pin, `memdio-rs/src/multichannel.rs`, is **L41** and therefore outside this window.

Counts: **40 lines**, **0 blank**, **40 lines beginning with `#`**, **0 leading-space lines**; **32 header
lines** (L1–L32), **1 label** (L33), **7 build-input pins** (L34–L40).

## 4. Per-line measurements (L1–L40)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 94 | 96 | 0–95 | 0 | 0 |
| L2 | 30 | 30 | 97–126 | 0 | 0 |
| L3 | 23 | 23 | 128–150 | 0 | 0 |
| L4 | 58 | 58 | 152–209 | 0 | 0 |
| L5 | 118 | 118 | 211–328 | 0 | 0 |
| L6 | 36 | 36 | 330–365 | 0 | 0 |
| L7 | 52 | 52 | 367–418 | 0 | 0 |
| L8 | 59 | 59 | 420–478 | 0 | 0 |
| L9 | 55 | 55 | 480–534 | 0 | 0 |
| L10 | 90 | 90 | 536–625 | 0 | 0 |
| L11 | 33 | 33 | 627–659 | 0 | 0 |
| L12 | 85 | 85 | 661–745 | 0 | 0 |
| L13 | 83 | 83 | 747–829 | 0 | 0 |
| L14 | 44 | 44 | 831–874 | 0 | 0 |
| L15 | 38 | 38 | 876–913 | 0 | 0 |
| L16 | 110 | 110 | 915–1,024 | 0 | 0 |
| L17 | 76 | 76 | 1,026–1,101 | 0 | 0 |
| L18 | 17 | 17 | 1,103–1,119 | 0 | 0 |
| L19 | 35 | 35 | 1,121–1,155 | 0 | 0 |
| L20 | 193 | 193 | 1,157–1,349 | 0 | 0 |
| L21 | 175 | 175 | 1,351–1,525 | 0 | 0 |
| L22 | 68 | 68 | 1,527–1,594 | 0 | 0 |
| L23 | 373 | 373 | 1,596–1,968 | 0 | 0 |
| L24 | 33 | 33 | 1,970–2,002 | 0 | 0 |
| L25 | 119 | 119 | 2,004–2,122 | 0 | 0 |
| L26 | 67 | 67 | 2,124–2,190 | 0 | 0 |
| L27 | 66 | 66 | 2,192–2,257 | 0 | 0 |
| L28 | 42 | 42 | 2,259–2,300 | 0 | 0 |
| L29 | 83 | 83 | 2,302–2,384 | 0 | 0 |
| L30 | 181 | 181 | 2,386–2,566 | 0 | 0 |
| L31 | 131 | 131 | 2,568–2,698 | 0 | 0 |
| L32 | 37 | 37 | 2,700–2,736 | 0 | 0 |
| L33 | 24 | 24 | 2,738–2,761 | 0 | 0 |
| L34 | 81 | 81 | 2,763–2,843 | 0 | 0 |
| L35 | 92 | 92 | 2,845–2,936 | 0 | 0 |
| L36 | 92 | 92 | 2,938–3,029 | 0 | 0 |
| L37 | 90 | 90 | 3,031–3,120 | 0 | 0 |
| L38 | 101 | 101 | 3,122–3,222 | 0 | 0 |
| L39 | 92 | 92 | 3,224–3,315 | 0 | 0 |
| L40 | 92 | 92 | 3,317–3,408 | 0 | 0 |

Span **bytes 0–3,408 = 3,409 bytes**; the fenced block is the same **3,409 bytes**, made of
**3,370 content bytes = 3,368 characters** plus **39** newlines. The 2-byte gap between content bytes and
characters is the single em dash on L1 (3 B for 1 char). L40 ends at 3,408, its LF at 3,409, and L41 begins at
**3,410** (`#     memdio-rs/src/multichannel.rs: bfa3b2f1…`) — one byte past this block. Indentation is
**0 leading and 0 trailing spaces on all 40 lines**; no tabs, no CR, no trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| `HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` (L4) | ✅ the commit object exists and is an ancestor of the current HEAD `e1b9066` |
| `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP … x86_64 GNU/Linux` (L5) | ✅ `uname -a` reproduces the line **character-for-character** (including the double space in `Sep  4`) |
| `OS: Debian GNU/Linux 12 (bookworm)` (L6) | ✅ `/etc/os-release` has `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; `Ubuntu` in L5 is only the kernel build string |
| `UTC evidence header captured: 2026-12-17T07:52:14Z` (L7) | ✅ consistent with the file's birth `07:52:14.895Z`; it is **62.9 s after** the cited snapshot's `07:51:12Z` capture |
| `snapshot_id`, `identity_digest`, `entries`, `total_bytes` (L9, L12, L13) | ✅ `manifest.json` reports `p5-final-s24-20261217T075112Z-faa149c6`, `faa149c6a9bf…2e88`, `1542 (527 tracked, 1014 untracked, 1 native .so)`, `total_bytes=30602759` — all equal |
| `manifest.json sha256: b3944c7e…5808` (L10) and `manifest.sha256 matches: True` (L11) | ✅ the computed SHA-256 of `manifest.json` is exactly `b3944c7e104e…5808`, and `sha256sum -c manifest.sha256` prints `manifest.json: OK` |
| `snapshot self-verification: RESULT: PASS` (L14) | 📄 record-level: `verify_snapshot.py:194` prints `RESULT: PASS` on zero errors and its header expects exactly that string with the same identity digest; **not re-run** here |
| `.so` path, SHA-256, size, mtime (L16–L19) | ✅ the file exists at that exact path, hashes to `d70bd1e9227e…d6a5`, is **9,188,200 B**, and has mtime `2026-12-17T07:47:33.473Z` |
| ABI sentence (L20) | ✅ `sysconfig.get_config_var("EXT_SUFFIX")` is `.cpython-311-x86_64-linux-gnu.so`, the interpreter is Python 3.11.2, and `memdio-rs/Cargo.toml` declares `crate-type = ["cdylib", "rlib"]` |
| `elf_file:` and build ID (L21–L22) | ✅ `file -b` prints exactly the described ELF line (same BuildID, `with debug_info, not stripped`), and `readelf -n` reports build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| `dt_needed:` five libraries (L23) | ✅ `readelf -d` lists `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2` in the same order |
| `undefined_cpython_symbols: 81` (L24) | ✅ counting undefined dynamic symbols matching `^_?Py` gives **81** (79 `Py*` plus `_Py_Dealloc` and `_Py_NoneStruct`); a narrower `grep ' Py'` gives only 79 |
| Build command and working dir (L25–L26) | ✅ the raw build log at the cited path exists (559 B) and records CPython 3.11, pyo3 bindings, `Compiling memdio-rs`, and an editable install of `memdio-rs-0.1.0`; the build was **not** repeated |
| `build_window_utc` (L27) and `build_task` (L28) | 🔒 record-only telemetry: the `.so` mtime `07:47:33.473Z` falls in the stated `07:47:29Z .. 07:47:33Z` window, and the log shows `Finished … in 2.06s` |
| Toolchain line (L30) | ✅ `rustc 1.85.0 (4d91de4e4 2025-02-17)` and `cargo 1.85.0 (d73d2caf9 2024-12-31)` via the pinned 1.85.0 toolchain; `.venv/bin/maturin` is `maturin 1.16.0`; `Cargo.lock` pins `pyo3 0.29.3`; `rust-toolchain.toml` says `channel = "1.85.0"` |
| `rustup_active_toolchain` (L31) | ✅ `rustup show active-toolchain` inside `memdio-rs/` prints the identical value (`1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`) |
| `source_matches_build_inputs: True` (L32) | 🔒 record claim: the eight pins it refers to are L34–L41 (the eighth outside the window); each hash visible here matches live bytes |
| The seven build-input pins (L34–L40) | ✅ every SHA-256 equals the live file: `deny.toml` `65fe7562…dff8`, `Cargo.lock` `d424815f…ea95`, `Cargo.toml` `326053e5…c223`, `build.rs` `deab561b…c379`, `rust-toolchain.toml` `c5d4a3a3…b9bd`, `src/dsp.rs` `114e732a…f2a10`, `src/lib.rs` `d6708630…2461` |
| Criterion 3 fit (`plans/phase5-exit-criteria.md:7`) | 📄 record-level: criterion 3 requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` to exit 0, Local-only; this file carries the command at **L51/L56**, the env at **L52/L58**, `exit code: 0` at **L61**, `11 passed in 1.29s` at **L68** and `C3-VERDICT=PASS` at **L73** — all outside this window, in the same file |
| Hostname `a7yr9xquq7` (L5) | 📄 quoted evidence only: it is a string inside the recorded `uname` line; **no command was sent to that host** and the instance was not touched |
| Snapshot binding | ✅ **absent** from both manifests and from every `tree/`, exactly as expected for a file born 62.9 s after the final capture; the tree holds the earlier `c3-native-python-byte-parity-s24.txt` instead |

## 6. Byte-exactness traps

- **Three sibling names, three documents.** `…-final-s24.txt` (5,516 B, the target), `…-s24.txt` (2,919 B) and
  `…byte-parity.txt` (4,562 B) differ only by suffix or by a missing `-final-s24`; quoting the wrong one swaps
  the entire record. `phase5-results/INDEX.md` row 3 cites the **third** name.
- **The window stops mid-list, not at a section end.** L33 opens `build_inputs_sha256:` and L34–L40 carry
  **seven** pins; the eighth (`src/multichannel.rs`) is **L41**. A quote that claims “all build inputs” must
  include L41, and this 3,409-byte span must not be described as the complete list.
- **One em dash, two extra bytes.** L1's `—` is 3 B for 1 char, so the window is **3,370 B against 3,368
  chars** and the whole file **5,443 B against 5,441 chars**; a report showing equal totals is wrong.
- **`undefined_cpython_symbols: 81` is 79 + 2.** The count includes `_Py_Dealloc` and `_Py_NoneStruct`; a
  `grep ' Py'` census returns 79 and would “disprove” the record. The matching pattern is `^_?Py` on the
  undefined dynamic symbol table.
- **L23 is 373 B of `dt_needed`** with five `0x0000000000000001 (NEEDED)` records separated by `; ` and long
  space runs; re-wrapping or collapsing spaces changes the span.
- **L21 is a verbatim `file(1)` line**, including `BuildID[sha1]=…, with debug_info, not stripped`; normalising
  it breaks byte equality.
- **Every window line starts with `#`** and none carries leading indentation: the deep indents are *after* the
  `#` (`#   `, `#     `). Stripping `#` or trimming the interior spaces changes bytes on almost every line.
- **No blank line inside L1–L40.** The file's only blanks are L65 and L69; inserting one in the header block
  shifts every later offset by one.
- **Three 64-hex identity strings (L10, L12, L17) look alike but mean different things** — manifest hash,
  snapshot identity digest and `.so` hash. A single substituted character silently changes identity; §7 shows a
  prior report where exactly that happened.
- **L14 is a record-level PASS about a snapshot that predates the file.** The cited capture is `07:51:12Z`, the
  file was born `07:52:14.895Z`; neither the snapshot nor its tree contains this file. Quoting L14 is faithful;
  reading it as “the snapshot verifies this file” is not.
- **L5 contains the protected hostname.** It is quoted bytes from the evidence; nothing in this task contacted
  that host.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l1-40-cp-s26.md` (71 L), `work-p5-c3-l1-40-cu-s26.md` (71 L) | L1–40 blocks | ✅ both fenced blocks are byte-identical to live L1–L40 (**3,409 B**) |
| `work-p5-c3-l1-40-ct-s26.md` (298 L) | L1–40 as a per-line table, not a fence | ✅ its identity facts agree (73 lines, 5,516 B, SHA `7dbc44e7…ce75`, final byte `0x0a`); no fenced block to compare byte-wise |
| `work-p5-c3-l1-36-cm-s26.md` (67 L), `-co-s26.md` (50 L) | L1–36 blocks | ✅ each 3,030 B, byte-identical to live L1–L36 |
| `work-p5-c3-l1-20-bd-s26.md`, `-bo-s26.md`, `-bu-s26.md`, `-ci-s26.md` | L1–20 blocks | ✅ each 1,350 B, byte-identical to live L1–L20 |
| `work-p5-c3-l1-20-cf-s26.md` (34 L) | L1–20 block | ⚠️ **corrupted**: 1,351 B, with two `도` characters (U+B3C4, 3 B each) replacing `0cd8` and a `d` inside the L12 `identity_digest` (5 bytes lost, 6 gained, net +1 byte), so the quoted digest is wrong |
| `work-p5-c3-l1-20-bk-s26.md`, `-by-s26.md`, `-cd-s26.md` | L1–20 | ⚠️ no fenced block (table/indented presentation), so no byte-exact claim can be checked |
| `work-p5-c3-l1-10-bl-s26.md`, `-bz-s26.md`, `-ce-s26.md` | L1–10 blocks | ✅ each 626 B, byte-identical to live L1–L10 |
| `work-p5-c3-l1-10-bh-s26.md`, `-br-s26.md`, `-bw-s26.md` | L1–10 | ⚠️ no fenced block |
| `work-p5-c3-l21-29-bf-s26.md` (89 L) | L21–29 block | ✅ 1,034 B, byte-identical to the live range (inside this window) |
| `work-p5-c3-l37-73-co-s26.md` (267 L), `-cm-s26.md` | L37–73 blocks | ✅ each 2,484 B, byte-identical to live L37–L73; they also verify `output_bytes=793` = 787 content + 6 (five inter-line LFs plus the trailing LF after L68) and the 81-symbol count |
| `phase5-results/INDEX.md:13` (row 3) | evidence `c3-native-python-byte-parity.txt` + `ci/<run-id>/…` logs, **PRESENT**, “must pair with c8 red leg” | ⚠️ names the 4,562 B pre-freeze sibling, **not** this `-final-s24` file; the criterion linkage (pair with c8) is consistent, the filename is not |
| `plans/phase5-exit-criteria.md:7` | criterion 3 text (byte parity + guards; command exits 0; Local-only) | ✅ the same file records that command (L51/L56), `exit code: 0` (L61), `11 passed` (L68) and `C3-VERDICT=PASS` (L73) — all after the window |
| `source-snapshot-final-s24/README.md` | snapshot ID, identity digest, 1542 entries / 30602759 B, manifest and `.so` hashes, `.so` mtime | ✅ every value it lists equals L9–L13 and L16–L19 |
| Snapshot manifests and tree | target absent | ✅ expected: born `07:52:14.895Z`, 62.9 s after the `07:51:12Z` capture; the tree instead carries `c3-native-python-byte-parity-s24.txt` |

No record gives a different size, digest or span for L1–L40 of this file. The defects found are all in other
records' presentation (`cf` corrupted, `bk`/`by`/`cd`/`bh`/`br`/`bw` table-only), never in the bytes this report
quotes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, `git cat-file -t`,
  `git merge-base --is-ancestor`, `uname -n`, `uname -a`, `grep PRETTY_NAME /etc/os-release`,
  `.venv/bin/python -V`/`-VV`, `.venv/bin/python -m pytest --version`, `.venv/bin/maturin --version`,
  `rustup run 1.85.0 rustc --version`, `rustup run 1.85.0 cargo --version`, `rustup show active-toolchain`
  (inside `memdio-rs/`), `file -b`, `readelf -n`, `readelf -d`, `nm -D --undefined-only`, `sha256sum -c`,
  plus a `.venv/bin/python` pass that split the file (`split(b"\n")` → 74 parts, last empty), computed
  per-line chars/bytes/offsets and leading/trailing spaces, blank/tab/CR/non-ASCII censuses, the block/span
  arithmetic, and extracted/re-compared the fenced blocks of every prior `work-p5-c3-l*` report that overlaps
  L1–L40.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L1–L40
  (40 lines, 3,409 bytes); it was not retyped.
- No test, build, maturin invocation, benchmark or gate was run; the version probes only print local version
  strings, and nothing was executed on the hostname quoted inside the evidence.

Only `plans/work-p5-c3-l1-40-cv-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l1-40-cv-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:21Z; sizes, hashes, offsets and Git states are capture-time.*