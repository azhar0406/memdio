# P5-C12-L1-107-EA-S26 — all 107 lines of `c12-rust-verification-loop.txt`, verbatim

**Task:** quote lines 1–107 verbatim of `c12-rust-verification-loop.txt`.
**Answer:** the file is **exactly 107 newline-terminated lines**, so the whole file is quoted below: a
**6,874-byte** block at byte offsets **0–6,873**, made of **6,768 content bytes = 6,766 characters**
plus **106** newlines; the file's 107th newline sits at byte **6,874**, making **6,875 B**. The 2-byte
bytes/chars gap is the single U+2014 em dash on L1 (bytes 38–40). The content is the criterion-12
**Rust verification loop** record for the pinned 1.85.0 toolchain: toolchain contract, dependency
snapshot, twelve input hashes, versions, host, the seven commands, their exit-0 results, output
detail, the rebuilt native binding, the 11-test Python/native parity run, the source note, raw-log
references and `C12-VERDICT=PASS`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded cargo/pytest loop was **not** re-executed; the pins, hashes, paths and versions were
re-checked statically, and the file's own results are quoted as record-level values.
**Capture:** **2026-12-17T21:37Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c12-rust-verification-loop.txt`. The
snapshot trees hold two different revisions, and only one matches live:

| Path | Size / lines | SHA-256 | Role |
|---|---:|---|---|
| **`phase5-results/c12-rust-verification-loop.txt`** | **6,875 B / 107** | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** | **the target** (mtime 07:46:33Z) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 6,875 B / 107 | `743c2444…` | final-s24 copy, **byte-identical** to live |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 B / 247 | `656002ca…` | nested stable-s24 copy, an **older** revision |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 B / 247 | `656002ca…` | stable-s24 copy, same older revision |

The final-s24 manifest lists the live path (path + snapshot_path pair); the stable-s24 manifest lists
the older 247-line revision. The live file was born `03:35:54Z` and last written `07:46:33Z`, before
the final capture `07:51:12Z`, which is why the final tree matches it. No file was created, moved or
renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size | **6,875 bytes** (`wc -c` = `stat` size) |
| Lines | **107** (`wc -l` = 107; 107 LF; L107 terminated; 0 CR) |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| MD5 | `b70f664bf3cf2c37de01940512f64cd2` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 03:35:54.301067662Z` / `2026-12-17 07:46:33.457714646Z` / `644` |
| Charset | **one** non-ASCII character in the file: U+2014 `—` on **L1**, file bytes **38–40**; every other byte is ASCII |
| Blanks | **none** — all 107 lines are non-empty (several are a bare `#`) |
| Leading spaces | **none** — every line starts at column 0 |
| Trailing spaces / tabs / CR | none / none / none |
| Longest line | **173 B (L87)**, the `.so` SHA-256 line |
| Layout | L1 title; L2–L4 repo/branch/HEAD; L5–L17 toolchain contract; L18–L23 dependency snapshot; L24–L37 input hashes; L38–L46 versions; L47–L51 host; L52–L60 commands; L61–L69 results; L70–L83 output detail; L84–L90 native binding; L91–L93 Python/native parity; L94–L97 source note; L98–L102 raw logs and previous canonical file; L103–L106 evidence time and scope; L107 verdict |

Arithmetic that closes: **6,768 content bytes = 6,766 characters + 2** (one 3-byte em dash) and
**6,768 + 107 newlines = 6,875 B**; the fenced block below is **6,768 + 106 = 6,874 B** because it
excludes the final LF at byte 6,874.

## 2. All 107 lines, verbatim (byte-exact block)

Line numbers are 1 through 107; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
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

## 3. Line map

