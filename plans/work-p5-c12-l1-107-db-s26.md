# P5-C12-L1-107-DB-S26 — All 107 lines (verbatim) of `c12-rust-verification-loop.txt`

**Task:** Quote all 107 lines of `phase5-results/c12-rust-verification-loop.txt` verbatim (the whole
file).
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **107 lines / 6,875 bytes**, SHA-256 `743c2444…fe79`, tracked and clean (HEAD blob
`4bc8a784…`). All 107 lines are quoted verbatim in the Raw block below. The file is the criterion-12
"Rust verification loop" evidence record — every line begins with `#`. Its body covers, in order: the
refreshed title and session/toolchain-fix banner (line 1, carrying an em dash); repo, branch, and full
HEAD SHA plus a dirty-worktree note (lines 2–3); the cargo working directory (line 4); a blank line
(line 5); the **toolchain-contract** section — the approved MSRV exception (channel pin `1.85.0`,
component list, `rust-version` pins, `rust.yml`/`parity.yml` edits, the pyo3 0.29 rationale, the vote id
`v1797491336`, and a two-line `rustup toolchain install` command whose line 16 ends with a continuation
backslash) (lines 6–17); a blank line (line 18); the **dependency snapshot** (pyo3 0.29.3, serde bumps,
and the Cargo.lock SHA-256) (lines 19–23); a blank line (line 24); the **input-hashes** section listing
`Cargo.toml`, `Cargo.lock`, `build.rs`, `rust-toolchain.toml`, `src/lib.rs`, `src/dsp.rs`,
`src/multichannel.rs`, `tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`, `deny.toml`,
`.github/workflows/rust.yml`, and `.github/workflows/parity.yml` (lines 25–37); a blank line (line 38);
the **VERSIONS** section (rustc, cargo, rustfmt, clippy, cargo-machete, cargo-deny, maturin) (lines
39–46); a blank line (line 47); the **HOST** section (`uname`, `PRETTY_NAME`, `VERSION_ID`) (lines
48–51); a blank line (line 52); the **COMMANDS** section (five `cargo` steps, `maturin develop`, and the
`MEMDIO_PARITY_REQUIRE=1` pytest native-parity command) (lines 53–60); a blank line (line 61); the
**RESULTS** section with the aligned UTC-window/exit-code table (lines 62–69); a blank line (line 70); the
**Output detail** section (`fmt`, `clippy` with the `Finished `dev` profile` line, the `test` block of
seven `test result: ok` lines, `machete`, and `deny`) (lines 71–83); a blank line (line 84); the
**NATIVE BINDING** section (so path, SHA-256, size/mtime, build-id, wheel) (lines 85–90); a blank line
(line 91); the **PYTHON/NATIVE PARITY** line (`11 passed in 1.38s`, exit 0) (line 93); the **SOURCE
NOTE** about `flat_slots()` rewritten from `slice::as_chunks` to `chunks_exact(4)` (lines 95–97); a
blank line (line 98); the **RAW LOGS** and **PREVIOUS CANONICAL FILE** lines (lines 99–102); a blank line
(line 103); the evidence-generated timestamp (line 104); the SCOPE lines (105–106); and the closing
`C12-VERDICT=PASS` (line 107). The window **is not pure ASCII**: line 1 carries a single em dash
(—, U+2014, shown `M-bM-^@M-^T` under `cat -A`). No line carries trailing whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size (bytes) | 6,875 |
| Lines (`wc -l`) | 107 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c12-rust-verification-loop.txt` | 107 |
| Bytes | `wc -c c12-rust-verification-loop.txt` | 6,875 |
| SHA-256 | `sha256sum c12-rust-verification-loop.txt` | `743c2444…fe79` |

## All 107 lines (verbatim, no prefix)

```
# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
#
# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)
#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),
#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].
#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).
#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".
#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".
#   No other workflow content touched (red-leg / junit / logging edits preserved).
#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;
#   decisions.md records "Decision: A" for v1797491336.
#   No RUSTC_WRAPPER set/unset; kache left configured as-is.
#   Local toolchain installed with: rustup toolchain install 1.85.0 \
#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)
#
# DEPENDENCY SNAPSHOT (resolved this run)
#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3
#   serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)
#   serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)
#   Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
#
# INPUT HASHES (sha256, taken immediately before the checks; re-checked unchanged after)
#   326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml
#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock
#   deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs
#   c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml
#   d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs
#   114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs
#   bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs
#   9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs
#   36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs
#   65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml
#   0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c  .github/workflows/rust.yml
#   1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb  .github/workflows/parity.yml
#
# VERSIONS
#   rustc 1.85.0 (4d91de4e4 2025-02-17)
#   cargo 1.85.0 (d73d2caf9 2024-12-31)
#   rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)
#   clippy 0.1.85 (4d91de4e48 2025-02-17)
#   cargo-machete 0.10.1
#   cargo-deny 0.22.3
#   maturin 1.16.0
#
# HOST
#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux
#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
#   VERSION_ID="12"
#
# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):
#   1) cargo fmt --check
#   2) cargo clippy --all-targets -- -D warnings
#   3) cargo test --locked
#   4) cargo machete
#   5) cargo deny check
#   then: ../.venv/bin/maturin develop --locked
#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
#
# RESULTS (UTC window, exit code)
#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0
#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0
#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0
#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0
#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0
#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0
#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0
#
# Output detail:
#   fmt:      no output (clean).
#   clippy:   0 warnings, 0 errors;     Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.41s
#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests
#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s
#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s
#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!
#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)
#
# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)
#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   size_bytes=9188200 mtime=Dec 17 07:46
#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)
#
# PYTHON/NATIVE PARITY (rebuilt binding)
#   11 passed in 1.38s  (exit 0)
#
# SOURCE NOTE: memdio-rs/tests/byte_parity.rs flat_slots() was rewritten from the
#   unstable slice::as_chunks (not stable at 1.85.0) to chunks_exact(4); semantics
#   unchanged (same complete 4-byte slots, same trailing remainder ignored).
#
# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log
#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.
# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt
#   (23,812 B, generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved).
#
# Evidence generated: 2026-12-17T07:46:29Z
# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes
#   above. Not CI evidence (criterion 13).
# C12-VERDICT=PASS
```

## Notes on the window

- **Every line begins with `#`** (the whole record is comment-formatted prose).
- **Line 1** — the refreshed title; the dash between `LOOP` and `REFRESHED` is an em dash (U+2014,
  shown `M-bM-^@M-^T` under `cat -A`); it is the sole non-ASCII character in the file.
