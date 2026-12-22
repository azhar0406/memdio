# REVIEW — work-p5-c4-snapshot-copies-s-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Exactly 4 files (2 live + 2 snapshot):** the recorded `find` returns only the live and `source-snapshot-final-s24/tree` copies of the USE_RUST0 and USE_RUST1 matrix files. Exact.
- **Sizes and SHA-256:** A (USE_RUST0) live and snapshot = 2,818 B / `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`; B (USE_RUST1) = 2,817 B / `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`. Exact.
- **`cmp` identical:** both pairs compare equal (exit 0, no output). Exact.
- **Manifest record:** `source-snapshot-final-s24/manifest.json` L2807/L2815 carry exactly these two paths with the same sizes/hashes, origin `untracked`, mode `0o644`. Exact.
- **Not present elsewhere:** 0 `c4-codec-matrix` hits in `source-snapshot-s24/manifest.json` and in `source-snapshot-s24-provenance-amendment-01.json`. Exact.

## Required changes
None. The copy set, both identities, the manifest cross-check and the absence claims reproduce exactly.
