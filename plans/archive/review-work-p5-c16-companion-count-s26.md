# Review — P5 C16 companion-draft count (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c16-companion-count-s26.md` (SHA-256
`2e82f862811c2f8b53d981a96a9d45b8fcd0864b0c1606964e464299b837a3ee`) read-only against the four
live files at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- A top-level `plans/` search for `*c16-truncation-companion-draft*` returns exactly **4 files**, with
  the same four names as the report: original, fix, fix report, and review. The **1 original / 2 fix /
  1 review** categorization and total of four are correct.
- All four exist with mode **0644 / `-rw-r--r--`**. Their reported modification minutes are correct:
  original **10:30 UTC**, review **10:37 UTC**, and both fix artifacts **11:38 UTC** on 2026-12-17.
- The purpose descriptions agree with the documents: the review requests changes to the original, and
  the fix report identifies the fix as its 570-line deliverable. The count report does not alter the
  underlying C16 pending disposition.

## Required change

1. **Correct all four byte sizes and every dependent size label** (`:27,39,49,63,81–87,108–122,
   145–155,169–170`). Live `stat` gives:

   | File | Reported | Required live size |
   |---|---:|---:|
   | `phase5-c16-truncation-companion-draft-fix-s24-report.md` | 2,918 B | **2,966 B** |
   | `phase5-c16-truncation-companion-draft-fix-s24.md` | 45,056 B | **45,572 B** |
   | `phase5-c16-truncation-companion-draft-s24.md` | 37,888 B | **37,000 B** |
   | `review-phase5-c16-truncation-companion-draft-s24.md` | 2,048 B | **2,198 B** |

   These are not later changes: all four mtimes precede the count report's 13:55:16 UTC creation by
   more than two hours. The fix report itself independently records **45,572 B** for the fix at its L3.
   Replace the exact values everywhere, and recompute or remove the abbreviated `2.0K`/`2.9K`/`37K`/
   `45K` labels and summary range; in particular, 2,198 B is not 2.0K under either decimal or binary
   rounding. Define the unit if retaining the `35K–45K` distribution boundary, or use exact byte
   ranges. The four-file count itself needs no correction.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.
