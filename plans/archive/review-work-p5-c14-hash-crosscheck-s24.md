# Review — P5 C14 hash cross-check ledger, s24

**Verdict: CHANGES_REQUESTED.** The paths and primary JSON hash reproduce, but the ledger does not record the 24 fixture hashes it claims to have recorded.

## Required changes

1. **Replace all 24 `[S24_LIVE_HASH]` placeholders with the actual full SHA-256 results** (`plans/work-p5-c14-hash-crosscheck-s24.md:18–48`). Include the exact reproducible read-only hashing/selection command, capture time and per-path comparisons against the manifest, with discrepancies or missing files explicitly reported. Do not mark placeholder results as verified or claim every hash was recorded.
2. **Complete the citation-check reconciliation and qualify the conclusion** (`:12–14,52–57`). Cross-check the separately cited rerun-checklist hash as a different file from the evidence JSON, with exact values and paths; do not imply a hash mismatch between them. State that current hashes establish file identity at capture, not that the JSON's recorded reaggregation ran on those bytes. Use English for the conclusion.

## Verified

All 24 listed Phase 4 files exist and independently match the full hashes in `plans/work-p5-c14-live-fixture-manifest-s24.md`; the primary evidence JSON hashes to `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`. No source/evidence edits, reaggregation, tests, benchmarks or Git mutation were performed.
