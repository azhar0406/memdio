# P5 C6 loader pipeline parity evidence facts (s26)

**Task:** Verify the live C6 loader pipeline parity evidence is 1,895 bytes, 24 lines, and SHA-256 begins `f157e654`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c6-loader-pipeline-parity-s24.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **24** |
| Bytes (`wc -c` / byte count) | **1,895** |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git index entry | `100644 cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 24 LF bytes; newline-terminated; 0 CR bytes |

The final line records `Skip/failure check : 0 skipped, 0 failed`. This verifies the artifact's current identity and boundary text only; the historical test or pipeline execution was not rerun.

## Scope compliance

Only `plans/work-p5-c6-evidence-facts-re-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