- **Line 16** — the two-line `rustup toolchain install` command: this line ends with a continuation
  backslash (`…install 1.85.0 \`), joining it to line 17 (`#     --profile minimal
  --component rustfmt,clippy   (rustup 1.29.3)`).
- **Lines 25–37** — the input-hashes section: each line is `<sha256>  <path>` with two spaces between
  the hash and path, across twelve files (`Cargo.toml` … `.github/workflows/parity.yml`).
- **Lines 63–68** — the RESULTS alignment table: the tool name, the start/end UTC timestamps separated
  by ` .. `, and `exit 0`, all column-aligned.
- **Lines 71–83** — the Output detail. Line 73 (`clippy`) carries backticks around `dev` in
  `Finished `dev` profile …`. Line 74 lists seven `running N tests` segments separated by `/`; lines
  75–81 give the seven corresponding `test result: ok. N passed …` lines (indented under line 74).
- **Line 83** — the `deny` line notes three non-fatal license-not-encountered warnings for the
  0BSD/Unlicense/Zlib allowances.
- **Line 93** — the PYTHON/NATIVE PARITY summary `11 passed in 1.38s  (exit 0)` (two spaces before
  `(exit 0)`).
- **Line 107** — the closing verdict `# C12-VERDICT=PASS`.
- No line carries trailing whitespace (confirmed via `cat -A`; grep for `[ \t]+$` over the whole file
  returned nothing).

## Non-ASCII inventory (whole file L1–107)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 1 |

Under `cat -A` the em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94). No other
non-ASCII code point appears anywhere in the file.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

All 107 lines of `c12-rust-verification-loop.txt` (6,875 B / 107 L, tracked and clean, blob
`4bc8a784…`) are quoted verbatim above. The record is the criterion-12 "Rust verification loop" evidence
in comment form: the refreshed title (em dash on line 1), the toolchain-contract/MSRV-exception block
(with the line-16 continuation backslash), the dependency snapshot, the twelve input hashes, the
VERSIONS and HOST sections, the COMMANDS, the RESULTS exit-code table, the Output detail (clippy/test/
machete/deny), the native-binding provenance, the 11-passed native-parity line, the `flat_slots()`
source note, the raw-log and previous-canonical-file lines, the SCOPE lines, and the closing
`C12-VERDICT=PASS`. The only non-ASCII character in the file is the em dash (U+2014) on line 1, and no
line carries trailing whitespace.
