# REVIEW — work-p5-index-c1-row-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **INDEX row content and line (§1):** `phase5-results/INDEX.md:11` (1-based; `grep -n 'Golden vectors stable'` -> 11) = `| 1 | Golden vectors stable | c1-goldens-check.txt | PRESENT | Command echo + exit 0 + empty diff required. Proper evidence header (Host OS, UTC timestamp, tool versions). |`. Exact.
- **Named file identity (§2):** `c1-goldens-check.txt` exists, 3,003 B / 51 lines / sha `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`. Exact.
- **Final evidence file:** `c1-goldens-check-final-s24.txt` exists, 5,093 B / 80 L / sha `0b8f76d4...`. Exact.
- **Staleness conclusion (§3):** `work-p5-c1-approval-status-s26.md:30,189` names the final file as the evidence of record and says INDEX still names the 3,003 B historical file; `work-p5-c1-latest-facts-s26.md` also calls the row stale. Correct.

## Required changes
1. **Wrong filename in the live-evidence paragraph (§2).** It says "The expected file `phase5-results/c1-choices-check.txt` was verified live", but the table below it and §3 verify `c1-goldens-check.txt`. `c1-choices-check.txt` does not exist anywhere in `phase5-results/`. Replace it with `c1-goldens-check.txt`.
2. **Size is attributed to the INDEX row but is not in it (§3).** "While `INDEX.md` identifies `c1-goldens-check.txt` (3,003 B) as the record" - the row text contains no size. Attribute 3,003 B to the file, not to the INDEX row (as `work-p5-c1-latest-facts-s26.md:46` correctly notes: "size is not in the row").

## Why changes
The stale-ness finding is correct, but one identifier (the file name) and one attribution do not reproduce; a report that compares an INDEX row against evidence identity must name the right file.
