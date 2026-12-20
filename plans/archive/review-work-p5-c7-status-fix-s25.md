# Review — P5 C7 status fix (s25)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the historical-source comparison** (`plans/work-p5-c7-status-fix-s25.md:22–26`). The `64fae9b..e1b9066` Git diff includes `tests/_parity_native.py` and Rust source changes, not just the determinism import removal. But the evidence's HEAD label does not prove the run used clean commit blobs: the cited earlier snapshot already contains the current helper and determinism file, while its Rust `lib.rs`/`multichannel.rs` and native binary differ from the final snapshot. Report commit differences as such and distinguish snapshot comparisons from unproven run-time inputs; withdraw the unsupported assertion that no relevant source change is known.
2. **Describe opt-out and native-required behavior accurately** (`:3–4,27–29,43–46`). `MEMDIO_USE_RUST=0` selects the fallback leg, but this command also sets `MEMDIO_PARITY_REQUIRE=1`; the selected test files explicitly load and compare the native extension. Do not describe the run as operating “without Rust extensions” or as proving general fallback correctness. Limit the result to the recorded 16 tests and exit code in that captured environment, carried forward rather than freshly validated at HEAD.
3. **Correct the approval and rerun conclusions** (`:33–49`). The cited mapping review is narrow and predates the evidence; that does not by itself prove it is the only review on record. State the bounded search/time or narrow the claim to cited reviews. `plans/work-p5-exit-table-s26.md:231–240` describes rerunning as the closing condition **if a fresh stamp is wanted**, not an unconditional requirement for criterion closure or a review of that rerun. Present these as open verification/approval questions, not an established mandatory route, unless separate authority is cited.

## Verified

The evidence is 1,256 bytes and 16 lines, with SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`; its recorded command, 16 passes and exit 0 match. `64fae9b` is an ancestor 30 commits behind `e1b9066`, and the mapping review's quoted narrow scope and timestamps match. No source or Git state was changed; no tests or benchmarks were run.
