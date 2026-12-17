# WORK — P6 C1 current checker state, verify (session 24)

**Task:** re-run the documented read-only checker to verify the totals and README status recorded in `plans/work-p6-c1-current-checker-state-s24.md`, and record command, exits and drift.
**Mode:** READ-ONLY. No document edited; no Git-mutating command run.
**Date:** 2026-12-17T10:20:26Z · **Branch:** `phase5-parity` @ `97c5c8c` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Command and result

```bash
python3 scripts/check_relative_links.py --root . --strict
```

```
Scanned 2331 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
BROKEN:
  …
```

**Exit: 2.** Saved to `/tmp/opencode/link-strict-c1state2.txt` (scratch; this report is durable).

## 2. Drift against the original report (09:40:57Z, `a10cb34`)

| Metric | Original | Now (10:20Z, `97c5c8c`) | Drift |
|---|---:|---:|---|
| Scanned Markdown | 2192 | 2331 | +139 files |
| Relative links | 890 | 890 | 0 |
| OK | 531 | 531 | 0 |
| WARN | 0 | 0 | 0 |
| FAIL | 359 | 359 | 0 |
| Exit | 2 | 2 | 0 |

Only the scanned-file count drifted; every target-level figure is identical. The original headline totals and exit reproduce exactly.

## 3. Breakdown (unchanged)

| Location | FAILs |
|---|---:|
| live `plans/` | 101 |
| `phase5-results/source-snapshot-s24/tree/plans` | 86 |
| `phase5-results/source-snapshot-final-s24/tree/plans` | 86 |
| nested s24 tree inside final snapshot | 86 |
| **total** | **359** |

Live per-file: `e6-verify-completion.md` 29, `release-cut-workflow.md` 25, `work-p5-master-evidence-index-s24.md` 15, `phase3-wheel-matrix.md` 14, `e6-acceptance-checklist.md` 9, `phase3-linux-targets.md` 4, `phase3-abi3-decision.md` 3, `phase3-remote-runbook-mac.md` 2 = 101. 88 unique missing targets.

## 4. README status

| Path | Status |
|---|---|
| `README.md` (root) | present, 0 checker findings |
| `docs/README.md` | absent |
| `plans/README.md` | absent |

Matches the original report.

## 5. Conclusion

Verified: the original report's command, exit code, OK/WARN/FAIL totals, breakdown and README status all reproduce. The only drift is the scanned-file count, which grows as plans are written and does not affect the target totals. The strict gate remains blocked (`FAIL=359`, exit 2).

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c1-current-checker-state-verify-s24.md` | This verify (new) |
| `plans/work-p6-c1-current-checker-state-s24.md`, all checked documents | Read only |

Read-only. No source edit, no Git mutation.
