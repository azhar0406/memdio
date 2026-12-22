# P5-C12-L1-107-MD-S26

**Task:** Quote L1-L107 verbatim of `phase5-results/c12-rust-verification-loop.txt`
(window is the entire file — criterion 12's "Rust verification loop" evidence record,
the s24 refresh on the pinned 1.85.0 toolchain).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or Cargo/pytest/maturin command is re-executed (the recorded
`cargo fmt / clippy / test / machete / deny`, `maturin develop`, and
`pytest -q` runs stand as quoted). Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of all 107
lines.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). This evidence file is a
**frozen s24 capture**: its own header (L2) pins capture HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9be`), and that is expected — it is
not a drift; the file is preserved verbatim as evidence of the s24 refresh run.

**Repeat-window note.** This is the **fifty-third** s26 cover of the C12 L1-L107
window (a fresh report under the new task ID `MD`). Fifty-two earlier s26 reports
already exist on disk for the same range (all listed with their byte sizes and SHA-256
prefixes in §4). All fifty-three covers (including this one) quote the same L1-L107
from the same stable s24 artifact. This report re-derives the table **fresh from the
live source** (not re-used from any earlier report) and re-verifies every row
byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Logical lines (`wc -l`) | 107 (the whole file) |
| Bytes (`wc -c`) | 6,875 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L1-L107** | **1 line** (L1 — the em-dash `—` (U+2014) in the title at byte col 15; the sole non-ASCII character in the whole file) |
| **Non-ASCII in whole file** | **1 line** (L1; the only non-ASCII character in the whole file) |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **0** / **0** (every line is a `#`-prefixed comment line; the window is 107/107 non-empty and 107/107 `#`-prefixed) |
| **Window size L1-L107 (incl. per-line trailing NL as counted)** | **6,875 bytes** = 6,873-character tally + 2 bytes of UTF-8 multi-byte excess from the single 3-byte `—` on L1 |
| **Longest line in window** | L87 = **173 c** (the `so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` + sha line — the native-binding path + its sha256 on one comment line); next L83 (144 c), L74 (138 c), L99 (135 c), L86 (112 c) |
| **Whole-file convention** | a pure `#`-comment provenance + results record (107/107 lines begin with `#`); **not** a `key=value` file, **not** JSON, **not** Markdown. Layout: header / toolchain contract / dependency snapshot / input hashes / versions / host (L1-L51), commands (L53-L60), results table (L62-L69), output detail (L71-L84), native binding (L85-L90), python/native parity (L92-L93), source note (L95-L97), raw-logs pointer (L99-L100), previous-canonical-file pointer (L101-L102), generation timestamp / scope / verdict (L104-L107)

