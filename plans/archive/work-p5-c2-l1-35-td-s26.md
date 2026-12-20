# P5-C2-L1-35-TD-S26 — lines 1–35 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** quote lines 1–35 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim. This is the
fifth assignment of this window (suffix `td`); the same window was already reported as
`plans/work-p5-c2-l1-35-rn-s26.md`, `plans/work-p5-c2-l1-35-rs-s26.md`,
`plans/work-p5-c2-l1-35-sd-s26.md` and `plans/work-p5-c2-l1-35-ta-s26.md`, and the bytes below are
unchanged.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded `cargo test --locked --test byte_parity` run was **not**
re-executed.
**Capture:** 2026-12-18T06:18Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c2 :N` = `phase5-results/c2-byte-parity-final-s24.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c2-byte-parity-final-s24.txt` is **7,551 bytes / 148 lines**, tracked and clean (blob
`bf78e7d409387e350768268e9ac3d8dbc4a811c3`), SHA-256
`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`. It is the final-freeze criterion-2 evidence record: snapshot identity, native-extension build
provenance, build-input digests, then the captured `cargo test` run.

Lines 1–35 are the **header**: the criterion title and repo/branch/HEAD/host/OS/stamp lines, the
frozen-snapshot block (snapshot id, manifest digest, identity digest, entry census, self-verification),
the native-extension block (path, digest, size, mtime, ABI, ELF facts, build command, build window,
toolchain) and the start of the `build_inputs_sha256` list (L34 `deny.toml`, L35 `Cargo.lock`). The
list continues past the window (L36–L41 hold the remaining six inputs), so the window ends
mid-list.

As a block the 35 lines are **2,940 bytes** at offsets **0–2,939**: **2,906 content bytes =
2,904 characters** plus **2** bytes of multi-byte excess (the single U+2014 em dash in L1's
`CRITERION 2 — ...`) plus **34** newlines. The file's 35th newline (between L35 and L36) is
outside the block.

Traps preserved: **every line begins with `#`** — 9 lines are `# ` header lines (L1–L8, L15), 24
are `#   ` detail lines and 2 are `#     ` list items (L34–L35) — with **no blank lines**, **no
leading or trailing spaces**, and **three long lines** (L23 373 B, L20 193 B, L30 181 B).

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | 7,551 B |
| Lines | 148 (`wc -l` = 148; final newline present; no CR) |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git blob at `HEAD` | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 07:52:13.275746618Z` |
| Own stamp | `2026-12-17T07:52:13Z` (`c2 :7`), matching the mtime to the second |
| Copies on disk | exactly one (`find` for the file name returns the worktree path only) |
| Snapshot | **not** a `manifest` entry (see §7) |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L1–L35 (header, through `build_inputs_sha256` / `Cargo.lock`) |
| Byte offsets in file | 0–2,939 inclusive |
| Block bytes | **2,940** |
| Content bytes | 2,906 |
| Characters | 2,938 (2,904 content + 34 newlines) |
| Multi-byte excess | +2 (one U+2014 on L1) |
| Newlines inside block | 34 |
| Check | 2,904 + 2 + 34 = 2,940 ✅ |
| File bytes | 7,551, of which this window is the first 2,940 |

## 4. Per-line account (35 rows)

| Line | Chars | Bytes | Byte offsets | Form |
|---:|---:|---:|---|---|
| L1 | 97 | 99 | 0–98 | non-ASCII, # + 1 space, header |
| L2 | 30 | 30 | 100–129 | # + 1 space, header |
| L3 | 23 | 23 | 131–153 | # + 1 space, header |
| L4 | 58 | 58 | 155–212 | # + 1 space, header |
| L5 | 118 | 118 | 214–331 | # + 1 space, header |
| L6 | 36 | 36 | 333–368 | # + 1 space, header |
| L7 | 52 | 52 | 370–421 | # + 1 space, header |
| L8 | 59 | 59 | 423–481 | # + 1 space, header |
| L9 | 55 | 55 | 483–537 | # + 3 spaces, detail |
| L10 | 90 | 90 | 539–628 | # + 3 spaces, detail |
| L11 | 33 | 33 | 630–662 | # + 3 spaces, detail |
| L12 | 85 | 85 | 664–748 | # + 3 spaces, detail |
| L13 | 83 | 83 | 750–832 | # + 3 spaces, detail |
| L14 | 44 | 44 | 834–877 | # + 3 spaces, detail |
| L15 | 38 | 38 | 879–916 | # + 1 space, header |
| L16 | 110 | 110 | 918–1,027 | # + 3 spaces, detail |
| L17 | 76 | 76 | 1,029–1,104 | # + 3 spaces, detail |
| L18 | 17 | 17 | 1,106–1,122 | # + 3 spaces, detail |
| L19 | 35 | 35 | 1,124–1,158 | # + 3 spaces, detail |
| L20 | 193 | 193 | 1,160–1,352 | long line, # + 3 spaces, detail |
| L21 | 175 | 175 | 1,354–1,528 | long line, # + 3 spaces, detail |
| L22 | 68 | 68 | 1,530–1,597 | # + 3 spaces, detail |
| L23 | 373 | 373 | 1,599–1,971 | long line, # + 3 spaces, detail |
| L24 | 33 | 33 | 1,973–2,005 | # + 3 spaces, detail |
| L25 | 119 | 119 | 2,007–2,125 | # + 3 spaces, detail |
| L26 | 67 | 67 | 2,127–2,193 | # + 3 spaces, detail |
| L27 | 66 | 66 | 2,195–2,260 | # + 3 spaces, detail |
| L28 | 42 | 42 | 2,262–2,303 | # + 3 spaces, detail |
| L29 | 83 | 83 | 2,305–2,387 | # + 3 spaces, detail |
| L30 | 181 | 181 | 2,389–2,569 | long line, # + 3 spaces, detail |
| L31 | 131 | 131 | 2,571–2,701 | # + 3 spaces, detail |
| L32 | 37 | 37 | 2,703–2,739 | # + 3 spaces, detail |
| L33 | 24 | 24 | 2,741–2,764 | # + 3 spaces, detail |
| L34 | 81 | 81 | 2,766–2,846 | # + 5 spaces, list item |
| L35 | 92 | 92 | 2,848–2,939 | # + 5 spaces, list item |

Offsets tile the block exactly; no line is empty.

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

- **L1** — title `# CRITERION 2 — RUST BYTE-PARITY TEST (cargo test --locked --test
  byte_parity) (FINAL FREEZE s24)`; carries the window's only non-ASCII character.
- **L2–L3** — repo `/home/node/work/memdio`, branch `phase5-parity`.
- **L4** — `HEAD: 64fae9be… (64fae9b)`, the branch tip at capture time.
- **L5–L6** — host uname line and `Debian GNU/Linux 12 (bookworm)`.
- **L7** — `UTC evidence header captured: 2026-12-17T07:52:13Z`.
- **L8–L14** — frozen-snapshot block: dir `phase5-results/source-snapshot-final-s24`
  (L8), `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` (L9), `manifest.json sha256:
  b3944c7e…3808` (L10), `manifest.sha256 matches: True` (L11), `identity_digest:
  faa149c6…2e88` (L12), `entries: 1542 (527 tracked, 1014 untracked, 1 native .so),
  total_bytes=30602759` (L13), `snapshot self-verification: RESULT: PASS` (L14).
- **L15–L31** — native-extension / build provenance: `.so` path (L16), digest
  `d70bd1e9…d6a5` (L17), size 9,188,200 (L18), mtime `2026-12-17T07:47:33Z` (L19), ABI (L20),
  `elf_file` (L21), Build ID `142fc95a…d1da6` (L22), `dt_needed` (L23), 81 undefined CPython
  symbols (L24), the `maturin develop --locked` build command (L25), working directory (L26), build
  window `07:47:29Z .. 07:47:33Z` (L27), build task `P5-C12-TOOLCHAIN-FIX (s24)` (L28), raw build log
  path (L29), toolchain versions (L30), active rustup toolchain (L31).
- **L32–L35** — `source_matches_build_inputs: True` (L32), `build_inputs_sha256:` (L33),
  `deny.toml` digest (L34) and `memdio-rs/Cargo.lock` digest (L35). The remaining six inputs
  (`Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `dsp.rs`, `lib.rs`, `multichannel.rs`) are on
  L36–L41 and are **outside this window**; they are not quoted or scored here.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :6` (criterion 2) | `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0; local-only | ✅ L1 names the same command; the window is the header only, so the run's exit status is on later lines and is **not** asserted here |
