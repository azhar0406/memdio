# WORK — P6 C3 archive pairing counts for the 12 LIVE_SET files (session 26, read-only)

**Task:** verify archive folder pairing counts for the 12 live-set files, read-only.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written. The census script was reproduced in memory; nothing was executed that writes.
**Capture:** 2026-12-17T13:37Z, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**LIVE_SET source:** the literal 12-file set in `plans/work-p6-c3-census-script-s24.md:36–43`.

## 1. The 12 live-set files and their direct pairings

All 12 exist as top-level `plans/*.md`. Exact-stem partners (`work-<stem>.md`, `review-<stem>.md`, `review-work-<stem>.md`):

| LIVE_SET file | work- | review- | review-work- | Direct pair |
|---|:-:|:-:|:-:|---|
| `phase-plan.md` | – | – | – | none |
| `phase-plan-r5.md` | – | – | – | none |
| `phase6-execution-plan.md` | – | – | – | none |
| `phase6-docs-consolidation-plan.md` | – | – | – | none |
| `phase6-ops-docs.md` | – | – | – | none |
| `phase6-dryrun-path-audit.md` | – | – | – | none |
| `phase6-readiness-s23.md` | – | **yes** | – | review orphan (`review-phase6-readiness-s23.md`) |
| `phase6-c2-rulings-brief.md` | – | – | – | none |
| `phase6-c3-prep-s23.md` | – | **yes** | – | review orphan (`review-phase6-c3-prep-s23.md`) |
| `stale-claims-inventory.md` | – | – | – | none |
| `stale-claims-recheck.md` | – | – | – | none |
| `readme-link-check-20261212.md` | – | – | – | none |

Counts for the live set: **12/12 present, 0 exact pairs, 2 reviews with no live-set work partner, 0 work files**. None is an archive candidate (`candidates = all_md − LIVE_SET`), so none can collide with `plans/archive/` (which holds only `CONSOLIDATION-SUMMARY.md`).

## 2. Reproduction of the s24 audit's repository counts (`work-p6-c3-archive-pairing-audit-s24.md:13–21`)

| Dimension | s24 (10:37Z, `f206b1b`) | Live (13:37Z, `e1b9066`) | Verdict |
|---|---:|---:|---|
| `.md` candidates (all_md − LIVE_SET) | 878 | **1,173** | stale (expected: files kept arriving) |
| Tracked candidates | 873 | **889** | stale |
| Untracked candidates | 5 | **284** | stale |
| Archive collisions | 0 | **0** | ✅ reproduces |
| Review/work pairs | 178 | **239** (script substring rule) | stale |
| Orphan reviews | 172 | **178** | stale |
| Orphan works | 209 | **373** | stale |

Method note: the s24 table says "Exact stem match", but the preserved script pairs on **substring containment** (`work-p6-c3-census-script-s24.md:82–90`). Under strict exact equality the live result is 132 pairs / 286 orphan reviews / 475 orphan works; under the script's substring rule it is 239 / 178 / 373. The s25 refresh (`plans/work-p6-c3-archive-pairing-s25.md:21–27,60–76`) already documented this misdescription and recorded 182 pairs at 11:37Z. Counts differ between captures only because the shared worktree keeps growing.

## 3. Defects / notes

1. **s24 pairing counts do not reproduce** (178/172/209 vs 239/178/373) — not because the audit was wrong at its capture, but because it is time-bound and its "exact stem match" label contradicts its own script. Always name the rule and the capture time with a pairing count.
2. The s24 audit's per-file section (§2, the nine historical leads) uses "Orphan Review" for files that are actually work files with no review side; that label should be "orphan work" per the script's own definitions.
3. Collisions = 0 reproduces, and the nine historical leads still exist (spot-checked in the s25 refresh §5 as well).
4. The 12 live-set files themselves are correctly excluded from candidates; only `phase6-readiness-s23.md` and `phase6-c3-prep-s23.md` have a review file, and neither review has a work side.

## 4. Verdict

For the 12 live-set files: all present, none a candidate, none with an archive collision, 0 paired, 2 orphan reviews. The s24 repository-wide pairing figures are stale at this capture; only the zero-collision result reproduces.

## 5. Commands used (read-only)

```bash
grep -n 'LIVE_SET' plans/work-p6-c3-census-script-s24.md
linux: ls plans/archive
python3 - <<'PY'  # LIVE_SET literal; md set; git ls-files plans/; os.listdir(archive); substring pairing per script :82–90
PY
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-archive-pairing-s26.md` | created (this report) |
