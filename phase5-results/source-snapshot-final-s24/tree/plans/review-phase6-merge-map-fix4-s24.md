# Review — Phase 6 merge-map fix4, session 24

**Verdict: CHANGES_REQUESTED.** The reported deliverable is a C6 checker checklist for a different review, not the assigned merge-map remediation. The target map still ends at §4 despite promising §5.

## Required changes

1. Implement and review the complete per-file move/disposition manifest requested in `plans/review-phase6-merge-map-fix3-s24.md`, with path, destination, owner, rationale, reference impact and approval status. Freeze and invalidate on drift; do not make the unsafe dynamic `find` generator authoritative or move live control files by default.
2. Produce the exact pre-reviewed link-rewrite inventory with correct moved/kept target and source-relative semantics, anchors and non-Markdown consumers; obtain owner approval for edits outside current scopes. Do not leave TBD rows or defer inventory until after moves.
3. Obtain authorized resolution of the C5 summary path and preserve the flat stub. Restore meaningful frozen-input and append-only checks, replacing the invalid `git diff --short` proposal, without weakening existing protections.
4. Align chunk ownership and dependencies with the governing plan: C6 is read-only, C4 uses supersession, and C3 rewrites, README ownership, C2 dispositions and C7's full scope/gates require explicit reconciliation. Correct unsupported attribution/count/completion claims and keep the map blocked until reviewed.

## Verified

`plans/phase6-c6-execution-checklist-fix-s24.md:1–20` identifies a separate C6 checklist task. The merge map still has only §§1–4, and the prior remediation brief still contains the rejected dynamic generator, TBD rewrites and invalid frozen check. No source edits, Git mutations or benchmarks were performed.
