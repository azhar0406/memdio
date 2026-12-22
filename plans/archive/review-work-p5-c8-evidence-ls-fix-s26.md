# Review — P5 C8 evidence-list fix (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the red-file timestamp delta in §1.2 (L47–48).** The report says the header timestamp and mtime are “11 s apart.” Live values are `#UTC 2026-12-17T03:44:22Z` and mtime `2026-12-17 03:45:28.117095023 +0000`, approximately **66 seconds apart** (the run-finished time in the header is 03:44:23Z, about 65 seconds before mtime). Correct the delta and avoid saying the header timestamp and mtime agree as an 11-second interval.

## Verified

- The revised successor exists at 198 lines and the predecessor remains unchanged at 270 lines with the reviewed SHA-256 `1d48c8fa…99fa`.
- The false seven-field compliance matrix has been withdrawn. The revised report distinguishes green 2/4 leading fields and 3/6 presence from the red leg's present fields and explicitly records its strict-ordering caveat; this matches the live evidence and cited audits.
- The recursive `c8*.txt` inventory is 8 files (2 primary + 6 snapshot copies). All copies are byte-identical to their primaries, and the reported size totals, hashes, timestamps (apart from the delta above), and clean/tracked status verify.
- The C8 acceptance hold is preserved, the plan's C3 pairing is stated accurately, Phase 5 is identified, and the INDEX row is quoted literally.

Only this review file was written. `memdio search` failed because the memory database was locked; review continued.
