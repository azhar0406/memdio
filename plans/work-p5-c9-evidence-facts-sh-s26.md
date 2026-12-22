# P5 C9 no-tolerance grep evidence facts (s26)

**Task:** Verify the live C9 no-tolerance grep evidence is 720 bytes, 13 lines, and SHA-256 begins `a3e5cb74`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c9-no-tolerance-grep.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **13** |
| Bytes (`wc -c` / byte count) | **720** |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Git index entry | `100644 b191395581c1384684454a8bb4db1d6709346e85` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 13 LF bytes; newline-terminated; 0 CR bytes |

The first line identifies the exact command record; the last line says `(no output — empty match set)`. This verifies current artifact identity and boundary text only; the grep was not rerun.

## Scope compliance

Only `plans/work-p5-c9-evidence-facts-sh-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
