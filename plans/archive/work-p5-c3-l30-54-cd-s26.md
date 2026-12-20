# WORK — L30–54 verbatim of c3-native-python-byte-parity-final-s24.txt (s26-CD)

**Task:** quote lines 30–54 verbatim of `phase5-results/c3-native-python-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test, build, benchmark or network run (the pytest command
quoted below is evidence text, not a check executed here).

**Capture:** 2026-12-17T19:13:12Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as task `-cb`;
the source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **5,516 B** |
| Lines | **73 lines** (`wc -l` = 73 = `splitlines()`; newline-terminated) — L30–54 is a 25-line interior slice |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git blob / commit / mtime / mode | `c26f0384ac698f46b40b2020ae26d190a78fc58f` / `dfdef82` / 2026-12-17T07:52:14Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; the whole file has 3 non-ASCII bytes, all on L1 — this slice (L30–54) is pure ASCII |
| Copies | **1** copy only — the live file; it is a post-snapshot artifact with no snapshot-tree copy |

## L30–54 — verbatim (line number + `|` prefix added only for display)

```
30|#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0
31|#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
32|#   source_matches_build_inputs: True
33|#   build_inputs_sha256:
34|#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8
35|#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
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
51|#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
52|# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)
53|#
54|================================================================================
```

All 25 lines' content bytes (UTF-8, excluding LF) sum to **1,819 B**. Every line is at column 0
(no leading whitespace); the format is a `# ` header comment block, with 2-space indented sub-fields
after `#  ` (e.g. L34–L41 `#     <path>: <64-hex>`, L43–L49 `#   <key>: <value>`). The `|` prefixes
are display-only additions.

The slice is the provenance/toolchain/command section of the C3 native byte-parity header:
L30 the toolchain line (maturin 1.16.0, rustc/cargo 1.85.0, target x86_64-unknown-linux-gnu,
PyO3 0.29.3, pin 1.85.0); L31 the active rustup toolchain; L32 `source_matches_build_inputs: True`;
L33–L41 the `build_inputs_sha256` map (8 full 64-hex digests for `deny.toml`, `memdio-rs/Cargo.lock`,
`Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs`);
L42–L49 a VERSIONS block (Python 3.11.2 / executable, rustc, cargo, rustup toolchain, maturin 1.16.0,
pytest 9.2.0); L50–L52 the commands to run, the exact criterion command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`
and the environment note; L53 a bare `#`; L54 the opening `=` banner of the result section (the
result body lies beyond L54 and is not quoted here).

## Byte-exact verification

A programmatic diff of the 25 quoted lines against the source `splitlines()` confirms **L30–L54 are
byte-exact**, including the full 64-hex build-input hashes (L34–L41), the toolchain strings,
the `Oct  7 2026` Python build date on L43, the bare `#` at L53 and the `=` banner at L54. Line count
confirmed two ways: `wc -l` = 73 and `splitlines()` = 73 (newline-terminated). Slice content = 1,819 B.

## Consistency with existing reports

- Identity (5,516 B / 73 lines / SHA `7dbc44e7…6ce75` / MD5 `1af5cd8a…9810a1` / blob `c26f0384` /
  `dfdef82` / mtime 07:52:14Z, single copy) matches `review-p5-c3-final-evidence-s24.md:10`,
  `review-work-p5-c123-recheck-s26.md:12`, `review-work-p5-c3-approval-status-check-s26.md:26`,
  `work-p5-c123-recheck-s26.md:36`, `work-p5-c3-approval-status-s26.md:27,66,91`,
  `work-p5-c3-distinct-variants-v-s26.md:13,21` and `work-p5-c3-evidence-copies-u-s26.md:20,36`.
- Quoted content matches prior line-level quotes of this same range in the companion reports
  `work-p5-c3-l30-54-bb-s26.md`, `-bi-s26.md`, `-bl-s26.md`, `-bt-s26.md`, `-bx-s26.md` and
  `-cb-s26.md` (the `-cb` report is the directly earlier capture of this task). Adjacent ranges are
  quoted in the `l21-29`, `l21-54` and `l55-73` reports. No conflicting quote found.
- Context note: C3 is the native byte-parity evidence (exit 0, `11 passed in 1.29s`,
  `C3-VERDICT=PASS`); this slice is its header provenance, toolchain and command section. This report
  merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L30–54 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` are quoted verbatim above and
verified byte-exact. Source file: 73 lines / 5,516 B / SHA-256 `7dbc44e7…6ce75` (MD5
`1af5cd8a…9810a1`) / blob `c26f0384…c58f`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:14Z.
This was a read-only quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l30-54-cd-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
