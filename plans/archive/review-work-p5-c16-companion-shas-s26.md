# REVIEW — work-p5-c16-companion-shas-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently
- **File count 4:** exactly 4 files match `*c16-truncation-companion-draft*` in `plans/`. Exact.
- **SHA-256 hashes (all 4):** match live exactly - `aa2c27e5...` (fix report), `cfc6e668...` (fix version), `7fd5e929...` (original), `931b24c8...` (review). Exact.
- **Mtimes:** 11:38 / 11:38 / 10:30 / 10:37 - all match.
- **Permissions:** all `0644` (rw-r--r--). Match.

## Defect: all four byte sizes are wrong
The report marks each **File Size** "✅ VERIFIED", but every value is wrong. The recorded numbers are K-rounded rather than measured:

| File | Reported | Live | Diff |
|---|---:|---:|---:|
| fix-s24-report.md | 2,918 | **2,966** | +48 |
| fix-s24.md | 45,056 (=44K) | **45,572** | +516 |
| draft-s24.md | 37,888 (=37K) | **37,000** | -888 |
| review-...-s24.md | 2,048 (=2K) | **2,198** | +150 |

(`os.path.getsize` is authoritative; 45,056 / 37,888 / 2,048 are exact multiples of 1024.) The hashes match live, so the content was read correctly - only the size field was filled with rounded estimates. The Conclusion's "File sizes verified (2.0K - 45K)" and "Final Result: PASS" inherit the error.

## Required changes
1. Replace the four **File Size** values with the live byte counts: 2,966 / 45,572 / 37,000 / 2,198 (keep or recompute the K parentheses from these).
2. Update the File Size Distribution and the "2.0K - 45K" range in the Conclusion if they change.
3. Do not mark File Size "✅ VERIFIED" until it is the measured value.

Hashes, mtimes, permissions and the file count are correct and need no change.
