# P5-C2-L1-35-EK-S26 — L1–35 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 1–35 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** lines 1–35 are the header of the criterion-2 Rust byte-parity record: the criterion title,
repo/branch/HEAD, host and OS, the evidence-header timestamp, the whole frozen-snapshot block
(manifest digest, identity digest, entry counts, total bytes, self-verification result), the native
extension and build provenance, the toolchain and source-match lines, and the start of the
`build_inputs_sha256` list (through `deny.toml` and `Cargo.lock`). The quote is a **2,940-byte** block
at byte offsets **0–2,939**, made of **2,906 content bytes = 2,904 characters** plus **34** newlines;
L35's LF sits at byte **2,940** and L36 begins at **2,941**. The 2-byte bytes/chars gap is the single
U+2014 em dash on L1 (bytes 14–16).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no build, no benchmark**; no network call. The
recorded `cargo test` run was **not** re-executed; the snapshot verifier script was run **read-only**
(it prints only and writes nothing) to confirm the file's self-verification claim.
**Capture:** **2026-12-17T21:46Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B / 148
lines, born `07:52:13Z`). It must not be confused with the sibling records:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c2-byte-parity-final-s24.txt`** | **7,551 B / 148** | **the target**: the refreshed RUN 1 record |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B / 102 | an earlier s24 run of the same test |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B / 92 | the earlier Ubuntu CI-style record |

The live file is absent from **both** snapshot manifests (the final-s24 capture is `07:51:12Z`, 61 s
before the file's birth), so no tree copy exists. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** (`wc -c` = `stat` size) |
| Lines | **148** (`wc -l` = 148; 148 LF; L148 terminated; 0 CR) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Charset | one non-ASCII spot in the window: L1 U+2014 (bytes 14–16); every other window byte is ASCII |
| Blanks | **none** in L1–L35 |
| Leading spaces | **none** — every window line starts at column 0 |
| Trailing whitespace | none in the window; no tabs, no CR |
| Longest window line | **373 B (L23)**, the `dt_needed` line |
| Layout | L1 title; L2–L4 repo/branch/HEAD; L5–L6 host/OS; L7 header timestamp; L8–L14 frozen-snapshot block; L15–L30 native extension and build provenance; L31 toolchain override; L32 source-match; L33–L35 start of the build-input hash list |

Arithmetic that closes: **2,906 content bytes = 2,904 characters + 2** (one 3-byte em dash) and
**2,906 + 34 newlines = 2,940 B** for the block; L35 ends at byte 2,939 and its LF at 2,940.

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

- **L1** `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)` — the em dash sits at bytes 14–16.
- **L2–L4** repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD `64fae9be…` (`64fae9b`).
- **L5** host: `Linux a7yr9xquq7 7.0.0-38-generic … x86_64`; **L6** Debian 12.
- **L7** `UTC evidence header captured: 2026-12-17T07:52:13Z`.
- **L8** frozen snapshot path; **L9** `snapshot_id`; **L10** `manifest.json sha256` `b3944c7e…`; **L11** `manifest.sha256 matches: True`; **L12** `identity_digest` `faa149c6…`; **L13** `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`; **L14** `snapshot self-verification: RESULT: PASS`.
- **L15** native-extension label; **L16** `.so` path; **L17** sha256 `d70bd1e9…`; **L18** `size: 9188200`; **L19** `mtime_utc: 2026-12-17T07:47:33Z`; **L20** ABI; **L21** `elf_file`; **L22** `elf_build_id`; **L23** `dt_needed` (373 B); **L24** `undefined_cpython_symbols: 81`.
- **L25** `exact_build_command`; **L26** `working_directory`; **L27** `build_window_utc`; **L28** `build_task`; **L29** `raw_build_log`; **L30** `toolchain` (maturin/rustc/cargo/target).
- **L31** `rustup_active_toolchain`; **L32** `source_matches_build_inputs: True`; **L33** `build_inputs_sha256:`.
- **L34** `deny.toml` `65fe7562…`; **L35** `memdio-rs/Cargo.lock` `d424815f…`; the list continues below the window.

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
at **2,940**, and L36 begins at **2,941**. Only L1 has a byte/char gap (3-byte U+2014, +2 bytes);
every other line has equal counts. Every line starts at column 0 and no line has trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 title and command | ✅ criterion 2 is `plans/phase5-exit-criteria.md:6`: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0 |
| L2–L4 repo/branch/HEAD | ✅ `git merge-base --is-ancestor 64fae9be HEAD` exits 0; branch is `phase5-parity` |
| L5–L6 host | ✅ `uname -a` reports `Linux a7yr9xquq7 7.0.0-38-generic`; `/etc/os-release` is Debian 12 |
| L7 header timestamp | ✅ equals the file's birth second (`07:52:13.274Z`) |
| L8–L14 snapshot block | ✅ `manifest.json` hashes to `b3944c7e…`; `manifest.sha256` verifies `OK`; `snapshot_id` is `p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest` is `faa149c6…`; `entry_count` 1542, `tracked_count` 527, `untracked_count` 1014, `venv_binary_count` 1, `total_bytes` 30602759 — all exactly as written |
| L14 self-verification | ✅ `verify_snapshot.py` ran read-only: `OK manifest.json`, `OK identity_digest`, `OK snapshot …: 1542/1542 files, 30602759 bytes`, `RESULT: PASS` (exit 0); it printed only and wrote nothing |
| L16–L24 native extension | ✅ live `.so` at the recorded path with **size 9,188,200 B**, **SHA-256 `d70bd1e9…`**, **mtime `07:47:33.473Z`** (matching L19 to the second), `Build ID: 142fc95a…`, the five `dt_needed` entries and `undefined_cpython_symbols: 81` match the manifest's native block |
| L25–L29 build provenance | ✅ `exact_build_command`, `working_directory`, `build_window_utc` `07:47:29Z..07:47:33Z`, `build_task P5-C12-TOOLCHAIN-FIX (s24)` and `raw_build_log` (559 B) all match the manifest and live files |
| L30–L31 toolchain | ✅ inside `memdio-rs/` the pinned toolchain reports rustc/cargo **1.85.0**; maturin is **1.16.0**; the rustup override line names the same `rust-toolchain.toml` |
| L32 source match | ✅ `source_matches_build_inputs: True` matches the manifest field |
| L34–L35 hashes | ✅ live `deny.toml` = `65fe7562…` and `memdio-rs/Cargo.lock` = `d424815f…`; the remaining entries continue below the window and also match |

## 6. Byte-exactness traps

- **The em dash on L1 is 3 bytes** at offsets 14–16; replacing it changes both the byte total and the
  2,904-character count.
- **The window is a prefix and ends mid-hash-list.** L35 is the Cargo.lock hash; L36 is Cargo.toml,
  and the list continues to L41. Quoting “the header” as a whole skips or adds hash lines.
- **Hash entries are indented after the `#`.** L34/L35 read `#     deny.toml: …` with five spaces
  between `#` and the name; the leading-space measure is 0 because the line starts with `#`.
