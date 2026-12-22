# REVIEW — work-p5-c4-manifest-entries-v-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Exactly 2 C4 entries in the final-s24 manifest:** `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and `...USE_RUST1.txt` - no other `c4-*` basenames exist in the manifest.
- **USE_RUST0:** manifest size 2,818 / sha256 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`; live 2,818 B / identical full digest. Exact.
- **USE_RUST1:** manifest size 2,817 / sha256 `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`; live 2,817 B / identical full digest. Exact.

## Required changes
None. Both entries reproduce exactly in size and SHA-256.
