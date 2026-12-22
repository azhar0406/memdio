# P5 C11 no-conditional-ECC grep evidence facts (s26)

**Task:** Verify the live C11 no-conditional-ECC grep evidence is 399 bytes, 9 lines, and SHA-256 begins `8c002f6e`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c11-no-conditional-ecc-grep.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **9** |
| Bytes (`wc -c` / byte count) | **399** |
| SHA-256 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| Git index entry | `100644 004f8a83f6d800016d71de4d8e8e76616075dcbd` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 9 LF bytes; newline-terminated; 0 CR bytes |

The first line identifies the exact command record; the last line says `(no output — empty match set)`. This verifies the artifact's current identity and boundary text only; the grep command was not rerun.

## Scope compliance

Only `plans/work-p5-c11-evidence-facts-rk-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
