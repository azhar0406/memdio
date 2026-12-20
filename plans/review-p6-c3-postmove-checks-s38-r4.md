# Re-review r4: C3 post-move checks s38

**Verdict: CHANGES_REQUESTED.** The Git parsing fixes work for ordinary moves, but required change 1 still does not reject every bad destination or a missing executed record. Changes 2 and 3 remain intact.

## Required change 1 — still incomplete

The exact snippet was extracted from the current document and executed, not merely inspected:

- Live repository: `reconcile_ok executed_dests= 0`, exit 0 — expected result.
- External fixture with one tracked `git mv` rename plus one untracked archive file: `reconcile_ok executed_dests= 2`, exit 0 — expected result.
- Additional unsigned archive file: `MOVED UNSIGNED: plans/archive/unsigned.md`, `reconcile_failures= 1`, exit 1 — expected result.
- Signed destination with a changed basename: `reconcile_failures= 1`, exit 1 — expected result.
- **Signed untracked destination outside `plans/archive/`: `reconcile_ok executed_dests= 1`, exit 0 — incorrect.** Line 22 records untracked files only when their path already starts with `plans/archive/`, so the line 27 outside-prefix check is unreachable for this case. Reconciliation must compare the actual executed source/destination record before filtering archive paths, or otherwise detect signed untracked moves to invalid destinations.

The r3 requirement to fail on a missing executed record is also still absent. There is no expected executed count or mover-log comparison; zero detections always prints success. After `--apply --limit 100`, a missing/empty detection must fail rather than report `executed_dests=0` as OK. Use the mover's per-stage executed log/count and require the detected set to equal it (not merely a nonzero count).

## Required changes 2 and 3 — retained

- Exact 0/2/3 exit semantics, parser-required `--mode`, optional parser-level `--manifest`, empty-map behavior, and the physical-archive attribution exception remain correct.
- Numeric baseline, pilot→Phase 5→link-gate order, repeated remainder checks, distinct pilot/final JSON paths, and final reconciliation instruction remain present.

## Verification and repository state

All fixture operations were under `/home/node/tmp/opencode/`; the temporary fixture was removed afterward. No real moves, commits, pushes, or staging occurred. Live status still has zero rename/delete entries and zero staged entries. This report is the only repository file written by the reviewer.

`memdio encode` timed out after 60 seconds and returned no memory ID; findings are from direct snippet execution.
