# P5-C12-L1-20-BP-S26 Verification Report

**Task:** Quote lines 1-20 verbatim of `c12-rust-verification-loop.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Extraction
The lines 1-20 of `phase5-results/c12-rust-verification-loop.txt` are as follows:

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
```

## Conclusion
Lines 1-20 of `phase5-results/c12-rust-verification-loop.txt` have been recorded verbatim.
