# P5-C2-L1-35-DB-S26 — L1–35 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–35 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** the window is **35 lines**, a **2,940-byte** block at byte offsets **0–2,939**: the header
(criterion 2 title, repo, branch, full HEAD, host, OS, capture stamp, frozen-snapshot path), the **snapshot
identity block** (snapshot_id, manifest sha256, `manifest.sha256 matches: True`, identity_digest, the
**1,542-entry / 30,602,759-byte** census, `RESULT: PASS`), the **native-build provenance** (`.so` path,
sha256, size, mtime, ABI, `file` line, build id, five `NEEDED` libraries, **81** undefined CPython symbols,
exact build command, working directory, build window, build task, raw log, toolchain, rustup override,
`source_matches_build_inputs: True`) and the first **two of the eight** `build_inputs_sha256` pins. It is
**2,906 content bytes = 2,904 characters** plus **34** newlines (one em dash on L1), and it stops at L35;
the final LF at byte 2,940 is outside the block.
**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, review, decision, evidence,
index or fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network
call. The recorded `cargo test` run was **not** re-executed.
**Capture:** **2026-12-17T20:45Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes:
` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The target resolves to exactly one live path: **`phase5-results/c2-byte-parity-final-s24.txt`**. Two siblings
are **different documents** and must not be substituted:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c2-byte-parity-final-s24.txt`** | **7,551 B** | **148** | **`b3edf050087c…d757`** | **this file**: the 07:52:13Z final-freeze record |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | 102 | `4d16dd2fdad8…` | an earlier s24 record; **this is the one copied into the final snapshot tree** |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B | 92 | `f93049874d5d…` | the Ubuntu-host record; in **both** manifests and their trees |

Snapshot binding is **absent by construction**: the target was **born `2026-12-17T07:52:13.274Z`**, i.e.
**61.3 s after** the final snapshot capture closed (`07:51:12Z`), so it appears in **neither** manifest
(`source-snapshot-s24`, 691 entries, `04:34:00Z`; `source-snapshot-final-s24`, 1,542 entries, `07:51:12Z`) and
has **no `tree/` copy**. The file's own L8–L14 snapshot block describes the snapshot it was **written
against**, which predates the file — the evidence quotes an identity, not a snapshot that contains it. No file
was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** |
| Lines | **148** (`wc -l` = 148; 148 LF; **L148 is terminated**, final byte `0x0a`) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`; only commit `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Charset | **1** non-ASCII code point in the whole file: U+2014 `—` on **L1**; L1–L35 are otherwise ASCII |
| Blanks / tabs / CR / trailing spaces | blanks only at **L67, L141, L143, L144** (all outside the window); 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest lines | **373 B (L23)**, 193 B (L20), 181 B (L30), 175 B (L21) — all **inside** this window; the next longest are 131 B, at L31 (in-window) and L47 (outside) |
| Structure | L1 title; L2–L7 header; L8–L14 snapshot identity; L15–L32 native build provenance; L33–L41 the eight build-input pins; L42–L52 versions and commands; L53–L60 run block; L61–L144 captured output with blank separators; L145 rule; L146–L148 summary |

Arithmetic that must close: **7,403 content bytes = 7,401 characters + 2** (the single 3-byte U+2014 on L1),
and **7,403 + 148 newlines = 7,551 B** total. The quoted block is L1–L35 joined by **34** newlines =
**2,940 B** (2,906 content bytes = 2,904 characters + 2 for the em dash).
## 2. L1–35, verbatim (byte-exact block)

Line numbers are **1 through 35**. The block is the file's own bytes, with no line-number prefixes and no
re-wrapping; it starts at byte 0 and does **not** include the LF at byte 2,940.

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

- **L1** the title `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL
  FREEZE s24)` — 97 c / **99 B**, the only non-ASCII line (U+2014 after `CRITERION 2`).