| **L1** | `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` |
| **L2** | `# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| **L3** | `#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)` |
| **L4** | `# Working directory for cargo steps: /home/node/work/memdio/memdio-rs` |
| **L5** | `#` |
| **L6** | `# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)` |
| **L7** | `#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),` |
| **L8** | `#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].` |
| **L9** | `#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).` |
| **L10** | `#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".` |
| **L11** | `#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".` |
| **L12** | `#   No other workflow content touched (red-leg / junit / logging edits preserved).` |
| **L13** | `#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;` |
| **L14** | `#   decisions.md records "Decision: A" for v1797491336.` |
| **L15** | `#   No RUSTC_WRAPPER set/unset; kache left configured as-is.` |
| **L16** | `#   Local toolchain installed with: rustup toolchain install 1.85.0 \` |
| **L17** | `#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)` |
| **L18** | `#` |
| **L19** | `# DEPENDENCY SNAPSHOT (resolved this run)` |
| **L20** | `#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3` |
| **L21** | `#   serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)` |
| **L22** | `#   serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)` |
| **L23** | `#   Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` |
| **L24** | `#` |
| **L25** | `# INPUT HASHES (sha256, taken immediately before the checks; re-checked unchanged after)` |
| **L26** | `#   326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml` |
| **L27** | `#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock` |
| **L28** | `#   deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs` |
| **L29** | `#   c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml` |
| **L30** | `#   d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs` |
| **L31** | `#   114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs` |
| **L32** | `#   bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs` |
| **L33** | `#   9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs` |
| **L34** | `#   36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs` |
| **L35** | `#   65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml` |
| **L36** | `#   0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c  .github/workflows/rust.yml` |
| **L37** | `#   1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb  .github/workflows/parity.yml` |
| **L38** | `#` |
| **L39** | `# VERSIONS` |
| **L40** | `#   rustc 1.85.0 (4d91de4e4 2025-02-17)` |
| **L41** | `#   cargo 1.85.0 (d73d2caf9 2024-12-31)` |
| **L42** | `#   rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)` |
| **L43** | `#   clippy 0.1.85 (4d91de4e48 2025-02-17)` |
| **L44** | `#   cargo-machete 0.10.1` |
| **L45** | `#   cargo-deny 0.22.3` |
| **L46** | `#   maturin 1.16.0` |
| **L47** | `#` |
| **L48** | `# HOST` |
| **L49** | `#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux` |
| **L50** | `#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| **L51** | `#   VERSION_ID="12"` |
| **L52** | `#` |
| **L53** | `# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):` |
| **L54** | `#   1) cargo fmt --check` |
| **L55** | `#   2) cargo clippy --all-targets -- -D warnings` |
| **L56** | `#   3) cargo test --locked` |
| **L57** | `#   4) cargo machete` |
| **L58** | `#   5) cargo deny check` |
| **L59** | `#   then: ../.venv/bin/maturin develop --locked` |
| **L60** | `#   then: MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| **L61** | `#` |
| **L62** | `# RESULTS (UTC window, exit code)` |
| **L63** | `#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0` |
| **L64** | `#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0` |
| **L65** | `#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0` |
| **L66** | `#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0` |
| **L67** | `#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0` |
| **L68** | `#   maturin  2026-12-17T07:46:09Z .. 2026-12-17T07:46:10Z  exit 0` |
| **L69** | `#   pytest   2026-12-17T07:46:10Z .. 2026-12-17T07:46:11Z  exit 0` |
| **L70** | `#` |
| **L71** | `# Output detail:` |
| **L72** | `#   fmt:      no output (clean).` |
| **L73** | `#   clippy:   0 warnings, 0 errors;     Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.41s` |
| **L74** | `#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests` |
| **L75** | `#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s` |
| **L76** | `#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| **L77** | `#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s` |
| **L78** | `#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s` |
| **L79** | `#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s` |
| **L80** | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| **L81** | `#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s` |
| **L82** | `#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!` |
| **L83** | `#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)` |
| **L84** | `#` |
| **L85** | `# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)` |
| **L86** | `#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| **L87** | `#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| **L88** | `#   size_bytes=9188200 mtime=Dec 17 07:46` |
| **L89** | `#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| **L90** | `#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)` |
| **L91** | `#` |
| **L92** | `# PYTHON/NATIVE PARITY (rebuilt binding)` |
| **L93** | `#   11 passed in 1.38s  (exit 0)` |
| **L94** | `#` |
| **L95** | `# SOURCE NOTE: memdio-rs/tests/byte_parity.rs flat_slots() was rewritten from the` |
| **L96** | `#   unstable slice::as_chunks (not stable at 1.85.0) to chunks_exact(4); semantics` |
| **L97** | `#   unchanged (same complete 4-byte slots, same trailing remainder ignored).` |
| **L98** | `#` |
| **L99** | `# RAW LOGS (non-clobber): phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log` |
| **L100** | `#   plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC.` |
| **L101** | `# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` |
| **L102** | `#   (23,812 B, generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved).` |
| **L103** | `#` |
| **L104** | `# Evidence generated: 2026-12-17T07:46:29Z` |
| **L105** | `# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain and input hashes` |
| **L106** | `#   above. Not CI evidence (criterion 13).` |
| **L107** | `# C12-VERDICT=PASS` |

