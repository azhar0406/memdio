# P5-C2-L1-35-QV-S26 — Lines 1–35 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** Quote lines 1–35 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. Only this report file was created. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; no build, test, benchmark or network call. The
recorded `cargo test --locked --test byte_parity` run was **not** re-executed.
**Capture:** 2026-12-18T03:27Z (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes:
` M memdio-issues.md`, ` M status.md` (neither touched here).

## 1. Verdict

The window is the **opening provenance header** of the criterion-2 final-freeze s24 record: 35
`#`-comment lines pinning repo, branch, HEAD, host, OS, capture time, snapshot identity, and the
native-extension build provenance, ending mid-way through the `build_inputs_sha256` list. It is a
**2,940-byte block** at byte offsets **0–2,939**, made of **2,906 content bytes** (2,904 characters
plus 2 UTF-8 excess bytes for the U+2014 em dash on L1) and **34** newlines. Counting the newline that
terminates L35 raises the 35-line span to **2,941 bytes (2,939 characters including newlines)** — the
figure some earlier covers quote. Both numbers are correct under their stated convention; the fenced
block below is the 2,940-byte joined form.

## 2. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size (bytes) | 7,551 |
| Lines (`wc -l`) | 148 |
| Final newline | yes (148 LF; no CR) |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| Tracked / clean | yes / clean (`git status --porcelain` empty for this path) |
| Copies on disk | exactly one (`find phase5-results -name c2-byte-parity-final-s24.txt`) |
| Whole-file non-ASCII | one character: U+2014 on L1 (byte offset 14) |
| Whole-file empty lines | L67, L141, L143, L144 (none inside this window) |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L1–L35 = 35 lines |
| Byte offsets (block) | 0–2,939 inclusive |
| Block bytes | **2,940** |
| Content bytes | 2,906 |
| Characters | 2,904 |
| Multi-byte excess | +2 (single U+2014 on L1) |
| Newlines inside block | 34 (L1–L34 terminators) |
| Check | 2,904 + 2 + 34 = 2,940 ✅ |
| 35-line span incl. L35 terminator | 2,941 bytes / 2,939 characters-with-newlines |
| Empty lines in window | 0 |
| Leading / trailing spaces | 0 / 0 (the 2- and 4-space indents sit **after** the leading `#`) |
| Tabs / CR | none / none |
| Longest line | L23 = 373 bytes (the five-`NEEDED`-libraries line) |
| Next longest | L20 193 B, L30 181 B, L21 175 B, L31 131 B, L25 119 B |

## 4. Per-line account (35 rows)

| Line | chars | bytes | byte offsets | lead | trail |
|---|---:|---:|---|---:|---:|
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

Offsets tile the block exactly and every row has chars = bytes except L1 (97 chars / 99 bytes, the
em dash). No row has leading or trailing whitespace.

## 5. Verbatim block (L1–L35, no prefixes)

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

## 6. Content walkthrough

- **L1** — `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)`; the only non-ASCII byte in the file (em dash at byte 14).
- **L2–L4** — repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD `64fae9be…` (`64fae9b`), the s24 build commit.
- **L5–L6** — host line (`Linux … #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64`; note the double space before `Sep  4`) and OS (`Debian GNU/Linux 12 (bookworm)`).
- **L7** — `# UTC evidence header captured: 2026-12-17T07:52:13Z`, the file's own birth second.
- **L8–L14** — frozen snapshot block: `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6`, `manifest.json sha256: b3944c7e…`, `manifest.sha256 matches: True`, `identity_digest: faa149c6…`, `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, `snapshot self-verification: RESULT: PASS`.
- **L15–L19** — native-extension identity: path, `sha256: d70bd1e9…`, `size: 9188200`, `mtime_utc: 2026-12-17T07:47:33Z`.
- **L20–L24** — ABI string, `elf_file` line, `elf_build_id: 142fc95a…`, `dt_needed` triple (`libz.so.1`, `libgcc_s.so.1`, third entry begins at the cut), `undefined_cpython_symbols: 81`.
- **L25–L32** — build provenance: `maturin develop --locked` command, working directory, `build_window_utc: 07:47:29Z .. 07:47:33Z`, `build_task: P5-C12-TOOLCHAIN-FIX (s24)`, `raw_build_log:` path, `toolchain:` (maturin 1.16.0, rustc/cargo 1.85.0), `rustup_active_toolchain`, `source_matches_build_inputs: True`.
- **L33–L35** — `build_inputs_sha256:` plus the first two hashes (`deny.toml`, `memdio-rs/Cargo.lock`); the window ends here, before the remaining input hashes.

## 7. Consistency with earlier reproductions

A scan of every fenced block in `plans/work-p5-c2-l1-35-*.md` against joined L1–L35 finds **55 prior
fenced reproductions** — **50 exact** at 2,940 B and **5 display-prefixed** (`N|` labels that strip
back to the same bytes; 3,036 B with the labels). Fourteen further reports present the window without
a fenced byte block and are not counted. All 55 fenced copies agree with the live bytes.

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
| `work-p5-c2-l1-35-nm-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-os-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ow-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-pd-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-pk-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-pn-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-pp-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ps-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-py-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-pz-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-qf-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-qj-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-ql-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-qo-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-qr-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-qt-s26.md` | L1–35 block | ✅ 2,940 B |
| `work-p5-c2-l1-35-cw-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B = 2,940 + 96 label overhead; strips to 2,940 B |
| `work-p5-c2-l1-35-de-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-di-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-dm-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-dp-s26.md` | L1–35 block | ⚠️ display-prefixed `N|`: 3,036 B, same overhead |
| `work-p5-c2-l1-35-cz-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-dh-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-iv-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-jb-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-jg-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-mb-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-mf-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-mm-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-mt-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-mx-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-nn-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-pf-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-pg-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |
| `work-p5-c2-l1-35-qa-s26.md` | L1–35 block | ⚠️ presentation without a fenced byte block; all 35 rows match |

Two sibling records deserve a note: `work-p5-c2-l1-35-qa-s26.md` computes 2,941 B from the 35-line
span including the L35 terminator (2,939 characters-with-newlines + 2 excess bytes); both figures
describe the same 35 lines under different conventions and neither contradicts this block.

## 8. Cross-checks against the plan and the live tree

| Cited record | Claim | Live check |
|---|---|---|
| `plans/phase5-exit-criteria.md:6` (criterion 2) | `cargo test --locked --test byte_parity` exits 0, local-only | ✅ criterion 2 is at line 6; L1 names the same command |
| `phase5-results/INDEX.md:12` (row 2) | lists `c2-byte_parity-{ubuntu,macos}.txt` and CI logs | ⚠️ row 2 does not name this FINAL FREEZE file; no row cites it |
| L10 `manifest.json sha256: b3944c7e…` | frozen snapshot manifest digest | ✅ live `phase5-results/source-snapshot-final-s24/manifest.json` = `b3944c7e104ee8cce409534b…` |
| L17–L19 `.so` sha / size / mtime | `d70bd1e9…`, 9,188,200 B, `2026-12-17T07:47:33Z` | ✅ live `.so` matches digest and size; mtime `07:47:33.473Z` |
| L29 raw build log | `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` | ✅ the file exists on disk |
| L4 HEAD `64fae9b…` | s24 build commit | 🔒 quoted as-recorded; it is not the live HEAD (`e1b9066`), which is expected for frozen evidence |
| L13 entries 1542 / total_bytes 30602759, L14 `RESULT: PASS` | snapshot self-verification | 🔒 quoted as-recorded; the self-verification was not re-run |

## 9. Read-only statement

This report is `plans/work-p5-c2-l1-35-qv-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `hash-object`, `status`,
`rev-parse`, `merge-base --is-ancestor`). No cargo, maturin, pytest or benchmark command was run; the
host quoted on L5 was not touched. The block was extracted from the file's own bytes and compared for
exact equality with live L1–L35 (2,940 bytes); it was not retyped.
