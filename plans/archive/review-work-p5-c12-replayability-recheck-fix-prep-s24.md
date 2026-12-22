# Review — P5 C12 replayability recheck fix verification prep (s24)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Identify the correction under review and give accurate recount expectations** (`plans/work-p5-c12-replayability-recheck-fix-prep-s24.md:13,27–32`). The reviewed defect is in `plans/work-p5-c12-replayability-recheck-s24.md`; `...replayability-check-fix-s24.md` is the underlying 56-line source to recount, not the correction being verified. Its actual count is **3** `##` headings, not the example 6; `grep -c` gives APPROVED=0, CHANGES_REQUESTED=1, BLOCKED=0. Check that the correction removes the invented A1/A2 claims as well as correctly naming the approved review. Distinguish the correction from its source throughout.

2. **Restore the full execution/provenance review requirements** (`:36–49`). The original review requires an accurate record of what this recheck actually ran, when and from which working directory, including exit codes and evidence; unsupported live claims must be withdrawn. It also requires the correct deliverable path and a non-atomic-read caveat. Verify all of these, rather than testing only for a blanket “no new cargo or pytest” statement or a possibly historical HEAD. Historical outcomes must not be represented as a new replay.

3. **Correct the pytest and outcome checks** (`:62–65,81–87`). The historical 07:46 command/cwd combination has a known mismatch, not a path that can be verified to have no mismatch: `tests/test_native_python_byte_parity.py` exists at repository root but not under `memdio-rs/tests/`; the displayed interpreter path is relative to `memdio-rs`. Require explicit qualification and do not infer which command actually ran from the exit-zero record. Also verify removal or evidence for the unrelated three-pending-reviews/discrepant-approvals assertion, and distinguish document approval from C12 or overall completion, as the original RC3 requires.

4. **Make lineage verification time-bound and complete** (`:67–77`). `0aee456` was a historical HEAD, not the current one; live HEAD at review is `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Recapture HEAD and UTC with non-atomic-read caveat. The two commands show `0aee456`'s parent and an ancestor relation, but neither proves that `4563094` is the *immediate child* of `6a8e587`, nor establishes the earlier 09:35 fix capture relative to the later commits. Verify parent and commit times directly and avoid attributing later HEADs to that capture.

5. **Reconcile subsequent correction history** (`:3–5`). At prep capture the proposed correction was future work; the correction and fix2 now exist. The first correction's review is CHANGES_REQUESTED for citing a nonexistent analogous review; fix2 retracts that assertion and has no located review. Update the verification targets and check the exact review identities and verdicts without implying the new fix2 is already approved.

## Verified

- The exact underlying review `plans/review-work-p5-c12-replayability-check-fix-s24.md` is APPROVED. The 12 recorded input hashes all match the current named files, but that time-bound subset does not prove complete dirty-tree or environmental identity.
- `0aee456` has parent `868db9a`; `4563094` has parent `6a8e587`. The historical evidence records command outcomes, not a new run by this review.

No source, evidence or Git state was modified; no cargo, tests, replay or benchmark was run.
