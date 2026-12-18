# WORK — P6-C3 top-level plans / archive-pairing recount (s26)

**Task:** recount top-level `plans/` Markdown files and archive-pairing counts read-only.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no file moved or renamed; no Git-mutating command; no benchmark, test or build.

**Capture:** 2026-12-17T13:18:04Z primary census; 13:18:31Z confirmation sample ·
repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, unchanged from the s25 capture).

**Method:** exact reproduction of the read-only algorithm preserved in
`plans/work-p6-c3-census-script-s24.md:30–122` (LIVE_SET of 12 protected files, `os.listdir` for
top-level entries, `Path.glob('*.md')`, `git ls-files plans/`, substring-core `review-*`/`work-*`
pairing). Only `git rev-parse`, `git ls-files`, `date -u`, `os.listdir` and `Path` reads were used;
nothing was written to the repo by the census.

## 1. Fresh counts and delta from s25

| Dimension | s25 pre-write 11:37:26Z | s25 post-write 11:38:07Z | **s26 13:18:04Z** | Δ vs s25 post-write |
|---|---:|---:|---:|---:|
| Top-level entries in `plans/` | 914 | 916 | **1,100** | +184 |
| `.md` files at `plans/` top level | 912 | 914 | **1,098** | +184 |
| Tracked files under `plans/` | 903 | — | **903** | 0 |
| Top-level `.md` leaves (tracked / untracked) | — | — | **901 / 197** | — |
| Archive candidates (`.md` − LIVE_SET) | 900 | 902 | **1,086** | +184 |
| — tracked candidates | 889 | 889 | **889** | **0** |
| — untracked candidates | 11 | 13 | **197** | +184 |
| Archive collisions | 0 | 0 | **0** | 0 |
| `review-*` files total | 356 | — | **404** | +48 (vs pre-write) |
| `work-*` files total | 402 | — | **535** | +133 (vs pre-write) |
| Paired cores (substring rule) | 182 | 183 | **225** | +42 |
| Orphan reviews | 172 | 172 | **177** | +5 |
| Orphan works | 222 | 222 | **312** | +90 |

The 12-file `LIVE_SET` is unchanged and **all 12 files are present** at top level; none was removed
or reclassified. The entire +184 growth since 11:38Z is **untracked** Markdown (tracked candidates
stay at 889), consistent with concurrent session reports. The tracked-file count under `plans/`
(903) is identical to s25.

**Scope caveats** (per `plans/review-work-p6-c3-archive-pairing-s25.md:10–12`): "candidates" here is
only the mechanical `.md` − `LIVE_SET` filter — a census superset that still contains protected and
in-flight files, **not** an identified or approved move list. The 903 figure is the recursive
`git ls-files plans/` count, and "untracked" means simply not-in-index: ignored paths are not
separated and Git exit codes were not checked in the copied script. A zero-collision reading does not
remove the mandatory fresh execution-time check. The +184 is net drift only; no preserved path sets
were compared, so it does not by itself prove 184 specific file additions.

## 2. Collision check — still zero

`plans/archive/` contains exactly one entry, `CONSOLIDATION-SUMMARY.md`. That basename does not
exist among top-level `.md` files, so candidate ∩ archive = **0**. No filename workaround or
execution-time stop is triggered by this tree.

## 3. Pairing detail

Counts use the script's substring-core rule (`core == w_core or core in w_core or w_core in core`
after stripping one `review-`/`work-` prefix), reproduced only for numeric comparability with the
prior script-based audits — **not** as an authoritative pairing. `plans/review-work-p6-c3-archive-pairing-s25.md:10`
records that this containment heuristic is a *rejected* stand-in for the fix3 exact
`review-<stem>`/`work-<stem>` pairing and that "paired cores"/orphan totals derived from it must be
qualified as heuristic observations. Strict equality would yield a smaller paired set; switching
rules here would reclassify matches and change orphan totals, so it was not done. Heuristically, the
paired-core count rose from 183 to 225 (+42) while orphan works rose by 90 — consistent with new
untracked reports, some pairing previously orphaned counterparts; no per-path before/after set was
retained, so these are net drifts, not a validated list of new pairs.

## 4. Protected / historical checks

- All 12 `LIVE_SET` files present (verified by name, including `phase6-c3-prep-s23.md`,
  `phase6-c2-rulings-brief.md`, `phase-plan.md`, `phase-plan-r5.md`).
- The historical nine-file lead set from `work-p6-c3-archive-pairing-audit-s24.md:29–39`
  (`e6-acceptance-checklist.md`, `e6-verify-completion.md`, `phase3-abi3-decision.md`,
  `phase3-linux-targets.md`, `phase3-wheel-matrix.md`, `phase4-orchestration-spec.md`,
  `phase4-runbook-mac.md`, `release-cut-workflow.md`,
  `review-phase3-ci-matrix-analysis-20261212.md`) is **9/9 present**. `release-cut-workflow.md`
  retains its C7 dependency hold.
- Protected control files `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`,
  `phase6-user-gated-items.md` remain mechanically candidates but on the strict hold list; no
  move is authorized.

## 5. Drift and self-reference

A confirmation sample at 13:18:31Z (27 s later) already showed **1,100** top-level `.md` leaves —
**+2** over the primary census — with tracked leaves still **901** and untracked leaves **199**.
A further verification sample at 13:19:25Z showed **1,105** `.md` leaves (901 tracked / 204
untracked), 1,107 top-level entries and 1,093 candidates, with tracked candidates still 889 and
zero collisions. Drift is continuous and entirely untracked concurrent output; the load-bearing
facts (tracked candidates 889, tracked files under `plans/` 903, zero collisions, intact LIVE_SET)
remain stable. This confirms the standing review caveat that these counts are time-scoped and the
capture is non-atomic.

This report was written **after** the primary census. Once it exists it adds one more untracked
`work-*` candidate (`work-p6-c3-census-s26.md`), increasing top-level entries/`.md`/candidates/
untracked candidates by 1 each and orphan works by 1 (its filename has no paired core). No
post-write recount was performed, to keep the recorded figures tied to one timestamped algorithm run.

## 6. Disposition

No candidate is approved for archival. C3 remains **BLOCKED** pending a signed, per-file
candidate list and formal execution authorization; pair unity, the hold set, exact-path-only moves
and the zero-collision stop condition remain in force. **This task performed no moves.**

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-census-s26.md` | created (this report) |

No scratch file was created inside the repo; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
