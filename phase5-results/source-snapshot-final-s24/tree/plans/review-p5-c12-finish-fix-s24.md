# Review — Phase 5 C12 finish fix, session 24

**Verdict: CHANGES_REQUESTED.** The reported deliverable addresses the separate rerun-checklist review, not the assigned C12 finish fixes. It describes future procedures and expressly records that no build or test was run; it is not evidence that C12 was repaired.

## Required changes

1. Resolve the Rust toolchain/MSRV and CI conflict identified in `plans/review-p5-c12-finish-s24.md:5`: the current `memdio-rs/rust-toolchain.toml:16` still says floating `stable`, Cargo uses PyO3 0.29, and both Rust and parity workflows still specify 1.79. Honor the 1.79 requirement with an authorized advisory resolution, or obtain explicit authorization for an MSRV change, pin a reproducible supported compiler and update all relevant CI/build contracts. Do not declare C12 green until this is resolved.
2. Freeze and identify the approved input state, resolve lock/advisory drift, and rerun the five C12 checks with complete versioned no-clobber evidence as requested in the prior review. The historical C12 record claims PyO3 0.29.0/serde_json 1.0.157, while the live lock currently has 0.29.3/1.0.154; do not attribute that older PASS to the current state without matching contents and hashes.
3. Build the native binding from that same frozen snapshot and selected interpreter; record its hash, ABI and build provenance, and rerun the native-required Python byte-parity/authority/ECC tests and affected gates. The supplied checklist includes a future recipe, but its own lines 7–9 say no build or test was performed.

## Verified

`plans/work-p5-rerun-checklist-fix2-s24.md:1–9` identifies itself as a fix for `plans/review-p5-rerun-checklist-fix-s24.md`, a different assignment. No source edits, Git mutations, tests or local benchmarks were performed during this review.
