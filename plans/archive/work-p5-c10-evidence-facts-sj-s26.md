# P5 C10 no-PyMC grep evidence facts (s26)

**Task:** Verify the live C10 no-PyMC grep evidence is 447 bytes, 9 lines, and SHA-256 begins `311b2b00`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c10-no-pymc-grep.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **9** |
| Bytes (`wc -c` / byte count) | **447** |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Git index entry | `100644 d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 9 LF bytes; newline-terminated; 0 CR bytes |

The first line identifies the exact command record; the last line says `(no output — empty match set)`. This verifies current artifact identity and boundary text only; the grep was not rerun.

## Scope compliance

Only `plans/work-p5-c10-evidence-facts-sj-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
