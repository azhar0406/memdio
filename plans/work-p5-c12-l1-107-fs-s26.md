# P5-C12-L1-107-FS-S26 — All 107 lines (verbatim) of `c12-rust-verification-loop.txt`

**Task:** Quote lines 1–107 of `phase5-results/c12-rust-verification-loop.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **107 lines / 6,875 bytes**, SHA-256 `743c2444…fe79`, tracked and clean (HEAD blob
`4bc8a784…`). All 107 lines are quoted verbatim below. The file is the criterion-12 Rust verification-loop
evidence record for session 24 (the "refreshed" run after the toolchain fix). Its body is entirely
comment lines (each beginning with `# `) covering: the title and repo/HEAD line (line 1, carrying an em
dash — U+2014), the dirty-worktree note, the working directory, the approved-MSRV toolchain-contract
block (lines 8–17, including a trailing backslash on the `rustup toolchain install` line), the dependency
snapshot (lines 21–23), the input-hash block (lines 27–37), the versions (lines 41–46), the host block
(lines 50–52), the sequential commands (lines 55–61), the results/exit-code block (lines 65–69), the
output-detail block (lines 73–83, with backticks around `dev` on the clippy line and an apostrophe in
"didn't" on the machete line), the native-binding provenance (lines 87–91), the parity result (line 94),
the source note about `flat_slots()` (lines 96–98), the raw-log locations (lines 100–101), the previous
canonical file reference (lines 102–103), and the closing evidence-generated + scope + `C12-VERDICT=PASS`
lines. The window is **not pure ASCII**: line 1 carries a single em dash. No line carries trailing
whitespace.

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

