# REVIEW — work-p5-c12-criteria-exact-ab-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Re-verified
- **Line number is correct:** `plans/phase5-exit-criteria.md:16` is criterion 12 (213 bytes).

## Required change
1. **The quote is not exact - the backticks around the proof command were dropped.** Live, line 16 is:
   `12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**`
   The report quotes the command without its surrounding backticks, so the text is not verbatim. Restore them.

## Why changes
The task is an exact quote; dropping inline-code markers is a formatting change, not a verbatim copy.
