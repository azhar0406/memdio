# P5-C2-L1-35-NM-S26 — L1–35 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–35 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** the window is the whole evidence header of the criterion-2 record: the title, repo,
branch and HEAD, host and OS, the UTC capture stamp, the final-s24 snapshot block (snapshot id,
manifest digest, identity digest, entry counts, self-verification), the native-extension provenance
block (path, digest, size, mtime, ABI, ELF/build id, the five `NEEDED` libraries, the undefined
CPython symbol count, build command, working directory, build window, task, raw log and toolchain),
and the first **two of the eight** `build_inputs_sha256` entries (`deny.toml`, `Cargo.lock`). The
quote is a **2,940-byte** block at byte offsets **0–2,939**, made of **2,906 content bytes = 2,904
characters** plus **34** newlines; the two-byte gap is the single U+2014 em dash on L1. L35's LF sits
at byte **2,940** and L36 begins at **2,941**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded `cargo test` run was **not** re-executed; the header is quoted as a record and
cross-checked against the live tree and the shipped snapshot verifier (read-only).
**Capture:** **2026-12-18T01:39Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c2-byte-parity-final-s24.txt`
(7,551 B / 148 lines, born `07:52:13Z`). It must not be confused with the two older criterion-2
records:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c2-byte-parity-final-s24.txt`** | **7,551 B / 148** | **the target**: the refreshed RUN 1 record |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B / 102 | an earlier s24 run (title `P5 Criterion 2 - byte_parity test rerun (session 24)`) |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B / 92 | the original Ubuntu record named by INDEX row 2 |

The live file is absent from **both** snapshot manifests (stable-s24 captured `04:34:00Z`, final-s24
`07:51:12Z`, both before its `07:52:13Z` birth), so no tree copy exists. The snapshot block it quotes
on L8–L14 therefore describes the **earlier** final-s24 capture, not this file. No file was created,
moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** (`wc -c` = `stat` size) |
| Lines | **148** (`wc -l` = 148; 148 LF; L148 terminated; 0 CR) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Charset | **one non-ASCII character in the whole file**: U+2014 em dash at L1 character index 14 (byte offset 14, 3 bytes instead of 1); everything else ASCII |
| Blanks | **none** in L1–L35 |
| Leading spaces | **none** — all 35 window lines start at column 0 (nesting is carried by spaces after `#`) |
| Trailing spaces / tabs / CR | none / none / none |
| Longest window line | **373 B (L23)**, the `dt_needed` line listing five shared libraries; next L20 193 B, L30 181 B, L21 175 B, L31 131 B, L25 119 B |
| Layout | L1 title; L2–L7 repo/branch/HEAD/host/OS/UTC; L8–L14 snapshot block; L15–L32 build provenance; L33–L35 `build_inputs_sha256` header plus two of eight entries (the run transcript continues at L36–L148, outside the window) |

Arithmetic that closes: **2,906 content bytes = 2,904 characters + 2 em-dash bytes**, and
**2,906 + 34 = 2,940 B** for the block; L35 ends at byte 2,939 and its LF at 2,940.

## 2. L1–35, verbatim (byte-exact block)

