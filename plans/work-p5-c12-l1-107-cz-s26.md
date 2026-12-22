# P5-C12-L1-107-CZ-S26 — L1–107 of `c12-rust-verification-loop.txt`, verbatim

**Task:** quote lines 1–107 verbatim of `c12-rust-verification-loop.txt`.
**Answer:** the window is **the whole file** — **107 lines**, a **6,874-byte** block at byte offsets
**0–6,873**: the refreshed criterion-12 record with the toolchain contract (approved MSRV exception, vote
`v1797491336` = A), the dependency snapshot, **12** input hashes, the tool versions, the host, the seven
commands, their UTC/exit results, the output detail (including the 7-line `cargo test` summary totalling
**115** tests), the rebuilt native binding, the Python/native parity result, the `flat_slots` source note,
the raw-log inventory, the previous canonical file and `C12-VERDICT=PASS`. The file has **107 LF and a final
LF**, so the block is **6,874 B** while the file is **6,875 B**. The window has **one non-ASCII character**
(an em dash on L1), so it is **6,768 content bytes = 6,766 characters** plus 106 newlines.
**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, review, decision, evidence,
index or fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network
call. The recorded commands were **not** re-executed (only `--version` queries were issued).
**Capture:** **2026-12-17T20:40Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes:
` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The target resolves to exactly one live path: **`phase5-results/c12-rust-verification-loop.txt`**. Two
other names are involved and neither may be substituted:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c12-rust-verification-loop.txt`** | **6,875 B** | **107** | **`743c2444edc7…fe79`** | **this file**: the refreshed 1.85.0 record (the target) |
| `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 B | 247 | `d32760b87a10…` | the **previous canonical**: the 1.100.1-stable run, preserved (L101–L102) |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 B | 247 | `656002ca1a00…` | the **older content of the same path** as captured at 04:34Z |

The last row is the trap worth stating up front: the **same repository path** had **10,917 B / 247 lines** at
the `source-snapshot-s24` capture (`04:34:00Z`), was rewritten in place to **6,875 B / 107 lines**, and only
the rewritten bytes are the live target and the `HEAD` blob. The `source-snapshot-final-s24` manifest
(`07:51:12Z`, 1,542 entries) lists the path as **6,875 B / `743c2444edc7…`** and the pre-toolchain file as
23,812 B; its `tree/` copy of the target is byte-identical to the live file. The `source-snapshot-s24`
manifest (691 entries, `04:34:00Z`) lists the same path as **10,917 B / `656002ca1a00…`**. No file was
created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size | **6,875 bytes** |
| Lines | **107** (`wc -l` = 107; 107 LF; **L107 is terminated**, final byte `0x0a`) |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** |
| MD5 | `b70f664bf3cf2c37de01940512f64cd2` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`; only commit `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-17 03:35:54.301067662Z` / `2026-12-17 07:46:33.457714646Z` / `644` |
| Charset | **1** non-ASCII code point: U+2014 `—` on **L1** (after `LOOP` in the title); every other byte is ASCII |
| Blanks / tabs / CR / trailing spaces | **no empty lines**; 13 “blank-looking” lines are a lone `#` (L5, L18, L24, L38, L47, L52, L61, L70, L84, L91, L94, L98, L103); 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest line | **173 B (L87)**, the `sha256` line of the rebuilt `.so`; next longest 144 B (L83) |
| Line shape | **all 107 lines start with `#`** (a shell-style comment record), including the `#`-only separators |
| Structure | L1–L5 header; L6–L17 toolchain contract; L19–L24 dependency snapshot; L25–L37 input hashes; L39–L46 versions; L48–L51 host; L53–L60 commands; L62–L69 results; L71–L83 output detail; L85–L90 native binding; L92–L93 parity; L95–L97 source note; L99–L100 raw logs; L101–L102 previous canonical; L104–L107 generated/scope/verdict |

Arithmetic that must close: **6,768 content bytes = 6,766 characters + 2** (the single 3-byte U+2014 on L1),
and **6,768 + 107 newlines = 6,875 B** total. The quoted block is the 107 lines joined by **106** newlines =
**6,874 B**.
## 2. L1–107, verbatim (byte-exact block)