| L9–L14 vs `manifest` | snapshot id, manifest digest, identity digest, census, total bytes, self-verification | ✅ re-read live: `manifest` is 523,936 B with digest `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; `snapshot_id` = `p5-final-s24-20261217T075112Z-faa149c6`; 1,542 entries (527 tracked, 1,014 untracked, 1 `venv-binary`); Σ size = 30,602,759. The header repeats the manifest's own values |
| L4 `HEAD: 64fae9b` | branch tip at capture | ✅ `git rev-list -1 --before=2026-12-17T07:51:12Z HEAD` = `64fae9be…`, so the recorded HEAD is correct for that moment |
| L17–L19 vs live `.so` | digest `d70bd1e9…`, size 9,188,200, mtime `2026-12-17T07:47:33Z` | ✅ the live `.so` has exactly that digest, size and mtime (`2026-12-17 07:47:33.473Z`) |
| `manifest` membership | is this evidence file in the frozen snapshot? | ❌ **not** an entry: the file was written at `2026-12-17T07:52:13.275Z`, **61 s after** the snapshot capture `2026-12-17T07:51:12Z`, so it could not be captured. Its header cites the snapshot; the snapshot does not contain it |
| `INDEX :12` (row 2) | Rust byte parity, artifacts `c2-byte_parity-{ubuntu,macos}.txt` (2) + CI logs, **PRESENT (ubuntu)**, macOS **PENDING** | ⚠️ the row names two differently named files and CI logs, **not** this final-s24 record; the row was not re-scored here (read-only). Reported as a register/artifact-name mismatch, not corrected |
| `decisions.md` | any C2 ruling | ✅ case-insensitive scans for `criterion 2` and for the word `c2` both return 0 hits; no C2 decision is recorded under those terms (bounded keyword claim) |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c2-l1-35-*.md` (110 files, excluding this `td` report and
the earlier `rn`, `rs`, `sd` and `ta` reports for the same window, counted at 06:18Z) finds
**91 exact byte-identical reproductions** of the 2,940-byte block, **5 display-prefixed**
reproductions at 3,036 B = 2,940 B + 96 B of `N|` labels over 35 lines, and **14** files with no
whole-window fenced block.

