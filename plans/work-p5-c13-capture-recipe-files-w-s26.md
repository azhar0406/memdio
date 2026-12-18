# P5-C13-CAPTURE-RECIPE-FILES-W-S26 — expected C13 evidence filenames in the original recipe

**Task:** list the expected C13 evidence filenames in `plans/phase5-ci-capture-recipe.md` with line numbers.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `plans/phase5-ci-capture-recipe.md` |
| Size / lines | 13,589 B / 267 lines |
| SHA-256 | `965f79fd54d6d43eba10c6ae73dc6ac35fc6c1850690d86d7355553d8fa15552` |

## Expected evidence filenames

The original recipe names exactly **one** evidence deliverable:

| Line | Filename | Context |
|---:|---|---|
| 7 | `phase5-results/c13-parity-ci-run.json` | "Deliverable produced by this recipe" |
| 64 | `phase5-results/c13-parity-ci-run.json` | `OUT="…"` variable assignment |
| 225 | `phase5-results/c13-parity-ci-run.json` | step 5 gate: "Evidence file written to …" |

No other `phase5-results/` output file is named. Scratch files (rate-limit.json, runs.json, jobs.json, etc.) are written under `/tmp/opencode/c13`, not under `phase5-results/`.

## What the original recipe does NOT name

- **`phase5-results/ci/<run-id>/matrix-jobs.json`** — not mentioned. The word `matrix-jobs` does not appear (grep rc=1).
- **`phase5-results/ci/<run-id>/` directory** — not mentioned.
- **`phase5-results/c13-parity-ci-run.txt`** (text header sidecar) — not mentioned.

These are added in the revised recipe `plans/phase5-ci-capture-recipe-fix-s24.md` (L38-L50, L74, L139, L198, L314), which names `c13-parity-ci-run.json` + `c13-parity-ci-run.txt` + `ci/<run-id>/matrix-jobs.json` + per-job `junit-*` and `parity-failure-*` artifacts.

## INDEX row 13 (for comparison)

`phase5-results/INDEX.md:23` lists the expected files as `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`, matching the fix-s24 recipe, not the original.

## Result

The original `phase5-ci-capture-recipe.md` names one evidence file: `phase5-results/c13-parity-ci-run.json` (L7, L64, L225). The `ci/<run-id>/matrix-jobs.json` and `.txt` sidecar files are absent from the original and appear only in the fix-s24 revision.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-capture-recipe-files-w-s26.md` | created (this report) |
