# WORK — L1–35 verbatim of c2-byte-parity-final-s24.txt (s26-DM)

**Task:** quote lines 1–35 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the build/toolchain details quoted below are evidence text, not a check executed
here).

**Capture:** 2026-12-17T21:17:07Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cm/-cw/-cz/-db/-de/-dh/-di/-dk`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L1–35 is a header slice at the file start |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file — a single em dash (U+2014) on L1, which is in this slice; the slice is otherwise ASCII |
| Copies | 1 copy (the live file; no snapshot-tree copy) |

## L1–35 — verbatim (line number + `|` prefix added only for display)

```
1|# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test byte_parity) (FINAL FREEZE s24)
2|# Repo: /home/node/work/memdio
3|# Branch: phase5-parity
4|# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
5|# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
6|# OS: Debian GNU/Linux 12 (bookworm)
7|# UTC evidence header captured: 2026-12-17T07:52:13Z
8|# Frozen snapshot: phase5-results/source-snapshot-final-s24
9|#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
10|#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
11|#   manifest.sha256 matches: True
12|#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
13|#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759
14|#   snapshot self-verification: RESULT: PASS
15|# Native extension / build provenance:
16|#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
17|#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
18|#   size: 9188200
19|#   mtime_utc: 2026-12-17T07:47:33Z
20|#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)
21|#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped
22|#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
23|#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]
24|#   undefined_cpython_symbols: 81
25|#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked
26|#   working_directory: memdio-rs (repo root /home/node/work/memdio)
27|#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z
28|#   build_task: P5-C12-TOOLCHAIN-FIX (s24)
29|#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log
30|#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0
31|#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
32|#   source_matches_build_inputs: True
33|#   build_inputs_sha256:
34|#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8
35|#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
```

L1–35 content bytes (UTF-8, excluding LF) sum to **2,906 B**. Every line is a `# ` header comment at
column 0; there are no empty lines. L1 carries an em dash (U+2014) in "CRITERION 2 — RUST
BYTE-PARITY TEST", preserved byte-exact. L5 contains a hostname string and the literal `Fri Sep  4`
with **two spaces** between `Sep` and `4` — quoted verbatim as evidence text only; no connection,
command or operation was performed against any host. The `|` prefixes are display-only additions.

The slice is the provenance header of the C2 final Rust byte-parity evidence: L1 title (criterion 2,
`cargo test --locked --test byte_parity`, FINAL FREEZE s24); L2–L7 repo / branch / HEAD `64fae9b` /
host+uname / OS / UTC header capture; L8–L14 the frozen snapshot (`p5-final-s24-…faa149c6`,
manifest sha256 `b3944c7e…5808`, `manifest.sha256 matches: True`, identity digest `faa149c6…`, 1542
entries, `RESULT: PASS`); L15–L24 native extension build provenance (`.so` path, sha256
`d70bd1e9…6a5`, size 9,188,200, mtime 07:47:33Z, ABI/EXT_SUFFIX, ELF details with build id
`142fc95a…`, five DT_NEEDED libraries, 81 undefined CPython symbols); L25–L32 the exact build command,
working directory, build window, build task, raw build log, toolchain versions, active rustup toolchain
and `source_matches_build_inputs: True`; L33–L35 the start of the `build_inputs_sha256` map
(`deny.toml` and `memdio-rs/Cargo.lock` hashes). L36–L148 are outside this slice and are not quoted
here.

## Byte-exact verification

A programmatic diff of the 35 quoted lines against the source `splitlines()` confirms **L1–L35 are
byte-exact**, including the em dash on L1, the host/uname line with the `Fri Sep  4` double space
(L5), the 64-hex hashes (L10/L12/L17/L34/L35) and 40-hex ELF build IDs (L21/L22), the exact build
command (L25), the toolchain string (L30), and all header prose. Line count confirmed two ways:
`wc -l` = 148 and `splitlines()` = 148 (newline-terminated). Slice content = 2,906 B. The single copy
is, trivially, identical to itself.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` / MD5 `0be6a5df7689bc07d6116e3540d03977` / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3` /
  `dfdef82` / mtime 07:52:13Z) matches `review-work-p5-c123-recheck-s26.md:12`,
  `review-work-p5-c2-evidence-lines-f-s26.md:9`,
  `review-work-p5-c2-evidence-size-check-s26.md:8`,
  `review-work-p5-c2-final-evidence-check-s26.md:8`, `review-work-p5-c2-final-evidence-s26.md:11`,
  `review-work-p5-c2-hash-s26.md:17`, and the earlier exact-range reports
  `work-p5-c2-l1-35-cm/cw/cz/db/de/dh/di/dk-s26.md`.
- Quoted content matches prior line-level quotes of this header (title, HEAD, snapshot manifest, native
  `.so` provenance, toolchain and build-input hashes) in those companions and the C2 evidence reviews.
  No conflicting quote found.
- Context note: C2 is the final local Rust byte-parity evidence; this slice is its provenance header.
  This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–35 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 148 lines / 7,551 B / SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (MD5 `0be6a5df7689bc07d6116e3540d03977`) / blob
`bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:13Z. This was a read-only quote and
identity check — no test, build, benchmark, network call or host operation, and no file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l1-35-dm-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
