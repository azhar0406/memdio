# Review — P5 C4 L1–L10 BH (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the L1–L10 comparison.** The report says the files differ only on L1 and L2, and that L3–L10 are byte-identical. L8 also differs: it contains `MEMDIO_USE_RUST=0` versus `MEMDIO_USE_RUST=1`. State that the three differences are L1, L2, and L8; the other lines in this window match.
2. **Correct or scope the non-ASCII location statement.** Each whole file has 18 non-ASCII bytes from six em dashes, located on L1 (two), L4, L11, L13, and L25. The current identity-table parenthetical lists only L1/L4. Either list all whole-file locations or explicitly say the listed locations are within the quoted L1–L10 window.

## Verified

- Both C4 files’ identity claims verify: RUST0 is 2,818 bytes / 34 LF-terminated lines, SHA-256 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`, blob `46270b042a10f257a6221623ad6e6a1615c42d98`; RUST1 is 2,817 bytes / 34 lines, SHA-256 `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`, blob `0b56d602425c1a3d287835d11d46760c93f09717`. Both are tracked and clean.
- Both ten-line quoted blocks match their respective live files exactly after removing the stated line-number prefixes. Per-line lengths and the 733-byte subtotal are correct.
- The complete files differ on L1, L2, L8, and L21; the one-byte file-size delta comes from the different L21 timing. `memdio search` failed because the memory database is locked; review continued. No tests or benchmarks were run.

Only this review file was written.