- **L1** `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` — the em dash sits here.
- **L2** repo, branch `phase5-parity`, HEAD `64fae9be…`; **L3** the dirty-worktree parenthetical; **L4** the `memdio-rs` working directory.
- **L5** bare `#`; **L6–L17** the toolchain contract: the supervisor vote, `rust-toolchain.toml` channel/profile/components, `Cargo.toml` `rust-version = "1.85"`, workflow line edits, the pyo3/RUSTSEC reason, and the `rustup toolchain install 1.85.0` line (L16 ends with `\`, L17 continues it).
- **L18–L23** dependency snapshot: pyo3 family `0.29.3`, `serde_json` `1.0.157`, serde `1.0.230`, Cargo.lock digest `d424815f…`.
- **L24–L37** twelve `sha256  path` input-hash lines (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, lib.rs, dsp.rs, multichannel.rs, byte_parity.rs, dsp_parity_and_ecc.rs, deny.toml, rust.yml, parity.yml).
- **L38–L46** versions: rustc/cargo `1.85.0`, rustfmt, clippy, cargo-machete `0.10.1`, cargo-deny `0.22.3`, maturin `1.16.0`.
- **L48–L51** host (after the L47 `#` separator): `a7yr9xquq7`, kernel `7.0.0-38-generic`, Debian 12.
- **L52–L60** the seven commands: five cargo steps (fmt/clippy/test/machete/deny), then `maturin develop --locked`, then the 11-test pytest.
- **L61–L69** results: seven `exit 0` rows with UTC windows from `07:46:04Z` to `07:46:11Z`.
- **L70–L83** output detail: fmt clean; clippy `0 warnings, 0 errors`; test suites `29/72/5/8/1` passed (**115** total) plus two `0` suites; machete clean; deny ok with three non-fatal license warnings.
- **L84–L90** native binding: `.so` path, its `d70bd1e9…` SHA-256, `size_bytes=9188200`, mtime `Dec 17 07:46`, build ID, and the wheel name.
- **L91–L93** `11 passed in 1.38s (exit 0)` for the rebuilt binding.
- **L94–L97** source note: `byte_parity.rs` `flat_slots()` rewritten from `slice::as_chunks` to `chunks_exact(4)`.
- **L98–L102** raw-log directory, its files, and the previous canonical 23,812-B file.
- **L103–L106** evidence generated `2026-12-17T07:46:29Z`; local-scope caveat (not CI).
- **L107** `# C12-VERDICT=PASS`.

## 4. Per-line measurements (L1–L107)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 88 | 90 | 0–89 | 0 | 0 |
| L2 | 99 | 99 | 91–189 | 0 | 0 |
| L3 | 83 | 83 | 191–273 | 0 | 0 |
| L4 | 69 | 69 | 275–343 | 0 | 0 |
| L5 | 1 | 1 | 345–345 | 0 | 0 |
| L6 | 79 | 79 | 347–425 | 0 | 0 |
| L7 | 80 | 80 | 427–506 | 0 | 0 |
| L8 | 71 | 71 | 508–578 | 0 | 0 |
| L9 | 85 | 85 | 580–664 | 0 | 0 |
| L10 | 80 | 80 | 666–745 | 0 | 0 |
| L11 | 73 | 73 | 747–819 | 0 | 0 |
| L12 | 82 | 82 | 821–902 | 0 | 0 |
| L13 | 82 | 82 | 904–985 | 0 | 0 |
| L14 | 55 | 55 | 987–1,041 | 0 | 0 |
| L15 | 60 | 60 | 1,043–1,102 | 0 | 0 |
| L16 | 69 | 69 | 1,104–1,172 | 0 | 0 |
| L17 | 68 | 68 | 1,174–1,241 | 0 | 0 |
| L18 | 1 | 1 | 1,243–1,243 | 0 | 0 |
| L19 | 41 | 41 | 1,245–1,285 | 0 | 0 |
| L20 | 80 | 80 | 1,287–1,366 | 0 | 0 |
| L21 | 67 | 67 | 1,368–1,434 | 0 | 0 |
| L22 | 75 | 75 | 1,436–1,510 | 0 | 0 |
| L23 | 103 | 103 | 1,512–1,614 | 0 | 0 |
| L24 | 1 | 1 | 1,616–1,616 | 0 | 0 |
| L25 | 88 | 88 | 1,618–1,705 | 0 | 0 |
| L26 | 90 | 90 | 1,707–1,796 | 0 | 0 |
| L27 | 90 | 90 | 1,798–1,887 | 0 | 0 |
| L28 | 88 | 88 | 1,889–1,976 | 0 | 0 |
| L29 | 99 | 99 | 1,978–2,076 | 0 | 0 |
| L30 | 90 | 90 | 2,078–2,167 | 0 | 0 |
| L31 | 90 | 90 | 2,169–2,258 | 0 | 0 |
| L32 | 99 | 99 | 2,260–2,358 | 0 | 0 |
| L33 | 100 | 100 | 2,360–2,459 | 0 | 0 |
| L34 | 107 | 107 | 2,461–2,567 | 0 | 0 |
| L35 | 79 | 79 | 2,569–2,647 | 0 | 0 |
| L36 | 96 | 96 | 2,649–2,744 | 0 | 0 |
| L37 | 98 | 98 | 2,746–2,843 | 0 | 0 |
| L38 | 1 | 1 | 2,845–2,845 | 0 | 0 |
| L39 | 10 | 10 | 2,847–2,856 | 0 | 0 |
| L40 | 39 | 39 | 2,858–2,896 | 0 | 0 |
| L41 | 39 | 39 | 2,898–2,936 | 0 | 0 |
| L42 | 48 | 48 | 2,938–2,985 | 0 | 0 |
| L43 | 41 | 41 | 2,987–3,027 | 0 | 0 |
| L44 | 24 | 24 | 3,029–3,052 | 0 | 0 |
| L45 | 21 | 21 | 3,054–3,074 | 0 | 0 |
| L46 | 18 | 18 | 3,076–3,093 | 0 | 0 |
| L47 | 1 | 1 | 3,095–3,095 | 0 | 0 |
| L48 | 6 | 6 | 3,097–3,102 | 0 | 0 |
| L49 | 54 | 54 | 3,104–3,157 | 0 | 0 |
| L50 | 48 | 48 | 3,159–3,206 | 0 | 0 |
| L51 | 19 | 19 | 3,208–3,226 | 0 | 0 |
| L52 | 1 | 1 | 3,228–3,228 | 0 | 0 |
| L53 | 79 | 79 | 3,230–3,308 | 0 | 0 |
| L54 | 24 | 24 | 3,310–3,333 | 0 | 0 |
| L55 | 48 | 48 | 3,335–3,382 | 0 | 0 |
| L56 | 26 | 26 | 3,384–3,409 | 0 | 0 |
| L57 | 20 | 20 | 3,411–3,430 | 0 | 0 |
| L58 | 23 | 23 | 3,432–3,454 | 0 | 0 |
| L59 | 47 | 47 | 3,456–3,502 | 0 | 0 |
| L60 | 106 | 106 | 3,504–3,609 | 0 | 0 |
| L61 | 1 | 1 | 3,611–3,611 | 0 | 0 |
| L62 | 33 | 33 | 3,613–3,645 | 0 | 0 |
| L63 | 65 | 65 | 3,647–3,711 | 0 | 0 |
| L64 | 65 | 65 | 3,713–3,777 | 0 | 0 |
| L65 | 65 | 65 | 3,779–3,843 | 0 | 0 |
| L66 | 65 | 65 | 3,845–3,909 | 0 | 0 |
| L67 | 65 | 65 | 3,911–3,975 | 0 | 0 |
| L68 | 65 | 65 | 3,977–4,041 | 0 | 0 |
| L69 | 65 | 65 | 4,043–4,107 | 0 | 0 |
| L70 | 1 | 1 | 4,109–4,109 | 0 | 0 |
| L71 | 16 | 16 | 4,111–4,126 | 0 | 0 |
| L72 | 32 | 32 | 4,128–4,159 | 0 | 0 |
| L73 | 107 | 107 | 4,161–4,267 | 0 | 0 |
| L74 | 138 | 138 | 4,269–4,406 | 0 | 0 |
| L75 | 108 | 108 | 4,408–4,515 | 0 | 0 |
| L76 | 108 | 108 | 4,517–4,624 | 0 | 0 |
| L77 | 107 | 107 | 4,626–4,732 | 0 | 0 |
| L78 | 107 | 107 | 4,734–4,840 | 0 | 0 |
| L79 | 107 | 107 | 4,842–4,948 | 0 | 0 |
| L80 | 107 | 107 | 4,950–5,056 | 0 | 0 |
| L81 | 107 | 107 | 5,058–5,164 | 0 | 0 |
| L82 | 92 | 92 | 5,166–5,257 | 0 | 0 |
| L83 | 144 | 144 | 5,259–5,402 | 0 | 0 |
| L84 | 1 | 1 | 5,404–5,404 | 0 | 0 |
| L85 | 68 | 68 | 5,406–5,473 | 0 | 0 |
| L86 | 112 | 112 | 5,475–5,586 | 0 | 0 |
| L87 | 173 | 173 | 5,588–5,760 | 0 | 0 |
| L88 | 41 | 41 | 5,762–5,802 | 0 | 0 |
| L89 | 63 | 63 | 5,804–5,866 | 0 | 0 |
| L90 | 81 | 81 | 5,868–5,948 | 0 | 0 |
| L91 | 1 | 1 | 5,950–5,950 | 0 | 0 |
| L92 | 40 | 40 | 5,952–5,991 | 0 | 0 |
| L93 | 32 | 32 | 5,993–6,024 | 0 | 0 |
| L94 | 1 | 1 | 6,026–6,026 | 0 | 0 |
| L95 | 81 | 81 | 6,028–6,108 | 0 | 0 |
| L96 | 82 | 82 | 6,110–6,191 | 0 | 0 |
| L97 | 76 | 76 | 6,193–6,268 | 0 | 0 |
| L98 | 1 | 1 | 6,270–6,270 | 0 | 0 |
| L99 | 135 | 135 | 6,272–6,406 | 0 | 0 |
| L100 | 91 | 91 | 6,408–6,498 | 0 | 0 |
| L101 | 94 | 94 | 6,500–6,593 | 0 | 0 |
| L102 | 87 | 87 | 6,595–6,681 | 0 | 0 |
| L103 | 1 | 1 | 6,683–6,683 | 0 | 0 |
| L104 | 42 | 42 | 6,685–6,726 | 0 | 0 |
| L105 | 84 | 84 | 6,728–6,811 | 0 | 0 |
| L106 | 42 | 42 | 6,813–6,854 | 0 | 0 |
| L107 | 18 | 18 | 6,856–6,873 | 0 | 0 |

Span **bytes 0–6,873 = 6,874 bytes**; the fenced block is the same **6,874 bytes**, made of
**6,768 content bytes = 6,766 characters** plus **106** newlines. L107 ends at byte 6,873; its LF
sits at **6,874**, the file's last byte (hence 6,875 B). Only L1 has a byte/char gap (3-byte U+2014,
+2 bytes); every other line has equal counts. **Every line starts at column 0** (the `#` and the
3-space `#   ` prefixes are payload after the hash, not leading whitespace), and no line has trailing
whitespace.

