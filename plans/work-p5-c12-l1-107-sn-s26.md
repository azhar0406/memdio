# P5-C12-L1-107-SN-S26 — lines 1–107 (verbatim) of `c12-rust-verification-loop.txt`

**Task:** quote lines 1–107 of `phase5-results/c12-rust-verification-loop.txt` verbatim. This is
a repeated assignment of this window (suffix `sn`); the same window was already reported as
`plans/work-p5-c12-l1-107-sk-s26.md` and `plans/work-p5-c12-l1-107-sj-s26.md`, and the bytes below are
unchanged.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded cargo fmt/clippy/test/machete/deny, maturin and pytest steps
were **not** re-executed.
**Capture:** 2026-12-18T05:51Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c12 :N` = `phase5-results/c12-rust-verification-loop.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 bytes** (every line is
newline-terminated), tracked and clean (blob `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`), SHA-256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`. It is the criterion-12 verification-loop record as refreshed on 2026-12-17 under the
toolchain fix, and **lines 1–107 are the entire file**.

Window content: the refreshed evidence header (criterion title, repo/branch/HEAD, the approved MSRV
exception and its five CI/workflow facts, the dependency snapshot with the `Cargo.lock` digest), twelve
input hashes, tool versions, host, the seven commands, the per-step UTC windows with exit codes, output
detail for fmt/clippy/test/machete/deny, the rebuilt native binding's provenance, the 11-test Python
parity result, the `byte_parity.rs` source note, the raw-log inventory, the previous canonical file it
supersedes, the generated stamp and the scope line, ending on `# C12-VERDICT=PASS` (L107).

Because the window is the whole file it **is** a complete evidence record, but the block quoted below
omits the file's single final newline (byte offset 6,874), so the block is **6,874 bytes** at offsets
**0–6,873** and the containing file is one byte larger.

Full-block arithmetic: **6,768 content bytes = 6,766 characters** plus **2** bytes of multi-byte
excess from the single U+2014 em dash on L1, plus **106** newlines between the 107 lines = **6,874**.

