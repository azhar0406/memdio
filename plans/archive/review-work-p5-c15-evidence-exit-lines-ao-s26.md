# Review — P5 C15 evidence exit lines AO (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the exit/verdict-line count in §Verdict.** It says “Six lines carry an exit-code or verdict token,” but the report's own enumerated line sets are L17, L19, L33, L34, L38, L40, and L41: **seven physical lines**. If L18 (`sys.exit(1)`) is included as an exit-code line—as it is in the source-branch table—the count is **eight**. State the counting rule and make the stated count consistent with the quoted/table entries.

## Verified

- `phase5-results/c15-parity-doc-set-equality.txt` is 2,342 bytes / 41 LF-terminated lines, SHA-256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, Git blob `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, tracked and clean.
- The conditional source lines and observed run lines at L17–19, L33–34, L38, and L40–41 match the live file. The report's interpretation of the exit statuses and PASS verdict is consistent with the recorded text.
- The separate “Full verbatim reproduction” omits some context lines, but those are included in the preceding table; the required line excerpts are present. `memdio search` succeeded. No tests or benchmarks were run.

Only this review file was written.
