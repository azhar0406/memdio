# P6-C3 Control Check (s26)

**Task:** Verify the 10 unique control files' tracked state from `plans/work-p6-c3-control-unique-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:1xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Tracked and modified state

Each of the 10 unique paths was checked with `git ls-files <path>` and `git status --porcelain -- <path>`:

| # | File | Tracked | Modified @HEAD |
|---:|---|:---:|:---:|
| 1 | `plans/phase6-c3-execution-plan-draft-s24.md` | yes | no |
| 2 | `plans/phase6-c3-live-inventory-fix-s24.md` | yes | no |
| 3 | `plans/phase6-c3-prep-fix-s24.md` | yes | no |
| 4 | `plans/phase6-c3-prep-s23.md` | yes | no |
| 5 | `plans/work-p6-c3-execution-checklist-status-s24.md` | yes | no |
| 6 | `plans/work-p6-c3-live-inventory-final-fix-s24.md` | yes | no |
| 7 | `plans/work-p6-c3-live-inventory-final-s24.md` | yes | no |
| 8 | `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` | yes | no |
| 9 | `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` | yes | no |
| 10 | `plans/work-p6-c3-prep-final-recheck-s24.md` | yes | no |

`git diff --name-only HEAD -- <all 10>` returns nothing. **10/10 tracked, 10/10 unmodified: PASS.**

## 2. Supporting claims

- **Glob coverage:** `git ls-files plans/phase6*` matches exactly 4 of the 10 (the `phase6-c3-*` files); the 6 `work-p6-*` files are tracked but outside that glob. The unique report's note is correct.
- **`--error-unmatch` unreliability:** `git ls-files --error-unmatch -q <path>` exits 129 here because this git version has no `-q` switch ("unknown switch `q'"), even for tracked files. The unique report's methodology note is correct: plain `git ls-files <path>` is the authoritative tracked check.
- **Uniqueness:** the s25 scope list has 12 mentions collapsing to 10 unique paths (duplicates: `work-p6-c3-prep-final-recheck-fix3-s24.md` and `phase6-c3-prep-fix-s24.md`).

## 3. Verdict

Confirmed live: the 10 unique control files are all tracked and all unchanged relative to HEAD, and the supporting notes (4/10 glob match, `--error-unmatch -q` unusable) are correct.