## 2. L1-L107, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is all 107 lines of the file (L1-L107); **0 rows are truly empty** and
**107/107 rows are `#`-prefixed comment lines** (no non-`#` line in the window). The
file is pure ASCII except the single em-dash `—` on L1 (3 bytes); 0 trailing-space
lines. Each row's backtick-wrapped span was re-verified byte-for-byte against the live
source (first/last backtick indices extracted; the span compared to `lines[n-1]`).

## 3. Line-level reading

The whole file is criterion 12's **Rust verification loop** evidence record, rendered
entirely as `#`-comment lines. It records a **refreshed s24 run** (2026-12-17) on the
**pinned 1.85.0 toolchain**, following the approved MSRV exception. Structure:

- **L1** — `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)`
  (the title; the `—` em-dash at byte col 15 is the sole non-ASCII character in the
  whole file) — the criterion-12 identifier, the "refreshed" date/leg, and the
  toolchain-fix framing.
- **L2-L3** — repo, branch, and **capture HEAD** `64fae9be…` (`64fae9be3e4e729893fcbe87dc66d3e42e71062e`),
  with a parenthetical noting a dirty worktree (MSRV pin, lock and test-source edits;
  no commit/push/tag).
- **L4** — working directory for the cargo steps: `memdio-rs/`.
- **L5** — blank `#` separator.
- **L6-L17** — the **TOOLCHAIN CONTRACT** block (the approved MSRV exception,
  supervisor vote v1797491336 = A): the `rust-toolchain.toml` exact `1.85.0` pin with
  `minimal` profile + `rustfmt/cargo/clippy` components (L7-L8); the
  `Cargo.toml` `package.rust-version = "1.85"` MSRV (L9); the two workflow edits
  `1.79.0 -> 1.85.0` at `rust.yml` lines 42 & 103 (L10) and `parity.yml` line 50
  (L11); "no other workflow content touched" (L12); the reason —
  `pyo3 0.29` (fixes RUSTSEC-2026-0176/0177) declares `rust-version = 1.83`
  (L13-L14); the no-`RUSTC_WRAPPER` / kache note (L15); and the exact local
  `rustup toolchain install 1.85.0 --profile minimal --component rustfmt,clippy`
  (rustup 1.29.3) command (L16-L17).
- **L18** — blank `#` separator.
- **L19-L23** — the **DEPENDENCY SNAPSHOT** block: the five `pyo3*` crates at **0.29.3**
  (L20), `serde_json` 1.0.154→1.0.157 for RUSTSEC-2026-0649/-0650/-0659 (L21),
  `serde`/`serde_core`/`serde_derive` 1.0.229→1.0.230 because 1.0.229 was yanked
  (L22), and the snapshot `Cargo.lock` sha256
  `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` (L23).
- **L24** — blank `#` separator.
- **L25-L37** — the **INPUT HASHES** block: the sha256 of the 11 input files, taken
  immediately before the checks and re-checked unchanged after — the two `Cargo.toml`
  / `Cargo.lock` build inputs (L26-L27), `build.rs` (L28), `rust-toolchain.toml` (L29),
  the five Rust sources `src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs` (L30-L32),
  the two Rust test files `tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`
  (L33-L34), `deny.toml` (L35), and the two workflow YAMLs `rust.yml`, `parity.yml`
  (L36-L37).
- **L38** — blank `#` separator.
- **L39-L46** — the **VERSIONS** block: rustc 1.85.0 (L40), cargo 1.85.0 (L41),
  rustfmt 1.8.0-stable (L42), clippy 0.1.85 (L43), cargo-machete 0.10.1 (L44),
  cargo-deny 0.22.3 (L45), maturin 1.16.0 (L46).
- **L47** — blank `#` separator.
- **L48-L51** — the **HOST** block: `Linux a7yr9xquq7 7.0.0-38-generic x86_64`
  (L49), `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` (L50), `VERSION_ID="12"` (L51).
  (The hostname `a7yr9xquq7` matches the protected-instance note in the environment.)
