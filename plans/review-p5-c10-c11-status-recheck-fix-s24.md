# Review — P5 C10/C11 status re-check fix (s24)

**Verdict: CHANGES_REQUESTED.** The fix corrects the review's C6/C7 labels and paths, C10 recorded exit, four-file parity glob count, and provenance context. One remaining statement overstates the C11 evidence still needed.

## Verified

- C6 is criterion 6, **Loader contract**, with existing `phase5-results/c6-loader-pipeline-parity-s24.txt`; C7 is criterion 7, **Opt-out/fallback leg**, with `c7-optout-leg-s24.txt`. Both evidence paths exist and have exit 0.
- `tests/test_*parity*.py` expands to four files. The C10 evidence records the negated command's exit 0; the live raw grep exit 1 is separately identified.
- The frozen manifest is `b3944c7e…`; C6/C7/C5 evidence is keyed to the earlier `dbaf5a1d…`, while C4 has no snapshot/HEAD header. The fix accurately distinguishes these provenance cases and includes the C6 evidence in the C3–C8 inventory.

## Required change

1. **Narrow the outstanding C11 rerun requirement** (`plans/work-p5-c10-c11-status-recheck-fix-s24.md:159–167, 234–240`). The report says “Full green confirmation requires re-running all six commands” and “re-run all six commands fresh,” but its own table at L131 records `c3-native-python-byte-parity-final-s24.txt` as final-frozen-state evidence, and provenance at L155 confirms that C3 is the only C3–C8 capture matching manifest `b3944c7e…`. The approved C11 evidence inventory likewise marks C3 PROVEN and identifies G1–G5 (C4–C8) plus G6 supporting grep captures as pending. Revise these statements to require fresh final-state evidence for the still-pending C4–C8 items and G6 greps, not all six C3–C8 commands. Keep C11 full criterion CONDITIONAL / UNVERIFIED until those remaining items are complete.

Read-only review. No source, test, or evidence files were changed; no tests or benchmarks were run.
