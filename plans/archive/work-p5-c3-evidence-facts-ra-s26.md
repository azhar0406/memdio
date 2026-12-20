# P5 C3 evidence facts — final native/Python parity tail (s26)

**Task:** Verify the live C3 evidence file is 5,516 bytes, 73 lines, and SHA-256 begins `7dbc44e7`.
**Mode:** READ-ONLY. Only this report was written. No source or evidence file was edited; no Git mutation, test, build, or benchmark was run.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Result

**Verified.** The matching live file is `phase5-results/c3-native-python-byte-parity-final-s24.txt`.

| Property | Live result |
|---|---|
| Lines (`wc -l`) | **73** |
| Bytes (`wc -c` / byte count) | **5,516** |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| Git index entry | `100644 c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| Scoped worktree status | Clean; no modification shown |
| Byte format | 73 LF bytes; newline-terminated; 0 CR bytes |

The first line identifies the C3 native-required Python byte-parity / authority / ECC pytest final freeze (s24); the last line reads `C3-VERDICT=PASS`. This verifies the current artifact identity and boundary text only; it does not rerun or independently certify the historical test execution.

## Scope compliance

Only `plans/work-p5-c3-evidence-facts-ra-s26.md` was created. The evidence file and Git state were left unchanged. No tests or benchmarks were run.

The required memdio memory write failed because the database is locked; no memory entry was confirmed. This does not affect the live-file verification.