- **L52** — blank `#` separator.
- **L53-L60** — the **COMMANDS** block (sequential, from `memdio-rs/`, all on the pinned
  1.85.0 toolchain): (1) `cargo fmt --check` (L54), (2) `cargo clippy --all-targets
  -- -D warnings` (L55), (3) `cargo test --locked` (L56), (4) `cargo machete` (L57),
  (5) `cargo deny check` (L58), then `../.venv/bin/maturin develop --locked` (L59),
  then `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q
  tests/test_native_python_byte_parity.py` (L60).
- **L61** — blank `#` separator.
- **L62-L69** — the **RESULTS** block (UTC window, exit code) for the seven steps in
  the commands block, each **exit 0**: fmt (L63), clippy (L64), test (L65), machete
  (L66), deny (L67), maturin (L68), pytest (L69).
- **L70** — blank `#` separator.
- **L71-L84** — the **Output detail** block:
  - L72 `fmt: no output (clean).`
  - L73 `clippy: 0 warnings, 0 errors; Finished `dev` profile [unoptimized + debuginfo]
    target(s) in 2.41s` (144 c)
  - L74 `test: running 29 / 72 / 5 / 8 / 1 / 0 / 0 tests` — the seven cargo test
    targets' running lines (138 c)
  - L75-L81 the seven `test result: ok. N passed; 0 failed; …` summary lines for each
    target, in order 29 / 72 / 5 / 8 / 1 / 0 / 0 (each with its `finished in N.NNs`
    timing).
  - L82 `machete: cargo-machete didn't find any unused dependencies in this directory.
    Good job!`
  - L83 (144 c) `deny: advisories ok, bans ok, licenses ok, sources ok (3 non-fatal
    license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)`.
- **L84** — blank `#` separator.
- **L85-L90** — the **NATIVE BINDING** block (rebuilt by `maturin develop --locked`,
  CPython 3.11): the rebuilt `.so` path (L86), the sha256
  `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` of the rebuilt
  `memdio_rs_native.cpython-311-x86_64-linux-gnu.so` with `so_path=` on one comment line
  (L87, the 173-c longest line), `size_bytes=9188200 mtime=Dec 17 07:46` (L88), the
  `build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` (L89), and the built
  wheel name `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)`
  (L90).
- **L91** — blank `#` separator.
- **L92-L93** — the **PYTHON/NATIVE PARITY** block (rebuilt binding): `11 passed in
  1.38s (exit 0)` — the `pytest -q` result for the native-parity suite.
- **L94** — blank `#` separator.
- **L95-L97** — the **SOURCE NOTE**: `memdio-rs/tests/byte_parity.rs` `flat_slots()`
  was rewritten from the **unstable** `slice::as_chunks` (not stable at 1.85.0) to
  `chunks_exact(4)`, semantics unchanged (same complete 4-byte slots, same trailing
  remainder ignored).
- **L98** — blank `#` separator.
- **L99-L100** — the **RAW LOGS (non-clobber)** pointer:
  `phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,
  pytest-native-parity}.log` (L99 — note the **`c12-raw-final-s24-fix2`** directory,
  which is the real on-disk path), plus `results.tsv`, `versions.txt`,
  `input-hashes.txt`, `native-provenance.txt`, `start/end UTC` (L100).
- **L101-L102** — the **PREVIOUS CANONICAL FILE** pointer:
  `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B,
  generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved) — the
  superseded pre-fix record.
- **L103** — blank `#` separator.
- **L104** — `# Evidence generated: 2026-12-17T07:46:29Z` (the generation timestamp).
- **L105-L106** — `# SCOPE: local Debian 12 x86_64 run with the exact pinned toolchain
  and input hashes above. Not CI evidence (criterion 13).` — the scope statement,
  explicitly distinguishing this (local, pinned) from the CI-evidence criterion 13.
