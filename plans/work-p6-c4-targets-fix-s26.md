# WORK — P6 C4 addendum targets verification (s26) — FIX

**Task:** resolve the two required changes in `plans/review-work-p6-c4-targets-s26.md` (CHANGES_REQUESTED) against `plans/work-p6-c4-targets-s26.md` (not modified).
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark, test or build. Only this report was written (a scratch directory under `/home/node/tmp/` was used and deleted).
**Capture:** 2026-12-17T14:20Z, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 0. Corrections made

| RC | Defect | Correction |
|---|---|---|
| 1 | "D5 supersession grep = 0" stated as general marker absence | Narrowed to the literal string observation (§1) |
| 2 | `grep \| wc` counts asserted as complete | grep status/stderr captured and checked (§2) |

## 1. Marker check — narrowed to the literal observation

What was actually checked:

```bash
grep -n 'D5 supersession' plans/phase-plan.md; echo "target_rc=$?"
```

Result: no output, **exit 1** (`target_rc=1`). That establishes only that the **exact literal `D5 supersession`** does not occur in `plans/phase-plan.md`. It does **not** rule out a differently worded D5-specific supersession marker or addendum (e.g. "D5 … superseded", "supersession addendum for D5"), and no such search was run. A case-insensitive search for `supersession` in the target also returned nothing, but that is still a string search, not a semantic proof.

Retained from the original report: L1 of `plans/phase-plan.md` is the `SUPERSEDED (frozen history, R1)` banner pointing to `plans/phase-plan-r5.md`, so the whole file is already superseded as a document; the point of the marker check is only that no D5-specific supersession text was found by literal search.

## 2. Recursive counts — producers checked

The pipeline `grep … | wc -l` reports `wc`'s status, which masks grep errors:

```bash
grep -rn 'x' /nonexistent_dir_abc | wc -l; echo "pipeline_rc=$?"   # 0, pipeline_rc=0
grep -rn 'x' /nonexistent_dir_abc >/dev/null 2>&1; echo "raw_rc=$?" # raw_rc=2
```

So each count below was produced with grep's own status and stderr captured:

```bash
grep -rn 'D5 supersession' plans/ > out 2> err; rc=$?
grep -rl 'D5 supersession' plans/ > files 2>> err
```

| Scope | Command | Result at 14:20Z | grep rc | stderr |
|---|---|---|---:|---:|
| Target file | `grep -n 'D5 supersession' plans/phase-plan.md` | 0 lines | 1 (no match) | — |
| `plans/` recursive, lines | `grep -rn 'D5 supersession' plans/` | **103 lines** | **0** | 0 B |
| `plans/` recursive, files | `grep -rl 'D5 supersession' plans/` | **42 files** | **0** | 0 B |

The producer statuses are 0 with empty stderr, so these counts are complete for their moment; they are still **time-scoped** and already differ from the earlier figures (67 lines / 29 files at 13:19Z, 56 / 27 at 13:05Z, 52 at 12:57Z) because concurrent sessions keep writing notes quoting the marker. The load-bearing fact is the scope distinction: 0 in `plans/phase-plan.md`, non-zero elsewhere under `plans/`. Earlier exact totals should be read as unverified historical pipeline outputs unless recaptured with the status check above.

## 3. Unchanged verified facts (from the original report)

Both target hashes (`phase-plan.md` `62490148…`, `phase6-ops-docs.md` `21a122e4…`), sizes/line counts, cited lines L55/L63/L75/L86, four whole-word `D5` occurrences, the L101/L126 policy quotations, and the L1 superseded banner reproduce. The two example files cited (`plans/work-p6-c4-d5-line-recheck-fix2-s24.md`, `plans/phase6-c4-execution-checklist-fix-s24.md`) contain the marker.

## 4. Verdict

Target hashes and text verify. The marker conclusion now states only the literal absence in the target file, and recursive counts are reported with checked producer statuses and a time scope.

## 5. Commands used (read-only)

```bash
grep -n 'D5 supersession' plans/phase-plan.md; echo $?
grep -n -i supersession plans/phase-plan.md
grep -rn 'D5 supersession' plans/ > out 2> err; echo $?; wc -l out err
grep -rl 'D5 supersession' plans/ > files 2>> err; echo $?; wc -l files
grep -rn 'x' /nonexistent_dir_abc | wc -l; grep -rn 'x' /nonexistent_dir_abc >/dev/null 2>&1; echo $?
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-targets-fix-s26.md` | created (this revised report) |
