# WORK — P6 C1 checker path audit fix3 verify (session 24)

**Task:** verify the path claims/commands of the checker path audit fix3 against the live checker files and list drift. **Note:** `plans/work-p6-c1-checker-path-audit-fix3-s24.md` does **not exist**; the latest documents are `plans/work-p6-c1-checker-path-audit-fix2-s24.md` and `plans/review-p6-c1-checker-path-audit-fix2-recheck-s24.md` (CHANGES_REQUESTED). This verify is therefore of fix2 against its review.
**Mode:** READ-ONLY. No source edit, no Git mutation, no benchmark.
**Date:** 2026-12-17T10:14:02Z · **Branch:** `phase5-parity` @ `46c4375` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Verdict

**The central claim holds; one review item is only partly closed and one count is still drifting.** No fix3 exists yet, so the fix2 review's RC1 (zero-link proof over all findings) is satisfiable and RC2 (historical count) is still open.

## 2. RC1 — zero-link proof over all findings, not broken only

The recheck review requires inspecting every finding (OK, WARN and FAIL), e.g. by calling `check_root` and filtering by target. Re-run now:

```python
import sys; sys.path.insert(0, "scripts")
import check_relative_links as c
from pathlib import Path
r = c.check_root(Path(".").resolve())
hits = [f for f in r.findings if any(n in f.target for n in ("IMPLEMENTATION_PLAN", "MVP_PLAN", "memdio-complete-plan", "progress-checklist"))]
```

| Metric | Result |
|---|---|
| Scanned Markdown files | 2,308 |
| Relative targets | 890 (OK 531 / WARN 0 / FAIL 359) |
| Findings naming any of the four files | **0** |

So no OK link points at the four names either; the fix2's broken-only argument is now backed by a full-findings scan. The claim must stay limited to this scan (target substring, current tree).

## 3. RC2 — mention-count consistency

| Source | Count |
|---|---|
| fix2 text: "at review time it was eight" | 8 |
| fix2 list: 2 inventory files + 8 other files | 10 |
| fix2 re-count at `c53a224` | 22 |
| this run at `46c4375` | **26** |

The eight-vs-ten arithmetic contradiction is real and unresolved; no saved evidence reconstructs the exact historical count, so it should be marked unknown. The re-count keeps moving (22 → 26 in ~30 min) because new plans quote the names, which confirms the fix2's own point: use the command, never the number.

## 4. Other path claims

| Claim | Check | Result |
|---|---|---|
| `plans/phase6-execution-plan.md:149–152` holds the four `git mv`s | lines 149–152 list the C1 moves | confirmed |
| eight live contributors tracked after `dfdef82` | tracking state of the eight files | confirmed tracked |
| checker is `scripts/check_relative_links.py`, `check_root` at L181 | function exists | confirmed |
| header capture contradiction (fix) | `64fae9b` predates `dfdef82` | confirmed by the fix2 statement; no drift |

## 5. Drift list

1. **No fix3 document exists**; the review of fix2 is CHANGES_REQUESTED, so the task name is ahead of the files.
2. **Mention count**: 8/10/22/26 are inconsistent captures; only the command is stable.
3. The zero-link claim is verified now (0 of 890 targets across all statuses) but is time-scoped like every count.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c1-fix3-verify-s24.md` | This verify (new) |
| `plans/work-p6-c1-checker-path-audit-fix2-s24.md`, `plans/review-p6-c1-checker-path-audit-fix2-recheck-s24.md`, `plans/work-p6-c1-checker-path-audit-fix-s24.md`, `scripts/check_relative_links.py`, `plans/phase6-execution-plan.md` | Read only |

Read-only. No edit of checked documents, no Git mutation.