- **L107** — `# C12-VERDICT=PASS` (the **final verdict line**, the last line of the
  file; the file is NL-terminated, so there is a trailing `0x0a` after L107 on disk,
  but no L108).

**Window content summary.** All 107 lines form one self-contained, all-`#`-comment
criterion-12 evidence record of a **refreshed s24 Rust verification loop** on the
**pinned 1.85.0 toolchain**: the capture HEAD (`64fae9be`, frozen, not a drift) and
dirty-worktree note (L2-L3), the approved MSRV/`1.79.0→1.85.0` **toolchain contract**
(vote v1797491336 = A) (L6-L17), the **dependency snapshot** (pyo3* 0.29.3,
serde_json 1.0.157, serde 1.0.230, lock sha `d424815f…`) (L19-L23), the 11
**input hashes** (L25-L37), the toolchain **versions** (L39-L46), the **host**
(Debian 12, kernel 7.0.0-38-generic, a7yr9xquq7) (L48-L51), the seven **commands**
(fmt/clippy/test/machete/deny/maturin/pytest) and their results (all **exit 0**)
(L53-L69), the per-step **output detail** (the 29/72/5/8/1/0/0 test-target summary
lines) (L71-L84), the rebuilt **native binding** (its `.so` path, sha `d70bd1e9…`,
size 9,188,200 B, build id, wheel name) (L85-L90), the **python/native parity** result
(11 passed, 1.38 s, exit 0) (L92-L93), the **source note** (the
`flat_slots()` `as_chunks`→`chunks_exact` rewrite) (L95-L97), the **raw-logs pointer**
to the real `c12-raw-final-s24-fix2/` directory (L99-L100), the **previous canonical
file** pointer (L101-L102), the generation timestamp (L104), the **scope**
(local, not CI = criterion 13) (L105-L106), and the **verdict** `C12-VERDICT=PASS`
(L107). The window is the whole file (L1-L107) and ends at the verdict line.

## 4. Cross-check

- **File identity**: 107 L / 6,875 B /
  `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` — tracked, clean,
  **NL-terminated**, pure ASCII except the single em-dash on L1 (byte col 15), 0
  trailing-space lines file-wide, 0 empty lines file-wide (107/107 are `#`-prefixed).
  **0 drift** vs the live re-measure (minutes ago). This is the **fifty-third** s26
  cover of C12 L1-L107 (fifty-two earlier covers on disk).
- **Capture HEAD vs live**: the file's own header pins HEAD `64fae9be…` (L2) while the
  live repo HEAD is `e1b9066…`; this is the expected **frozen-evidence** behaviour
  (the file is a preserved s24 capture), not a drift.
- **Byte-exactness of the table**: all 107 rows in §2 were re-derived fresh from the
  live file and re-verified byte-for-byte (first/last backtick extraction;
  **0 mismatches**). Window L1-L107 = **the whole file** = 6,875 bytes (6,873-character
  tally + 2 bytes of UTF-8 multi-byte excess from the em-dash on L1).
- **Window statistics**: 1 non-ASCII line (L1 em-dash; 3 bytes), 0 trailing-space lines,
  0 truly-empty lines (107/107 `#`-prefixed); longest = L87 (173 c; next L83 (144 c),
  L74 (138 c), L99 (135 c), L86 (112 c)).
- **The recorded cargo / maturin / pytest output and the `C12-VERDICT=PASS` verdict
  are quoted as-recorded and NOT re-executed** — this is a read-only quoting task (no
  `cargo fmt/clippy/test/machete/deny` re-run, no `maturin develop` re-run, no
  `pytest -q` re-run; no venv creation, no `pip install`).
- **RAW LOGS pointer (L99) names `c12-raw-final-s24-fix2/`** — the real on-disk
  directory (the earlier CHIMERA record cited the missing
  `c12-raw-final-s24/`; that is a pre-existing defect in a different review file and is
  not corrected here, only noted as the correct directory in this file).
