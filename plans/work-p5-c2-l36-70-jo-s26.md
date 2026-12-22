# WORK — L36–70 verbatim of c2-byte-parity-final-s24.txt (s26-JO)

**Task:** quote lines 36–70 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, byte-offset and code-point inspection). No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark or network
run (the `cargo test` result quoted below is evidence text, not a check executed here).

**Capture:** 2026-12-17T23:37:59Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cm/cw/cz/db/de/dh/di/dk/dm/dp/ds/dt/eg/ek/er/eu/fh/fs/ge/gf/gx/hg/hs/ia/id/if/in/iq/iu/ix/iz/jb/jg/jj/jl/jn`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** (whole file) |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L36–70 is a 35-line middle slice |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file, **none in this slice** (pure ASCII L36–70) |
| Copies / variants | 1 copy only — the live file; absent from both snapshot manifests, so no tree copy exists. Sibling records with different names: `c2-byte-parity-s24.txt` (4,249 B / 102 lines) and `c2-byte_parity-ubuntu.txt` (4,538 B / 92 lines), **not quoted here** |

## L36–70 — verbatim (line number + `|` prefix added only for display)

```
36|#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223
37|#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379
38|#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd
39|#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10
40|#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461
41|#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a
42|# Versions:
43|#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])
44|#   Python executable: /home/node/work/memdio/.venv/bin/python
45|#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)
46|#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)
47|#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
48|#   maturin: maturin 1.16.0
49|#   pytest: pytest 9.2.0
50|# Commands to run:
51|#   cd memdio-rs && cargo test --locked --test byte_parity
52|#
53|================================================================================
54|RUN 1
55|command: cargo test --locked --test byte_parity
56|cwd: /home/node/work/memdio/memdio-rs
57|env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)
58|UTC start: 2026-12-17T07:52:11Z
59|UTC end: 2026-12-17T07:52:13Z
60|exit code: 0
61|stdout+stderr (verbatim, merged; complete):
62|   Compiling pyo3-ffi v0.29.3
63|   Compiling pyo3 v0.29.3
64|   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)
65|    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s
66|     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)
67|
68|running 72 tests
69|test s1_header_1b_matches_golden_c1_a ... ok
70|test crc32_computed_correctly_for_test_payloads ... ok
```

L36–70 content bytes (UTF-8, excluding LF) sum to **1,804 B**; the slice spans byte offsets
2,941–4,779 (L36 starts at byte 2,941; L70's LF at byte 4,779; L71 begins at 4,780). L67 is empty; L62–L64
have 3 leading spaces, L65 has 4, L66 has 5, and every other window line begins at column 0. The `|`
prefixes are display-only additions. The slice is pure ASCII.

The window covers the tail of the C2 byte-parity build-input hash list (L36–L41: six `<sha256>  <path>`
entries for `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`,
`src/multichannel.rs`), the `Versions:` block (L42–L49: Python 3.11.2 and its executable, rustc/cargo
1.85.0, the pinned rustup active toolchain, maturin 1.16.0, pytest 9.2.0), the `Commands to run:` block
(L50–L52), an 80-char `=` separator (L53), and the RUN 1 header/result (L54–L61: the
`cargo test --locked --test byte_parity` command, cwd, no `env_extra`, the `07:52:11Z..07:52:13Z` window,
`exit code: 0`, and the merged-output banner), followed by the four compile/finish/run lines (L62–L66),
the blank L67, `running 72 tests` (L68), and the first two `... ok` test lines (L69–L70). Paths and host
strings are quoted as recorded text only; no cargo, test or build operation was performed.

## Byte-exact verification

A programmatic diff of the 35 quoted lines against the source `splitlines()` confirms **L36–L70 are
byte-exact**, including the six hash entries and their two-space separators (L36–L41), the version
strings (L42–L49), the command block (L50–L52), the separator (L53), `exit code: 0` (L60), the
compile/finish/run lines with their 3/4/5-space indents (L62–L66), the empty L67, `running 72 tests`
(L68), and the two `... ok` lines (L69–L70). Line count confirmed two ways for the whole file: `wc -l`
= 148 and `splitlines()` = 148 (newline-terminated). Slice content = 1,804 B (pure ASCII). The
single live copy has no tree duplicate.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` / MD5 `0be6a5df7689bc07d6116e3540d03977` / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` /
  mtime 07:52:13Z) matches the earlier exact-range reports
  `work-p5-c2-l36-70-cm/cw/cz/db/de/dh/di/dk/dm/dp/ds/dt/eg/ek/er/eu/fh/fs/ge/gf/gx/hg/hs/ia/id/if/in/iq/iu/ix/iz/jb/jg/jj/jl/jn-s26.md`, and the quoted content matches their line-level quotes of this
  window (build-input hashes, `Versions:`/`Commands to run:` blocks, RUN 1 header with `exit code: 0`,
  the compile/finish/run lines, `running 72 tests`, and the `... ok` lines). No conflicting quote found.
- Filename variants are documented above (the sibling `c2-byte-parity-s24.txt` and
  `c2-byte_parity-ubuntu.txt` are different records, not near-duplicate copies of the named file); this
  report quotes only the named live file and makes no criterion-status claim.

No discrepancy found in the quoted bytes.

## Verdict

L36–70 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact (35-line middle slice, 1,804 B content). Source file: 148 lines / 7,551 B / SHA-256
`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (MD5 `0be6a5df7689bc07d6116e3540d03977`) / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:13Z.
This was a read-only quote and identity check — no test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l36-70-jo-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