## 5. What the file records, and what reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L1 criterion 12 | ✅ `plans/phase5-exit-criteria.md:16` carries criterion 12, the Rust verification loop |
| L2 branch/HEAD `64fae9be` | ✅ `git merge-base --is-ancestor 64fae9be HEAD` exits 0; branch is `phase5-parity` |
| L6–L17 toolchain contract | ✅ `memdio-rs/rust-toolchain.toml` has `channel = "1.85.0"`, `profile = "minimal"`, `components = ["rustfmt", "cargo", "clippy"]`; `memdio-rs/Cargo.toml:8` has `rust-version = "1.85"`; `.github/workflows/rust.yml:42,103` and `parity.yml:50` read `toolchain: "1.85.0"` |
| L19–L23 dependency snapshot | ✅ `Cargo.lock` has `pyo3 0.29.3` and `serde_json 1.0.157`; the recorded Cargo.lock SHA-256 `d424815f…` matches live |
| L24–L37 input hashes | ✅ all **twelve** recorded `sha256` values equal the live files, byte for byte (Cargo.toml `326053e5…`, Cargo.lock `d424815f…`, build.rs `deab561b…`, rust-toolchain.toml `c5d4a3a3…`, lib.rs `d6708630…`, dsp.rs `114e732a…`, multichannel.rs `bfa3b2f1…`, byte_parity.rs `9bfab806…`, dsp_parity_and_ecc.rs `36d90286…`, deny.toml `65fe7562…`, rust.yml `0653bce5…`, parity.yml `1f46e543…`) |
| L39–L46 versions | ✅ inside `memdio-rs/` the pinned toolchain reports `rustc 1.85.0 (4d91de4e4 2025-02-17)` and `cargo 1.85.0 (d73d2caf9 2024-12-31)`, exactly L40–L41 (the shell default outside the pin is 1.100.1, which is why the pin matters) |
| L47–L51 host | ✅ `uname -a` reports `Linux a7yr9xquq7 7.0.0-38-generic`; `/etc/os-release` is Debian 12 |
| L52–L60 commands | ✅ steps 1–5 are the criterion-12 command run from `memdio-rs/`; steps 6–7 are the maturin build and the 11-test pytest |
| L62–L69 results | ✅ `phase5-results/c12-raw-final-s24-fix2/results.tsv` begins with the same `fmt 07:46:04Z..07:46:05Z 0` rows; all seven recorded exits are 0 |
| L70–L83 output detail | ✅ the test counts sum to **115** passed (`29+72+5+8+1`), matching INDEX row 12; machete and deny texts match the recorded wording |
| L84–L90 native binding | ✅ the `.so` exists at the recorded path with **size 9,188,200 B** and **SHA-256 `d70bd1e9…`**; live mtime is **07:47:33Z**, slightly after the record's `07:46` (same bytes, a later rebuild/touch) |
| L91–L93 Python/native parity | 🔒 record-level `11 passed in 1.38s (exit 0)`; `tests/test_native_python_byte_parity.py` has **11** `def test_` functions, consistent with the count |
| L94–L97 source note | ✅ `memdio-rs/tests/byte_parity.rs:434` uses `.chunks_exact(4)` |
| L98–L102 raw logs and previous file | ✅ `phase5-results/c12-raw-final-s24-fix2/` holds fmt/clippy/test/machete/deny/maturin/pytest logs, `results.tsv`, `input-hashes.txt`, `native-provenance.txt`; the previous canonical file is **23,812 B** |
| L107 verdict | ✅ `C12-VERDICT=PASS`; criterion 12 requires exit 0, which every row records |

