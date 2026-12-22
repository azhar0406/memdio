# P5 C12 Replayability Recheck — Fix 2 (s24)

**Task:** address the CHANGES_REQUESTED finding in
`plans/review-work-p5-c12-replayability-recheck-fix-s24.md` by correcting the analogous-review
claim in `plans/work-p5-c12-replayability-recheck-fix-s24.md` and checking its references.

**Mode:** Read-only correction note. No source/evidence files or Git metadata were changed. No
Cargo, tests, builds, benchmarks, or replay were run. This new plan is the only file written.

## Required change — correct the review identity

The earlier fix incorrectly claimed that a distinct
`plans/review-p5-c12-replayability-check-fix-s24.md` existed with a CHANGES_REQUESTED verdict,
contrasting it with an approved review. That exact path does not exist in the plans directory and
the asserted separate verdict is unsupported. Retract the claim; do not use it to distinguish or
qualify the approval.

The exact live review of the underlying replayability-check fix is
`plans/review-work-p5-c12-replayability-check-fix-s24.md`. It is 12 lines and says **APPROVED** on
line 3. It reviews `plans/work-p5-c12-replayability-check-fix-s24.md`. Use this exact path whenever
referring to that review. Its approval is limited to the fix document and does not establish a new
C12 execution, a replay, or overall Criterion 12 completion.

The file `plans/review-p5-c12-replayability-check-s24.md` does exist, but it is a differently named
review, not evidence for the fabricated `...check-fix...` path or verdict claim. Do not conflate it
with the exact live review above.

## Reference audit

Checked the prior fix document for review-path/verdict assertions. The false statement at its
§“Actual approval target” (lines 41–45) and the repeated assertion at its §“Limits of the 12 hashes
and outcome language” (lines 145–146) are withdrawn. The approved-review references at lines 38–40,
68, 113–115, and 143 are consistently identified by the exact live path:
`plans/review-work-p5-c12-replayability-check-fix-s24.md`.

The review finding required correction of the fabricated analogous-review claim; it did not
invalidate the fix's separately verified counts, provenance limitations, or bounded replayability
language. Those claims remain subject to the qualifications in the prior fix. In particular, the
12 recorded hashes are only a subset check, historical command outcomes are not a new run, and
replayability remains conditionally specified rather than independently demonstrated.

## Verification and disposition

Read-only path check confirms that
`plans/review-work-p5-c12-replayability-check-fix-s24.md` exists and the claimed
`plans/review-p5-c12-replayability-check-fix-s24.md` does not. The unrelated
`plans/review-p5-c12-replayability-check-s24.md` exists. No references in this new note assert the
nonexistent review or its unsupported verdict. No other changes were made.

**Disposition:** the CHANGES_REQUESTED review-identity issue is addressed in this correction note.
This statement does not claim an external approval of this note or any overall C12 status.
