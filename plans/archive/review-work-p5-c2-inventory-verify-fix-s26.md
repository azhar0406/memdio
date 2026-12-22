# Review — P5 C2 inventory verification fix (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Complete the six unchanged paths at `plans/work-p5-c2-inventory-verify-fix-s26.md:79–80`: the list omits `tests/test_codec_parity_matrix.py`. The diff confirms eight changed and six unchanged paths.
2. Reconcile the verdict at `:24–26` with the historical-size classification at `:128,133`. The former says only one historical claim is directly disproven, while the latter calls the old `PARITY.md` size inaccurate based on its committed content. State whether that conclusion is conditional on the original worktree matching the commit, and make the verdict and table consistent.

## Verified

All 14 enumerated paths exist and are tracked; the eight changed paths and their diff counts match. The revision addresses the prior review's main scope, history and cache-count concerns. No source or Git state was changed; no tests or benchmarks were run.