- **L13 and L23 are long single lines** (the entry-count line and the 373-B `dt_needed` line);
  re-wrapping either breaks the line count.
- **There are no blank lines in L1–L35**; the first blank is L67, far outside the window.
- **Every line starts at column 0** and no line carries trailing whitespace.
- **The em dash is the only non-ASCII byte in the window**, so bytes = chars on the other 34 lines.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c2*.md` against joined L1–L35 finds **11 block
reproductions** — **6 exact** and **5 display-prefixed** (`N|` labels that strip back to the same
2,940 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l1-35-cm-s26.md` | L1–35 block | ✅ 2,940 B, byte-identical |
| `work-p5-c2-l1-35-db-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-dk-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ds-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-dt-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-eg-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-cw-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B = 2,940 + 96 label overhead; strips to 2,940 B |
| `work-p5-c2-l1-35-de-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-di-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-dm-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-dp-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `plans/phase5-exit-criteria.md:6` | criterion 2 command | ✅ same command; the title's parenthetical is the criterion's text |
| `phase5-results/INDEX.md:11` (row 2) | `c2-byte_parity-{ubuntu,macos}.txt` (2) + CI logs | ⚠️ the row names the older `c2-byte_parity-ubuntu.txt` pair, not this `-final-s24` refresh |
| Sibling records | `c2-byte-parity-s24.txt` (4,249 B / 102 L) and `c2-byte_parity-ubuntu.txt` (4,538 B / 92 L) | ✅ distinct documents, distinct sizes and digests |

No checked record gives a different text, size or digest for L1–L35. The only deltas are the
presentation prefixes in five reports and the stale INDEX naming.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `nl`, `sed -n`, `grep -n`,
  `sha256sum -c manifest.sha256` (inside the snapshot dir), `uname -a`, `cat /etc/os-release`,
  `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`, `pip show maturin`,
  `rustc --version`/`cargo --version` inside `memdio-rs/` (version query only), `git status
  --porcelain`, `git rev-parse`, `git log`, `git merge-base --is-ancestor`, plus a `.venv/bin/python`
  pass that split the file on `\n` (148 parts), computed per-line chars/bytes/offsets/leading/trailing
  spaces for L1–L35, the blank/CR/tab/ASCII censuses, the L1 em-dash location, the manifest field
  comparisons, and extraction/re-comparison of every fenced block in `plans/*c2*.md`.
- `phase5-results/source-snapshot-final-s24/verify_snapshot.py` was executed read-only; it only
  prints its checks (`RESULT: PASS`, 1542/1542 files) and writes no file.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  35 lines (2,940 bytes); it was not retyped.
- No cargo test, build, benchmark or gate was executed.

Only `plans/work-p5-c2-l1-35-ek-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-35-ek-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:46Z; sizes, hashes, offsets and Git states are capture-time.*
