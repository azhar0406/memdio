# P5-C12 Rust Loop Facts (s26)

**Task:** Produce the C12 rust loop facts from live evidence, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (no cargo command was run). Only this report written.
**Capture:** 2026-12-17T14:41:51Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. Canonical record

`phase5-results/c12-rust-verification-loop.txt` — 107 lines, 6,875 B, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked and clean (last commit `dfdef82`), ending `# C12-VERDICT=PASS` (L107), evidence generated 2026-12-17T07:46:29Z at HEAD `64fae9b`. The pre-toolchain-fix predecessor is preserved: `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B).

## 2. Loop results (L62–69, all exit 0)

| Step | Window (UTC) | Exit |
|---|---|---:|
| fmt | 07:46:04–05Z | 0 |
| clippy | 07:46:05–07Z | 0 |
| test | 07:46:07–08Z | 0 |
| machete | 07:46:08Z | 0 |
| deny | 07:46:08–09Z | 0 |
| maturin | 07:46:09–10Z | 0 |
| pytest | 07:46:10–11Z | 0 |

Test totals (L74–82): 29 + 72 + 5 + 8 + 1 + 0 + 0 = **115 passed, 0 failed**. Python/native parity: **11 passed** (L92), matching 11 `def test_` in `tests/test_native_python_byte_parity.py`. Clippy: 0 warnings/0 errors. Machete: no unused dependencies. Deny: advisories/bans/licenses/sources ok (3 non-fatal license-not-encountered warnings).

## 3. Toolchain contract (L6–15)

- `memdio-rs/rust-toolchain.toml`: `channel = "1.85.0"`, `profile = "minimal"`, `components = ["rustfmt", "cargo", "clippy"]` → live file identical.
- `memdio-rs/Cargo.toml`: `rust-version = "1.85"` → live identical.
- Workflows: `.github/workflows/rust.yml:42,103` and `parity.yml:50` all pin `"1.85.0"` → live identical (the MSRV exception is recorded in `decisions.md`, vote v1797491336 = A).

## 4. Recorded versions and host

rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0; host Debian 12 bookworm, Linux 7.0.0-38-generic x86_64.

## 5. Input hashes re-checked live

All 12 recorded input hashes (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, src/lib.rs, src/dsp.rs, src/multichannel.rs, tests/byte_parity.rs, tests/dsp_parity_and_ecc.rs, deny.toml, workflows rust.yml/parity.yml) **still match** live `sha256sum` at HEAD. The native `.so` line (L86–87) also matches live: `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, 9,188,200 B.

## 6. Linked raw logs

`phase5-results/c12-raw-final-s24-fix2/` holds 13 files (the 7 named logs plus results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC); `results.tsv` has all 7 rows exit 0.

## 7. Verdict

Confirmed: C12 records a local PASS for the full Rust loop plus maturin/pytest at 07:46Z on the pinned 1.85.0 toolchain, 115 Rust tests and 11 parity tests passed, all recorded input hashes and the native binary identity still match the live tree. This is a local-only PASS (not CI evidence), and it is not a fresh re-execution at HEAD.
