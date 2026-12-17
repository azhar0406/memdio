# WORK (fix) — P6 link-check baseline, live re-run 2 (session 24)

**Task:** fix the §3 per-class row and reconcile the arithmetic in `plans/work-p6-link-baseline-live2-s24.md` per `plans/review-p6-link-baseline-live2-s24.md` (CHANGES_REQUESTED).
**Mode:** READ-ONLY. The saved 08:21Z output was re-parsed; no document checked by the linker was edited; no Git-mutating command was run.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.

## 1. Headline totals (verified, unchanged)

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict
# Scanned 2016 Markdown files, 872 relative link(s).
# OK=528  WARN=0  FAIL=344
# exit 2
```

Canonical invocation note: the baseline chain documents `python3 scripts/check_relative_links.py …`; `.venv/bin/python` runs the same script (the venv python is 3.11.2). Either is equivalent; `python3` is the documented form.

Durability note: `/tmp/opencode/link-strict-live2.txt` is scratch. The durable record is this report plus the report it corrects.

## 2. Corrected per-location breakdown (replaces the old §3 first table)

Re-parsed from the saved 344 BROKEN lines:

| Failing location | FAILs |
|---|---:|
| live `plans/` | 86 |
| `phase5-results/source-snapshot-s24/tree/plans` | 86 |
| `phase5-results/source-snapshot-final-s24/tree/plans` | 86 |
| `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans` (nested copy) | 86 |
| **total** | **344** |

Arithmetic:

- **Old claim:** "final-s24/tree = 258" then 258 + 86 + 86 = **430 ≠ 344**.
- **Corrected:** `final-s24/tree` = **172** (its two `plans/` directories, 86 each), and 172 + 86 (s24 snapshot) + 86 (live) = **344** ✓.
- The 258 was a mis-aggregation of three snapshot locations (86 × 3); the final snapshot contains only two of them.
- Equivalently, four 86-failure locations × 86 = 344, which is the review's preferred presentation and makes the nesting explicit: the final snapshot's `tree/` contains a full nested copy of the s24 snapshot.

## 3. Unchanged parts of the original report

- §1 command/output/exit: unchanged.
- §2 history table (392/218/132/0/86 → 892/436/264/0/172 → 2016/872/528/0/344, all exit 2): unchanged; the doubling is due to nested snapshot trees.
- §3 second table (85 `.cao-tasks` + 1 typo = 86 per tree copy; 88 unique missing targets): unchanged.
- §4 live per-file table (29/25/14/9/4/3/2 = 86): unchanged.
- §5 interpretation: unchanged. The strict gate remains blocked (exit 0 requires FAIL=0 WARN=0); snapshot failures are copies of the same historical failures; no document was edited.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p6-link-baseline-live2-fix-s24.md` | This correction (new) |
| `plans/work-p6-link-baseline-live2-s24.md`, `plans/review-p6-link-baseline-live2-s24.md` | Read only |
| `/tmp/opencode/link-strict-live2.txt` | Re-parsed (scratch) |

Read-only. No edit, no Git mutation.