Line numbers are **1 through 107**. The block is the file's own bytes, with no line-number prefixes and no
re-wrapping; it is the whole file, and it does **not** include the final LF at byte 6,874.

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

- **L1–L5 header** — L1 the title (`# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24,
  toolchain fix)`, 88 c / **90 B**, the only non-ASCII line); L2 repo, branch and the **full 40-hex** HEAD;
  L3 the dirty-worktree note; L4 the cargo working directory; L5 a lone `#`.
- **L6–L17 toolchain contract** — the approved MSRV exception (vote `v1797491336` = A), the exact
  `1.85.0` pin with `profile = "minimal"` and the three components, `package.rust-version = "1.85"`, the
  two workflow edits (`rust.yml` lines 42 and 103, `parity.yml` line 50), the “no other workflow content”
  note, the pyo3 0.29 / RUSTSEC reason, the `decisions.md` pointer, the `RUSTC_WRAPPER` / kache note, the
  `rustup toolchain install` invocation (rustup 1.29.3) and a lone `#`.
- **L19–L24 dependency snapshot** — pyo3 family at **0.29.3**, serde_json **1.0.157**, serde family
  **1.0.230**, and the **Cargo.lock sha256 `d424815f…ce95`**; closed by a lone `#`.
- **L25–L37 input hashes** — **12** sha256 pins (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml,
  src/lib.rs, src/dsp.rs, src/multichannel.rs, tests/byte_parity.rs, tests/dsp_parity_and_ecc.rs,
  deny.toml, rust.yml, parity.yml); closed by a lone `#`.
- **L39–L46 versions** — rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85,
  cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0; closed by a lone `#`.
- **L48–L51 host** — `Linux … 7.0.0-38-generic x86_64 GNU/Linux`, `PRETTY_NAME="Debian GNU/Linux 12
  (bookworm)"`, `VERSION_ID="12"`; closed by a lone `#`.
- **L53–L60 commands** — the five required steps (`fmt`, `clippy`, `test --locked`, `machete`, `deny check`)
  plus `maturin develop --locked` and the env-gated native parity `pytest`; closed by a lone `#`.
- **L62–L69 results** — seven `UTC window … exit 0` rows (fmt through pytest), all **exit 0**; closed by a
  lone `#`.
- **L71–L83 output detail** — fmt clean; clippy `Finished … in 2.41s`; the seven `running N tests` groups and
  their seven `test result: ok. N passed …` lines (**29 + 72 + 5 + 8 + 1 + 0 + 0 = 115**); the machete
  “didn't find any unused dependencies” sentence; the deny summary plus its 3 non-fatal license warnings;
  closed by a lone `#`.
- **L85–L90 native binding** — `so_path`, the `.so` sha256 `d70bd1e9…bfd6a5`, `size_bytes=9188200
  mtime=Dec 17 07:46`, `build_id=Build ID: 142fc95a…`, and the wheel line; closed by a lone `#`.
- **L92–L93 Python/native parity** — `11 passed in 1.38s  (exit 0)`; closed by a lone `#`.
- **L95–L97 source note** — `flat_slots()` rewritten from `slice::as_chunks` to `chunks_exact(4)` with
  unchanged semantics; closed by a lone `#`.
- **L99–L100 raw logs** — the non-clobber log directory and the six auxiliary files; closed by a lone `#`.
- **L101–L102 previous canonical** — the pre-toolchain file, 23,812 B, “generated 2026-12-17T04:36Z on the
  stable=1.100.1 toolchain”; closed by a lone `#`.
- **L104–L107 tail** — generated `2026-12-17T07:46:29Z`; the local-Debian-12 scope note and “Not CI
  evidence (criterion 13)”; **`C12-VERDICT=PASS`** (18 B, last line).

