# REVIEW - work-p5-c4-evidence-facts-ar-s26.md

**Verdict: APPROVED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified independently (all hold)
- **USE_RUST0:** 2,818 B / 34 lines, sha256 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`, blob `46270b04...`, tracked-clean at `dfdef82`, mtime 04:35:42Z, mode 644, LF-only (0 CR, 0 tabs, 18 non-ASCII), newline-terminated. Exact.
- **USE_RUST1:** 2,817 B / 34 lines, sha256 `8d94c63b...246`, blob `0b56d602...`, mtime 04:35:51Z, same format facts. Exact.
- **Selector lines:** L7 is 66 B in both; L8 is 109 B in both, `#   MEMDIO_USE_RUST=0|1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`, byte-exact with the 3-space indent; L8 is the only line containing `MEMDIO_USE_RUST` in each file. Exact. L14 is the documented hard-fail gate.
- **Diff set:** a programmatic per-line comparison finds exactly L1, L2, L8 and L21 differing (L21 `12 passed in 14.66s` vs `9.34s`, one byte shorter in USE_RUST1, which explains 2,818 vs 2,817). All other lines are identical, `Exit code: 0` at L23 included. Exact.
- **Cross-references:** `work-p5-c4-files-s26.md:13-14`, `review-work-p5-c4-files-s26.md:9`, `work-p5-c4-evidence-tail-r-s26.md:63`, `work-p5-c4-criteria-exact-ab-s26.md:39`, `work-p5-c4-criteria-exact-aa-s26.md:54,64` and `review-work-p5-c4-approval-status-s26.md:8` all say what is cited.

## Note (not a defect)
The citation to `review-work-p5-c4567-recheck-fix-s26.md:12,77,84` only partly resolves: that live review file has 25 lines, so only :12 exists (and it does support the selector-leg statement); the :77/:84 text lives in `work-p5-c4567-recheck-fix-s26.md`, not the review. The substantive claim is unaffected.

## Required changes
None. Both identities, the selector strings, the four-line diff set and the surrounding conclusions reproduce exactly.
