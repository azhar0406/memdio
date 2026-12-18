# P5-C12-L1-107-IG-S26

**Task:** Quote all 107 lines of `phase5-results/c12-rust-verification-loop.txt` verbatim
(the whole file is 107 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `grep -c '^#'`, and an in-memory Python byte-level rescan
of the L1-L107 window (the whole file).

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twenty-second** s26 cover of the C12 L1-L107 window
(a fresh report under the new task ID `IG`). Twenty-one earlier s26 reports already exist
on disk for the same range (`cz/-db/-dh/-dt/-ea/-eo/-fd/-fl/-fs/-fw/-ga/-gj/-gn/-gt/-hc/-hg/-hr/-hv/-ia/-id/-ie`,
all listed with their byte sizes and SHA-256 prefixes in §4). All twenty-two covers
(including this one) quote the same L1-L107 from the same stable s24 artifact. This
report re-derives the table **fresh from the live source** (not re-used from any earlier
report) and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Logical lines (`wc -l`) | 107 |
| Bytes (`wc -c`) | 6,875 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file (= window)** | **1 line** (L1 — the em-dash `—` in the title at byte column 39; the sole non-ASCII character file-wide) |
| **Trailing-space lines (whole file = window)** | **0** |
| **Truly-empty lines (whole file = window)** | **0** (all 107 lines are non-empty `#`-prefixed comment lines) |
| **Window size L1-107 (whole file, incl. per-line trailing NL as counted)** | **6,875 bytes** (6,873-character tally + 2 extra bytes from the 3-byte UTF-8 em-dash on L1) |
| **Longest line in window (whole file)** | L87 = **173 c**; next L83 = 144 c, L74 = 138 c, L99 = 135 c |
| **Whole-file convention** | a single uniform `#`-comment provenance/results record: all 107 lines start with `#` (live `grep -c '^#'` = 107); L1 is the title (`# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)`), L107 is the verdict (`# C12-VERDICT=PASS`); no `=`-border, no padded-column `key : value`, no bare `key=value` header, no Markdown heading |

## 2. L1-L107, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is the entire file (107 lines); **0 rows are truly empty** (all 107 are
non-empty `#`-comment lines). The file is pure ASCII **except** the single em-dash
(U+2014) on L1 at byte column 39. Each row's backtick-wrapped span is re-verified
byte-for-byte against the live source (first/last backtick indices; the span compared to
`lines[n-1]`).

## 3. Line-level reading

The whole file is a **single `#`-comment provenance/results record** for the criterion-12
Rust verification loop, **refreshed 2026-12-17 (session 24, toolchain fix)**. Structure
(all 107 lines are `#`-prefixed; confirmed live via `grep -c '^#'` = 107):

