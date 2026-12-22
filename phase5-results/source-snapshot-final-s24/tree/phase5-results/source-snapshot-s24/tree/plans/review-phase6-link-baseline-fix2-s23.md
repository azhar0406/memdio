# Review — Phase 6 link-baseline fix-2 S23

**Verdict: APPROVED**  
**Review date:** 2026-12-17  
**Scope:** Read-only review of the current `plans/phase6-link-baseline-s23.md` (fix-2 state) and `plans/work-phase6-link-baseline-fix2-s23.md` against the 4 required changes in `plans/review-phase6-link-baseline-fix-s23.md`. No source files or git state were modified.

## Prior review context

Fix-1 (`plans/work-phase6-link-baseline-fix-s23.md`) addressed the original 2 blockers (narrow exclusion, C5 manifest schema) but was found CHANGES_REQUESTED with 4 new blockers: (1) exclusion called an unchanged strict gate; (2) segment-anywhere filter overbroad; (3) verification not fail-closed; (4) ownership/audit-trail unresolved. Fix-2 addresses all 4.

## Independent verification

### Blocker 1 — exclusion labeled as unapproved policy exception
- §0 status, §1.1, §7, and §10 now state: any target-side exclusion is an **unapproved policy exception**, not "the strict gate unchanged." The gate's meaning changes from zero-broken to zero-unexempted.
- §10 explicitly corrects the fix-1 work report's claim that both blockers were fully resolved.
- The absolute zero-broken gate remains **blocked at FAIL=86** until explicit owner authorization.
- Independent strict run confirms: `OK=132 WARN=0 FAIL=86`, exit 2. ✓

### Blocker 2 — exception bounded to approved identities and anchored root
- The segment-anywhere rule is explicitly **withdrawn/rejected** in §1.1 and §7.
- Any future authorized exception requires: exact approved finding identities `(source, line, kind, target)` with pre/post-move mapping, anchored to `<repo-root>/.cao-tasks/20261205-phase0-resume/...`, lookalike/nested/outside-root/`..`/symlink escapes still failing, omissions reported independently.
- §8 test matrix includes all requested cases: clean, existing-target, new-typo-in-historical-tree, lookalike-dir, nested-copy, outside-root, dotdot-escape, symlink-escape, verification-still-fails, warning-only-strict/nonstrict, invocation-error. ✓

### Blocker 3 — fail-closed verification script
- §8 replaced the old non-asserting shell block with an executable script (`bash -n` PASS, 139 lines).
- Captures and asserts strict exit codes (`before`: rc 2; `after`: rc 0), stops on mismatch.
- Compares 86-finding **identity multiset** against §2–§4 tables before execution.
- After any authorized exception, validates `exemptions[]` inventory matches approved list exactly.
- Uses `APPROVED_E6_PATH`/`APPROVED_LINUX_PATH` env vars instead of assuming pre/post-move paths.
- Verifies frozen artifact SHA-256 (`bf7375d3…`) and repoint occurrence count.
- §4 qualifies repoints as candidate/pending, notes vanished originals cannot be directly compared. ✓

### Blocker 4 — ownership and audit-trail reconciliation
- §7 C5 row and sequencing mark manifest schema, summary location (`plans/archive/CONSOLIDATION-SUMMARY.md` vs `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`), C5 assignment, and stub contents as **pending plan-owner reconciliation**.
- `reference-manifest.txt` remains free of classification rows, but must follow the full move schema (every actual move including C1/C2, from an approved explicit manifest, with actual dates — not C3-only/static 2026-12-16).
- Source-retirement vs identity-scoped checker-exception are explicitly alternatives requiring plan-owner selection. ✓

## Notes (non-blocking)

- The fix-1 work report (`plans/work-phase6-link-baseline-fix-s23.md`) still contains the overclaimed "both blockers fully resolved" statement; §10 of the baseline correctly flags this as incorrect. The fix-1 report was out of fix-2's edit scope.
- The blocked gate (FAIL=86) is the correct state until plan-owner decisions are made; this review approves the document's accuracy and fail-closed design, not gate passage.

## Conclusion

All 4 required changes from `plans/review-phase6-link-baseline-fix-s23.md` are addressed. The baseline now correctly labels the exclusion as an unapproved policy exception, withdraws the overbroad segment rule, provides a fail-closed verification script with identity comparison and full test matrix, and marks ownership/audit-trail as pending reconciliation. No required changes remain.
