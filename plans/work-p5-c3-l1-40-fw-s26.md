# P5-C3-L1-40-FW-S26 — L1–40 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–40 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Answer:** the window is the whole evidence header of the criterion-3 record: the title, repo,
branch and HEAD, host and OS, the UTC capture stamp, the final-s24 snapshot block (snapshot id,
manifest digest, identity digest, entry counts, self-verification), the native-extension provenance
block (path, digest, size, mtime, ABI, ELF/build id, the five `NEEDED` libraries, the undefined
CPython symbol count, build command, working directory, build window, task, raw log and toolchain),
and the first **seven of the eight** `build_inputs_sha256` entries (`deny.toml` through `lib.rs`).
The quote is a **3,409-byte** block at byte offsets **0–3,408**, made of **3,370 content bytes =
3,368 characters** plus **39** newlines; the two-byte gap is the single U+2014 em dash on L1. L40's
LF sits at byte **3,409** and L41 begins at **3,410**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded pytest run was **not** re-executed; the header is quoted as a record and cross-checked
against the live tree and the shipped snapshot verifier (read-only).
**Capture:** **2026-12-17T22:13Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c3-native-python-byte-parity-final-s24.txt`
(5,516 B / 73 lines, born `07:52:14Z`). It must not be confused with the two older records:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c3-native-python-byte-parity-final-s24.txt`** | **5,516 B / 73** | **the target**: the refreshed RUN 1 record |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B / 30 | an earlier s24 run of the same test |
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B / 71 | the original criterion-3 record |

The live file is absent from **both** snapshot manifests (stable-s24 captured `04:34:00Z`, final-s24
`07:51:12Z`, both before its `07:52:14Z` birth), so no tree copy exists. The snapshot block it quotes
on L8–L14 therefore describes the **earlier** final-s24 capture, not this file. No file was created,
moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** (`wc -c` = `stat` size) |
| Lines | **73** (`wc -l` = 73; 73 LF; L73 terminated; 0 CR) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `c26f0384ac698f46b40b2020ae26d190a78fc58f`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Charset | **one non-ASCII character in the window**: U+2014 em dash at L1 character index 14 (byte offset 14, 3 bytes instead of 1); everything else ASCII |
| Blanks | **none** in L1–L40 |
| Leading spaces | **none** — all 40 window lines start at column 0 (the nested provenance lines begin with `#`, then spaces) |
| Trailing spaces / tabs / CR | none / none / none |
| Longest window line | **373 B (L23)**, the `dt_needed` line listing five shared libraries |
| Layout | L1 title; L2–L7 repo/branch/HEAD/host/OS/UTC; L8–L14 snapshot block; L15–L32 build provenance; L33–L40 `build_inputs_sha256` header plus seven of eight entries |

Arithmetic that closes: **3,370 content bytes = 3,368 characters + 2 em-dash bytes**, and
**3,370 + 39 = 3,409 B** for the block; L40 ends at byte 3,408 and its LF at 3,409.

## 2. L1–40, verbatim (byte-exact block)

Line numbers are 1 through 40; the block is the file's own bytes with no prefixes and no re-wrapping.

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

