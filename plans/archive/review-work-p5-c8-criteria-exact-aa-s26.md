# REVIEW — work-p5-c8-criteria-exact-aa-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Location `:12`:** line 12 of 29 is criterion 8, 292 bytes, ASCII, offset 1,321 → 1,613, newline-terminated; `grep -n '^8\.'` returns exactly one hit (`12:`); neighbours are criterion 7 (197 B) at :11 and criterion 9 (582 B) at :13. Exact.
- **Verbatim quote:** the quoted line is byte-identical to the live line.
- **Machine checks:** 2 backticks, 8 asterisks, 5 periods, 1 semicolon, 0 commas, no tab/CR, 36 whitespace-separated words, starts `8. *`, ends `. **Local-only.**`. Exact.
- **File identity:** 6,116 B / 29 lines, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, blob `b7e79fdb...`, tracked-clean, last commit `c1ec536`, mtime/birth/mode as quoted. Exact.
- **Backticked command:** 73 bytes. Exact.
- **§6-§7 cross-references:** `ci-evidence-plan.md:31`, `INDEX.md:18`, `verify-script-map.md:143`, `review-phase5-verify-scope-session21.md:29`, `work-p5-exit-criteria-lines-d-s26.md:50` and the two machine tests (`A == "**"+crit[0:3]+crit[5:]`, `B == "**"+core[0:3]+core[5:]`) all reproduce as claimed.

## Required changes
1. **Wrong per-segment byte counts in §3.** Live the segments are: 1 = 67 (correct), 2 `Proof: ` = **7** (report says 6), 3 `run ` = **4** (report says 6), 4 = 75 (correct), 5 = **123** (report says 122), 6 = 16 (correct). The reported total 292 is right, but only because three individual counts are wrong and happen to cancel; since the task is a count-exact decomposition, correct them to 7 / 4 / 123.

## Why changes
The quote, identity and every machine check reproduce, but the decomposition table - the report's own byte-level evidence - contains three incorrect segment counts.
