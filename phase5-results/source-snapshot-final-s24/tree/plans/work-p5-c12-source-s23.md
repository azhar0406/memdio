# P5-C12 Source Warning Fixes — Session 23

## Changes

- Removed the unused `MC3M_CHANNELS` import from `memdio-rs/src/dsp.rs`.
- Removed unnecessary mutability from `ang` and deleted unused `n` from `decode_segment` in `memdio-rs/src/lib.rs`.
- Kept the golden-vector description metadata in `memdio-rs/tests/byte_parity.rs`, with a targeted `dead_code` allowance on the field. Added a file-level `non_snake_case` allowance because generated test names intentionally preserve golden scenario IDs; test names were not changed.
- Added root `deny.toml`: allows the MIT project license and observed dependency license identifiers only; warns on duplicate crate versions, denies wildcard dependencies and unknown sources, permits only crates.io's canonical registry, and allows no git sources. No blanket license or source exceptions were added.

## Verification

- `cd memdio-rs && cargo fmt --check` — PASS (exit 0).
- `cd memdio-rs && cargo test --locked` — PASS (exit 0): 115 passed, 0 failed across 5 test binaries; no compiler warnings in the captured output.
- `cd memdio-rs && cargo clippy --all-targets -- -D warnings` — BLOCKED: clippy is not installed for the pinned `1.79.0-x86_64-unknown-linux-gnu` toolchain. Did not switch toolchains or install components. The requested warning sources are addressed, but this environment cannot verify the clippy gate.
- rust-analyzer workspace analysis completed for 10 Rust files.

## Scope

The requested source/config files and this required report are the only files intentionally edited for this task. Existing unrelated worktree changes were left untouched.
