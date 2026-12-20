# WORK — L36–70 verbatim of c2-byte-parity-final-s24.txt (s26-DH)

**Task:** quote lines 36–70 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the cargo test output quoted below is evidence text, not a check executed here).

**Capture:** 2026-12-17T21:00:35Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cm/-cw/-cz/-db/-de`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L36–70 is a 35-line middle slice |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file, all on L1 — this slice is pure ASCII |
| Copies | 1 copy (the live file; no snapshot-tree copy) |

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

L36–70 content bytes (UTF-8, excluding LF) sum to **1,804 B**. L67 is an empty line; L62–L64 have 3
leading spaces, L65 has 4, L66 has 5; L53 is an 80-character `=` separator; L52 is a bare `#`. All
other lines are at column 0. The `|` prefixes are display-only additions.

The slice is the middle of the C2 final Rust byte-parity evidence, spanning: the tail of the
`build_inputs_sha256` map (L36–L41: `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `dsp.rs`, `lib.rs`,
`multichannel.rs` — continuing from L33–L35 in the header slice); the `Versions` block (L42–L49: Python
3.11.2 with build string, executable, rustc/cargo 1.85.0, rustup active toolchain, maturin 1.16.0,
pytest 9.2.0); `Commands to run` (L50–L51: `cd memdio-rs && cargo test --locked --test byte_parity`);
the `#` + `=` separator (L52–L53); the `RUN 1` metadata block (L54–L61: command, cwd, `env_extra` note,
UTC window 07:52:11Z→07:52:13Z, exit code 0, `stdout+stderr (verbatim, merged; complete):`); the cargo
compile output (L62–L66: compiling pyo3-ffi/pyo3/memdio-rs, `Finished ... in 1.55s`, `Running
tests/byte_parity.rs ...`); L67 empty; and the start of the test results — `running 72 tests` (L68) and
the first two passing tests (L69–L70). L1–L35 and L71–L148 are outside this slice and are not quoted
here.

## Byte-exact verification

A programmatic diff of the 35 quoted lines against the source `splitlines()` confirms **L36–L70 are
byte-exact**, including the six 64-hex build-input hashes (L36–L41), the version strings (L43–L49),
the exact `cd memdio-rs && cargo test --locked --test byte_parity` command (L51), the 80-char separator
(L53), the RUN 1 metadata (L54–L61), the 3/4/5-space-indented cargo compile lines (L62–L66), the empty
line (L67), the `running 72 tests` banner (L68) and the two test result lines (L69–L70). Line count
confirmed two ways: `wc -l` = 148 and `splitlines()` = 148 (newline-terminated). Slice content =
1,804 B. The single copy is, trivially, identical to itself.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` / MD5 `0be6a5df7689bc07d6116e3540d03977` / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3` /
  `dfdef82` / mtime 07:52:13Z) matches `review-work-p5-c123-recheck-s26.md:12`,
  `review-work-p5-c2-evidence-lines-f-s26.md:9`,
  `review-work-p5-c2-evidence-size-check-s26.md:8`,
  `review-work-p5-c2-final-evidence-check-s26.md:8`, `review-work-p5-c2-final-evidence-s26.md:11`,
  and the earlier exact-range reports `work-p5-c2-l36-70-cm/cw/cz/db/de-s26.md`.
- Quoted content matches prior line-level quotes of this middle section in those companions (build-input
  hashes, versions, command, RUN 1 block, cargo compile output, `running 72 tests`). No conflicting
  quote found.
- Context note: C2 is the final local Rust byte-parity evidence (`running 72 tests`, all passing,
  `C2-VERDICT=PASS` at L148); this slice is its versions/build/Run-1-start section. This report merely
  quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L36–70 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact (1,804 B middle slice; whole file 7,551 B / 148 lines). Source file: 148 lines / 7,551 B /
SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (MD5 `0be6a5df7689bc07d6116e3540d03977`) / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked-clean at `dfdef82`, mtime
2026-12-17T07:52:13Z. This was a read-only quote and identity check — no test, build, benchmark,
network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l36-70-dh-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
