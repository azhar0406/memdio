# P5 C5 determinism evidence facts (s26)

**Task:** Verify the live C5 determinism evidence file is 858 bytes, 19 lines, and SHA-256 begins `9e2b1353`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c5-codec-determinism-s24.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **19** |
| Bytes (`wc -c` / byte count) | **858** |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git index entry | `100644 45398588c2b640dcca17b6580545776a5cc0b0b8` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 19 LF bytes; newline-terminated; 0 CR bytes |

The first line records `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`; the last line records `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`. This verifies the artifact identity and boundary text only; the historical test command was not rerun.

## Scope compliance

Only `plans/work-p5-c5-evidence-facts-rg-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write timed out; no memory entry was confirmed. This does not affect the live-file verification.