Counts: **13 lone-`#` separators** among the 107 lines; the file has **0 empty lines**, **0 tabs**,
**0 CR**, **0 trailing-whitespace lines**, and **all 107 lines start with `#` at column 0**. The visible
indentation sits after the `#` and is part of the payload.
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
**6,768 content bytes = 6,766 characters** plus **106** newlines. L107 ends at byte 6,873 and its LF
sits at **6,874**, which is the file's last byte (hence 6,875 B). Only **L1** differs between bytes and
characters (90 B / 88 c); every other line has equal counts. No line has leading spaces — all 107 start with
`#` at column 0 — and no line has trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L2 HEAD `64fae9be…71062e` | ✅ 40-hex commit, ancestor of HEAD `e1b9066`, authored `2026-12-16T13:25:25Z` |
| L3 dirty worktree at run time | 🔒 record-level: the live worktree is a later state (2 tracked modified files plus untracked `plans/` output), so the run-time dirty set cannot be re-derived |
| L6 vote `v1797491336` = A | ✅ `decisions.md` records `v1797491336` (2026-12-17) with “Decision: A” and a separate “Phase 5 C12 MSRV exception” section |
| L7–L8 `channel = "1.85.0"`, `profile = "minimal"`, components rustfmt/cargo/clippy | ✅ `memdio-rs/rust-toolchain.toml` holds exactly that, with the comment “Keep this channel exact (not `stable`)”; file sha matches L29 |
| L9 `package.rust-version = "1.85"` | ✅ `memdio-rs/Cargo.toml` line 8 reads `rust-version = "1.85"`; file sha matches L26 |
| L10 `rust.yml` lines 42 and 103 `1.79.0` → `1.85.0` | ✅ both lines now read `toolchain: "1.85.0"`; file sha matches L36 |
| L11 `parity.yml` line 50 | ✅ line 50 reads `toolchain: "1.85.0"`; file sha matches L37 |
| L13 pyo3 0.29 declares rust-version 1.83 | ✅ the registry copy `pyo3-0.29.3/Cargo.toml` line 14 is `rust-version = "1.83"` |
| L16–L17 rustup 1.29.3 | ✅ live `rustup --version` = `rustup 1.29.3 (edbc831ce 2026-11-02)` |
| L20 pyo3 family 0.29.3 | ✅ `Cargo.lock` has pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend all **0.29.3** |
| L21 serde_json 1.0.157, L22 serde family 1.0.230 | ✅ lock: `serde_json 1.0.157`, `serde` / `serde_core` / `serde_derive` all **1.0.230** |
| L23/L27 Cargo.lock sha256 `d424815f…ce95` | ✅ live `sha256sum memdio-rs/Cargo.lock` equals it byte-for-byte |
| L26–L37 the **12** input pins | ✅ **all 12** live `sha256sum` values equal the quoted digests exactly (Cargo.toml `326053e5…`, build.rs `deab561b…`, rust-toolchain.toml `c5d4a3a3…`, src/lib.rs `d6708630…`, src/dsp.rs `114e732a…`, src/multichannel.rs `bfa3b2f1…`, tests/byte_parity.rs `9bfab806…`, tests/dsp_parity_and_ecc.rs `36d90286…`, deny.toml `65fe7562…`, rust.yml `0653bce5…`, parity.yml `1f46e543…`) |
| L40–L46 tool versions | ✅ rustc `1.85.0 (4d91de4e4 2025-02-17)`, cargo `1.85.0 (d73d2caf9 2024-12-31)`, rustfmt `1.8.0-stable`, clippy `0.1.85`, cargo-machete `0.10.1`, cargo-deny `0.22.3`, maturin `1.16.0` — all equal live `--version` output |
| L49–L51 host and OS | ✅ `uname -srm` gives the same kernel/arch string; `/etc/os-release` gives the identical `PRETTY_NAME` and `VERSION_ID="12"` |
| L54–L60 the five commands + maturin + pytest | 🔒 record-level echo; each command appears once, in the stated order, and the raw logs of that run exist (§L99) |
| L63–L69 seven UTC windows, all `exit 0` | ✅ `c12-raw-final-s24-fix2/results.tsv` has exactly those 7 rows (fmt 07:46:04–05, clippy 07:46:05–07, test 07:46:07–08, machete 07:46:08, deny 07:46:08–09, maturin 07:46:09–10, pytest 07:46:10–11), every exit **0**; `start_utc.txt` = `07:45:57Z`, `end_utc.txt` = `07:46:11Z` |
| L72 `fmt: no output (clean)` | ✅ `fmt.log` is 0 bytes |
| L73 clippy `0 warnings, 0 errors; Finished … in 2.41s` | ✅ `clippy.log` contains the `Compiling memdio-rs` line and `Finished … in 2.41s`, with **no** warning or error lines |
| L74–L81 seven test groups, 29/72/5/8/1/0/0 = **115** | ✅ `test.log` has exactly **7** `running N tests` groups and **7** `test result: ok. N passed` lines with those counts; 29 + 72 + 5 + 8 + 1 = **115** |
| L82 machete sentence | ✅ `machete.log` contains that sentence verbatim |
| L83 deny summary + 3 non-fatal warnings | ✅ `deny.log` ends with `advisories ok, bans ok, licenses ok, sources ok` and carries exactly three `license-not-encountered` warnings (0BSD, Unlicense, Zlib) |
| L86–L90 `.so` path, sha256, size, build id, wheel | ✅ path exists; live sha256 equals `d70bd1e9…bfd6a5`; size **9,188,200**; `readelf -n` gives Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`. ⚠️ the live file's **mtime is 07:47:33Z**, not the recorded `Dec 17 07:46` — same size and same sha256, so the bytes are identical and the `.so` was merely rebuilt/installed again a minute after the record was composed |
| L93 `11 passed in 1.38s (exit 0)` | ✅ `pytest-native-parity.log` ends with `11 passed in 1.38s`; not re-run |
| L95–L97 `flat_slots()` note | ✅ `memdio-rs/tests/byte_parity.rs` lines 431–434: the comment names `as_chunks::<4>()` and the code uses `.chunks_exact(4)`; no `as_chunks` call remains |
| L99–L100 raw logs | ✅ `phase5-results/c12-raw-final-s24-fix2/` holds the 7 logs, `results.tsv`, `start_utc.txt`, `end_utc.txt`, `versions.txt`, `input-hashes.txt`, `native-provenance.txt` |
| L101–L102 previous canonical file | ⚠️ `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` is **23,812 B** with rustc/cargo **1.100.1** and internal step times **04:35:18–04:35:43Z**; it carries no `generated` stamp, so the quoted `04:36Z` is a rounded compose time consistent with the run, not a value recorded inside that file |
| L104 `Evidence generated: 2026-12-17T07:46:29Z` | ✅ consistent with the file's mtime `07:46:33.457Z` (written 4 s later) |
| L105–L106 local Debian 12 scope / “Not CI evidence (criterion 13)” | 🔒 scope statement; criterion 12 is the Local-only one (§7) |
| L107 `C12-VERDICT=PASS` | ✅ the file's only `C12-VERDICT` line, at L107 |
| Criterion 12 fit (`plans/phase5-exit-criteria.md:16`) | 📄 the criterion requires `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` to exit 0, Local-only; the file records all five steps plus maturin and pytest at **exit 0** (L63–L69) and the verdict at L107 |
## 6. Byte-exactness traps

- **The block is one byte shorter than the file.** 107 lines joined by 106 newlines = **6,874 B**, while
  `wc -c` = **6,875 B**. Appending the final LF to the block makes it 6,875 B and is wrong for a line quote;
  calling the file 6,874 B is wrong for the file.
- **One non-ASCII character, on L1 only.** The U+2014 em dash in the title is 3 B for 1 char, so the window is
  **6,768 B = 6,766 chars**; every other line has equal counts. A “bytes = chars” claim is false by 2 B, and
  typographic look-alikes (en dash, hyphen) would change the bytes.
- **The 13 lone-`#` lines are not blank lines.** L5, L18, L24, L38, L47, L52, L61, L70, L84, L91, L94, L98,
  L103 each contain exactly one `#`; the file has **zero** empty lines. Stripping or “tidying” them changes
  the line count and the 6,874-byte arithmetic.
