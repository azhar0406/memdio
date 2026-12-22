# Review — P5 C3 evidence-header lines Q (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the maturin pinning claim in §Field verification.** The report says maturin 1.16.0 is “as pinned in the repo toolchain.” Live repository configuration pins Rust 1.85.0 in `memdio-rs/rust-toolchain.toml` and the CI workflows, but does not pin maturin 1.16.0; the workflows install maturin without a version constraint. The observed local `.venv/bin/maturin --version` is 1.16.0, but that is a live installed version, not a repository toolchain pin. Describe it as such or point to a real pin.

## Verified

- `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 bytes / 73 lines, SHA-256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`, tracked and clean. Its first 12 lines match the report verbatim.
- The recorded host/OS, evidence timestamp/run window, snapshot manifest digest and checksum file, Python 3.11.2, pytest 9.2.0, pinned Rust/cargo 1.85.0, and recorded exit/summary agree with live files or recorded evidence. No test or benchmark was run for this review.
- `memdio search` succeeded.

Only this review file was written.
