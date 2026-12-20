# P6-C3 Control File Verification (s26) — FIX

**Task:** resolve the three required changes in `plans/review-work-p6-c3-control-verify-s26.md` (CHANGES_REQUESTED) against `plans/work-p6-c3-control-verify-s26.md` (not modified).
**Mode:** READ-ONLY. Only this file was written: no source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Subject:** the claims of `plans/work-p6-c3-control-files-s25.md`.

## 0. Corrections made

| RC | Defect | Correction |
|---|---|---|
| 1 | Only 4 of the 11 listed files were checked | All 11 unique files checked (§1) |
| 2 | The "tracked under `git ls-files plans/phase6*`" claim was not checked | Checked; it is false for the 6 `work-p6-*` files (§2) |
| 3 | Conclusion "claims are accurate" too broad | Narrowed to what was verified (§3) |

## 1. All 11 unique control files (s25 list; one path is listed twice)

`s25` lists `plans/phase6-c3-prep-fix-s24.md` twice, so its 12 bullets are 11 unique paths. For each: existence in the worktree, tracking (`git ls-files --error-unmatch`), and modification (`git diff --name-only HEAD -- <path>`).

| # | File | Exists | Tracked | Modified vs HEAD |
|---|---|:-:|:-:|:-:|
| 1 | `plans/phase6-c3-execution-plan-draft-s24.md` | yes | yes | no |
| 2 | `plans/work-p6-c3-execution-checklist-status-s24.md` | yes | yes | no |
| 3 | `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` | yes | yes | no |
| 4 | `plans/work-p6-c3-live-inventory-final-fix-s24.md` | yes | yes | no |
| 5 | `plans/work-p6-c3-live-inventory-final-s24.md` | yes | yes | no |
| 6 | `plans/work-p6-c3-prep-final-recheck-s24.md` | yes | yes | no |
| 7 | `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` | yes | yes | no |
| 8 | `plans/phase6-c3-live-inventory-fix-s24.md` | yes | yes | no |
| 9 | `plans/phase6-c3-prep-fix-s24.md` | yes | yes | no |
| 10 | `plans/phase6-c3-prep-s23.md` | yes | yes | no |
| 11 | `plans/phase6-c3-prep-fix-s24.md` (repeat of 9) | yes | yes | no |

`git diff --name-only HEAD` over the full set returns 0 lines. **All 11 are tracked and unmodified at HEAD.**

## 2. The tracking-glob claim is inaccurate

s25: "All listed above are tracked under `git ls-files plans/phase6*`". Per file, whether it is in the output of `git ls-files 'plans/phase6*'`:

| File | In `plans/phase6*` |
|---|:-:|
| `plans/phase6-c3-execution-plan-draft-s24.md` | yes |
| `plans/phase6-c3-live-inventory-fix-s24.md` | yes |
| `plans/phase6-c3-prep-fix-s24.md` | yes |
| `plans/phase6-c3-prep-s23.md` | yes |
| `plans/work-p6-c3-execution-checklist-status-s24.md` | **no** |
| `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` | **no** |
| `plans/work-p6-c3-live-inventory-final-fix-s24.md` | **no** |
| `plans/work-p6-c3-live-inventory-final-s24.md` | **no** |
| `plans/work-p6-c3-prep-final-recheck-s24.md` | **no** |
| `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` | **no** |

The glob matches 67 tracked paths (5 of them from this set); the 6 `work-p6-*` files are tracked under other names and are matched by `plans/work-p6*` (89 paths), not by `plans/phase6*`. So the s25 sentence is **inaccurate as written** for the `work-p6-*` files; the underlying fact (they are tracked) is true.

## 3. Protection rules (§2 of the original report)

The prerequisite wording cited from `plans/phase6-c3-execution-plan-draft-s24.md` §4 (reviewed replacement authored + reference-update plan approved/executed before reclassification) matches the source, and no listed file is moved or renamed. That part stands; it is a statement about paths, not about the glob claim.

## 4. Narrowed conclusion

What was verified at HEAD `e1b9066`:
- all 11 unique C3 control-chain files exist, are Git-tracked in the worktree, and have no local modifications (`git diff --name-only HEAD` empty);
- they remain at their documented paths;
- the s25 protection-rule citation matches its source.

What was **not** verified or is inaccurate:
- the s25 claim that all of them are tracked under `git ls-files plans/phase6*` is false for the 6 `work-p6-*` files (they are tracked, just via other paths);
- s25's list contains a duplicate entry (`phase6-c3-prep-fix-s24.md` twice).

This verifies the "no local modifications" claim and the tracking of each file; it does not validate every sentence of the s25 note.

## 5. Commands used (read-only)

```bash
for f in <11 paths>; do git ls-files --error-unmatch "$f"; done
git diff --name-only HEAD -- <11 paths>
git ls-files 'plans/phase6*' | wc -l        # 67
git ls-files 'plans/work-p6*' | wc -l       # 89
git ls-files 'plans/phase6*' | grep -Fx <path>
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-control-verify-fix-s26.md` | created (this revised report) |