Traps preserved: **every line starts with `#` at column 0** (no indents at all), **13 bare `#`
separator lines** (L5, L18, L24, L38, L47, L52, L61, L70, L84, L91, L94, L98, L103), **no blank
lines**, **no trailing whitespace**, **no tabs, no CR**, and **four long lines** (L87 173 B — a
64-hex digest plus the `.so` path, L83 144 B, L74 138 B, L99 135 B).

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size | 6,875 B |
| Lines | 107 (`wc -l` = 107; final newline present; no CR) |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob at `HEAD` | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 07:46:33.457714646Z` |
| Own stamp | `# Evidence generated: 2026-12-17T07:46:29Z` (`c12 :104`), 4 s before the mtime |
| Snapshot | `manifest` entry: 6,875 B, same digest, origin `untracked` |
| Copies on disk | four, all byte-identical (`743c2444edc7…`, 6,875 B): worktree, `source-snapshot-final-s24/tree/`, `source-snapshot-s24/tree/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L1–L107 (**whole file**) |
| Byte offsets in file | 0–6,873 inclusive |
| Block bytes | **6,874** |
| Content bytes | 6,768 |
| Characters | 6,872 (6,766 content + 106 newlines) |
| Multi-byte excess | +2 (one U+2014 on L1) |
| Newlines inside block | 106 (the file's 107th newline, at 6,874, is outside) |
| Check | 6,766 + 2 + 106 = 6,874 ✅ |
| File bytes | 6,875 = block 6,874 + 1 final newline |

## 4. Per-line account (107 rows)

| Line | Chars | Bytes | Byte offsets | Note |
|---:|---:|---:|---|---|
| L1 | 88 | 90 | 0–89 | non-ASCII (em dash) |
| L2 | 99 | 99 | 91–189 | — |
| L3 | 83 | 83 | 191–273 | — |
| L4 | 69 | 69 | 275–343 | — |
| L5 | 1 | 1 | 345–345 | bare `#` separator |
| L6 | 79 | 79 | 347–425 | — |
| L7 | 80 | 80 | 427–506 | — |
| L8 | 71 | 71 | 508–578 | — |
| L9 | 85 | 85 | 580–664 | — |
| L10 | 80 | 80 | 666–745 | — |
| L11 | 73 | 73 | 747–819 | — |
| L12 | 82 | 82 | 821–902 | — |
| L13 | 82 | 82 | 904–985 | — |
| L14 | 55 | 55 | 987–1,041 | — |
| L15 | 60 | 60 | 1,043–1,102 | — |
| L16 | 69 | 69 | 1,104–1,172 | — |
| L17 | 68 | 68 | 1,174–1,241 | — |
| L18 | 1 | 1 | 1,243–1,243 | bare `#` separator |
| L19 | 41 | 41 | 1,245–1,285 | — |
| L20 | 80 | 80 | 1,287–1,366 | — |
| L21 | 67 | 67 | 1,368–1,434 | — |
| L22 | 75 | 75 | 1,436–1,510 | — |
| L23 | 103 | 103 | 1,512–1,614 | — |
| L24 | 1 | 1 | 1,616–1,616 | bare `#` separator |
| L25 | 88 | 88 | 1,618–1,705 | — |
| L26 | 90 | 90 | 1,707–1,796 | sha256 + path |
| L27 | 90 | 90 | 1,798–1,887 | sha256 + path |
| L28 | 88 | 88 | 1,889–1,976 | sha256 + path |
| L29 | 99 | 99 | 1,978–2,076 | sha256 + path |
| L30 | 90 | 90 | 2,078–2,167 | sha256 + path |
| L31 | 90 | 90 | 2,169–2,258 | sha256 + path |
| L32 | 99 | 99 | 2,260–2,358 | sha256 + path |
| L33 | 100 | 100 | 2,360–2,459 | sha256 + path |
| L34 | 107 | 107 | 2,461–2,567 | sha256 + path |
| L35 | 79 | 79 | 2,569–2,647 | sha256 + path |
| L36 | 96 | 96 | 2,649–2,744 | sha256 + path |
| L37 | 98 | 98 | 2,746–2,843 | sha256 + path |
| L38 | 1 | 1 | 2,845–2,845 | bare `#` separator |
| L39 | 10 | 10 | 2,847–2,856 | — |
| L40 | 39 | 39 | 2,858–2,896 | — |
| L41 | 39 | 39 | 2,898–2,936 | — |
| L42 | 48 | 48 | 2,938–2,985 | — |
| L43 | 41 | 41 | 2,987–3,027 | — |
| L44 | 24 | 24 | 3,029–3,052 | — |
| L45 | 21 | 21 | 3,054–3,074 | — |
| L46 | 18 | 18 | 3,076–3,093 | — |
| L47 | 1 | 1 | 3,095–3,095 | bare `#` separator |
| L48 | 6 | 6 | 3,097–3,102 | — |
| L49 | 54 | 54 | 3,104–3,157 | — |
| L50 | 48 | 48 | 3,159–3,206 | — |
| L51 | 19 | 19 | 3,208–3,226 | — |
| L52 | 1 | 1 | 3,228–3,228 | bare `#` separator |
| L53 | 79 | 79 | 3,230–3,308 | section head |
| L54 | 24 | 24 | 3,310–3,333 | — |
| L55 | 48 | 48 | 3,335–3,382 | — |
| L56 | 26 | 26 | 3,384–3,409 | — |
| L57 | 20 | 20 | 3,411–3,430 | — |
| L58 | 23 | 23 | 3,432–3,454 | — |
| L59 | 47 | 47 | 3,456–3,502 | — |
| L60 | 106 | 106 | 3,504–3,609 | — |
| L61 | 1 | 1 | 3,611–3,611 | bare `#` separator |
| L62 | 33 | 33 | 3,613–3,645 | — |
| L63 | 65 | 65 | 3,647–3,711 | — |
| L64 | 65 | 65 | 3,713–3,777 | — |
| L65 | 65 | 65 | 3,779–3,843 | — |
| L66 | 65 | 65 | 3,845–3,909 | — |
| L67 | 65 | 65 | 3,911–3,975 | — |
| L68 | 65 | 65 | 3,977–4,041 | — |
| L69 | 65 | 65 | 4,043–4,107 | — |
| L70 | 1 | 1 | 4,109–4,109 | bare `#` separator |
| L71 | 16 | 16 | 4,111–4,126 | section head |
| L72 | 32 | 32 | 4,128–4,159 | — |
| L73 | 107 | 107 | 4,161–4,267 | — |
| L74 | 138 | 138 | 4,269–4,406 | long line |
| L75 | 108 | 108 | 4,408–4,515 | — |
| L76 | 108 | 108 | 4,517–4,624 | — |
| L77 | 107 | 107 | 4,626–4,732 | — |
| L78 | 107 | 107 | 4,734–4,840 | — |
| L79 | 107 | 107 | 4,842–4,948 | — |
| L80 | 107 | 107 | 4,950–5,056 | — |
| L81 | 107 | 107 | 5,058–5,164 | — |
| L82 | 92 | 92 | 5,166–5,257 | — |
| L83 | 144 | 144 | 5,259–5,402 | long line |
| L84 | 1 | 1 | 5,404–5,404 | bare `#` separator |
| L85 | 68 | 68 | 5,406–5,473 | — |
| L86 | 112 | 112 | 5,475–5,586 | — |
| L87 | 173 | 173 | 5,588–5,760 | long line, sha256 + path |
| L88 | 41 | 41 | 5,762–5,802 | — |
| L89 | 63 | 63 | 5,804–5,866 | — |
| L90 | 81 | 81 | 5,868–5,948 | — |
| L91 | 1 | 1 | 5,950–5,950 | bare `#` separator |
| L92 | 40 | 40 | 5,952–5,991 | — |
| L93 | 32 | 32 | 5,993–6,024 | — |
| L94 | 1 | 1 | 6,026–6,026 | bare `#` separator |
| L95 | 81 | 81 | 6,028–6,108 | — |
| L96 | 82 | 82 | 6,110–6,191 | — |
| L97 | 76 | 76 | 6,193–6,268 | — |
| L98 | 1 | 1 | 6,270–6,270 | bare `#` separator |
| L99 | 135 | 135 | 6,272–6,406 | long line |
| L100 | 91 | 91 | 6,408–6,498 | — |
| L101 | 94 | 94 | 6,500–6,593 | — |
| L102 | 87 | 87 | 6,595–6,681 | — |
| L103 | 1 | 1 | 6,683–6,683 | bare `#` separator |
| L104 | 42 | 42 | 6,685–6,726 | — |
| L105 | 84 | 84 | 6,728–6,811 | — |
| L106 | 42 | 42 | 6,813–6,854 | — |
| L107 | 18 | 18 | 6,856–6,873 | — |

