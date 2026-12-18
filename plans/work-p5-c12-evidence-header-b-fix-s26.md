# P5-C12-EVIDENCE-HEADER-B-S26 Verification Report (revised)

**Task:** Verify header command/tool/host/UTC and exit markers in `phase5-results/c12-rust-verification-loop.txt` live.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.
**Revision:** applies `plans/review-work-p5-c12-evidence-header-b-s26.md` (CHANGES_REQUESTED, 2 changes); supersedes `plans/work-p5-c12-evidence-header-b-s26.md`.

## 1. Header Verification
The evidence file `phase5-results/c12-rust-verification-loop.txt` was audited for its metadata.

| Field | Live Value | Status |
| :--- | :--- | :---: |
| **Host / OS** | Host (`:49`): `Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux`; OS (`:50–51`): `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, `VERSION_ID="12"` | ✅ Present |
| **UTC Timestamp** | `2026-12-17T07:46:29Z` (evidence generated, `:104`) | ✅ Present |
| **HEAD** | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (recorded at `:2`; historical, not the current HEAD) | ✅ Present |
| **Toolchain** | `rust-toolchain.toml: channel = "1.85.0"`, `rustup 1.29.3` | ✅ Present |
| **Working Dir** | `/home/node/work/memdio/memdio-rs` (`:4`) | ✅ Present |

**Recorded tool versions (`:40–45`):** rustc 1.85.0 (4d91de4e4 2025-02-17); cargo 1.85.0 (d73d2caf9 2024-12-31); rustfmt 1.8.0-stable (4d91de4e48 2025-02-17); clippy 0.1.85 (4d91de4e48 2025-02-17); cargo-machete 0.10.1; cargo-deny 0.22.3 (plus maturin 1.16.0 at `:46`). The pin/components and rustup version above do not replace these fields.

**Scope (reported separately, `:105–106`):** `local Debian 12 x86_64 run with the exact pinned toolchain and input hashes above. Not CI evidence (criterion 13).`

### Command and Provenance
The file does not use a single "Exact command" line but instead details a "TOOLCHAIN CONTRACT" and a "Sourcing" process:
- **Toolchain**: Explicitly pinned to `1.85.0` with `rustfmt`, `cargo`, and `clippy`.
- **Inputs**: 12 input hashes are recorded, including `Cargo.toml`, `Cargo.lock`, and `src/lib.rs`.
- **Native Binding**: Records the built `.so` size (9,188,200 B) and SHA-256.

## 2. Command and Exit Marker Verification
The five commands required by `plans/phase5-exit-criteria.md:16` are listed at `:53–58` (sequential, from `memdio-rs/`, on the pinned 1.85.0 toolchain), each with its own UTC window and exit 0 at `:63–67`:

| # | Command (`:53–58`) | UTC window (`:63–67`) | Exit |
|---|---|---|---|
| 1 | `cargo fmt --check` | 2026-12-17T07:46:04Z .. 07:46:05Z | 0 |
| 2 | `cargo clippy --all-targets -- -D warnings` | 2026-12-17T07:46:05Z .. 07:46:07Z | 0 |
| 3 | `cargo test --locked` | 2026-12-17T07:46:07Z .. 07:46:08Z | 0 |
| 4 | `cargo machete` | 2026-12-17T07:46:08Z .. 07:46:08Z | 0 |
| 5 | `cargo deny check` | 2026-12-17T07:46:08Z .. 07:46:09Z | 0 |

Additional provenance (follow-on steps): `../.venv/bin/maturin develop --locked` (`:59`) exit 0, window 07:46:09Z .. 07:46:10Z (`:68`); `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` (`:60`) exit 0, window 07:46:10Z .. 07:46:11Z (`:69`), with `11 passed in 1.38s` (`:93`).

- **Python/Native Parity**: `11 passed in 1.38s (exit 0)`
- **Overall Verdict**: `C12-VERDICT=PASS` (`:107`)

## Conclusion
The evidence file `phase5-results/c12-rust-verification-loop.txt` contains all required provenance and identity markers: the HOST/OS fields, the recorded tool versions, and all five criterion-12 commands each with a UTC window and exit 0, plus the maturin and native-pytest follow-on steps. It correctly concludes with `C12-VERDICT=PASS`.
