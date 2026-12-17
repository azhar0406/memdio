# WORK — P6 link-check live run 3 (session 24)

**Task:** run the documented link checker read-only against the latest tree and refresh totals and per-file counts after the newest plans files.
**Mode:** READ-ONLY. No document was edited; no Git-mutating command was run.
**Date:** 2026-12-17T08:36:03Z · **Branch:** `phase5-parity` @ `2ec4c70` (HEAD advanced from `64fae9b` via wip checkpoints; working tree has 2 modified + 4 untracked entries) · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Exact command, output and exit

```bash
python3 scripts/check_relative_links.py --root . --strict
```

```
Scanned 2062 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
BROKEN:
  …
```

**Exit: 2.** Full output saved to `/tmp/opencode/link-strict-live3.txt` (scratch; this report is the durable record).

## 2. Trend

| Run | Scanned | Links | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| s23 baseline | 392 | 218 | 132 | 0 | 86 | 2 |
| s24 recheck | 892 | 436 | 264 | 0 | 172 | 2 |
| live2 (08:21Z) | 2016 | 872 | 528 | 0 | 344 | 2 |
| **live3 (08:36Z)** | **2062** | **890** | **531** | **0** | **359** | **2** |

+46 files, +18 links, +15 FAILs versus live2. The increase is one new plans file plus concurrent writes.

## 3. Breakdown by location

| Failing location | FAILs |
|---|---:|
| live `plans/` | **101** |
| `phase5-results/source-snapshot-s24/tree/plans` | 86 |
| `phase5-results/source-snapshot-final-s24/tree/plans` | 86 |
| `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans` (nested) | 86 |
| **total** | **359** |

101 + 86 + 86 + 86 = 359 ✓. 88 unique missing targets overall (the same historical set plus the new file's references).

## 4. Live per-file counts (101 FAILs)

| File | FAILs |
|---|---:|
| `plans/e6-verify-completion.md` | 29 |
| `plans/release-cut-workflow.md` | 25 |
| `plans/work-p5-master-evidence-index-s24.md` | **15 (new)** |
| `plans/phase3-wheel-matrix.md` | 14 |
| `plans/e6-acceptance-checklist.md` | 9 |
| `plans/phase3-linux-targets.md` | 4 |
| `plans/phase3-abi3-decision.md` | 3 |
| `plans/phase3-remote-runbook-mac.md` | 2 |
| **total** | **101** |

The 15 new failures in `plans/work-p5-master-evidence-index-s24.md` (lines 769, 776, 874, 1155, 1162, 1279, 1969, 1976, 2074, …) all point at the never-tracked `.cao-tasks/20261205-phase0-resume/` directory (`e6-execution-runbook.md`, `rebuild-readiness-checklist.md`, `e6-readiness-recheck-20261211.md`). They are the same missing-target class as the pre-existing failures, not a new kind of breakage.

## 5. Interpretation

- The strict gate remains **blocked** (exit 0 requires `FAIL=0 WARN=0`).
- Snapshot-subtree failures (258 of 359) are copies of the same historical failures inside preserved trees; the live count is 101.
- Counts drift continuously as agents write; compare against a frozen baseline rather than expecting a fixed number.
- No checked document was edited in this task.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-link-check-live3-s24.md` | This report (new) |
| `/tmp/opencode/link-strict-live3.txt` | Scratch copy of exact output |
| All checked documents | Read only |

Read-only. No source edit, no Git mutation.
