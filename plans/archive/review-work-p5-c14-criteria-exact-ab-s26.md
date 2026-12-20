# Review — P5 C14 criteria exact AB (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c14-criteria-exact-ab-s26.md` (5,292 B / 82 lines; SHA-256
`9ad2081174b4efd8bc26829b73c95e2ee4a72ccdd2b4fd950cd64418a67ef765`) against the live criterion
file, Git metadata, and its AA predecessor. AB corrects the source size to 6,116 B and preserves the
exact quotation, but three defects remain.

## Required changes

1. **Correct the character count at `:13`, `:38`, and `:77` from 1,346 to 1,342.** L18 has **1,342
   Unicode characters**, **1,346 UTF-8 bytes excluding LF**, and **1,347 bytes including LF**. The two
   three-byte em dashes explain the four-byte difference. Keep total bytes 1,347 and em-dash count two,
   but label the values correctly.

2. **Correct the ending description at `:41`.** There is no trailing whitespace, but L18 ends with
   `.**` followed by LF—not directly with `.` then newline. The quotation itself correctly includes the
   closing bold markers.

3. **Rewrite the status/read-only paragraph at `:70–73`.** Raw `git status --porcelain` also lists
   untracked files, including this report, so it does not show “only” the two tracked modifications.
   “No file was created” also contradicts “The only new artifact is this report.” Scope the status claim
   to tracked files and state that no pre-existing file was modified; only the report was created.

## Independently verified

`plans/phase5-exit-criteria.md` is tracked and clean, **6,116 B / 29 LF-terminated lines**, SHA-256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, Git blob
`b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`. Criterion 14 is exactly L18. The fenced block reproduces
that entire line verbatim, including both em dashes, all paths and checks, and the closing scope text.
The structural summary is faithful to the quotation.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
