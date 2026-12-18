# Review — Phase 5 exit audit (s30)

**Verdict: APPROVED** (re-review: all 3 required changes resolved)

The audit's 16-row structure, evidence hashes, cited approval verdict lines, C13 blocked state, and C16 MET state otherwise reproduce. The C14 CLI check also reproduces (`--help` rc 0, `aggregate` rc 2, fixture overall PASS). The original review required three evidence/reproducibility corrections; their resolution is verified below.

## Original required changes — resolved

1. **Correct the pinned-toolchain statement at `plans/phase5-exit-audit-s30.md:8-9`.** It calls cargo/rustc **1.100.1** the pinned toolchain. Live root rustc/cargo are 1.100.1, but `memdio-rs/rust-toolchain.toml:17-20` pins **1.85.0**, and `(cd memdio-rs && rustc/cargo --version)` returns 1.85.0; the C12 evidence records the same at `phase5-results/c12-rust-verification-loop.txt:40-41`. Distinguish the root default from the memdio-rs pin and state the toolchain used for the reported live cargo commands; do not label 1.100.1 as pinned.
2. **Repair the C12 approval-of-record hash binding.** `plans/review-p5-c12-frozen-s30.md:12` records `743c2444…1c3666fe79` and later claims an exact live match, but the live artifact (and the audit row itself) is `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (`…1c3676fe79`). Correct that review or provide an approved successor with the exact hash before relying on it as a byte-bound approval-of-record. The audit's C12 evidence hash itself is correct.
3. **Include the Rust matrix axis in the C13 citation at `plans/phase5-exit-audit-s30.md:32`.** The cited `.github/workflows/parity.yml:29-36` ends before `rust: ["0", "1"]`, which is line **37**. Change the reference to `:29-37` so it supports the full OS × Python × Rust matrix claim.

## Re-review evidence (2026-12-18)

1. **Toolchain — resolved.** `plans/phase5-exit-audit-s30.md:8-14` now distinguishes the root 1.100.1 default from the `memdio-rs` 1.85.0 pin and states that the C2/C12 cargo commands ran inside `memdio-rs`. Live `(cd memdio-rs && rustc --version && cargo --version)` returned rustc/cargo **1.85.0**, matching `memdio-rs/rust-toolchain.toml:17-20` and the C12 evidence.
2. **C12 hash — resolved.** `plans/review-p5-c12-frozen-s30.md:12,21` now records the full live value. Independent `sha256sum phase5-results/c12-rust-verification-loop.txt` returned `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, exactly matching both citations. The old value remains only in the explicitly historical correction note.
3. **C13 matrix citation — resolved.** The C13 row (now audit line 37 after the tooling-text insertion) cites `.github/workflows/parity.yml:29-37`; live line 37 is `rust: ["0", "1"]`, so the full OS × Python × Rust claim is covered.

No required change remains from the original three items.