Line numbers are 1 through 35; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:13Z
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
```

## 3. Line map

- **L1** `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)` — 99 B, the window's only non-ASCII line.
- **L2–L4** `# Repo: /home/node/work/memdio`, `# Branch: phase5-parity`, `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)`.
- **L5** `# Host:` the full `uname -a` string (118 B), which keeps the kernel's **double space** in `Fri Sep  4`.
- **L6** `# OS: Debian GNU/Linux 12 (bookworm)`; **L7** `# UTC evidence header captured: 2026-12-17T07:52:13Z`.
- **L8** `# Frozen snapshot: phase5-results/source-snapshot-final-s24`; **L9** `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`.
- **L10** `manifest.json sha256: b3944c7e…`; **L11** `manifest.sha256 matches: True`; **L12** `identity_digest: faa149c6…`.
- **L13** `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`; **L14** `snapshot self-verification: RESULT: PASS`.
- **L15** `# Native extension / build provenance:`.
- **L16** the `.so` path under `.venv/lib/python3.11/site-packages/memdio_rs_native/` (110 B); **L17** its sha256 `d70bd1e9…`; **L18** `size: 9188200`; **L19** `mtime_utc: 2026-12-17T07:47:33Z`.
- **L20** the ABI line (193 B): tag `cpython-311-x86_64-linux-gnu`, `EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so`, Python 3.11.2, cdylib note, symbols resolved at dlopen.
- **L21** the `elf_file` line (175 B) with `BuildID[sha1]=142fc95a…` and `with debug_info, not stripped`; **L22** `elf_build_id` with the same id.
- **L23** the `dt_needed` line (373 B): `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`.
- **L24** `undefined_cpython_symbols: 81`.
- **L25** `exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked`; **L26** `working_directory: memdio-rs (repo root /home/node/work/memdio)`.
- **L27** `build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z`; **L28** `build_task: P5-C12-TOOLCHAIN-FIX (s24)`; **L29** `raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`.
- **L30** the toolchain line (181 B): maturin 1.16.0, rustc 1.85.0, cargo 1.85.0, target, pyo3 0.29.3, pin 1.85.0; **L31** the rustup override line (131 B, single quotes around the toolchain path); **L32** `source_matches_build_inputs: True`.
- **L33** `build_inputs_sha256:`; **L34** `deny.toml` hash `65fe7562…`; **L35** `memdio-rs/Cargo.lock` hash `d424815f…`. The remaining six entries (`Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs`) are L36–L41, outside the window.

## 4. Per-line measurements (L1–L35)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 97 | 99 | 0–98 | 0 | 0 |
| L2 | 30 | 30 | 100–129 | 0 | 0 |
| L3 | 23 | 23 | 131–153 | 0 | 0 |
| L4 | 58 | 58 | 155–212 | 0 | 0 |
| L5 | 118 | 118 | 214–331 | 0 | 0 |
| L6 | 36 | 36 | 333–368 | 0 | 0 |
| L7 | 52 | 52 | 370–421 | 0 | 0 |
| L8 | 59 | 59 | 423–481 | 0 | 0 |
| L9 | 55 | 55 | 483–537 | 0 | 0 |
| L10 | 90 | 90 | 539–628 | 0 | 0 |
| L11 | 33 | 33 | 630–662 | 0 | 0 |
| L12 | 85 | 85 | 664–748 | 0 | 0 |
| L13 | 83 | 83 | 750–832 | 0 | 0 |
| L14 | 44 | 44 | 834–877 | 0 | 0 |
| L15 | 38 | 38 | 879–916 | 0 | 0 |
| L16 | 110 | 110 | 918–1,027 | 0 | 0 |
| L17 | 76 | 76 | 1,029–1,104 | 0 | 0 |
| L18 | 17 | 17 | 1,106–1,122 | 0 | 0 |
| L19 | 35 | 35 | 1,124–1,158 | 0 | 0 |
| L20 | 193 | 193 | 1,160–1,352 | 0 | 0 |
| L21 | 175 | 175 | 1,354–1,528 | 0 | 0 |
| L22 | 68 | 68 | 1,530–1,597 | 0 | 0 |
| L23 | 373 | 373 | 1,599–1,971 | 0 | 0 |
| L24 | 33 | 33 | 1,973–2,005 | 0 | 0 |
| L25 | 119 | 119 | 2,007–2,125 | 0 | 0 |
| L26 | 67 | 67 | 2,127–2,193 | 0 | 0 |
| L27 | 66 | 66 | 2,195–2,260 | 0 | 0 |
| L28 | 42 | 42 | 2,262–2,303 | 0 | 0 |
| L29 | 83 | 83 | 2,305–2,387 | 0 | 0 |
| L30 | 181 | 181 | 2,389–2,569 | 0 | 0 |
| L31 | 131 | 131 | 2,571–2,701 | 0 | 0 |
| L32 | 37 | 37 | 2,703–2,739 | 0 | 0 |
| L33 | 24 | 24 | 2,741–2,764 | 0 | 0 |
| L34 | 81 | 81 | 2,766–2,846 | 0 | 0 |
| L35 | 92 | 92 | 2,848–2,939 | 0 | 0 |

