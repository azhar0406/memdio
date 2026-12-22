# P5-C2-L36-70-DP-S26 — L36-70 of `c2-byte-parity-final-s24.txt`

**Task:** quote lines 36-70 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size / lines | 7,551 B / 148 lines |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |

## L36-70 (verbatim)

```
#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223
#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379
#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd
#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10
#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461
#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a
# Versions:
#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])
#   Python executable: /home/node/work/memdio/.venv/bin/python
#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)
#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)
#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   maturin: maturin 1.16.0
#   pytest: pytest 9.2.0
# Commands to run:
#   cd memdio-rs && cargo test --locked --test byte_parity
#
================================================================================
RUN 1
command: cargo test --locked --test byte_parity
cwd: /home/node/work/memdio/memdio-rs
env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:11Z
UTC end: 2026-12-17T07:52:13Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
   Compiling pyo3-ffi v0.29.3
   Compiling pyo3 v0.29.3
   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s
     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)

running 72 tests
test s1_header_1b_matches_golden_c1_a ... ok
test crc32_computed_correctly_for_test_payloads ... ok
```

No line in L36-70 is empty. All lines end with a single LF.

## Result

L36-70 quoted above: the end of the build-input hashes, the Versions block (Python/pytest/rustc/cargo/rustup/maturin), the command to run, the `=` banner, and the RUN 1 header (command, cwd, env, UTC window, exit 0) with the start of the merged output (compilation lines and the first `72 tests` entries). Whole file: 7,551 B, 148 lines, SHA-256 `b3edf050…47d757`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l36-70-dp-s26.md` | created (this report) |
