# REVIEW — work-p5-index-c7-row-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Row 7 and related lines (§1):** `INDEX.md:17` quoted verbatim (8-file pattern, PENDING); `:5`, `:50`, `:55`, `:79` quoted correctly; INDEX mtime 04:36:25Z and last commit `dfdef82`. Exact.
- **Evidence identity (§2):** `c7-optout-leg-s24.txt` = 1,256 B / 16 lines / sha `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, tracked-clean at `dfdef82`, mtime 06:51:55Z; snapshot copy byte-identical; it is the only current `c7*` file. Exact. Content lines `:1` command, `:2` versions, `:3` host (Ubuntu SMP kernel string only), `:4` UTC, `:5` HEAD 64fae9b, `:6` manifest `dbaf5a1d...`, `:13-14` 16 passed, `:16` Exit Code 0. Exact.
- **M1 (verified):** `phase5-ci-evidence-plan.md:30` says "one file, cross-referenced"; only `:60` keeps the 8-cell pattern; the live name matches neither. Correct.
- **M2 (verified):** the file exists, is tracked, and the APPROVED `review-work-p5-c7-files-s26.md:3` (14:07:36Z) binds its identity - so PENDING / "entirely missing" is wrong; the correct status is PRESENT with PASS carried forward (fix2 `:11` exact, HEAD 64fae9b, no e1b9066 rerun, G8).
- **M3 (verified):** `:50`, `:55`, `:79` conflate c7 with genuinely absent files - the rerun sense is right but the absence wording is not.
- **M4 (verified):** `git ls-files phase5-results` = 2,310 tracked paths (re-checked for the c4-row review), so `:5`'s "only two committed / c9-c15 untracked" is false live.
- **M5 (verified):** the file has no explicit working-directory line and its host line has no distro token - a legitimate header caveat.
- **Criterion:** `exit :11` exact (opt-out leg, local-only).

## Required changes
None. Every identity fact, row claim and mismatch (M1-M5) reproduces exactly; the report also correctly separates the freshness gap (G8) from presence/identity.
