# P6 C3 — Archive Pairing Refresh (s25)

**Date / capture:** 2026-12-17T11:37:26Z (`date -u` at census time).
**Mode:** READ-ONLY census. **No moves, no renames, no content edits, no git mutation.**
**HEAD at capture:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`origin/phase5-parity` tip).
**Method:** Exact reproduction of the read-only algorithm preserved in
`plans/work-p6-c3-census-script-s24.md:30–122` (originally `/tmp/c3_census_v2.py`), run from the repo
root. It only calls `git rev-parse`, `git ls-files plans/`, `date -u`, `os.listdir` and `Path.glob`;
it writes nothing. Only this report file was created.

## 1. Fresh counts, with delta from the s24 audit

The s24 baseline is `plans/work-p6-c3-archive-pairing-audit-s24.md:13–21` (captured 10:37Z,
HEAD `f206b1b`).

| Dimension | s24 (10:37Z) | **s25 fresh (11:37Z)** | Δ |
|---|---:|---:|---:|
| Top-level entries in `plans/` | — | **914** | — |
| `.md` files at `plans/` top level | 890 (implied) | **912** | +22 |
| Tracked files under `plans/` | — | **903** | — |
| Archive candidates (`.md` − `LIVE_SET`) | 878 | **900** | **+22** |
| — tracked candidates | 873 | **889** | +16 |
| — untracked candidates | 5 | **11** | +6 |
| Archive collisions | 0 | **0** | 0 |
| Paired cores (`review-*`/`work-*`) | 178 | **182** | +4 |
| Orphan reviews | 172 | **172** | 0 |
| Orphan works | 209 | **222** | +13 |
| `review-*` files total | — | 356 | — |
| `work-*` files total | — | 402 | — |

`LIVE_SET` is unchanged — the same 12 files listed in `work-p6-c3-census-script-s24.md:36–43`,
matching `plans/work-p6-c3-live-inventory-final-fix-s24.md:83–87`. The +22 candidate growth equals
16 newly tracked plus 6 untracked `.md` files; no protected file was removed from `LIVE_SET`.

## 2. Collisions: still zero

`plans/archive/` contains exactly one entry: `CONSOLIDATION-SUMMARY.md`. That basename does **not**
exist at `plans/` top level, so the candidate-vs-archive intersection is empty: **0 collisions**.
No filename workaround or execution-time stop is triggered by the current tree.

## 3. Untracked candidates (11)

All are recent session artifacts; none is in `LIVE_SET`, none collides with `plans/archive/`:

```
phase5-c16-truncation-companion-draft-fix-s24.md
review-work-p6-c1-exec-plan-link-audit-s24.md
review-work-p6-c4-strict-link-gate-audit-s24.md
work-p5-c11-conditional-check-s25.md
work-p5-c12-replayability-recheck-fix2-s24.md
work-p5-c13-ci-capture-runbook-verify-fix-s24.md
work-p5-c13-ci-status-s25.md                         <- previous task's report
work-p5-evidence-tree-s25.md
work-p6-c5-status-s25.md
work-p6-c6-status-s25.md
work-p6-link-check-live-s25.md
```

The pre-existing working-tree modification to `status.md` is outside `plans/` and was untouched.

## 4. Pairing method — clarification of a s24 misdescription

The s24 audit calls the rule "exact stem match", but the preserved script actually pairs on
**substring containment** of stripped cores (`core == w_core or core in w_core or w_core in core`,
`work-p6-c3-census-script-s24.md:88`). Fresh numbers for both readings:

- **182 paired cores** by the script's substring rule (the reported figure).
- **130 exact stem pairs** by strict `review-<stem>` ↔ `work-<stem>` equality.
- **52 substring-only matches** — e.g. `review-c13-capture-acceptance-fix-s24.md` ↔
  `work-p5-c13-capture-acceptance-fix-s24.md`, and the common
  `review-work-<stem>.md` ↔ `work-<stem>.md` pattern where the review core retains a leading
  `work-` because the script strips only one prefix.

Any future C3 execution must use the **same** script algorithm to keep counts comparable; switching
to strict equality would reclassify those 52 and change orphan totals. Orphan figures above are the
script's: 172 review files and 222 work files have no paired core.

## 5. Historical nine-file lead set — rechecked

All nine files from `work-p6-c3-archive-pairing-audit-s24.md:29–39` still exist, none is in
`LIVE_SET`, none collides with `plans/archive/`, and none has a paired core under the script rule
(each remains an orphan review / unpaired candidate):

`e6-acceptance-checklist.md`, `e6-verify-completion.md`, `phase3-abi3-decision.md`,
`phase3-linux-targets.md`, `phase3-wheel-matrix.md`, `phase4-orchestration-spec.md`,
`phase4-runbook-mac.md`, `release-cut-workflow.md`, `review-phase3-ci-matrix-analysis-20261212.md`.

`release-cut-workflow.md` retains its **C7 dependency hold** — do not archive without C7 owner
review.

## 6. Protected control files

`phase6-docs-merge-map.md`, `phase6-chunk-precheck.md` and `phase6-user-gated-items.md` are present
and remain candidates by the mechanical rule, but are on the strict **hold** list and must not move
until a reviewed replacement and approved reference-update plan exist. `phase6-c2-rulings-brief.md`
is present and correctly excluded from candidates because it is in `LIVE_SET`.

## 7. Self-referential note

This census was taken **before** `plans/work-p6-c3-archive-pairing-s25.md` was written. Once the
file exists it becomes one more untracked `work-*` candidate (and, having no paired core in its
filename, an additional orphan work). A concurrent session also added
`review-work-p5-c14-fixture-hash-final-census-s24.md` between the two samples, which paired the
pre-existing orphan `work-p5-c14-fixture-hash-final-census-s24.md` (−1 orphan work). Section 8
records the measured post-write recount so the snapshots are not confused.

## 8. Post-write recount (measured 2026-12-17T11:38:07Z)

| Dimension | Pre-write (11:37:26Z) | Post-write (11:38:07Z) | Net |
|---|---:|---:|---:|
| Top-level entries | 914 | **916** | +2 |
| `.md` files | 912 | **914** | +2 |
| Archive candidates | 900 | **902** | +2 |
| Tracked candidates | 889 | **889** | 0 |
| Untracked candidates | 11 | **13** | +2 |
| Archive collisions | 0 | **0** | 0 |
| Paired cores | 182 | **183** | +1 |
| Orphan reviews | 172 | **172** | 0 |
| Orphan works | 222 | **222** | 0 |

The two additions are this report (`work-p6-c3-archive-pairing-s25.md`, untracked work, +1
candidate / +1 untracked / +1 orphan work) and the concurrently added
`review-work-p5-c14-fixture-hash-final-census-s24.md` (+1 candidate / +1 untracked / +1 paired
core, and −1 orphan work by pairing `work-p5-c14-fixture-hash-final-census-s24.md`). The zero
collision result is unaffected. HEAD remained `e1b9066` throughout.

## 9. Disposition

No candidate is approved for archival: C3 remains **BLOCKED** pending a signed per-file candidate
artifact and formal execution authorization. Pair unity (review + work resolved together), the
hold set, exact-path-only moves, and the zero-collision stop condition all remain in force. **This
task performed no moves.**

*Read-only census; numbers time-scoped to 2026-12-17T11:37:26Z.*
