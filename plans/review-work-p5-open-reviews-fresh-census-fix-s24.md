# Review — P5 open-reviews fresh-census fix (s24)

**Verdict: APPROVED.** The fix addresses all three required changes with appropriately bounded claims; its embedded current-census script executes read-only and reports filename candidates rather than asserting review absence.

## Verified

- **RC1 — matching limits:** The fix narrows the old 116-row claim to “no filename match” and `REVIEW_STATUS=UNKNOWN_UNTIL_CONTENT_AND_VERSION_CHECK`. It preserves ambiguous path/basename mentions for human review, correctly identifies the differently named C4 review as a counterexample, and warns that mentions alone do not prove review-target/version applicability. The included script ran successfully; current outputs are expressly non-atomic and time-dependent.
- **RC2 — C11 lineage:** The original BLOCKED review at 07:54:11Z says the requested `work-p5-c11-test-evidence-s24.md` did not then exist. That exact target is now present (197 lines); the 08:20:52Z inventory review explicitly APPROVES that same path and line-count version. The fix correctly rejects the nonexistent substitute-path claim and avoids treating line count as byte identity or the approval as covering later changes.
- **RC3 — concurrency/provenance:** The fix describes the original figures as capture-window outputs, states that a glob plus sequential reads is not atomic, distinguishes mtime reconstruction from immutable historical reproduction, and supplies a deterministic parser/reproduction command while requiring preserved bytes/hashes for exact historical reproduction.

The original census and target artifacts remain read-only. No tests, builds, benchmarks, or Git mutations were performed; the embedded command was only checked as a read-only script. No required changes remain.