- **L1** `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` — 96 B, the window's only non-ASCII line.
- **L2–L4** `# Repo: /home/node/work/memdio`, `# Branch: phase5-parity`, `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`.
- **L5** `# Host:` the full `uname -a` string (118 B), which keeps the kernel's **double space** in `Fri Sep  4`.
- **L6** `# OS: Debian GNU/Linux 12 (bookworm)`; **L7** `# UTC evidence header captured: 2026-12-17T07:52:14Z`.
- **L8** `# Frozen snapshot: phase5-results/source-snapshot-final-s24`; **L9** `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`.
- **L10** `manifest.json sha256: b3944c7e…`; **L11** `manifest.sha256 matches: True`; **L12** `identity_digest: faa149c6…`.
- **L13** `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`; **L14** `snapshot self-verification: RESULT: PASS`.
- **L15** `# Native extension / build provenance:`.
- **L16** the `.so` path under `.venv/lib/python3.11/site-packages/memdio_rs_native/` (110 B); **L17** its sha256 `d70bd1e9…`; **L18** `size: 9188200`; **L19** `mtime_utc: 2026-12-17T07:47:33Z`.
- **L20** the ABI line (193 B): tag `cpython-311-x86_64-linux-gnu`, `EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so`, Python 3.11.2, cdylib note.
- **L21** the `elf_file` line (175 B) with `BuildID[sha1]=142fc95a…` and `with debug_info, not stripped`; **L22** `elf_build_id` with the same id.
- **L23** the `dt_needed` line (373 B): `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`.
- **L24** `undefined_cpython_symbols: 81`.
- **L25** `exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked`; **L26** `working_directory: memdio-rs (repo root /home/node/work/memdio)`.
- **L27** `build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z`; **L28** `build_task: P5-C12-TOOLCHAIN-FIX (s24)`; **L29** `raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`.
- **L30** the toolchain line (181 B): maturin 1.16.0, rustc 1.85.0, cargo 1.85.0, target, pyo3 0.29.3, pin 1.85.0; **L31** the rustup override line (131 B, containing single quotes around the toolchain path); **L32** `source_matches_build_inputs: True`.
- **L33** `build_inputs_sha256:`; **L34–L40** seven of the eight entries: `deny.toml`, `memdio-rs/Cargo.lock`, `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`. The eighth (`src/multichannel.rs`) is L41, outside the window.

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
**3,370 content bytes = 3,368 characters** plus **39** newlines. L40 ends at byte 3,408; its LF sits
at **3,409**, and L41 begins at **3,410**. Only L1 has different char and byte counts (94 chars,
96 bytes, because of the em dash); every other line is pure ASCII. No line is indented, no line is
blank, and no line has trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 criterion-3 title | ✅ matches criterion 3 at `plans/phase5-exit-criteria.md:7` ("Python/native byte parity and authority/ECC guards pass") |
| L2–L4 repo / branch / HEAD | ✅ repo is `/home/node/work/memdio`, branch `phase5-parity`; `64fae9be…` is an ancestor of the current HEAD and is exactly the `base_commit_HEAD` recorded by the final-s24 manifest |
| L5 host | ✅ live `uname -a` is byte-for-byte the same string, including the double space in `Fri Sep  4 09:10:14 UTC 2026` and the kernel/build stamp |
| L6 OS | ✅ `/etc/os-release` `PRETTY_NAME` is `Debian GNU/Linux 12 (bookworm)` |
| L7 UTC stamp | ✅ the file was born `07:52:14.895Z`, matching the recorded `07:52:14Z` |
| L8–L9 snapshot | ✅ `phase5-results/source-snapshot-final-s24` exists and its manifest `snapshot_id` is `p5-final-s24-20261217T075112Z-faa149c6` |
| L10–L11 manifest digest | ✅ live `sha256sum` of that `manifest.json` is `b3944c7e…`, `sha256sum -c manifest.sha256` reports `OK`, and the shipped verifier prints `OK manifest.json sha256 b3944c7e…` |
| L12 identity digest | ✅ the manifest's `identity_digest` is `faa149c6…`, and the verifier recomputes `OK identity_digest faa149c6…` |
| L13 entry counts | ✅ manifest `contents` has `entry_count 1542`, `tracked_count 527`, `untracked_count 1014`, `venv_binary_count 1`, `total_bytes 30602759` — every number matches |
| L14 self-verification | ✅ the shipped read-only verifier ends `OK snapshot p5-final-s24-…: 1542/1542 files, 30602759 bytes` and `RESULT: PASS` |
| L16–L19 `.so` identity | ✅ the `.so` exists at the recorded path with sha256 `d70bd1e9…`, size **9188200**, mtime `2026-12-17T07:47:33Z` |
| L20 ABI | ✅ the extension is a `cpython-311-x86_64-linux-gnu` cdylib with that `EXT_SUFFIX`; live interpreter is Python 3.11.2 (manifest `abi.tag`/`ext_suffix` agree) |
| L21–L22 ELF / build id | ✅ live `file` output is the recorded string character for character, and `readelf -n` prints `Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| L23 `dt_needed` | ✅ `readelf -d` lists exactly those five `NEEDED` libraries in that order |
| L24 undefined count | ✅ reproducible: `nm -D --undefined-only` has 145 entries, of which **81** mention `Py` (79 names starting `Py` plus `_Py_Dealloc` and `_Py_NoneStruct`) |
| L25–L29 build provenance | ✅ the exact build command, working directory, build window and rebuild task are the manifest's `build_provenance` values; `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists (559 B, mtime 07:47) |
| L30–L31 toolchain | ✅ inside `memdio-rs/` live rustc/cargo are **1.85.0**, maturin **1.16.0**, and `rustup show active-toolchain` prints the same override line naming `memdio-rs/rust-toolchain.toml`; the manifest records pyo3 **0.29.3** and pin **1.85.0** |
| L32 source match | ✅ manifest `source_matches_build_inputs` is `True`; the live files still hash to the recorded values (next row) |
| L33–L40 build inputs | ✅ all seven listed files hash exactly as recorded: `deny.toml` `65fe7562…`, `Cargo.lock` `d424815f…`, `Cargo.toml` `326053e5…`, `build.rs` `deab561b…`, `rust-toolchain.toml` `c5d4a3a3…`, `src/dsp.rs` `114e732a…`, `src/lib.rs` `d6708630…`; the eighth, `src/multichannel.rs` `bfa3b2f1…`, is L41 |
| INDEX row 3 | ⚠️ `phase5-results/INDEX.md:13` names the older `c3-native-python-byte-parity.txt` (4,562 B / 71 L) and a CI log, not this `-final-s24` refresh; PRESENT still holds |

