# P5-C12-L1-50-CP-S26 — L1-50 of `c12-rust-verification-loop.txt`

**Task:** quote lines 1-50 verbatim of `phase5-results/c12-rust-verification-loop.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size / lines | 6,875 B / 107 lines |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |

## L1-50 (verbatim)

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
```

Empty lines: . All lines end with a single LF.

## Result

L1-50 quoted above: the C12 header (criterion, capture time, HEAD `64fae9b`, working dir, toolchain contract: pinned channel, components, rustup version), the recorded tool versions (rustc, cargo, rustfmt, clippy, cargo-machete, cargo-deny, maturin), and the HOST section (uname, PRETTY_NAME, VERSION_ID), ending just before the COMMANDS list. Whole file: 6,875 B, 107 lines, SHA-256 `743c2444…6fe79`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-l1-50-cp-s26.md` | created (this report) |
