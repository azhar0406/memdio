# P5 C12 Rust verification-loop evidence facts (s26)

**Task:** Verify the live C12 Rust verification-loop evidence is 6,875 bytes, 107 lines, and SHA-256 begins `743c2444`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c12-rust-verification-loop.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **107** |
| Bytes (`wc -c` / byte count) | **6,875** |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git index entry | `100644 4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 107 LF bytes; newline-terminated; 0 CR bytes |

The first line identifies the refreshed C12 Rust verification loop (session 24, toolchain fix); the last line is `# C12-VERDICT=PASS`. This verifies the artifact's current identity and boundary text only; no historical verification commands were rerun.

## Scope compliance

Only `plans/work-p5-c12-evidence-facts-sf-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
