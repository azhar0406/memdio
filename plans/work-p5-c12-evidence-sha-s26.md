# P5 C12 EVIDENCE SHA256 (s26, read-only)

**Date:** 2026-12-17 (UTC 14:10) · **Branch:** `phase5-parity` @ HEAD `e1b9066`
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** Record sha256 of `c12-rust-verification-loop.txt`.

---

## 1. Criterion 12

From `plans/phase5-exit-criteria.md` line 12-13 area: criterion 12 is the Rust verification loop (fmt, clippy, test, machete, deny, maturin develop, native parity pytest). The evidence file is `phase5-results/c12-rust-verification-loop.txt`.

## 2. Verified facts (2026-12-17, read-only)

| Check | Result |
|---|---|
| File | `phase5-results/c12-rust-verification-loop.txt` |
| Size | **6,875 bytes** (`ls -l` shows 6875) |
| Line count | **107 lines** (`wc -l`) |
| sha256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| mtime | 2026-12-17 07:46 |
| git log (last commit) | `dfdef82` (`wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) |
| git status | clean (tracked, no modifications) |

## 3. Content summary

Header: `CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` — repo `/home/node/work/memdio`, branch `phase5-parity`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (dirty worktree noted), working directory `memdio-rs/`.

- Toolchain contract: pinned 1.85.0 (`memdio-rs/rust-toolchain.toml`), MSRV exception approved (decision A for vote v1797491336), pyo3 0.29.3 fixes RUSTSEC-2026-0176/0177; serde_json/serde upgrades for RUSTSEC-2026-0649/0650/0659; yanked 1.0.229 → 1.0.230; `Cargo.lock` sha256 `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`.
- Commands and exits: fmt (0), clippy (0), test (0), machete (0), deny (0), maturin (0), pytest native parity (0) — all 2026-12-17T07:46:04Z → 07:46:11Z.
- Test counts: 29 + 72 + 5 + 8 + 1 + 0 + 0 tests, all ok.
- Native binding rebuilt: `memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (9,188,200 B, sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`), build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, wheel `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl`.
- Python/native parity: `11 passed in 1.38s`, exit 0.
- Source note: `byte_parity.rs` `flat_slots()` rewritten from unstable `slice::as_chunks` to `chunks_exact(4)` (stable at 1.85.0), semantics unchanged.
- Verdict: `C12-VERDICT=PASS`; evidence generated 2026-12-17T07:46:29Z; scope is local Debian 12 x86_64 (not CI, criterion 13).
- Prior canonical file preserved: `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B, generated 2026-12-17T04:36Z on stable=1.100.1).

## 4. Bottom line

`phase5-results/c12-rust-verification-loop.txt` is **6,875 bytes / 107 lines**, sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked and clean at `dfdef82`. Criterion 12 evidence (PASS), captured s24 freeze at HEAD `64fae9b`.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c12-evidence-sha-s26.md` (this file).*
