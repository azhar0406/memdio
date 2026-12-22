# P5 Criterion 7 final approval bindings and latest review verdicts (s26)

**Scope:** Consolidated status of what constitutes a binding C7 approval, the evidence currently on
record, and the latest review verdicts. Report/status reviews are distinguished from approval of the
criterion itself.

## Final approval standing

**Criterion 7 is not criterion-level approved.** The recorded local evidence is a carried-forward
PASS—16 tests passed, exit 0, captured at HEAD `64fae9b`—but no rerun at current HEAD `e1b9066` is
recorded; `phase5-results/INDEX.md` still marks the row PENDING. The current approval-status summary
states that no review approves C7 itself or names the evidence file
`phase5-results/c7-optout-leg-s24.txt` (`plans/work-p5-c7-approval-status-s26.md:15–23,27–31`).

The binding approval needed to close the review gap is **a criterion-level review that names the
exact evidence file** `phase5-results/c7-optout-leg-s24.txt` (1,256 B; SHA-256
`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`) and either accepts the
carried-forward evidence with its provenance limits or requires a fresh stamp
(`plans/work-p5-c7-approval-status-s26.md:147–153`). That approval must not be inferred from an
APPROVED status report, file inventory, or mapping review. This is consistent with the exit table:
Criterion 7 is shown as local PASS, but its only listed APPROVED review is explicitly narrow, predates
the s24 evidence, and G8 records that the evidence was re-read without a rerun
(`plans/work-p5-exit-table-s26.md:73,96,231–240`).

A fresh rerun at `e1b9066` is **conditional, not an unconditional approval prerequisite**: the exit
table says to rerun “if a fresh stamp is wanted” (`plans/work-p5-exit-table-s26.md:239–240`;
`plans/work-p5-c7-approval-status-s26.md:154–157`). INDEX maintenance is a separate task, not the
criterion-level approval (`plans/work-p5-c7-approval-status-s26.md:158–162`).

## Latest review verdicts and binding scope

| Review | Verdict | C7 effect |
|---|---|---|
| `plans/review-work-p5-c7-files-s26.md:1–20` | **APPROVED** | Approves the evidence-file inventory claims (including size, hash, lines, tracking and content). No required changes; the note that a “no rerun / carried-forward” qualifier could be added is non-blocking. It is not a review approving C7 (`plans/work-p5-c7-review-status-s26.md:10`). |
| `plans/review-work-p5-c7-status-fix2-s25.md:1–21` | **APPROVED** | Approves the status report after it correctly describes PASS as carried forward from `64fae9b`, says there was no rerun at `e1b9066`, and says no review approved C7 itself on this evidence (`:7–10,19–21`). Its approval binds that report only. |
| `plans/review-work-p5-c7-status-fix-s25.md:1–13` | **CHANGES_REQUESTED** | Required source-provenance qualification, accurate description of the native-required fallback-leg run (not general no-Rust correctness), and bounded approval/rerun claims. The later fix3 report addresses these points but remains unreviewed (`plans/work-p5-c7-status-fix3-s25.md:30–56,58–76,78–101`; status census `plans/work-p5-c7-approval-status-s26.md:117,138`). |
| `plans/review-work-p5-c7-status-s25.md:1–17` | **CHANGES_REQUESTED** | Required PASS to be qualified as historical carry-forward rather than fresh validation, and required correction of the overbroad Review Summary (`:6–13`). These changes were resolved in fix2 (`plans/review-work-p5-c7-status-fix2-s25.md:7–10`). |
| `plans/review-p5-c7-mapping-verify-s23.md:1–8,50–58` | **APPROVED (narrow)** | Covers collection, selector, naming and provenance only; explicitly disclaims approval of Criterion 7 and says it did not run the parity tests. It predates the s24 evidence. |
| `plans/review-work-p5-c4567-recheck-s26.md:1–10` | **CHANGES_REQUESTED** | Its multi-criterion report review required that C7 approval be distinguished from stale INDEX status, in addition to provenance and hash corrections; it is not itself a C7 approval. Its corrected report remained unreviewed in the approval-status census (`plans/work-p5-c7-approval-status-s26.md:116,118`). |

The s26 approval-status census identifies the only approved C7-adjacent reviews as the narrow
mapping review and two report reviews (fix2, files-s26); none is a criterion approval. It records
fix3 as unreviewed and distinguishes the optional rerun and INDEX fix from the binding review
(`plans/work-p5-c7-approval-status-s26.md:106–125,147–162`). The review-status synthesis reaches
the same conclusion (`plans/work-p5-c7-review-status-s26.md:22–28`).

## Bottom line

Current record: **local PASS carried forward; C7 final approval still awaits a binding
criterion-level review of the named evidence file.** Approval of related reports is not a substitute.
A new run may be requested as a fresh stamp, but the cited record does not make that rerun mandatory.
