# Review — Phase 5 C12 finish, session 24

**Verdict: CHANGES_REQUESTED.** The recorded five-step run passed on a newer compiler, but the change breaks the required Rust toolchain contract and its evidence is not attributable to the current dependency snapshot.

## Required changes

1. **Resolve the mandatory MSRV/toolchain conflict before claiming completion.** `rust-ai-tooling.md:5,25–26,62` explicitly requires Rust 1.79; `memdio-rs/rust-toolchain.toml` replaces it with floating `stable`, and `memdio-rs/Cargo.toml` moves PyO3 to 0.29. The crate registry confirms PyO3 0.29.0 requires Rust 1.83; `.github/workflows/parity.yml:48–50` and `.github/workflows/rust.yml:40–42,101–103` still explicitly select 1.79. The new `memdio-rs/tests/byte_parity.rs` `as_chunks` also requires a newer Rust release. Restore the required toolchain/compatible code and resolve the security advisory under an explicitly authorized policy, **or** obtain an explicit change to the project's 1.79/MSRV requirement, use a reproducible pinned supported compiler, and update every CI/toolchain/build contract with a matching green run. Do not silently substitute a floating compiler or weaken the advisory gate.

2. **Re-establish immutable run provenance and dependency/security results.** The report and `phase5-results/c12-rust-verification-loop.txt` claim PyO3 0.29.0 and serde_json 1.0.157, but the live `memdio-rs/Cargo.lock` during review has PyO3 0.29.3 and serde_json 1.0.154. Shared worktree changes may have occurred after the run; the evidence records no complete input or lockfile digest to distinguish them. Freeze/preserve the exact approved source, lock, policy/config, and toolchain contents, record their hashes before/after, reconcile versions against the required advisory floor, and rerun all five required steps including `cargo deny check` with fresh non-clobber evidence. Preserve the historical pass as a historical result only.

3. **Prove parity against the rebuilt binding at the reviewed snapshot.** The Rust `cargo test` log includes 72 Rust golden tests, but does not show that the changed PyO3 binding was rebuilt for the selected interpreter and passed the Python/native byte-parity and authority/ECC tests. Build the extension against the frozen dependencies/toolchain; record binary hash, build command and interpreter/ABI, then rerun the native-required parity tests and affected gates without benchmarks. Do not infer cross-language byte parity from historical extension or Rust-only logs.

## Verification and limits

- Developer's logs report all five steps exiting 0 on rustc 1.100.1, with 115 Rust tests; this is a historical local result, not a Rust 1.79 or current-snapshot proof. Independent `cargo check --locked --offline` and `cargo fmt --check` passed on the currently selected stable toolchain.
- Attempting `cargo +1.79.0 check --locked --offline` could not download the live lock's PyO3 0.29.3, so no independent 1.79 build result is claimed. Crates.io metadata independently confirms PyO3 0.29.0 MSRV 1.83. No local benchmarks, source edits, or Git mutations were performed.
