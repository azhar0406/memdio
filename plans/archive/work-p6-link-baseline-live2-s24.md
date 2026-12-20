# WORK — P6 link-check baseline, live re-run 2 (session 24)

**Task:** re-run the documented link checker read-only against the current tree and refresh strict totals and per-file counts after new plans files.
**Mode:** READ-ONLY. No checked document was edited; no Git-mutating command was run.
**Date:** 2026-12-17T08:21:46Z · **Branch:** `phase5-parity` @ `64fae9b` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Exact command, output and exit

```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict
```

```
Scanned 2016 Markdown files, 872 relative link(s).
OK=528  WARN=0  FAIL=344
BROKEN:
  /home/node/work/memdio/plans/e6-verify-completion.md:3  link  ../.cao-tasks/20261205-phase0-resume/e6-execution-result.md -> /home/node/work/memdio/.cao-tasks/20261205-phase0-resume/e6-execution-result.md
  … (344 BROKEN lines) …
```

**Exit: 2.** (Full output saved verbatim to `/tmp/opencode/link-strict-live2.txt` during the run.)

## 2. What changed since the previous baselines

| Run | Scanned `.md` | Links | OK | WARN | FAIL | Exit |
|---|---:|---:|---:|---:|---:|---:|
| s23 baseline (2026-12-16/17) | 392 | 218 | 132 | 0 | 86 | 2 |
| s24 recheck (earlier) | 892 | 436 | 264 | 0 | 172 | 2 |
| **this run (08:21Z)** | **2016** | **872** | **528** | **0** | **344** | **2** |

The scanned-file count keeps doubling because agents keep writing new Markdown, and because the two preserved snapshots under `phase5-results/` copy earlier trees (the final snapshot even contains the s24 snapshot's tree nested inside it). Scanned files now include 1394 under `phase5-results/` versus 532 under `plans/`.

The important invariant: every new tree copy duplicates the same **pre-existing** failures. The live tree's own failure count is unchanged.

## 3. Per-class breakdown of all 344 FAIL lines

| Failing file location | Count |
|---|---:|
| inside `phase5-results/source-snapshot-final-s24/tree/…` | 258 |
| inside `phase5-results/source-snapshot-s24/tree/…` | 86 |
| live tree (`plans/…`) | 86 |

By missing target:

| Missing target class | Count |
|---|---:|
| `.cao-tasks/20261205-phase0-resume/…` (never tracked, directory absent) | 85 per copy of the tree |
| `plans/phase3-wheel极matrix.md` (typo, real file is `phase3-wheel-matrix.md`) | 1 per copy of the tree |

88 unique missing targets overall.

## 4. Live-tree per-file counts (86 FAILs, unchanged from the s23 baseline)

| File | FAILs |
|---|---:|
| `plans/e6-verify-completion.md` | 29 |
| `plans/release-cut-workflow.md` | 25 |
| `plans/phase3-wheel-matrix.md` | 14 |
| `plans/e6-acceptance-checklist.md` | 9 |
| `plans/phase3-linux-targets.md` | 4 |
| `plans/phase3-abi3-decision.md` | 3 |
| `plans/phase3-remote-runbook-mac.md` | 2 |
| **total** | **86** |

Each snapshot copy repeats this same table (the copies are byte-identical trees).

## 5. Interpretation / caveats

- The strict gate remains **blocked**: exit 0 requires `FAIL=0 WARN=0`; it is 344 here (86 live). The absolute gate has not moved.
- The snapshot subtree failures are **copies of the same historical failures**, not new breakage. They inflate the totals but add no new identities. A checker policy decision on snapshot subtrees (skip vs scan) would change the totals, not the live result.
- No checked document was edited in this task; the typo and the `.cao-tasks` targets remain open items for the plans that own them.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-link-baseline-live2-s24.md` | This report (new) |
| `/tmp/opencode/link-strict-live2.txt` | Scratch copy of the exact output (not durable) |
| All checked documents | Read only |

Read-only. No source edit, no Git mutation.
