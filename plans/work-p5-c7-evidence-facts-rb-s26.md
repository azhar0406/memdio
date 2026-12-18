# P5 C7 opt-out leg evidence facts (s26)

**Task:** Verify the live C7 opt-out leg evidence is 1,256 bytes, 16 lines, and SHA-256 begins `7cf06505`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c7-optout-leg-s24.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **16** |
| Bytes (`wc -c` / byte count) | **1,256** |
| SHA-256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |
| Git index entry | `100644 55287bf8dd8214417537a61932ecf391abeb00d3` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 16 LF bytes; newline-terminated; 0 CR bytes |

The first line records an opt-out command with `MEMDIO_USE_RUST=0` for the codec parity matrix and determinism tests; the final line is `Exit Code: 0`. This verifies the artifact's current identity and boundary text only; the historical test command was not rerun.

## Scope compliance

Only `plans/work-p5-c7-evidence-facts-rb-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write timed out; no memory entry was confirmed. This does not affect the live-file verification.