Offsets tile the block exactly; no line is empty, so no end offset sits below its start.

## 5. Verbatim block (L1–L107, no prefixes)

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

## 6. Content walkthrough

- **L1** — title `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24,
  toolchain fix)`; the window's only non-ASCII character.
- **L2–L3** — repo, branch `phase5-parity`, `HEAD 64fae9be…`, and the note that the
  worktree was dirty (MSRV pin, lock and test-source edits) with no commit, push or tag.
- **L4** — cargo working directory `/home/node/work/memdio/memdio-rs`; **L5** bare `#`.
- **L6–L17** — the **toolchain contract**: the approved MSRV exception `supervisor vote
  v1797491336 = A` (L6); `rust-toolchain.toml` channel `1.85.0` with profile `minimal` and components
  `rustfmt, cargo, clippy` (L7–L8); `Cargo.toml` `package.rust-version = "1.85"` (L9); the three
  CI bumps `1.79.0` → `1.85.0` at `rust.yml` lines 42 and 103 (L10) and `parity.yml` line 50
  (L11); the statement that no other workflow content was touched (L12); the reason (pyo3 0.29 fixes
  RUSTSEC-2026-0176/0177 and declares rust-version 1.83, L13); the `decisions.md` record (L14); no
  RUSTC_WRAPPER set/unset (L15); and the local `rustup toolchain install 1.85.0` command (L16–L17).
- **L19–L23** — dependency snapshot: pyo3 family 0.29.3, `serde_json` 1.0.154 → 1.0.157
  (three RUSTSEC ids), `serde` family 1.0.229 → 1.0.230 (yanked), and the `Cargo.lock` digest
  `d424815f…` (L23).
- **L25–L37** — `INPUT HASHES`: twelve `sha256 + path` lines for `Cargo.toml`, `Cargo.lock`,
  `build.rs`, `rust-toolchain.toml`, `src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs`,
  `tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`, `deny.toml`, `rust.yml` and `parity.yml`.
- **L39–L46** — `VERSIONS`: rustc and cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85,
  cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0.
- **L48–L51** — `HOST`: the same `a7yr9xquq7` kernel line plus `Debian GNU/Linux 12` and
  `VERSION_ID="12"`.
- **L53–L60** — `COMMANDS`: the five criterion commands (`cargo fmt --check`, `cargo clippy
  --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`) followed
  by `maturin develop --locked` and the `MEMDIO_PARITY_REQUIRE=1 … pytest -q
  tests/test_native_python_byte_parity.py` run.
- **L62–L69** — `RESULTS`: per-step UTC windows and exit codes, **exit 0 for all seven**
  (fmt, clippy, test, machete, deny, maturin, pytest) inside 07:46:04Z–07:46:11Z.
- **L71–L83** — output detail: fmt clean (L72); clippy 0 warnings, 0 errors (L73, 138 B); the
  test breakdown 29/72/5/8/1/0/0 across seven binaries with `ok` result lines (L74–L81); machete
  "didn't find any unused dependencies" (L82); deny advisories/bans/licenses/sources ok with 3 non-fatal
  license-not-encountered warnings (L83, 144 B).
