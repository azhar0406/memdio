# REVIEW — work-p5-c3-test-exist-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark. The developer's summary describes a different deliverable (`work-p5-low-c8-lines-s26.md`); the assigned file is reviewed here.

## Claims re-verified independently (these hold)
- **Path source of truth (§1):** `plans/phase5-exit-criteria.md:7` is criterion 3 and names `tests/test_native_python_byte_parity.py`. Exact.
- **Existence:** the file exists, regular, tracked-clean. Exact.
- **Lines / bytes (§2):** `wc -l -c` = 436 / 17,529 (436 newlines = 436 splitlines). Exact.
- **SHA-256 (§2):** `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`. Exact.
- **HEAD (§2):** `e1b9066` with the quoted commit subject. Exact.

## Required change
1. **Wrong mtime date (§2).** The report records `mtime: 2026-12-17 18:55`, but the live mtime of `tests/test_native_python_byte_parity.py` is **2026-12-16 18:55:18Z** (`ls -la` shows `Dec 16 18:55`). Correct the date to 2026-12-16 (or drop the mtime row, which is not among the requested facts).

## Why changes
The requested facts (existence, line count, size, sha256) all reproduce exactly, but one recorded value - the mtime date - does not, and a wrong date in a live-facts table is a factual error. The rest of the report is accurate and properly read-only.

## Drift note (not a defect)
- `git status` now also shows ` M memdio-issues.md` besides ` M status.md`; this is post-capture drift in the shared worktree, not necessarily wrong at capture time.
