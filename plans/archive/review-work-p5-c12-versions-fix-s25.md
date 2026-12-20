# Review — P5 C12 versions fix (s25)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct historical probe provenance** (`plans/work-p5-c12-versions-fix-s25.md:53–65,73–90`). The 04:35 `versions.txt` records 1.100.1 but not the version probes' working directories or selection mechanism. The contemporaneous pre-toolchain-fix loop states the project's pin was temporarily `stable` and its successful cargo steps ran from `memdio-rs/`; calling the capture definitively a root/default probe imports today's resolution into history. The two short 1.85.0 files also record no cwd or override; the richer capture's `pwd` and nested override do not prove each individual version probe's cwd. Report the versions and recorded fields as facts, label proposed probe locations as hypotheses, and preserve the historical floating-stable-to-exact-pin timeline. See `plans/work-p5-c12-versions-reconcile-fix-s24.md:38–77`.
2. **Qualify historical dating and inventory provenance** (`:53–65,73–76`). The old `c12-raw-versions.txt` has no embedded capture timestamp; Dec 16 is its filesystem mtime, not a proven run date. INDEX classifies it as stale (`phase5-results/INDEX.md:28–35`), so use it only as a historical transcript. The `-fix/versions.txt` mtime is after its enclosing run window; do not imply the file establishes that run's probe time. Distinguish four direct version files from their snapshot copies if asserting an exhaustive inventory.

## Verified

The transcribed historical error outputs and exit codes, current configured 1.85.0 pin, version values in all four direct files, canonical five recorded zero exits and three non-fatal deny warnings match the cited sources. The report correctly distinguishes those historical records from a newly executed C12 loop. No source or Git state was changed; no tests, builds or benchmarks were run.
