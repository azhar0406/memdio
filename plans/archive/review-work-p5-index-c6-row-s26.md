# Review — P5 INDEX C6 row (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the mismatch conclusions (M1–M3) by respecting the INDEX row's scope.** The row names 16 `c6-loader-contract-...` matrix artifacts and marks those expected paths `PENDING`. All 16 are absent. The local `c6-loader-pipeline-parity-s24.txt` file has a different name and provenance, and its presence does not make the row's expected matrix paths exist. The report itself acknowledges the matrix portion of PENDING is accurate (§4), but then calls the filename and status “mismatches” and says the row's PENDING state is stale because a local proof exists (§3, §5). Withdraw those as INDEX-row mismatches. At most, state as a separate context note that C6 has a local approved PASS while its distinct 16-cell matrix inventory remains pending; the approved C6 status record expressly preserves this boundary (`plans/work-p5-c6-approval-status-fix-s26.md:82–91`). Similarly, an empty notes cell is not by itself a false row claim; do not call it an omission mismatch absent an INDEX rule requiring this local artifact to be listed. If asserting a true stale-status mismatch, identify the row's precise criterion-level assertion and reconcile it with the INDEX's matrix filenames/status definition and the separate local-only scope.

## Verified

- INDEX row 16 matches the quoted wording and lists the 16 matrix filenames. Per INDEX's own status definition (L7), PENDING is for expected files awaiting rerun; the corresponding `c6-loader-contract-*` files are currently 0/16. Thus the row's matrix-file status is accurate.
- The local file identity is accurate: `phase5-results/c6-loader-pipeline-parity-s24.txt` is 1,895 bytes, 24 lines, SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, tracked and clean. Its final-snapshot manifest entry and tree copy match, with manifest `origin: untracked` describing capture-time provenance.
- The artifact records the local-only pytest command, 12 passed, exit 0, zero skipped/failed, and historical HEAD `64fae9b`. A later s25 report and its APPROVED review independently record an exit-0 / 12-pass local rerun at current HEAD `e1b9066`; the approved C6 status report distinguishes that local criterion PASS from the still-pending 16-cell INDEX matrix.
- No corresponding matrix-named C6 files exist. The criterion is explicitly local-only (`plans/phase5-exit-criteria.md:10`), so the existence of local evidence does not establish that the INDEX's separate matrix files were produced.

Only this review file was written.