- **Every line starts with `#`.** This is a shell-comment record, not Markdown; a quote that strips `# ` from
  the lines is not the file. Leading spaces are **0** on all 107 lines; the visible indentation sits after
  the `#`.
- **The 12 input pins are exact 64-hex digests.** Shortening, re-casing or re-ordering them breaks both the
  quote and the verification; one of them (`Cargo.lock`) is quoted again at L23, so the two must agree.
- **L74 packs seven `running N tests` segments on one 138-B line**, and L75–L81 give the seven matching
  result lines; the totals only close as 29 + 72 + 5 + 8 + 1 + 0 + 0 = **115**.
- **L87 is the longest line (173 B)** and repeats the `.so` basename in the path and after the two spaces
  before the digest; L88's `mtime=Dec 17 07:46` is a *recorded* value — the live file is now `07:47:33Z`
  with the same bytes.
- **The same repository path had different bytes earlier.** `source-snapshot-s24` holds this path at
  **10,917 B / `656002ca…`**; the live file is **6,875 B / `743c2444…`**. Quoting the snapshot copy (or
  `HEAD` at an older commit) yields a different, 247-line document.
- **`pre-toolchain-fix-s24` is a different file, not a sibling slice.** It is 23,812 B, was produced on
  rustc 1.100.1 and ends with its own verdict; its internal clock (04:35Z) precedes this file's (07:46Z).