Span **bytes 0–2,939 = 2,940 bytes**; the fenced block is the same **2,940 bytes**, made of
**2,906 content bytes = 2,904 characters** plus **34** newlines. L35 ends at byte 2,939; its LF sits
at **2,940**, and L36 begins at **2,941**. Only L1 has different char and byte counts (97 chars,
99 bytes, because of the em dash); every other line is pure ASCII. No line is indented, no line is
blank, and no line has trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 criterion-2 title | ✅ matches criterion 2 at `plans/phase5-exit-criteria.md:6` (`(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0; `Local-only`) |
| L2–L4 repo / branch / HEAD | ✅ repo is `/home/node/work/memdio`, branch `phase5-parity`; `64fae9be…` is exactly the `base_commit_HEAD` recorded by the final-s24 manifest |
| L5 host | ✅ live `uname -a` is byte-for-byte the same string, including the double space in `Fri Sep  4 09:10:14 UTC 2026` |
| L6 OS | ✅ `/etc/os-release` `PRETTY_NAME` is `Debian GNU/Linux 12 (bookworm)` |
| L7 UTC stamp | ✅ the file was born `07:52:13.274Z`, matching the recorded `07:52:13Z` |
| L8–L9 snapshot | ✅ `phase5-results/source-snapshot-final-s24` exists and its manifest `snapshot_id` is `p5-final-s24-20261217T075112Z-faa149c6` |
| L10–L11 manifest digest | ✅ live `sha256sum` of that `manifest.json` is `b3944c7e…`, `manifest.sha256` verifies, and the shipped verifier prints `OK manifest.json sha256 b3944c7e…` |
| L12 identity digest | ✅ the manifest's `identity_digest` is `faa149c6…`, and the verifier recomputes `OK identity_digest faa149c6…` |
| L13 entry counts | ✅ manifest `contents` has `entry_count 1542`, `tracked_count 527`, `untracked_count 1014`, `venv_binary_count 1`, `total_bytes 30602759` — every number matches |
| L14 self-verification | ✅ the shipped read-only verifier ends `OK snapshot p5-final-s24-…: 1542/1542 files, 30602759 bytes` and `RESULT: PASS` |
| L16–L19 `.so` identity | ✅ the `.so` exists at the recorded path with sha256 `d70bd1e9…`, size **9188200**, mtime `2026-12-17T07:47:33Z` |
| L20 ABI | ✅ the extension is a `cpython-311-x86_64-linux-gnu` cdylib with that `EXT_SUFFIX`; live interpreter is Python 3.11.2 (the manifest's `native.elf`/ABI fields agree) |
| L21–L22 ELF / build id | ✅ live `file` output is the recorded string character for character, and `readelf -n` prints `Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| L23 `dt_needed` | ✅ `readelf -d` lists exactly those five `NEEDED` libraries in that order |
| L24 undefined count | ✅ reproducible: `nm -D --undefined-only` has 145 entries, of which **81** mention `Py` (79 names starting `Py` plus `_Py_Dealloc` and `_Py_NoneStruct`) |
| L25–L29 build provenance | ✅ the exact build command, working directory, build window and rebuild task are the manifest's `build_provenance` values; `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists (559 B, mtime 07:47) |
| L30–L31 toolchain | ✅ inside `memdio-rs/` live rustc/cargo are **1.85.0**, maturin **1.16.0**, `rustup show active-toolchain` prints the same override line naming `memdio-rs/rust-toolchain.toml`, and the lock pins pyo3 **0.29.3** |
| L32 source match | ✅ manifest `source_matches_build_inputs` is `True`; the live files still hash to the recorded values (next row) |
| L33–L35 build inputs | ✅ both listed files hash exactly as recorded: `deny.toml` `65fe7562…`, `memdio-rs/Cargo.lock` `d424815f…`; the other six entries are outside the window |
| INDEX row 2 | ⚠️ `phase5-results/INDEX.md:12` names `c2-byte_parity-{ubuntu,macos}.txt` plus CI logs, not this `-final-s24` refresh, and still calls the macOS file PENDING; `PRESENT (ubuntu)` still holds because `c2-byte_parity-ubuntu.txt` exists (4,538 B / 92 L) |
| Snapshot coverage | ⚠️ neither manifest lists this path: it was born `07:52:13Z`, 61 s after the `07:51:12Z` final capture — the quoted snapshot block describes the earlier capture, which is expected |

## 6. Byte-exactness traps

- **The em dash on L1 is the only non-ASCII character in the file.** U+2014 is 3 bytes in UTF-8, so
  L1 is 99 B but 97 characters; normalising it to `-` or `--` changes both totals.
- **L5 keeps the kernel's double space** in `Fri Sep  4`; collapsing it to one space removes a byte.
- **L23 is a single 373-B line** listing five `NEEDED` entries with long literal runs of spaces
  between the flag, the number and `Shared library:`; re-wrapping or normalising them breaks the
  byte count.
- **L20 (193 B), L30 (181 B), L21 (175 B), L31 (131 B) and L25 (119 B)** are long single lines that
  must not be reflowed.
- **The nesting is not indentation.** Every window line starts with `#` at column 0; the hierarchy is
  carried by spaces *after* the `#` (`#   ` for fields, `#     ` for the hash entries). Adding
  leading spaces or stripping the post-hash spaces is byte-visible.
- **L31 contains single quotes** around the toolchain path; they are payload, not markup.
- **L33 ends with a colon** and the hash list continues through L34–L35 into L36; the window stops
  after two of the eight entries.
- **No blank lines, no trailing whitespace, no tabs, no CR** anywhere in L1–L35.
- **The final LF of L35 sits at byte 2,940**, just outside the fenced block; the file itself has 148
  LF and ends with one.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c2*.md` against joined L1–L35 finds **39 block
reproductions** — **34 exact** and **5 display-prefixed** (`N|` labels that strip back to the same
2,940 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l1-35-cm-s26.md` | L1–35 block | ✅ 2,940 B, byte-identical |
| `work-p5-c2-l1-35-db-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-dk-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ds-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-dt-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-eg-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ek-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-eq-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-eu-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-fh-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-fq-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-gf-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-gx-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-hg-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ia-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-id-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-if-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-im-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-in-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-iq-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-it-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-jl-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-jo-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-jv-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-jz-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-kb-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ku-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-lj-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-lm-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-lq-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-lu-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-me-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-mq-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-nf-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-cw-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B = 2,940 + 96 label overhead; strips to 2,940 B |
| `work-p5-c2-l1-35-de-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-di-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-dm-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-dp-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `plans/phase5-exit-criteria.md:6` | criterion 2 | ✅ same `cargo test --locked --test byte_parity` proof, exits 0, `Local-only` |
| `phase5-results/INDEX.md:12` (row 2) | `c2-byte_parity-{ubuntu,macos}.txt` + CI logs | ⚠️ names the older records, not this `-final-s24` refresh; PRESENT still holds |
| Sibling records | `c2-byte-parity-s24.txt` (4,249 B / 102 L) and `c2-byte_parity-ubuntu.txt` (4,538 B / 92 L) | ✅ distinct documents with distinct sizes and digests |
| Companion file `c3-native-python-byte-parity-final-s24.txt` | 5,516 B / 73 L, born `07:52:14Z` | ✅ 33 of its 35 window lines are identical (all but L1, its own title, and L7, `07:52:14Z`) |
| Snapshot manifests | no entry for this path; the quoted snapshot block describes the final-s24 capture | ✅ born `07:52:13Z`, 61 s after the `07:51:12Z` capture |

No checked record gives a different text, size or digest for L1–L35. The only deltas are the five
presentation prefixes and the older INDEX naming.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `grep -n`, `sed -n`,
  `cat -n`, `cat -A`, `uname -a`, `.venv/bin/python -VV`, `rustc --version`, `cargo --version`,
  `rustup show active-toolchain`, `.venv/bin/maturin --version`, `file`, `readelf -n`, `readelf -d`,
  `nm -D --undefined-only`, `sha256sum -c manifest.sha256`,
  `.venv/bin/python phase5-results/source-snapshot-final-s24/verify_snapshot.py` (the shipped
  content-addressed verifier, snapshot copies only, no `--repo`), `git status --porcelain`, `git
  ls-files`, `git rev-parse`, `git log`, plus a `.venv/bin/python` pass that split the file on `\n`
  (149 pieces), computed per-line chars/bytes/offsets/leading/trailing spaces for L1–L35, the
  blank/CR/tab/non-ASCII censuses, the sums (2,906 + 34 = 2,940; 2,904 + 2 = 2,906), the
  cross-file comparison with the C3 final-s24 header, and extraction/re-comparison of every fenced
  block in `plans/*c2*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  35 lines (2,940 bytes); it was not retyped.
- No cargo test, build, benchmark or gate was executed; the verifier only re-hashed the preserved
  snapshot copies.

Only `plans/work-p5-c2-l1-35-nm-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-35-nm-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-18T01:39Z; sizes, hashes, offsets and Git states are capture-time.*
