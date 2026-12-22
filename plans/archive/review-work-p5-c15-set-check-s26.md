# REVIEW — work-p5-c15-set-check-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Set equality (shell):** left side = 4 `tests/test_*parity*.py` files; right side = 9 raw `PARITY.md` mentions -> 4 unique; `diff` with `sort -u` empty at exit 0. Exact.
- **Duplicate control (no `-u`):** exit 1, 7 diff lines with hunks `1a2,3` (2 names) and `2a5,7` (3 names) = 5 duplicate entries. Exact.
- **dash:** `sh -c 'diff <(…) <(…)'` -> `Syntax error: "(" unexpected`. Exact.
- **Python form (`ev`):** `missing []`, `extra []`, `SET EQUALITY: PASS`, exit 0. Exact.
- **Wording greps:** `approximate[[:space:]]+parity` -> exit 1, empty; real alternation `approximate|approx` -> exit 1, empty. Exact.
- **The one methodological defect it reports is real:** under `grep -E`, `approximate\|approx` matches a literal pipe, so that command's exit 1 is vacuous - the report correctly says so while keeping the conclusion.
- **Evidence identity:** `c15-parity-doc-set-equality.txt` = 41 lines / 2,342 B / sha `5d62a968...f3df`, tracked-clean. Exact.
- **Attribution:** `PARITY.md` last commit `df4d6f9` (2026-12-13 01:03:19 +0530); `tests/` last `dfdef82` (2026-12-17 08:28:07 +0000). Exact.
- **Criterion text at `exit :19`:** exact, including the "no 'approximate parity' wording" clause.

## Required changes
None. All set-equality, duplicate-control, shell-portability, Python-form, wording-grep, evidence-identity and attribution claims reproduce exactly, and the single vacuous-grep observation is correct.
