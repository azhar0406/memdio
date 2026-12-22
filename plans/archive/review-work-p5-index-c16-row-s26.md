# REVIEW — work-p5-index-c16-row-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **INDEX row (§1):** `INDEX.md:26` content as reported (criterion 16, `c16-divergence-review.md`, PENDING, manual review with `decisions.md` id).
- **Evidence identity (§2):** `c16-divergence-review.md` = 15,496 B, SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, tracked-clean at `dfdef82`. Exact (line count: 243 `wc -l` newlines; `splitlines` gives 244 because the file is truncated mid-line without a final newline).
- **Truncation defect:** the file's last bytes are `` `memdia-rs/src/lib.rs:641-735` (`#[ `` - it ends mid-construct. The report's reference to a truncation defect is real.
- **Status:** `work-p5-c16-companion-verify-s24.md:29,90` records C16 as PENDING/BLOCKED with no route selected, so PENDING in the INDEX is defensible.

## Required change
1. **Nonexistent citation (§3).** The report cites "`plans/work-p5-c16-preservation-check-fix2-s25.md`" to support the PENDING/BLOCKED status, but no such file exists anywhere (only `work-p5-c16-preservation-check-s25.md` and `work-p5-c16-preservation-check-fix-s25.md` exist, plus the s26 verify). Remove or replace it with a file that actually exists and states the status - e.g. `plans/work-p5-c16-companion-verify-s24.md:29` ("C16 stays PENDING/BLOCKED; no route, exception or approval selected") - and re-check every cited path.

## Why changes
The row comparison and file identity are right, but a load-bearing status citation points at a file that does not exist; status evidence must cite real records.
