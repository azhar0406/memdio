# Review — P5 C15 file listing (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

Correct the scope inference at `plans/work-p5-c15-file-ls-s26.md:17,40`. The C9 decision excludes the DSP file from the **C9 grep**, not explicitly from C15. Both DSP and determinism filenames are absent from the stated parity glob, but C15's literal criterion refers to filenames listed in `PARITY.md`; the historical C15 evidence applies an additional parity-glob filter. Distinguish that filtered check from an established C15 scope ruling rather than asserting the C9 decision resolves it.

## Verified

All five listed paths exist and were tracked at `dfdef82`; their reported sizes, line counts, hashes, test mtimes and totals match. Their current tracked state is clean. No source or Git state was changed; no benchmarks were run.
