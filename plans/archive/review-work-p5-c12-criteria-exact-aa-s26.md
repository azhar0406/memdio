# Review — P5 C12 exact criterion AA (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Fix the byte/character count in §Criterion 12.** The report states that L16 is 213 UTF-8 bytes / 213 characters and that the prefixed display line is 213 bytes / 213 characters. Live L16 is 213 bytes / 213 characters, but the display form `16|` adds three ASCII bytes/characters, so the displayed line is 216 bytes / 216 characters. Clarify that the 213 count applies to the source criterion only, excluding the display prefix.

## Verified

- `plans/phase5-exit-criteria.md` identity matches the report: 6,116 bytes / 29 lines, SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, Git blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked and clean. L16 is exactly quoted; it is 213 ASCII characters/bytes with no trailing whitespace.
- The five-step command description is accurate. The cited consistency reports quote the full criterion text; the evidence-SHA reports accurately distinguish additional evidence steps from criterion 12's proof command.
- `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.
