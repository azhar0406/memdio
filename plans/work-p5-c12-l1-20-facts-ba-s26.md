# P5-C12-L1-20-FACTS-BA-S26 — L1-20 of `c12-rust-verification-loop.txt`

**Task:** quote lines 1-20 of `phase5-results/c12-rust-verification-loop.txt` verbatim with its SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size / lines | 6,875 B / 107 lines |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |

## L1-20 (verbatim)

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
```

L1 contains an em dash (`—`, U+2014). L2 ends in the HEAD hash; L3 starts with 7 spaces. L5, L19 are a single `#`. L18 ends with a backslash (a wrapped shell command). All lines end with a single LF.

## Result

L1-20 quoted above with SHA-256 `743c2444…6fe79` (whole file 6,875 B, 107 lines): the refreshed criterion-12 header, the MSRV toolchain contract block (pin 1.85.0, workflow edits, pyo3 RUSTSEC rationale, decision A, rustup install command), and the start of the dependency snapshot (pyo3 family 0.29.3).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l1-20-facts-ba-s26.md` | created (this report) |