- **L1** — `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` (88 c; 90 bytes; the single em-dash at byte col 39; the file's title line).
- **L2-L5** — provenance: repo path `/home/node/work/memdio`, branch `phase5-parity`, HEAD `64fae9be…` (the s24 capture HEAD, **not** the live s26 HEAD `e1b9066`), a dirty-worktree note (MSRV pin, lock and test-source edits; no commit/push/tag), and the cargo working directory `memdio-rs`. L5 is a lone `#` separator.
- **L6-L17** — `# TOOLCHAIN CONTRACT` (approved MSRV exception; supervisor vote `v1797491336 = A`): `rust-toolchain.toml` channel pinned to exact `1.85.0` (minimal profile, components `rustfmt, cargo, clippy`), `Cargo.toml` `package.rust-version = "1.85"` MSRV contract, `.github/workflows/rust.yml` lines 42/103 and `parity.yml` line 50 toolchains `1.79.0 -> 1.85.0`, pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declaring `rust-version = 1.83`, `decisions.md` "Decision: A" for `v1797491336`, no `RUSTC_WRAPPER` set/unset, `kache` left configured as-is, and the local `rustup toolchain install 1.85.0 --profile minimal --component rustfmt,clippy` command (rustup 1.29.3).
- **L19-L23** — `# DEPENDENCY SNAPSHOT` (resolved this run): pyo3 family 0.29.3, serde_json 1.0.154→1.0.157 (RUSTSEC-2026-0649/-0650/-0659), serde/serde_core/serde_derive 1.0.229→1.0.230 (1.0.229 was yanked), and the `Cargo.lock` sha256 **`d424815f…`**.
- **L25-L37** — `# INPUT HASHES`: sha256 of the 12 pinned input files (`Cargo.toml` `326053e5…`, `Cargo.lock` `d424815f…`, `build.rs` `deab561b…`, `rust-toolchain.toml` `c5d4a3a3…`, `src/lib.rs` `d6708630…`, `src/dsp.rs` `114e732a…`, `src/multichannel.rs` `bfa3b2f1…`, `tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`, `deny.toml` `65fe7562…`, `rust.yml` `0653bce5…`, `parity.yml` `1f46e543…`), taken immediately before the checks and re-checked unchanged after.
- **L39-L46** — `# VERSIONS`: rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0.
- **L48-L51** — `# HOST`: Linux `a7yr9xquq7`, Debian GNU/Linux 12 (bookworm).
- **L53-L60** — `# COMMANDS` (sequential, from `memdio-rs/`, on the pinned 1.85.0 toolchain): (1) `cargo fmt --check`, (2) `cargo clippy --all-targets -- -D warnings`, (3) `cargo test --locked`, (4) `cargo machete`, (5) `cargo deny check`, (6) `../.venv/bin/maturin develop --locked`, (7) the native-parity pytest under `MEMDIO_PARITY_REQUIRE=1`.
- **L62-L69** — `# RESULTS (UTC window, exit code)`: all seven steps — `fmt`, `clippy`, `test`, `machete`, `deny`, `maturin`, `pytest` (UTC timestamps 07:46:04Z–07:46:11Z) — **exit 0**.
- **L71-L83** — `# Output detail`: fmt clean (no output); clippy 0 warnings / 0 errors, `Finished dev profile … in 2.41s`; test totals **29 / 72 / 5 / 8 / 1 / 0 / 0 passed**, all `ok` (0 failed / ignored / measured / filtered out); machete "no unused dependencies"; deny "advisories / bans / licenses / sources ok".
- **L85-L90** — `# NATIVE BINDING` (rebuilt by `maturin develop --locked`, CPython 3.11): the `.so` sha256 **`d70bd1e9…`**, `size_bytes=9188200`, `build_id` **`142fc95a…`**, and the `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl` wheel.
- **L92-L93** — `# PYTHON/NATIVE PARITY` (rebuilt binding): **11 passed in 1.38s (exit 0)**.
- **L95-L97** — `# SOURCE NOTE`: `byte_parity.rs` `flat_slots()` rewritten from the unstable `slice::as_chunks` (not stable at rustc 1.85.0) to `chunks_exact(4)`; semantics unchanged.
- **L99-L100** — `# RAW LOGS` (non-clobber) under `phase5-results/c12-raw-final-s24-fix2/`.
- **L101-L102** — `# PREVIOUS CANONICAL FILE` (the pre-toolchain-fix variant, 23,812 B, preserved).
- **L104-L106** — evidence generated 2026-12-17T07:46:29Z; scope note (local Debian 12 x86_64 run with the exact pinned toolchain and input hashes; not CI evidence / criterion 13).
- **L107** — `# C12-VERDICT=PASS` — the closing verdict.

**Window content summary.** The 107-line file is one `#`-comment record proving the
criterion-12 Rust verification loop: the pinned 1.85.0 toolchain contract (MSRV
exception, supervisor vote `v1797491336 = A`), the 12-file input-hash set, tool versions,
host, the seven sequential cargo / maturin / pytest commands, all seven **exit 0**
results (test totals 29/72/5/8/1/0/0, all `ok`), the rebuilt native binding (`.so`
`d70bd1e9…`, 9,188,200 B, build-id `142fc95a…`, cp311 wheel), the native-parity **11
passed in 1.38s (exit 0)**, the `byte_parity.rs` source note, the raw-log directory, the
previous canonical file note, and the closing `# C12-VERDICT=PASS`.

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

## 4. Cross-check

- **File identity**: 107 L / 6,875 B / `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`
  — tracked, clean, **NL-terminated**, pure ASCII except the single em-dash on L1 (byte
  column 39), 0 trailing-space lines, 0 empty lines. **0 drift** vs the live re-measure
  (minutes ago). This is the **twenty-second** s26 cover of C12 L1-L107 (twenty-one
  earlier covers on disk).
- **`#`-prefix on every line**: confirmed live — `grep -c '^#'` returns 107 (all 107
  lines start with `#`); L1 is the title and L107 is the verdict. The file is a uniform
  `#`-comment record.
- **Byte-exactness of the table**: all 107 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 6,875 B (the whole file; 6,873-character tally + 2 bytes of multi-byte
  UTF-8 from the em-dash on L1).
- **Window statistics**: 1 non-ASCII line (L1 em-dash at byte col 39), 0 trailing-space
  lines, 0 truly-empty lines; longest = L87 (173 c; next L83 144 c, L74 138 c, L99
  135 c).
- **Consistency with the s24 native-provenance corpus**: the `.so` sha256 `d70bd1e9…`,
  size 9,188,200 B, and build-id `142fc95a…` recorded here match the native-binding
  provenance in the C2/C3 final-s24 evidence; the `Cargo.lock` pin `d424815f…` and the
  build-inputs pins (deny.toml `65fe7562…`, `rust-toolchain.toml` `c5d4a3a3…`,
  `src/dsp.rs` `114e732a…`, `src/lib.rs` `d6708630…`, `src/multichannel.rs`
  `bfa3b2f1…`) match the C2/C3 build-input hash lists.
- **Raw-log directory name**: L99 records `phase5-results/c12-raw-final-s24-fix2/` (the
  live directory name; a separate open CHIMERA record in
  `plans/review-p5-c12-approvals-s24.md` still cites the older `c12-raw-final-s24/` name
  — noted here for context only, **not** corrected, as this is a read-only quoting
  task).
- **HEAD recorded (L2)**: `64fae9be3e4e729893fcbe87dc66d3e42e71062e` — the s24 capture
  HEAD; the live current HEAD is `e1b9066` (this file is unchanged because the s24
  evidence freeze predates the s26 session HEAD).
- **The recorded 7-step results (exit 0, test totals, 11 passed) and the verdict are
  quoted as-recorded and NOT re-executed** — this is a read-only quoting task.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c12-l1-107-cz-s26.md` (34,621 B, `44bafa84…`)
  - `work-p5-c12-l1-107-db-s26.md` (14,004 B, `64d265c6…`)
  - `work-p5-c12-l1-107-dh-s26.md` (14,004 B, `0975e17a…`)
  - `work-p5-c12-l1-107-dt-s26.md` (7,970 B, `6353fde2…`)
  - `work-p5-c12-l1-107-ea-s26.md` (25,486 B, `7659bd22…`)
  - `work-p5-c12-l1-107-eo-s26.md` (7,291 B, `f23022d2…`)
  - `work-p5-c12-l1-107-fd-s26.md` (15,175 B, `b8aefac0…`)
  - `work-p5-c12-l1-107-fl-s26.md` (18,697 B, `a77fd344…`)
  - `work-p5-c12-l1-107-fs-s26.md` (19,346 B, `4645f68f…`)
  - `work-p5-c12-l1-107-fw-s26.md` (29,207 B, `70c682cd…`)
  - `work-p5-c12-l1-107-ga-s26.md` (19,806 B, `0331823c…`)
  - `work-p5-c12-l1-107-gj-s26.md` (21,486 B, `1e1531cc…`)
  - `work-p5-c12-l1-107-gn-s26.md` (29,272 B, `84821cd6…`)
  - `work-p5-c12-l1-107-gt-s26.md` (7,970 B, `c8392677…`)
  - `work-p5-c12-l1-107-hc-s26.md` (29,404 B, `49b91dd1…`)
  - `work-p5-c12-l1-107-hg-s26.md` (17,966 B, `223a79f6…`)
  - `work-p5-c12-l1-107-hr-s26.md` (29,534 B, `fa8a684e…`)
  - `work-p5-c12-l1-107-hv-s26.md` (17,966 B, `8625241f…`)
  - `work-p5-c12-l1-107-ia-s26.md` (21,882 B, `790fb967…`)
  - `work-p5-c12-l1-107-id-s26.md` (21,943 B, `1e5dd869…`)
  - `work-p5-c12-l1-107-ie-s26.md` (7,970 B, `1a0dbc1f…`)

## 5. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 logical lines / 6,875 B**,
SHA-256 **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**, tracked,
clean, **NL-terminated**, a **single uniform `#`-comment record** (all 107 lines begin
with `#`; L1 title, L107 verdict; 0 trailing-space lines, 0 empty lines; pure ASCII
except the one em-dash on L1 at byte column 39). All 107 lines are quoted byte-exact
above. The file is the criterion-12 evidence: the pinned 1.85.0 toolchain contract (MSRV
exception, supervisor vote `v1797491336 = A`), the 12-file input-hash set, tool versions
(maturin 1.16.0, rustc/cargo 1.85.0, clippy 0.1.85, machete 0.10.1, deny 0.22.3), host
`a7yr9xquq7`, the seven sequential cargo/maturin/pytest commands, all seven **exit 0**
results (test totals 29/72/5/8/1/0/0 passed, all `ok`), the rebuilt native binding
(`.so` `d70bd1e9…`, 9,188,200 B, build-id `142fc95a…`, cp311 wheel), the native-parity
**11 passed in 1.38s (exit 0)**, the `byte_parity.rs` `chunks_exact(4)` source note, the
raw logs under `c12-raw-final-s24-fix2/`, the previous canonical file note (23,812 B),
and the closing **`# C12-VERDICT=PASS`**. **0 drift** vs the live source and the
twenty-one earlier s26 L1-L107 covers; no cargo/clippy/maturin/pytest was re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `grep -c '^#'`, and an in-memory Python byte-level
rescan for non-ASCII / trailing-space / empty / length over the L1-L107 window) were
used.*