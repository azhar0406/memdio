# P6-C3 CONTROL-FILES-CHECK-S25 — s25 (Phase 6 C3 control-chain files)

**Mode:** READ-ONLY. Only this file was written. No source or evidence files edited, no git mutations.

## Scope

Control-chain / execution-plan files for **C3** (Phase 6, C3 = C3 execution plan & control chain):
- Execution-plan draft: `plans/phase6-c3-execution-plan-draft-s24.md`
- STATUS / checklist docs:
  - `plans/work-p6-c3-execution-checklist-status-s24.md` (status snapshot)
  - `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` (recheck/fix3)
  - `plans/work-p6-c3-live-inventory-final-fix-s24.md` (live inventory final)
  - `plans/work-p6-c3-live-inventory-final-s24.md` (live inventory final)
  - `plans/work-p6-c3-prep-final-recheck-s24.md` (prep final recheck)
  - `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` (fix2)
  - `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` (fix3 — newest)
  - `plans/phase6-c3-live-inventory-fix-s24.md` (live inventory fix)
  - `plans/phase6-c3-prep-fix-s24.md` (approved fix)
  - `plans/phase6-c3-prep-s23.md` (s23 prep)
  - `plans/phase6-c3-prep-fix-s24.md` (c3 prep fix)

All listed above are tracked under `git ls-files plans/phase6*` and show **no local modifications** (`git diff --name-only HEAD` returns nothing for each path).

## Unchanged confirmation

```
git diff --name-only HEAD -- \
  plans/phase6-c3-execution-plan-draft-s24.md \
  plans/work-p6-c3-execution-checklist-status-s24.md \
  plans/work-p6-c3-prep-final-recheck-fix3-s24.md \
  plans/work-p6-c3-live-inventory-final-fix-s24.md \
  plans/work-p6-c3-live-inventory-final-s24.md \
  plans/work-p6-c3-prep-final-recheck-s24.md \
  plans/work-p6-c3-prep-final-recheck-fix2-s24.md \
  plans/phase6-c3-live-inventory-fix-s24.md \
  plans/phase6-c3-prep-fix-s24.md \
  plans/phase6-c3-prep-s23.md \
  plans/phase6-c3-prep-fix-s24.md > /dev/null
```

Result: **clean** — no modified, added, or deleted files among the control-chain set.

## Protected control files and preconditions (from `plans/phase6-c3-execution-plan-draft-s24.md`, §4)

### Prerequisite for keeping a control file live
Fix3 requires control files to remain live at their present paths **unless both prerequisites are completed before reclassification**:
1. A reviewed replacement has been authored.
2. A formal reference-update plan has been approved and executed before any control is reclassified.

The named control group includes:
- `phase6-docs-merge-map.md`
- `phase6-chunk-precheck.md`
- `phase6-user-gated-items.md`
- `phase6-c2-rulings-brief.md`
- Phase 6 execution/ops/dry-run/readiness/C3–C6 preparation records.

**No control file in this group is authorized for movement by this plan.** Protect other plan/index/decision/README files unless their owner and governing review explicitly classify them.

### Additional protection constraints
- **D-003 hold:** workers plan and review only while E is held. No source-code change, remote access, benchmark, commit, or execution action is authorized by this plan.
- **No content changes:** link rewrites, inbound-reference updates, typo repairs, renames, deletions, or directory restructuring are outside leaf-move-only scope and require separate documented scope/ownership approval. Do not bundle into a move.
- **No filename workaround:** if a destination collision exists at approval or execution time, stop. Do not rename the file to get around it.
- **No inferred global guarantees:** report only the state actually checked; do not claim that other owners made no edits or that no other move occurred outside this task.
- **No authorization by precedent:** do not cite the superseded old recheck, the 375-line checklist, its old-filter output, or this draft as a signed move list.

### Fix3-specific requirements (RC3)
- Remove the "safe-move candidates" and "approved move sequence" implications.
- State that this task performed **no C3 operation**; all unsafe original execution recommendations remain superseded.
- Retain strict zero-FAIL/WARN post-move gate and the independent occurrence-aware baseline/diff.
- Retain the two control-file prerequisites (authored replacement + approved reference-update plan).
- Keep D-003/content-edit holds, the zero-new-failure/absolute FAIL=0 WARN=0 gate, and full per-link inventory/diff.

## Summary

- All control-chain files involved in C3 execution plan drafts and STATUS docs are **unchanged** relative to HEAD (`git diff --name-only HEAD` clean).
- Protection rules enforce that control files stay live only after both prerequisites, forbid moving/renaming them, prohibit content changes, and require explicit reviewer classification of non-control files.
- The draft explicitly withdraws the erroneous "safe-move candidates"/"approved move sequence" implication (fix3 addresses RC3).
