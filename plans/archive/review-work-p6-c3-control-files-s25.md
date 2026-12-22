# REVIEW — work-p6-c3-control-files-s25.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only against the live tree (HEAD e1b9066, branch phase5-parity). No source, plan or evidence files edited; this review file is the only write.

## Verified correct

- **All 11 listed files exist** and are tracked under `plans/`.
- **No local modifications:** `git diff --name-only HEAD -- <the 11 paths>` is empty. The "Unchanged confirmation" result (clean) is correct.
- **§4 quotes** (protected control files and preconditions): the plan's text matches `plans/phase6-c3-execution-plan-draft-s24.md` §4 (L122–149) faithfully — both prerequisites (reviewed replacement authored; approved+executed reference-update plan), the named control group (`phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md`, plus Phase 6 records), and the five protection constraints (D-003 hold, no content changes, no filename workaround, no inferred global guarantees, no authorization by precedent).
- **RC3 / Fix3 claims:** `work-p6-c3-prep-final-recheck-fix3-s24.md` L32 contains exactly this RC3 requirement text; "safe-move candidates" and "approved move sequence" are absent from the draft (withdrawn); "no C3 operation" is stated at fix3 L357; the `FAIL=0 WARN=0` gate is retained in the draft L212–213; the "375-line checklist" is referenced in the draft L48/L148. All confirmed.

## Required change

1. **Tracking-glob claim is wrong (Scope, last paragraph).** The plan says "All listed above are tracked under `git ls-files plans/phase6*`". Live: `git ls-files 'plans/phase6*'` matches only 5 of the 11 files (the ones named `phase6-*`). The 6 files named `work-p6-*` (`work-p6-c3-execution-checklist-status-s24.md`, `work-p6-c3-prep-final-recheck-fix3-s24.md`, `work-p6-c3-live-inventory-final-fix-s24.md`, `work-p6-c3-live-inventory-final-s24.md`, `work-p6-c3-prep-final-recheck-s24.md`, `work-p6-c3-prep-final-recheck-fix2-s24.md`) are tracked, but NOT under that glob (it matches 0 `work-p6-*` paths). Replace the glob with one that covers all 11 (e.g. `git ls-files plans/ | grep -E 'p6-c3|phase6-c3'`, or list the paths explicitly), or reword to "tracked under `plans/`".

## Note (not a defect)

- The named control-group files are quoted from the draft §4; the plan does not independently assert their on-disk presence, so no separate check is required.