## 6. Byte-exactness traps

- **The em dash on L1 is the only non-ASCII character.** U+2014 is 3 bytes in UTF-8, so L1 is 96 B
  but 94 characters; normalising it to `-` or `--` changes both totals (3,409 B and 3,368 chars).
- **L5 keeps the kernel's double space** in `Fri Sep  4`; collapsing it to one space would remove a
  byte (contrast the c7 record, whose `Host:` line was whitespace-normalised).
- **L23 is a single 373-B line** listing five `NEEDED` entries; re-wrapping or reordering it breaks
  the line count and byte count.
- **L20 (193 B), L30 (181 B), L21 (175 B) and L31 (131 B)** are long single lines that must not be
  reflowed.
- **The nesting is not indentation.** Every window line starts with `#` at column 0; the hierarchy is
  carried by spaces *after* the `#` (`#   ` for fields, `#     ` for the hash entries). Adding leading
  spaces or stripping the post-hash spaces is byte-visible.
- **L31 contains single quotes** around the toolchain path; they are payload, not markup.
- **L33 ends with a colon** and the hash list continues through L34–L40 into L41; the window stops
  after seven of the eight entries.
- **No blank lines, no trailing whitespace, no tabs, no CR** anywhere in L1–L40.
- **The final LF of L40 sits at byte 3,409**, just outside the fenced block; the file itself has 73
  LF and ends with one.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c3*.md` against joined L1–L40 finds **11 block
reproductions** — **10 exact** and **1 display-prefixed** (`N|` labels that strip back to the same
3,409 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l1-40-cp-s26.md` | L1–40 block | ✅ 3,409 B, byte-identical |
| `work-p5-c3-l1-40-cu-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-cv-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-cw-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-dh-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-di-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-dm-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-dp-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-dt-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-fh-s26.md` | L1–40 block | ✅ 3,409 B |
| `work-p5-c3-l1-40-dk-s26.md` | L1–40 block | ⚠️ display-prefixed `N|`: 3,520 B = 3,409 + 111 label overhead; strips to 3,409 B |
| `plans/phase5-exit-criteria.md:7` | criterion 3 | ✅ same test file and `MEMDIO_PARITY_REQUIRE=1` gate, `exits 0` |
| `phase5-results/INDEX.md:13` (row 3) | `c3-native-python-byte-parity.txt` + a CI log | ⚠️ names the older record, not this `-final-s24` refresh; PRESENT still holds |
| Sibling records | `c3-native-python-byte-parity-s24.txt` (2,919 B / 30 L) and `c3-native-python-byte-parity.txt` (4,562 B / 71 L) | ✅ distinct documents, distinct sizes and digests |
| Snapshot manifests | no entry for this path; the quoted snapshot block describes the final-s24 capture | ✅ born `07:52:14Z`, 62 s after the `07:51:12Z` capture |
| Companion windows | `work-p5-c3-l41-73-*` reproduce the file's tail (L41–73, 2,105 B) | ✅ different window of the same file |

No checked record gives a different text, size or digest for L1–L40. The only deltas are the one
presentation prefix and the older INDEX naming.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `grep -n`, `sed -n`,
  `cat -A`, `uname -a`, `.venv/bin/python -VV`, `.venv/bin/python -m pytest --version`, `rustc
  --version`, `cargo --version`, `rustup show active-toolchain`, `.venv/bin/maturin --version`,
  `file`, `readelf -n`, `readelf -d`, `nm -D --undefined-only`, `sha256sum -c manifest.sha256`,
  `.venv/bin/python phase5-results/source-snapshot-final-s24/verify_snapshot.py` (the shipped
  content-addressed verifier, snapshot copies only, no `--repo`), `git status --porcelain`, `git
  rev-parse`, `git log`, plus a `.venv/bin/python` pass that split the file on `\n` (74 pieces),
  computed per-line chars/bytes/offsets/leading/trailing spaces for L1–L40, the blank/CR/tab/
  non-ASCII censuses, the sums (3,370 + 39 = 3,409; 3,368 character count; 3,370 − 3,368 = 2), and
  extraction/re-comparison of every fenced block in `plans/*c3*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  40 lines (3,409 bytes); it was not retyped.
- No pytest run, build, benchmark or gate was executed; the verifier only re-hashed the preserved
  snapshot copies.

Only `plans/work-p5-c3-l1-40-fw-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l1-40-fw-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T22:13Z; sizes, hashes, offsets and Git states are capture-time.*