## All 107 lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` |
| 2 | `# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 3 | `#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)` |
| 4 | `# Working directory for cargo steps: /home/node/work/memdio/memdio-rs` |
| 5 | `#` |
| 6 | `# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)` |
| 7 | `#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),` |
| 8 | `#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].` |
| 9 | `#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).` |
| 10 | `#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".` |
| 11 | `#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".` |
| 12 | `#   No other workflow content touched (red-leg / junit / logging edits preserved).` |
| 13 | `#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;` |
| 14 | `#   decisions.md records "Decision: A" for v1797491336.` |
| 15 | `#   No RUSTC_WRAPPER set/unset; kache left configured as-is.` |
| 16 | `#   Local toolchain installed with: rustup toolchain install 1.85.0 \` |
| 17 | `#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)` |
| 18 | `#` |
| 19 | `# DEPENDENCY SNAPSHOT (resolved this run)` |
| 20 | `#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3` |
| 21 | `#   serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)` |
| 22 | `#   serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)` |
| 23 | `#   Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` |
| 24 | `#` |
| 25 | `# INPUT HASHES (sha256, taken immediately before the checks; re-checked unchanged after)` |
| 26 | `#   326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml` |
| 27 | `#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock` |
| 28 | `#   deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs` |
| 29 | `#   c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml` |
| 30 | `#   d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs` |
| 31 | `#   114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs` |
| 32 | `#   bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs` |
| 33 | `#   9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs` |
| 34 | `#   36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs` |
| 35 | `#   65fe7562248ff2475f0ab5edaacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml` |
| 36 | `#   0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c  .github/workflows/rust.yml` |
| 37 | `#   1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb  .github/workflows/parity.yml` |
| 38 | `#` |
| 39 | `# VERSIONS` |
| 40 | `#   rustc 1.85.0 (4d91de4e4 2025-02-17)` |
| 41 | `#   cargo 1.85.0 (d73d2caf9 2024-12-31)` |
| 42 | `#   rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)` |
| 43 | `#   clippy 0.1.85 (4d91de4e48 2025-02-17)` |
| 44 | `#   cargo-machete 0.10.1` |
| 45 | `#   cargo-deny 0.22.3` |
| 46 | `#   maturin 1.16.0` |
| 47 | `#` |
| 48 | `# HOST` |
| 49 | `#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux` |
| 50 | `#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| 51 | `#   VERSION_ID="12"` |
| 52 | `#` |
| 53 | `# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):` |
| 54 | `#   1) cargo fmt --check` |
| 55 | `#   2) cargo clippy --all-targets -- -D warnings` |
| 56 | `#   3) cargo test --locked` |
| 57 | `#   4) cargo machete` |
| 58 | `#   5) cargo deny check` |
| 59 | `#   then: ../.venv/bin/maturin develop --locked` |
| 60 | `#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 61 | `#` |
| 62 | `# RESULTS (UTC window, exit code)` |
| 63 | `#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0` |
| 64 | `#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0` |
| 65 | `#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0` |
| 66 | `#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0` |
| 67 | `#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0` |
| 68 | `#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0` |
| 69 | `#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0` |
| 70 | `#` |
| 71 | `# Output detail:` |
| 72 | `#   fmt:      no output (clean).` |
| 73 | `#   clippy:   0 warnings, 0 errors;     Finished \`dev\` profile [unoptimized + debuginfo] target(s) in 2.41s` |
| 74 | `#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests` |
| 75 | `#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s` |
| 76 | `#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| 77 | `#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s` |
| 78 | `#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s` |
| 79 | `#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s` |
| 80 | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| 81 | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| 82 | `#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!` |
| 83 | `#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)` |
| 84 | `#` |
| 85 | `# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)` |
| 86 | `#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| 87 | `#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| 88 | `#   size_bytes=9188200 mtime=Dec 17 07:46` |
| 89 | `#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| 90 | `#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)` |
| 91 | `#` |
| 92 | `# PYTHON/NATIVE PARITY (rebuilt binding)` |
| 93 | `#   11 passed in 1.38s  (exit 0)` |
| 94 | `#` |
| 95 | `# SOURCE NOTE: memdio-rs/tests/byte_parity.rs flat_slots() was rewritten from the` |
| 96 | `#   unstable slice::as_chunks (not stable at 1.85.0) to chunks_exact(4); semantics` |
| 97 | `#   unchanged (same complete 4-byte slots, same trailing remainder ignored).` |
| 98 | `#` |
| 99 | `# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log` |
| 100 | `#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.` |
| 101 | `# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` |
| 102 | `#   (23,812 B, generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved).` |
| 103 | `#` |
| 104 | `# Evidence generated: 2026-12-17T07:46:29Z` |
| 105 | `# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes` |
| 106 | `#   above. Not CI evidence (criterion 13).` |
| 107 | `# C12-VERDICT=PASS` |

Raw verbatim (no prefix):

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

## Non-ASCII check

`sed -n '1,107p' c12-rust-verification-loop.txt | grep -P '[^\x00-\x7F]'` matched only line 1 — the window
carries a single em dash (—, U+2014, shown `M-bM-^@M-^T` under `cat -A`) on line 1. No other non-ASCII
byte appears in the file. No line carries trailing whitespace (confirmed via `cat -A`, which shows a
single `$` line-terminator per line and no trailing spaces/tabs).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

All 107 lines of `c12-rust-verification-loop.txt` (6,875 B / 107 L, tracked and clean, blob
`4bc8a784…`) are quoted verbatim above. The record is the criterion-12 Rust verification-loop evidence for
session 24 (refreshed after the MSRV toolchain fix): comment lines covering the approved-1.85.0
toolchain contract, the dependency snapshot (pyo3 0.29.3, serde 1.0.230, Cargo.lock hash), the input-hash
block, the versions/host, the sequential commands, the all-exit-0 results, the output detail (clippy
`Finished `dev` profile`, the machete "Good job!" line with its apostrophe), the maturin-built native
binding provenance, `11 passed in 1.38s` for the Python/native parity run, the `flat_slots()` source note,
the raw-log locations, the previous-canonical-file reference, and the closing `C12-VERDICT=PASS`. The
only non-ASCII byte in the file is the em dash (U+2014) on line 1; no line carries trailing whitespace.
