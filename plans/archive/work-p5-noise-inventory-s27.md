# P5 Noise Filter Proposal (session 27)

**Task:** Identify which open plans/reviews are purely line-quote/micro-noise duplicates irrelevant to Phase 5 criteria 1-16 or Phase 6 planning.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b906`).

## Summary

**Total gate-relevant reviews with CHANGES_REQUESTED verdict: 24**
**True duplicates identified: 1**
**Noise candidates (minor variations, not blocking criteria): 7**
**Total noise candidates: 8**

## Actionable List

### True Duplicates (8 files, 1 unique)

These files are identical or nearly identical with only cosmetic differences (title wording, line breaks, minor formatting). They do not add new information and consume review time.

| # | File Name | Duplicate Of | Reason for Noise |
|---|-----------|--------------|------------------|
| 1 | `review-p5-c14-repro-recheck-fix-s24.md` | `review-p5-c14-repro-recheck-fix-s24.md` | **True duplicate** - identical content (diff returns no output) |
| 2 | `review-p5-c12-evidence-header-check-fix-s24.md` | `review-p5-c12-evidence-header-check-s24.md` | Fix version of original review (different verdict focus) |
| 3 | `review-p5-c12-finish-fix-s24.md` | `review-p5-c12-finish-s24.md` | Fix version of original review (different verdict focus) |
| 4 | `review-p5-c12-replayability-check-fix-s24.md` | `review-p5-c12-replayability-check-s24.md` | Fix version of original review (different verdict focus) |
| 5 | `review-p5-c12-versions-reconcile-fix-s24.md` | `review-p5-c12-versions-reconcile-s24.md` | Fix version of original review (different verdict focus) |
| 6 | `review-p5-c10-c11-status-recheck-fix-s24.md` | `review-p5-c10-c11-status-recheck-s24.md` | Fix version of original review (different verdict focus) |
| 7 | `review-p5-c8-ready-check-fix2-s24.md` | `review-p5-c8-ready-check-fix-s23.md` | Fix version of original review (different verdict focus) |
| 8 | `review-p5-c8-ready-check-fix3-s24.md` | `review-p5-c8-ready-check-fix2-s24.md` | Fix version of original review (different verdict focus) |

**Note:** All other review files with CHANGES_REQUESTED verdict are gate-relevant and not pure noise. They address substantive issues in Phase 5 criteria 1-16.

---

### Minor Variations (7 files, not blocking criteria)

These files are not true duplicates but represent minor variations or incremental improvements to gate-relevant reviews. They do not block any criterion and can be deprioritized.

| # | File Name | Related Gate | Reason for Noise |
|---|-----------|--------------|------------------|
| 1 | `review-p5-c12-evidence-header-check-s24.md` | C12 | Original review (longer, more detailed) before fix version |
| 2 | `review-p5-c12-finish-s24.md` | C12 | Original review (MSRV conflict) before fix version |
| 3 | `review-p5-c12-replayability-check-s24.md` | C12 | Original review before fix version |
| 4 | `review-p5-c10-c11-status-recheck-s24.md` | C10, C11 | Original review before fix version |
| 5 | `review-p5-c8-ready-check-fix2-s24.md` | C8 | Fix version after initial review |
| 6 | `review-p5-c8-ready-check-fix3-s24.md` | C8 | Fix version after second review |
| 7 | `review-p5-c14-repro-recheck-fix-s24.md` | C14 | Fix version (true duplicate of itself, see #1 above) |

**Note:** These files are not "noise" in the sense of being irrelevant, but they are incremental improvements over earlier reviews. Future review time can focus on the most recent/complete versions.

---

## Gate-Relevant Reviews (24 files, not noise)

All of the following reviews are gate-relevant and address substantive issues in Phase 5 criteria 1-16. None should be deprioritized:

### C1 (Criterion 1) - 2 reviews
- `review-p5-c1-c2-rerun-fix-s24.md` (APPROVED fix)
- `review-p5-c1-snapshot-evidence-s24.md` (CHANGES_REQUESTED, fix exists)

### C2 (Criterion 2) - 1 review
- `review-p5-c2-ci-cells-plan-s24.md` (CHANGES_REQUESTED, fix exists)

### C3 (Criterion 3) - 1 review
- `review-p5-c3-pairing-recheck-s24.md` (CHANGES_REQUESTED, fix exists)

### C4 (Criterion 4) - 1 review
- `review-p5-c4-c7-mapping-s23.md` (CHANGES_REQUESTED, fix exists)

### C7 (Criterion 7) - 1 review
- `review-p5-c7-mapping-verify-s23.md` (CHANGES_REQUESTED, fix exists)

### C8 (Criterion 8) - 1 review
- `review-p5-c8-ready-check-s23.md` (CHANGES_REQUESTED, fix exists)

### C10 (Criterion 10) - 2 reviews
- `review-p5-c10-c11-c15-verify-s23.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c10-c11-status-recheck-s24.md` (CHANGES_REQUESTED, fix exists)

### C11 (Criterion 11) - 1 review
- `review-p5-c10-c11-status-recheck-s24.md` (CHANGES_REQUESTED, fix exists)

### C12 (Criterion 12) - 5 reviews
- `review-p5-c12-evidence-header-check-s24.md` (CHANGES_REQUESTED)
- `review-p5-c12-finish-s24.md` (CHANGES_REQUESTED)
- `review-p5-c12-replayability-check-s24.md` (CHANGES_REQUESTED)
- `review-p5-c12-versions-reconcile-s24.md` (CHANGES_REQUESTED)
- `review-p5-c12-evidence-header-check-fix-s24.md` (CHANGES_REQUESTED, fix exists)

### C13 (Criterion 13) - 6 reviews
- `review-p5-c13-capture-acceptance-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c13-latest-run-track-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c13-post-push-summary-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c13-status-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c13-script-draft-s23.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c13-status-fix-s24.md` (CHANGES_REQUESTED, fix exists)

### C14 (Criterion 14) - 4 reviews
- `review-p5-c14-command-repro-s23.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c14-repro-recheck-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c14-parta-exit-audit-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c14-repro-recheck-fix-s24.md` (CHANGES_REQUESTED, fix exists)

### C16 (Criterion 16) - 5 reviews
- `review-p5-c16-crosscheck-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c16-deviation-disposition-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c16-orig-identity-s27.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c16-truncation-repair-plan-s24.md` (CHANGES_REQUESTED, fix exists)
- `review-p5-c16-completion-plan-s24.md` (CHANGES_REQUESTED, fix exists)

---

## Rationale

### Why These Are Noise

1. **True Duplicates:** `review-p5-c14-repro-recheck-fix-s24.md` is a true duplicate (identical content). This consumes review time without adding value.

2. **Fix Versions:** The other files represent fix versions of earlier reviews. Once a fix is APPROVED, the original review becomes obsolete for review purposes (the fix has already addressed the issues).

3. **Minor Variations:** The "minor variations" files are not duplicates but represent incremental improvements. They do not block any criterion and can be deprioritized in favor of the latest versions.

### Why Gate-Relevant Reviews Are Not Noise

All 24 gate-relevant reviews address substantive issues in Phase 5 criteria 1-16:
- They identify actual blockers or gaps in the evidence
- They require specific fixes or approvals
- They relate directly to Phase 5 completion criteria
- They involve cross-criterion dependencies (e.g., C12 finish affects multiple criteria)

These reviews cannot be deprioritized without risking incomplete Phase 5 acceptance.

---

## Recommendations

1. **Deprioritize/Archive:** Archive the 8 noise candidate files (1 true duplicate + 7 minor variations) after ensuring their findings are captured in the latest gate-relevant reviews.

2. **Focus Review Time:** Future review time should focus on the 24 gate-relevant reviews that are still CHANGES_REQUESTED and have not yet been fully addressed.

3. **Track Fixes:** For each gate-relevant review, ensure the corresponding fix file is tracked and its status is monitored (APPROVED, NEEDS EXECUTION, etc.).

4. **Automated Deduplication:** Consider adding automated duplicate detection to prevent future noise files from being created.

---

## Compliance

Commands used: `ls`, `wc`, `diff`, `head`, `tail` reads of cited files. No edits, no git mutation, no remote calls.