## 6. Byte-exactness traps

- **The em dash on L1 is 3 bytes.** Replacing `—` with `-` gives 6,873/6,766 instead of 6,874/6,766.
- **107 lines is the whole file.** There is no partial window; dropping any line changes both the
  line count and the 6,768-B content.
- **Bare `#` lines are content, not blanks.** L5, L18, L24, L38, L47, L52, L61, L70, L84, L91, L94,
  L98 and L103 are exactly `#`; the file has no empty line at all.
- **The `#   ` prefixes are payload.** Every line starts at column 0; the three spaces after `#` are
  part of the text and must not be normalised.
- **L16 ends with a backslash** and L17 continues the `rustup toolchain install` command; joining or
  de-continuing them changes bytes.
- **Twelve hash lines have exactly two spaces between the 64-hex digest and the path**; collapsing
  them to a tab or one space is byte-visible.
- **L74 and L87 are long single lines** (L87 is the 173-B `.so` hash line); re-wrapping breaks the
  line count.
- **No trailing spaces, tabs or CR.** `cat -A` shows only the `$` end-of-line markers.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c12*.md` against the whole file finds **4 exact reports**,
each with a 6,874-B block identical to live L1–L107:

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c12-l1-107-cz-s26.md` | whole file block | ✅ 6,874 B, byte-identical |
| `work-p5-c12-l1-107-db-s26.md` | whole file block | ✅ 6,874 B |
| `work-p5-c12-l1-107-dh-s26.md` | whole file block | ✅ 6,874 B |
| `work-p5-c12-l1-107-dt-s26.md` | whole file block | ✅ 6,874 B |
| `work-p5-c12-l71-107-br-s26.md` | L71–107 tail window | ✅ a partial window, not a competing full quote |
| `plans/phase5-exit-criteria.md:16` | criterion 12 command | ✅ steps 1–5 equal the criterion's cargo chain from `memdio-rs/` |
| `phase5-results/INDEX.md:22` (row 12) | `c12-rust-verification-loop.txt` **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** | ⚠️ stale: the current file records **exit 0 for all seven** steps, clippy/machete/deny included |
| Snapshot trees | final copy identical; stable-s24 copy is an older 10,917-B / 247-line revision | ✅ no competing current quote |

No checked record gives a different text, size or digest for the current 107-line revision. The only
deltas are the stale INDEX row and the older stable-snapshot revision.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `nl`, `sed -n`, `grep -n`,
  `uname -a`, `cat /etc/os-release`, `git status --porcelain`, `git rev-parse`, `git log`,
  `git merge-base --is-ancestor`, `rustc --version` and `cargo --version` inside `memdio-rs/`
  (version query only, no build), plus a `.venv/bin/python` pass that split the file on `\n`
  (107 parts), computed per-line chars/bytes/offsets/leading/trailing spaces, the blank/CR/tab/
  non-ASCII censuses, the L1 em-dash location, the hash comparisons, and extraction/re-comparison of
  every fenced block in `plans/*c12*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with all
  107 lines (6,874 bytes); it was not retyped.
- No cargo step, maturin build, pytest run, benchmark or gate was executed here; the recorded exits
  and outputs are quoted as the file's values.

Only `plans/work-p5-c12-l1-107-ea-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l1-107-ea-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:37Z; sizes, hashes, offsets and Git states are capture-time.*
