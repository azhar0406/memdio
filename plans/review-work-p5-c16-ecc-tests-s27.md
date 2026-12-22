# Review — P5 C16 ECC contract tests (s27)

**Verdict: CHANGES_REQUESTED**

The test file hash (`2c1127cc…22dd`), 11,579 B / 293 lines, 42-case inventory and native gating all verify. An independent targeted run produced **42 passed**, and the independent nine-file verification reproduces **5 failed / 143 passed / 1 skipped**, exactly +42 over the 101-pass baseline with the same five loader-optin failures. No test implementation change is required.

## Required changes

1. **Correct the scope/dirty-set statement.** `plans/work-p5-c16-ecc-tests-s27.md:4-7` says the only change is the new test file and enumerates the unchanged dirty set, but omits modified `PARITY.md`. The independent verification at `plans/work-p5-c16-ecc-tests-verify-s27.md:56-59` identifies that doc edit (adding `tests/test_ecc_decode_contract.py` to §4). Record the actual complete tracked dirty set at capture and distinguish the new test from the companion/concurrent `PARITY.md` edit; do not claim the enumeration is complete while omitting it.

2. **Repair the baseline citations and retain the nine-file run evidence.** The references at `plans/work-p5-c16-ecc-tests-s27.md:45-47,56-58` to a “RE-RUN A” and a “ROOT CAUSE section” in `plans/work-p5-postfix-parity-run-s27.txt` are nonexistent; that 50-line file contains only runs 1, 1b, 2 and 3 with filtered failure names/summaries. Point to real evidence for the pre-existing loader failure and attach the full output of the exact eight-baseline-plus-new-file run whose 34.81 s result is quoted. The independent rerun confirms the counts, but it does not make the missing original raw log or false section citations accurate.