- **L23 and L6 both carry SHA-256 strings**, but for different objects: L23 hashes `Cargo.lock`, L6 (not in
  this file) would be the vote reference; do not cross-assign.
- **L2 is a 40-hex HEAD**, while the C7 evidence uses a 7-char short form; substituting short for long (or
  vice versa) changes the bytes and, here, the line's 99-char width.

## 7. Consistency with other records

A full scan of every `plans/*c12*.md` fenced block against all contiguous windows of this file found **51**
blocks that reproduce live bytes (44 exact, 7 display-prefixed) and **2** corrupt blocks; **no** prior report
quotes the whole L1–L107 window — the largest published windows are the two halves and the L45–L90 run.

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c12-l1-50-cp/ct/cv-s26.md` | L1–50 blocks | ✅ each 3,207 B, byte-identical to live L1–L50 |
| `work-p5-c12-l51-107-cv-s26.md` | L51–107 block | ✅ 3,666 B, byte-identical to live L51–L107 |
| `work-p5-c12-l51-107-cp-s26.md` | L51–107 block | ⚠️ display-prefixed: 3,845 B as shown; stripping the prefixes reproduces live L51–L107 (3,666 B) |
| `work-p5-c12-l71-107-br/cc/ce-s26.md` | L71–107 blocks | ✅ each 2,763 B, byte-identical |
| `work-p5-c12-l71-107-cm-s26.md` | L71–107 block | ⚠️ display-prefixed: 2,882 B as shown; stripping reproduces live |
| `work-p5-c12-l45-90-bk/bq/bw/bz/cf-s26.md` | L45–90 blocks | ✅ each 2,895 B, byte-identical |
| `work-p5-c12-l1-35-ci-s26.md`, `-cm-s26.md` | L1–35 blocks | ✅ each 2,648 B, byte-identical |
| `work-p5-c12-l1-44-bo-s26.md` | L1–44 block | ✅ 3,053 B, byte-identical |
| `work-p5-c12-l1-44-bf-s26.md` | L1–44 block | ⚠️ **corrupted**: one byte `5` of the deny.toml digest is replaced by `도C` (U+B3C4 plus `C`), making the block 3,056 B = 3,053 + 3 |
| `work-p5-c12-l1-20-bl/bp/bv/cd/facts-ba-s26.md` | L1–20 blocks | ✅ each 1,367 B, byte-identical |
| `work-p5-c12-l1-20-bs-s26.md` | L1–20 block | ⚠️ display-prefixed: 1,418 B as shown; stripping reproduces live |
| `work-p5-c12-l21-44-bd-s26.md` | L21–44 block | ✅ 1,685 B, byte-identical |
| `work-p5-c12-l21-44-bn/bx-s26.md` | L21–44 blocks | ⚠️ display-prefixed: 1,757 B as shown; stripping reproduces live |
| `work-p5-c12-l36-70-cm-s26.md` | L36–70 block | ✅ 1,461 B, byte-identical |
| `work-p5-c12-l36-70-co-s26.md` | L36–70 block | ⚠️ display-prefixed: 1,566 B as shown; stripping reproduces live |
| `work-p5-c12-l71-90-bm-s26.md` | L71–90 block | ⚠️ **corrupted**: the `.so` digest segment and its path tail are replaced by invented text (`lemmas: la biL deL …`), giving 1,772 B against live 1,838 B |
| `work-p5-c12-l91-107-bg/bo/by-s26.md`, `evidence-tail-bm-s26.md` | L91–107 blocks | ✅ each 924 B, byte-identical |
| `work-p5-c12-evidence-tail-r-s26.md` | L98–107 block | ✅ 604 B, byte-identical |
| `work-p5-c12-l100-107-be-s26.md` | L100–107 block | ✅ 466 B, byte-identical |
| `work-p5-c12-tail-lines-am-s26.md`, `verdict-check-s26.md` | L103–107 (191 B), L107 (18 B) | ✅ both byte-identical |
| `work-p5-c12-header-exact-au-s26.md`, `header-lines-q-s26.md`, `header-check-an-s26.md` | L1–14 (1,042 B), L1–12 (903 B), L1–5 (346 B) | ✅ all byte-identical |
| `work-p5-c12-run-citations-s24.md` | L53–60 block | ✅ 380 B, byte-identical |
| `phase5-results/INDEX.md:22` (row 12) | `c12-rust-verification-loop.txt`, **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)**, tools not installed | ⚠️ **stale**: the refreshed file records all seven steps at **exit 0** (L63–L69) and quotes cargo-machete 0.10.1 / cargo-deny 0.22.3 as installed (L44–L45) |
| `plans/phase5-exit-criteria.md:16` | criterion 12: the five-step chain exits 0; Local-only | ✅ the file records all five steps plus maturin and pytest at exit 0 and `C12-VERDICT=PASS` (L107) |
| Snapshot manifests and trees | final manifest 6,875 B / `743c2444…`; final tree identical; s24 manifest 10,917 B / `656002ca…` at the same path | ✅ reproduced; the earlier snapshot holds the previous 247-line content of the same path |

No record gives a different size, digest or span for the live L1–L107 file. The defects found are in **other**
records (two corrupted blocks, seven display-prefixed blocks, one stale INDEX row), never in the quoted bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `grep -c`, `grep -n`,
  `grep -o`, `sed -n`, `head`, `tail`, `uname`, `date -u`, `rustup run 1.85.0 {rustc,cargo,rustfmt} --version`,
  `rustup run 1.85.0 cargo clippy --version`, `cargo machete --version`, `cargo deny --version`,
  `.venv/bin/maturin --version`, `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`,
  `readelf -n`, `git status --porcelain`, `git rev-parse`, `git cat-file -t`, `git merge-base --is-ancestor`,
  `git log`, plus a `.venv/bin/python` pass that split the file (`split(b"\n")` → 108 parts, last empty),
  computed per-line chars/bytes/offsets/leading/trailing spaces, the blank/tab/CR/non-ASCII censuses, the
  block/span arithmetic, the 12-pin hash comparison, the lock-version extraction, the raw-log cross-checks,
  and extraction/re-comparison of every fenced block in `plans/*c12*.md` against all contiguous windows.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L1–L107
  (107 lines, 6,874 bytes); it was not retyped.
- No `cargo`, `pytest`, build, benchmark or gate command was executed — only `--version` queries — and
  nothing was executed on the host quoted inside L49.

Only `plans/work-p5-c12-l1-107-cz-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l1-107-cz-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:40Z; sizes, hashes, offsets and Git states are capture-time.*