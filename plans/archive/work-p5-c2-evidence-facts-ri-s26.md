# P5 C2 evidence facts — final parity tail (s26)

**Task:** Verify the live C2 evidence tail is 148 lines, 7,551 bytes, and SHA-256 begins `b3edf050`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c2-byte-parity-final-s24.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **148** |
| Bytes (`wc -c` / byte count) | **7,551** |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git index entry | `100644 bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 148 LF bytes; newline-terminated; 0 CR bytes |

The first line identifies the C2 RUST byte-parity test final freeze (s24); the last line reads `C2-VERDICT=PASS`. This verifies the artifact's current identity and boundary text only; it does not rerun or independently certify the historical test execution.

## Scope compliance

Only `plans/work-p5-c2-evidence-facts-ri-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
