# Review — Phase 6 merge-map fix5, session 24

**Verdict: CHANGES_REQUESTED.** The submitted deliverable `plans/work-p5-c12-toolchain-fix-s24.md` is a Phase 5 Rust toolchain report, not the requested Phase 6 merge-map fix. No `plans/work-phase6-merge-map-fix5-s24.md` was found and the merge map still ends at §4. The C12 work is outside this review.

## Required changes

1. Provide the requested Phase 6 remediation addressing every item in `plans/review-phase6-merge-map-fix4-s24.md` and the detailed fix3 review; keep execution blocked pending owner decisions and review. The subsequently available `plans/work-phase6-merge-map-fix4-s24.md` is a relevant draft, not the unrelated C6 checklist described in the earlier review, but does not close these findings.
2. Repair and freeze the complete per-path disposition manifest with reference impact, tracking state, owners and approval, and invalidate on drift. The fix4 draft directs `git mv` for all 417 listed files; at review time 236 of those paths are untracked, for which that instruction fails. Reconcile its stated 318 count with its actual list and protect live controls.
3. Replace the proposed rewrite table with a complete, reviewed source-relative inventory covering inbound/outbound links and non-Markdown consumers. For example, the draft marks `../decisions.md#L32` in moved `plans/release-cut-workflow.md:21` as “keep”, which would resolve under `plans/` rather than repository root after relocation; the actual rewrite must reflect the approved moved source and target. Secure the necessary scoped edit approvals.
4. Do not declare the flat C5 summary authoritative without the governing owner’s decision. Replace the draft's still-invalid `git diff --short` and existence-only test with valid frozen-baseline and append-only checks; preserve the existing stub. Reconcile C1/C3 README ownership, C3 rewrite authority, C2 decisions, C4 supersession and full C7 scope/gates with the governing plan before representing the map as executable.

## Verification

The unrelated C12 work record was identified by its title and contents. The merge map has only §§1–4. The fix4 manifest count and tracking states were checked read-only; no Git mutations, source edits, tests or benchmarks were performed.
