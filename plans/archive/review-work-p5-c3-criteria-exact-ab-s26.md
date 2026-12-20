# Review — P5 C3 exact criterion AB (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the criterion quotation to include the literal backticks in the source.** The report's quoted line omits the backticks around `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`; live line 7 includes them. Since the task requires the exact text, reproduce the source punctuation verbatim.

## Verified

- Criterion 3 is on line 7 of `plans/phase5-exit-criteria.md`; the surrounding wording and line number in the report are otherwise correct.
- The source identity is 6,116 bytes / 29 lines, SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, Git blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked and clean.
- `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.