| Record | Live check |
|---|---|
| `work-p5-c2-l1-35-cw-s26.md` | ⚠️ display-prefixed `N|` labels; 3,036 B = 2,940 + 96 |
| `work-p5-c2-l1-35-de-s26.md` | ⚠️ display-prefixed `N|` labels; 3,036 B = 2,940 + 96 |
| `work-p5-c2-l1-35-di-s26.md` | ⚠️ display-prefixed `N|` labels; 3,036 B = 2,940 + 96 |
| `work-p5-c2-l1-35-dm-s26.md` | ⚠️ display-prefixed `N|` labels; 3,036 B = 2,940 + 96 |
| `work-p5-c2-l1-35-dp-s26.md` | ⚠️ display-prefixed `N|` labels; 3,036 B = 2,940 + 96 |

The 14 files without a whole-window fenced block are `cz`, `dh`, `iv`, `jb`, `jg`, `mb`, `mf`, `mm`,
`mt`, `mx`, `nn`, `pf`, `pg`, `qa` (all `work-p5-c2-l1-35-<suffix>-s26.md`). All 91 exact and 5
prefixed copies agree with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c2-l1-35-td-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `rev-list`, `status`).
No cargo, maturin, pytest or benchmark command was executed; the recorded run was quoted, not
repeated. The only side effect is a best-effort `memdio encode` attempt for session memory (reported
in the task summary, not treated as evidence).