- **L2–L7 header** — repo path, branch `phase5-parity`, the **full 40-hex** HEAD followed by its 7-char short
  form in parentheses, the `uname -a` host line, `Debian GNU/Linux 12 (bookworm)`, and the capture stamp
  `2026-12-17T07:52:13Z` (the file's own birth second).
- **L8–L14 snapshot identity** — frozen-snapshot directory; `snapshot_id:
  p5-final-s24-20261217T075112Z-faa149c6`; `manifest.json sha256: b3944c7e…`; `manifest.sha256 matches: True`;
  `identity_digest: faa149c6…`; the census `entries: 1542 (527 tracked, 1014 untracked, 1 native .so),
  total_bytes=30602759`; and `snapshot self-verification: RESULT: PASS`.
- **L15–L32 native build provenance** — heading; `.so` path; sha256 `d70bd1e9…`; `size: 9188200`;
  `mtime_utc: 2026-12-17T07:47:33Z`; the ABI sentence; the `file` description with
  `BuildID[sha1]=142fc95a…`; `elf_build_id`; the **373-B, five-library** `dt_needed` line; `81` undefined
  CPython symbols; the exact `maturin develop --locked` command; working directory; build window
  `07:47:29Z .. 07:47:33Z`; build task `P5-C12-TOOLCHAIN-FIX`; raw build log; toolchain string; rustup active
  toolchain with the `rust-toolchain.toml` override; `source_matches_build_inputs: True`.
- **L33–L35 build inputs (start)** — the `build_inputs_sha256:` heading and the **first two of eight** pins:
  `deny.toml: 65fe7562…` (81 B) and `memdio-rs/Cargo.lock: d424815f…` (92 B). The list continues at **L36**
  (`Cargo.toml`) and ends at **L41** (`src/multichannel.rs`); the window therefore quotes **2 of 8** pins.

Counts: **35 lines** = 1 title (L1) + 6 header (L2–L7) + 7 snapshot (L8–L14) + 18 provenance (L15–L32) +
1 heading (L33) + 2 pins (L34–L35); **0 blank lines** inside the window (the file's four blanks are L67, L141,
L143, L144); **0 lines with leading or trailing spaces**; no tabs, no CR.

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
**2,906 content bytes = 2,904 characters** plus **34** newlines. L35 ends at byte 2,939 and its LF sits
at **2,940**; L36 starts at **2,941**. Only **L1** differs between bytes and characters (99 B / 97 c); every
other line has equal counts. No line has leading or trailing spaces, and the window contains no blank line.
## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 title / L2 repo / L3 branch | ✅ repo is `/home/node/work/memdio`, branch is `phase5-parity` |
| L4 HEAD `64fae9be…71062e (64fae9b)` | ✅ the full 40-hex object is a `commit`, is an ancestor of HEAD `e1b9066`, and abbreviates to `64fae9b` |
| L5 host line | ✅ byte-identical to live `uname -a` prefixed by `Host: `, **including the double space before `Sep  4`** (`__DATE__` padding) |
| L6 OS | ✅ `/etc/os-release` gives `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| L7 `2026-12-17T07:52:13Z` | ✅ equals the file's birth second `07:52:13.274Z`; the file was written immediately after the stamp |
| L8–L9 snapshot directory and `snapshot_id` | ✅ `manifest.json` `snapshot_id` is exactly `p5-final-s24-20261217T075112Z-faa149c6` |
| L10 manifest sha256 `b3944c7e…` | ✅ `sha256sum phase5-results/source-snapshot-final-s24/manifest.json` equals it byte-for-byte |
| L11 `manifest.sha256 matches: True` | ✅ the sibling `manifest.sha256` file holds that same digest and hashes to `e68b2f82…`, so the check is true |
| L12 `identity_digest: faa149c6…` | ✅ equals the manifest's `identity_digest` field |
| L13 `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759` | ✅ the manifest's `contents` block gives exactly `entry_count 1542`, `tracked_count 527`, `untracked_count 1014`, `venv_binary_count 1`, `total_bytes 30602759`; 527 + 1,014 + 1 = 1,542 |
| L14 `RESULT: PASS` | 📄 this is the **documented expected output** of `verify_snapshot.py` (README line 74), not a stored result file; its three ingredients reproduce (manifest checksum, entry census, identity digest), but the script itself was **not** executed here |
| L16–L18 `.so` path, sha256, size | ✅ the path exists; live sha256 = `d70bd1e9…bfd6a5`; live size = **9,188,200** |
| L19 `mtime_utc: 2026-12-17T07:47:33Z` | ✅ live `.so` mtime is `07:47:33.473Z` (truncated to the second) |
| L20 ABI | ✅ `EXT_SUFFIX` is `.cpython-311-x86_64-linux-gnu.so` and the interpreter is `Python 3.11.2` |
| L21 `file` line including `BuildID[sha1]=142fc95a…` and `with debug_info, not stripped` | ✅ live `file` output matches the quoted text |
| L22 `elf_build_id` | ✅ `readelf -n` reports `Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| L23 five `NEEDED` libraries, 373 B, 4 semicolons | ✅ `readelf -d` lists exactly **5** `NEEDED` entries in that order (libz, libgcc_s, libm, libc, ld-linux) |
| L24 `undefined_cpython_symbols: 81` | ✅ `nm -D --undefined-only` yields **81** `Py*` / `_Py*` symbols (79 `Py*` plus `_Py_Dealloc`, `_Py_NoneStruct`) |
| L25–L26 build command and working directory | ✅ the command and `memdio-rs` working directory match README's “Exact build command” row |
| L27 build window `07:47:29Z .. 07:47:33Z` | ✅ `c12-raw-final-s24-toolchain-fix/build_start_utc.txt` = `07:47:29Z` and `build_end_utc.txt` = `07:47:33Z` |
| L28 build task `P5-C12-TOOLCHAIN-FIX (s24)` | 📄 record-level label; the raw log directory carries the same task name |
| L29 raw build log path | ✅ `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists and ends with the wheel/editable-install lines |
| L30 toolchain string | ✅ maturin 1.16.0, rustc/cargo 1.85.0, target `x86_64-unknown-linux-gnu`, pyo3 0.29.3, pin 1.85.0 all match live `--version` output and `Cargo.lock` |
| L31 rustup active toolchain and override | ✅ `(cd memdio-rs && rustup show active-toolchain)` prints the same line, including the `rust-toolchain.toml` override |
| L32 `source_matches_build_inputs: True` | ✅ all **12** live input hashes equal the C12 values, so the “matches” statement holds; the flag itself is record-level |
| L34 `deny.toml: 65fe7562…` | ✅ live `sha256sum deny.toml` equals it |
| L35 `memdio-rs/Cargo.lock: d424815f…` | ✅ live `sha256sum memdio-rs/Cargo.lock` equals it (and L10's manifest hash is a different object) |
| Window boundary at L35 | ✅ the pin list continues at L36; L35 is the `Cargo.lock` pin, not the end of the list |
| Criterion 2 fit (`plans/phase5-exit-criteria.md:6`) | 📄 the criterion asks `(cd memdio-rs && cargo test --locked --test byte_parity)` to exit 0, Local-only; the same file records the command at L51/L55, `exit code: 0` at L60, `72 passed` at L142 and `C2-VERDICT=PASS` at L148 — all **outside** this window |
## 6. Byte-exactness traps

- **The window is a prefix, not the file.** 35 of 148 lines; quoting it as “the file” drops 113 lines
  including the `RUN 1` block, the captured output and the verdict. The block is **2,940 B**; the file is
  **7,551 B**.
- **The build-input list is cut mid-list.** L33–L35 quote only the heading and **2 of the 8** pins; the list
  continues with `Cargo.toml` at L36 and ends at L41. A report that calls these “the build inputs” without the
  count is incomplete.
- **One em dash, on L1 only.** The window is **2,906 B = 2,904 chars**; a “bytes = chars” claim is false by 2.
- **L5 keeps the double space before `Sep  4`.** Unlike some other evidence files that normalize the day
  padding to a single space, this file preserves `uname -a`'s two spaces; “fixing” it breaks the byte match.
- **L4 mixes 40-hex and 7-char forms** in one line; shortening the full SHA or deleting the parenthetical
  changes the bytes.
- **L23 is the longest line (373 B) with 5 libraries and 4 semicolons**, all on one physical line; re-wrapping
  it at the semicolons changes the byte count.
- **L20 is 193 B with nested parentheses and a semicolon**; L21 contains commas inside the `file` description.
  Neither may be reflowed.
- **L13's numbers must sum**: 527 tracked + 1,014 untracked + 1 native `.so` = **1,542** entries; any report
  that drops the `+1` or the native line breaks the census.
- **L10 and L35 are different SHA-256 objects** (`manifest.json` vs `Cargo.lock`); so are L12 (identity digest),
  L17 (`.so`) and L22 (build id). None may be cross-assigned.
- **L14's `RESULT: PASS` is an expected output, not a stored artifact.** The snapshot directory contains
  `verify_snapshot.py` and a README stating the expected line; no `RESULT: PASS` file exists there.
- **No blank lines in the window.** The file's blanks (L67, L141, L143, L144) are all later; inserting a
  separator into the quote adds bytes.
- **L7's stamp equals the file's birth second**, and the snapshot block it introduces was captured 61.3 s
  *earlier*; the evidence quotes that snapshot, it is not contained by it.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l1-35-cm-s26.md` | L1–35 block | ✅ 2,940 B, byte-identical to live L1–L35 |
| `work-p5-c2-l1-35-cw-s26.md` | L1–35 block | ⚠️ display-prefixed (`NNN\|`): 3,036 B as shown = 2,940 + 96 (the 35 prefixes: 9 × 2 B + 26 × 3 B); stripping them reproduces live L1–L35 |
| `work-p5-c2-l1-35-cz-s26.md` (409 L) | L1–35 as a table | ✅ table-based (no fenced block); all **35** backticked rows equal the live lines, and its identity facts (7,551 B / 148 L / `b3edf050…`) agree; it states no aggregate block size |
| `work-p5-c2-l1-20-bk/br/bw/bz/ce-s26.md` | L1–20 blocks | ✅ each 1,353 B, byte-identical |
| `work-p5-c2-l1-20-ci-s26.md` | L1–20 block | ⚠️ display-prefixed: 1,404 B as shown = 1,353 + 51 |
| `work-p5-c2-l1-19-bg-s26.md` | L1–19 block | ✅ 1,159 B, byte-identical |
| `work-p5-c2-l1-10-bl-s26.md` | L1–10 block | ⚠️ display-prefixed: 650 B as shown = 629 + 21 |
| `work-p5-c2-header-check-an-s26.md` | L1–5 block | ✅ 332 B, byte-identical |
| `work-p5-c2-l20-60-bb-s26.md` | L20–60 block | ✅ 3,180 B, byte-identical (overlaps this window at L20–L35) |
| `work-p5-c2-l21-60-bh/bl/bt/bx/cb/cd/cf/ci-s26.md` | L21–60 blocks | ✅ each 2,986 B, byte-identical (overlap at L21–L35) |
| `work-p5-c2-l36-70-cm/cw/cz/db-s26.md` | L36–70 blocks | ✅ each 1,838 B, byte-identical; L36 is the first line after this window |
| `phase5-results/INDEX.md:12` (row 2) | evidence `c2-byte_parity-{ubuntu,macos}.txt` + `ci/<run-id>/byte_parity-{os}.log`, **PRESENT (ubuntu)**, macOS **PENDING** | ⚠️ the row cites the Ubuntu pattern, **not** this `-final-s24` file; the macOS pendency is an open item unrelated to these bytes |
| `plans/phase5-exit-criteria.md:6` | criterion 2 text (Rust byte parity; command exits 0; Local-only) | ✅ the same file records the command (L51/L55), `exit code: 0` (L60), `72 passed` (L142) and `C2-VERDICT=PASS` (L148), all outside this window |
| Snapshot manifests and trees | target absent; `-s24` (4,249 B) and `_parity-ubuntu` (4,538 B) present | ✅ expected: the target was born 61.3 s after the `07:51:12Z` capture |

No record gives a different size, digest or span for L1–L35 of this file. The defects found are presentation
defects in other records (display prefixes, no aggregate size), never in the quoted bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `grep -c`, `grep -n`,
  `sed -n`, `head`, `tail`, `uname -a`, `date -u`, `file`, `readelf -n`, `readelf -d`, `nm -D --undefined-only`,
  `rustup show active-toolchain`, `.venv/bin/python --version`, `.venv/bin/python -c 'sysconfig…'`,
  `git status --porcelain`, `git rev-parse`, `git cat-file -t`, `git merge-base --is-ancestor`, `git log`,
  plus a `.venv/bin/python` pass that split the file (`split(b"\n")` → 149 parts, last empty), computed
  per-line chars/bytes/offsets/leading/trailing spaces, the blank/tab/CR/non-ASCII censuses, the
  block/span arithmetic, the manifest-field, `.so`, `file`/`readelf`/`nm` and build-input comparisons, and
  extraction/re-comparison of every fenced block in `plans/*c2*.md` against all contiguous windows.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L1–L35
  (35 lines, 2,940 bytes); it was not retyped.
- No `cargo test`, build, benchmark or gate command was executed, and nothing was executed on the host quoted
  inside L5.

Only `plans/work-p5-c2-l1-35-db-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-35-db-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:45Z; sizes, hashes, offsets and Git states are capture-time.*