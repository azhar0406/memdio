# Review — P5 C7 opt-out claims check (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Remove the garbled SHA-256 placeholder.** Line 12 of the check report puts `7cf06505... la la` in the "Claimed Value" column for the SHA-256 row. This is not the claim from the source report — the source (`work-p5-c7-optout-claims-s26.md:18`) states the full 64-hex hash `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`. Replace the placeholder with the actual claimed value so the table is self-consistent and auditable.

2. **Correct or address the source report's wrong command-length claim.** The source report (`work-p5-c7-optout-claims-s26.md:21,34`) asserts the command string is 107 characters. The actual command `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` is 137 characters. The check report endorses all 15 claims as accurate without flagging this discrepancy. Either note the source's incorrect length claim or explicitly scope the verification to exclude it.

## Verified

- The C7 evidence file `phase5-results/c7-optout-leg-s24.txt` is 1,256 B, 16 lines, SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, tracked, clean, mode 0644, mtime 2026-12-17T06:51:55Z. All reproduce.
- Content: L1 command (with `Command: ` label), L2 versions, L4 UTC, L5 HEAD `64fae9b`, L6 manifest `dbaf5a1d…`, L13 16 progress dots + `[100%]`, L14 `16 passed in 14.72s`, L16 `Exit Code: 0` — all verbatim.
- Test counts: 12 functions in `test_codec_parity_matrix.py` + 4 in `test_codec_determinism.py` = 16, matching the pass count.
- Git ancestry: `64fae9b` is 30 commits behind `e1b9066` (HEAD). Verified.
- The 15 numbered claims in the source report are correctly enumerated.

Only this review file was written.