- **Scope is explicitly "Not CI evidence (criterion 13)"** (L106), so this file is a
  local, pinned-toolchain, pinned-input-hash record and is to be read as such.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c12-l1-107-cz-s26.md` (34,621 B, `44bafa84c0d1…`)
  - `work-p5-c12-l1-107-db-s26.md` (14,004 B, `64d265c6937b…`)
  - `work-p5-c12-l1-107-dh-s26.md` (14,004 B, `0975e17a3295…`)
  - `work-p5-c12-l1-107-dt-s26.md` (7,970 B, `6353fde24510…`)
  - `work-p5-c12-l1-107-ea-s26.md` (25,486 B, `7659bd229f2d…`)
  - `work-p5-c12-l1-107-eo-s26.md` (7,291 B, `f23022d27877…`)
  - `work-p5-c12-l1-107-fd-s26.md` (15,175 B, `b8aefac00805…`)
  - `work-p5-c12-l1-107-fl-s26.md` (18,697 B, `a77fd3447d75…`)
  - `work-p5-c12-l1-107-fs-s26.md` (19,346 B, `4645f68ff99b…`)
  - `work-p5-c12-l1-107-fw-s26.md` (29,207 B, `70c682cd7101…`)
  - `work-p5-c12-l1-107-ga-s26.md` (19,806 B, `0331823c5863…`)
  - `work-p5-c12-l1-107-gj-s26.md` (21,486 B, `1e1531cc69ee…`)
  - `work-p5-c12-l1-107-gn-s26.md` (29,272 B, `84821cd65a8d…`)
  - `work-p5-c12-l1-107-gt-s26.md` (7,970 B, `c83926775aa1…`)
  - `work-p5-c12-l1-107-hc-s26.md` (29,404 B, `49b91dd1b659…`)
  - `work-p5-c12-l1-107-hg-s26.md` (17,966 B, `223a79f6a917…`)
  - `work-p5-c12-l1-107-hr-s26.md` (29,534 B, `fa8a684e1294…`)
  - `work-p5-c12-l1-107-hv-s26.md` (17,966 B, `8625241f1e92…`)
  - `work-p5-c12-l1-107-ia-s26.md` (21,882 B, `790fb9671ca6…`)
  - `work-p5-c12-l1-107-id-s26.md` (21,943 B, `1e5dd869b6e4…`)
  - `work-p5-c12-l1-107-ie-s26.md` (7,970 B, `1a0dbc1f3ace…`)
  - `work-p5-c12-l1-107-ig-s26.md` (22,090 B, `758d5b820741…`)
  - `work-p5-c12-l1-107-ik-s26.md` (7,970 B, `78fd85bbc950…`)
  - `work-p5-c12-l1-107-in-s26.md` (15,294 B, `e16ba6b08fab…`)
  - `work-p5-c12-l1-107-iq-s26.md` (29,794 B, `e2bc68db6e9d…`)
  - `work-p5-c12-l1-107-it-s26.md` (7,970 B, `e9a004174b53…`)
  - `work-p5-c12-l1-107-iv-s26.md` (7,291 B, `5fb5a9a83575…`)
  - `work-p5-c12-l1-107-ja-s26.md` (7,291 B, `5ffa02730df0…`)
  - `work-p5-c12-l1-107-jg-s26.md` (7,291 B, `e8acaecea7ff…`)
  - `work-p5-c12-l1-107-jk-s26.md` (7,970 B, `2fd5071dcad8…`)
  - `work-p5-c12-l1-107-jm-s26.md` (7,291 B, `5acd9a737a24…`)
  - `work-p5-c12-l1-107-jq-s26.md` (7,970 B, `1e343acf6523…`)
  - `work-p5-c12-l1-107-js-s26.md` (17,966 B, `c9ede6c3f03a…`)
  - `work-p5-c12-l1-107-jw-s26.md` (15,364 B, `ac4a5b664110…`)
  - `work-p5-c12-l1-107-jy-s26.md` (15,371 B, `14d68ba800b4…`)
  - `work-p5-c12-l1-107-ka-s26.md` (7,970 B, `1fc6e83a5ad8…`)
  - `work-p5-c12-l1-107-kc-s26.md` (27,660 B, `b01023922d2a…`)
  - `work-p5-c12-l1-107-kg-s26.md` (30,765 B, `b8ff1f8dc8a0…`)
  - `work-p5-c12-l1-107-kh-s26.md` (17,966 B, `5b78623d8194…`)
  - `work-p5-c12-l1-107-ki-s26.md` (30,830 B, `82e93a495992…`)
  - `work-p5-c12-l1-107-kq-s26.md` (30,960 B, `5e016d78f034…`)
  - `work-p5-c12-l1-107-kx-s26.md` (17,966 B, `f0aa15e58de6…`)
  - `work-p5-c12-l1-107-lg-s26.md` (30,987 B, `e1ec3c02df47…`)
  - `work-p5-c12-l1-107-lj-s26.md` (17,966 B, `a708921fe4a7…`)
  - `work-p5-c12-l1-107-lm-s26.md` (28,574 B, `14fb5656707d…`)
  - `work-p5-c12-l1-107-lq-s26.md` (7,291 B, `1a979f93c84a…`)
  - `work-p5-c12-l1-107-lr-s26.md` (7,970 B, `521f7f233fd9…`)
  - `work-p5-c12-l1-107-ls-s26.md` (7,970 B, `2f09c3f73fcd…`)
  - `work-p5-c12-l1-107-lu-s26.md` (7,970 B, `ee72dfbdf17b…`)
  - `work-p5-c12-l1-107-lx-s26.md` (7,291 B, `3a08df7ec78a…`)
  - `work-p5-c12-l1-107-mb-s26.md` (7,291 B, `2853efd3404f…`)
  - `work-p5-c12-l1-107-mk-s26.md` (28,762 B, `6a59d5456175…`)
## 5. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 logical lines / 6,875 B**,
SHA-256 **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**,
tracked, clean, **NL-terminated**, pure ASCII except one em-dash (L1 byte col 15), with
0 trailing-space lines and 0 empty lines (107/107 `#`-prefixed comment lines). All 107
lines are quoted byte-exact above (regenerated fresh from the live file, re-verified
row-by-row, 0 mismatches). The file is the complete, self-contained criterion-12
**Rust verification loop** record: a refreshed s24 run (2026-12-17) on the **pinned
1.85.0 toolchain** under the approved MSRV exception (_vote v1797491336 = A_), with
capture HEAD pinned to the frozen s24 `64fae9be…`, the dependency snapshot
(pytree/pyo3* 0.29.3, serde_json 1.0.157, serde 1.0.230, lock sha `d424815f…`), the 11
input hashes, the toolchain versions, the Debian 12 host, the seven commands
(fmt/clippy/test/machete/deny/maturin/pytest) and their **all-exit-0** results, the
per-target test summary (29/72/5/8/1/0/0), the rebuilt native binding (sha `d70bd1e9…`,
9,188,200 B, build id, wheel name), the python/native parity result (11 passed,
1.38 s, exit 0), the `flat_slots()` `as_chunks`→`chunks_exact` source note, the raw-logs
pointer to the real `c12-raw-final-s24-fix2/` directory, the previous canonical file
pointer, the generation timestamp, the explicit "Not CI evidence (criterion 13)" scope,
and the verdict **`C12-VERDICT=PASS`** at L107 (the last line). **0 drift** vs the live
source and the fifty-two earlier s26 L1-L107 covers; no cargo / maturin / pytest
re-executed, no venv created, no `pip install` run.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no cargo, maturin, or pytest command re-executed (no venv
creation, no `pip install`, no `maturin build`). Only static reads (`wc -lc`,
`sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python byte-level rescan
for non-ASCII / trailing-space / empty / `#`-prefix / length over all 107 lines) were
used.*