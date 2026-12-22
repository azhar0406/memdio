# WORK — P6 C1 current checker state (session 24)

**Task:** re-run the documented read-only link checker on the current tree and record current totals, exit code, timestamp and README status after the latest commits.
**Mode:** READ-ONLY. No document was edited; no Git-mutating command was run.
**Date:** 2026-12-17T09:40:57Z · **Branch:** `phase5-parity` @ `a10cb34` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Exact command, output and exit

```bash
python3 scripts/check_relative_links.py --root . --strict
```

```
Scanned 2192 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
BROKEN:
  …
```

**Exit: 2.** Full output saved to `/tmp/opencode/link-strict-c1state.txt` (scratch; this report is the durable record).

## 2. README status

| Path | Status |
|---|---|
| `README.md` (root) | **PRESENT**, 13,663 B, **tracked** (C2-owned) |
| `docs/README.md` | **ABSENT** (C1's planned creation) |
| `plans/README.md` | **ABSENT** (C1/C3 ownership overlap, unresolved) |

The checker reports **0 findings** in `README.md`: it contains no relative Markdown links that the checker resolves (no `](../…)`-style targets), so the 359 failures do not touch it.

## 3. Breakdown of the 359 FAILs

| Location | FAILs |
|---|---:|
| live `plans/` | 101 |
| `phase5-results/source-snapshot-s24/tree/plans` | 86 |
| `phase5-results/source-snapshot-final-s24/tree/plans` | 86 |
| `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans` (nested) | 86 |
| **total** | **359** |

101 + 86 + 86 + 86 = 359. 88 unique missing targets overall: the never-tracked `.cao-tasks/20261205-phase0-resume/` paths plus one typo (`phase3-wheel极matrix.md`), repeated per tree copy.

## 4. Live per-file counts (101)

| File | FAILs |
|---|---:|
| `plans/e6-verify-completion.md` | 29 |
| `plans/release-cut-workflow.md` | 25 |
| `plans/work-p5-master-evidence-index-s24.md` | 15 |
| `plans/phase3-wheel-matrix.md` | 14 |
| `plans/e6-acceptance-checklist.md` | 9 |
| `plans/phase3-linux-targets.md` | 4 |
| `plans/phase3-abi3-decision.md` | 3 |
| `plans/phase3-remote-runbook-mac.md` | 2 |

## 5. Comparison with the latest saved runs

| Run | Scanned | Links | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| live3 (08:36Z) | 2062 | 890 | 531 | 0 | 359 | 2 |
| **this run (09:40Z, `a10cb34`)** | **2192** | **890** | **531** | **0** | **359** | **2** |

The scanned-file count grew by 130 as agents wrote new Markdown, but links, OK, WARN and FAIL are **identical**. No new broken link was introduced by the latest commits (`a10cb34`, `084a120`, `247412e`).

## 6. Interpretation

- The strict gate remains **blocked**: exit 0 requires `FAIL=0 WARN=0`.
- The READMEs are not part of the failure set; the root README is tracked and present, while both planned READMEs are absent.
- Snapshot-tree failures are copies of the same historical failures.

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p6-c1-current-checker-state-s24.md` | This report (new) |
| `/tmp/opencode/link-strict-c1state.txt` | Scratch copy of the exact output |
| All checked documents | Read only |

Read-only. No source edit, no Git mutation.
