# Review — P5 C4 evidence-file lines F (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the INDEX citation and description.** The report at L39 says the two C4 codec-matrix evidence files match `phase5-results/INDEX.md:12`. Live INDEX line 12 is criterion 2 (Rust byte parity) and names C2 artifacts. The C4 pair is in INDEX line 14, criterion 4. Correct the citation and quote/describe the actual C4 row.

## Verified

- Both evidence files exist and match all reported identities: USE_RUST0 is 2,818 bytes / 34 lines, SHA-256 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`, blob `46270b042a10f257a6221623ad6e6a1615c42d98`; USE_RUST1 is 2,817 bytes / 34 lines, SHA-256 `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`, blob `0b56d602425c1a3d287835d11d46760c93f09717`. Both are tracked and clean.
- They are the only top-level files matching `*c4*` under `phase5-results/`; the reported count of two is correct.
- `phase5-results/INDEX.md:14` is the correct C4 row and names these two files.

Only this review file was written. `memdio search` succeeded.