- **L85–L90** — the rebuilt native binding: `.so` path (L86), digest
  `d70bd1e9…d6a5` plus path (L87, 173 B — the longest line), `size_bytes=9188200
  mtime=Dec 17 07:46` (L88), Build ID `142fc95a…d1da6` (L89) and the wheel name (L90).
- **L92–L93** — Python/native parity: `11 passed in 1.38s (exit 0)`.
- **L95–L97** — source note: `byte_parity.rs` `flat_slots()` rewritten from the unstable
  `slice::as_chunks` to `chunks_exact(4)` with unchanged semantics.
- **L99–L100** — raw-log directory `phase5-results/c12-raw-final-s24-fix2/` (seven named
  logs) plus the inventory files.
- **L101–L102** — the superseded canonical file
  `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B, 2026-12-17T04:36Z) recorded as
  preserved.
- **L104–L106** — `# Evidence generated: 2026-12-17T07:46:29Z`, the `SCOPE` line limiting the
  record to a local Debian 12 x86_64 run, and the note that it is not CI evidence (criterion 13).
- **L107** — `# C12-VERDICT=PASS`.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :16` (criterion 12) | `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check` exits 0; local-only | ✅ L53–L58 list exactly those five commands in that order, L63–L67 record **exit 0** for each, and L105–L106 repeat the local-only scope |
| `INDEX :22` (row 12) | `c12-rust-verification-loop.txt`, **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** — "clippy, machete, deny BLOCKED (tools not installed)" | ⚠️ **stale against this file**: the quoted window records clippy exit 0 (L64), machete exit 0 (L66) and deny exit 0 (L67), so the BLOCKED half of the row no longer describes the refreshed record. Reported, not corrected (read-only); the row also predates the toolchain refresh |
| L6 / L14 MSRV exception | approved by supervisor vote `v1797491336` = A, recorded in `decisions.md` | ✅ `decisions.md:190` heads the ruling with `v1797491336 2026-12-17: Phase 5 C12 toolchain/MSRV conflict` and `decisions.md:205` reads `Phase 5 C12 MSRV exception (approved 2026-12-17; vote v1797491336 Decision A)`. The claim is corroborated live |
| L2 `HEAD 64fae9be…` | branch tip while the record was produced | ✅ `git rev-list -1 --before=2026-12-17T07:46:33Z HEAD` = `64fae9be…`, so the recorded HEAD is right for that moment |
| L87–L88 `.so` digest and size | `d70bd1e9…d6a5`, 9,188,200 B | ✅ the live `.so` has exactly that digest and size. Its live mtime is `2026-12-17T07:47:33.473Z`, about a minute **after** the recorded `Dec 17 07:46`; since the bytes are identical this is consistent with a later identical rebuild (the c2 record's provenance names 07:47:33Z). The mtime text alone is not reproducible from the live file |
| `manifest` | snapshot membership | ✅ entry present: 6,875 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| L101–L102 superseded file | previous canonical file preserved | not opened here — the path is quoted as recorded; checking it is outside this quote task |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c12-l1-107-*.md` (123 files, excluding this `sn` report and the earlier `sa` and `sh` reports for the same window,
counted at 05:51Z) finds **106 exact byte-identical reproductions** of the 6,874-byte block, **4 display-prefixed**
reproductions at 7,194 B = 6,874 B + 320 B of `N|` labels over 107 lines (`1|`–`9|` are 2 B,
`10|`–`99|` are 3 B, `100|`–`107|` are 4 B: 9×2 + 90×3 + 8×4 = 320), and **13**
files with no whole-window fenced block.

| Record | Live check |
|---|---|
| `work-p5-c12-l1-107-fd-s26.md` | ⚠️ `N|` labels; 7194 B = 6,874 + 320 |
| `work-p5-c12-l1-107-in-s26.md` | ⚠️ `N|` labels; 7194 B = 6,874 + 320 |
| `work-p5-c12-l1-107-jw-s26.md` | ⚠️ `N|` labels; 7194 B = 6,874 + 320 |
| `work-p5-c12-l1-107-jy-s26.md` | ⚠️ `N|` labels; 7194 B = 6,874 + 320 |

The 13 files without a whole-window fenced block are `fl`, `ga`, `gj`, `ia`, `id`, `ig`, `kc`, `lm`,
`md`, `mk`, `nn`, `ns`, `ow` (all `work-p5-c12-l1-107-<suffix>-s26.md`). All 106 exact and 4 prefixed
copies agree with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c12-l1-107-sn-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `rev-list`, `status`).
No cargo, rustup, maturin, pytest or benchmark command was executed; the recorded loop was quoted, not
repeated. The only side effect is a best-effort `memdio encode` attempt for session memory (reported in
the task summary, not treated as evidence).
