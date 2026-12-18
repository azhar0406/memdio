# P5-C12-MID-LINES-AX-S26 — verbatim L71–L107 of c12-rust-verification-loop.txt

**Task:** Quote lines 71–107 of `phase5-results/c12-rust-verification-loop.txt` verbatim
(byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C12 loop commands were
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| **Lines (`wc -l`)** | **107** |
| **Bytes (`wc -c`)** | **6,875 B** |
| **SHA-256 (16-prefix)** | `743c2444edc7f215` |
| Git | tracked, clean |
| mtime | 2026-12-17 07:46:33Z |
| Final byte | `\n` (newline-terminated; 107 `\n` bytes = 107 physical lines) |

L71–L107 is the **final 37 lines** of the 107-line file (the file ends at L107).

## 2. Lines 71–107 verbatim (byte-exact, `cat -A`)

All lines are `#`-comment lines carrying the loop's RESULT / NATIVE / SOURCE / RAW / provenance /
verdict sections. L84, L91, L98, L103 are the empty `#` separators.

| Line | Content (byte-exact) |
|---:|---|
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

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output); **L107 is the
file's final line**.

## 3. Reading of the section

- **L71–L83** — the **`# Output detail:`** RESULT digest for the 7-tool loop:
  - **L72** `fmt` → `no output (clean)`.
  - **L73** `clippy` → `0 warnings, 0 errors`, Finished `dev` profile in 2.41 s.
  - **L74–L81** `test` → the **7 `test result: ok.` lines**: 29 / 72 / 5 / 8 / 1 / 0 / 0 passed,
    all `0 failed`, across the seven crates/targets (matching the raw `results.tsv` of 7 methods).
  - **L82** `machete` → no unused dependencies.
  - **L83** `deny` → advisories/bans/licenses/sources ok (3 non-fatal license-not-encountered
    warnings for 0BSD/Unlicense/Zlib allowances).
- **L84** — blank `#` separator.
- **L85–L90** — the **`# NATIVE BINDING`** provenance (rebuilt by `maturin develop --locked`,
  CPython 3.11): the `.so` path, its **sha256 `d70bd1e9…6a5`**, **size_bytes=9,188,200**,
  mtime Dec 17 07:46, **build_id `142fc95a…`**, and the built wheel
  `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl` (maturin 1.16.0).
- **L91** — separator.
- **L92–L93** — the **`# PYTHON/NATIVE PARITY`** (rebuilt binding): **`11 passed in 1.38s (exit 0)`**.
- **L94** — separator.
- **L95–L97** — the **`# SOURCE NOTE`**: `byte_parity.rs flat_slots()` was rewritten from the
  unstable `slice::as_chunks` (not stable at 1.85.0) to `chunks_exact(4)`; **semantics unchanged**.
- **L98** — separator.
- **L99–L100** — the **`# RAW LOGS (non-clobber)`** pointer to
  `phase5-results/c12-raw-final-s24-fix2/{fmt,clippy,test,machete,deny,maturin-develop,pytest-native-parity}.log`
  plus `results.tsv`, `versions.txt`, `input-hashes.txt`, `native-provenance.txt`, start/end UTC.
- **L101–L102** — the **`# PREVIOUS CANONICAL FILE`** pointer:
  `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B, generated 04:36Z on the
  stable=1.100.1 toolchain; **preserved**).
- **L103** — separator.
- **L104** — **`# Evidence generated: 2026-12-17T07:46:29Z`** (the capture instant).
- **L105–L106** — the **`# SCOPE`** bound: a **local Debian 12 x86_64** run with the exact pinned
  toolchain and input hashes; explicitly **not CI evidence** (criterion 13).
- **L107** — the final verdict: **`# C12-VERDICT=PASS`**.

## 4. Cross-check

- Identity (107 L / 6,875 B / sha `743c2444…`) matches the earlier C12 tasks this session
  (c12-evidence-facts AP; latest-state) — **live re-measure confirms 0 drift**.
- The **7 `test result: ok.` lines (L75–L81)** = 29/72/5/8/1/0/0 passed correspond one-to-one to the
  **13 raw files** under `c12-raw-final-s24-fix2/` (7 methods, all exit 0), per the run-citations
  audit.
- The **previous-canonical-file** pointer (L101–102) confirms the **pre-toolchain-fix predecessor
  (23,812 B) is preserved**, and this file (6,875 B) is the canonical post-toolchain-fix re-record.
- **L107 `# C12-VERDICT=PASS`** is the file's final line and the loop's overall verdict.

## 5. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 B**, SHA-256
**`743c2444edc7f215…`**, tracked, clean, newline-terminated. **Lines 71–107** (the final 37 lines)
are quoted byte-exact above: the `# Output detail:` RESULT digest (fmt/clippy/×7 test-results/
machete/deny), the NATIVE BINDING provenance (`.so` sha `d70bd1e9…`, size 9,188,200 B, build_id),
`# PYTHON/NATIVE PARITY … 11 passed in 1.38s (exit 0)`, the SOURCE NOTE (`flat_slots()` rewrite),
the RAW LOGS pointer (`c12-raw-final-s24-fix2/`), the PREVIOUS CANONICAL FILE pointer
(pre-toolchain-fix, 23,812 B, preserved), the evidence-generated timestamp, the SCOPE bound
(local Debian 12, not CI), and the final **`# C12-VERDICT=PASS`**. **0 discrepancies; no file was
modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark/test/build run.*