# REVIEW — work-p5-results-dir-count-b-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **File count (37) and names:** all 37 files match the live set exactly; all are tracked depth-1 and clean. Exact.
- **Directory count (8):** there are indeed 8 directories. Exact.
- **Tracked depth-1 = 37, untracked = 0:** reproduced. Exact.
- **Git status clean for phase5-results:** confirmed.

## Required change
1. **Wrong directory name in the directory list (§"Directories (8)").** The report lists `c12-raw-final-s24-retry2` but the live directory is `c12-raw-final-s23-retry2` (note: s2**3**, not s2**4**). The live set of 8 directories is: `c12-raw-final-s23`, `c12-raw-final-s23-retry2`, `c12-raw-final-s24`, `c12-raw-final-s24-fix`, `c12-raw-final-s24-fix2`, `c12-raw-final-s24-toolchain-fix`, `source-snapshot-final-s24`, `source-snapshot-s24`. The count (8) is correct but one name is wrong.

## Why changes
The file count, file names, counts and tracking status all reproduce, but one of the eight listed directory names does not exist on disk (`c12-raw-final-s24-retry2`); the real directory is `c12-raw-final-s23-retry2`. A directory census with a nonexistent name is a factual error.
