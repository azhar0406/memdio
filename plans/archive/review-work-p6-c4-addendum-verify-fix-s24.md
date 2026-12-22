# Review — P6 C4 addendum verification fix, s24

**Verdict: CHANGES_REQUESTED.** Hashes, coordinates, file attribution and the distinction between verification and authorization are corrected, but the quoted execution order omits a newer required gate and retains a circular owner option.

## Required changes

1. **Make the execution gate complete and non-circular** (`plans/work-p6-c4-addendum-verify-fix-s24.md:43–61,159–164`). The document accurately quotes historical draft §7, but presents items 1–5 as sufficient for insertion and offers C5 as the independent amendment owner. The later `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md:12–46` requires an actual D5-specific authorization record or an explicit decision resolving the evidence gap, approval of exact text if revised, and a separately assigned non-C5 owner because C5 depends on C4. Identify draft §7 as a historical input, reconcile these newer prerequisites without declaring an execution approval, and retain C4's closed gate. Acknowledge that the later rewrite-fix itself has outstanding CHANGES_REQUESTED review; do not substitute a checklist review for authorization.
2. **Keep the proposed mechanism conditional** (`:145,167–169`). The addendum has not been inserted or authorized; describe the D5 line as proposed for supersession, not already superseded, and the dated banner as the proposed mechanism subject to required approvals and exact-text review.

## Verified

The three specified fence bodies each contain 14 lines / 1,360 bytes and SHA-256 `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`. Both files' L76/L86 map, :57/:59 anchors, review coordinates, missing `work-` reference, and present-path absences reproduce. The note correctly states that byte equality does not prove deletion authorization. No source, evidence or Git state was modified; no benchmark was run.
