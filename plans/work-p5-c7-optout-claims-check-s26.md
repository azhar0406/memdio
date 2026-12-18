# P5-C7-OPT-OUT-CLAIMS-CHECK-S26 Verification Report

**Task:** Verify `plans/work-p5-c7-optout-claims-s26.md` claims against live files.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Artifact Identity Verification
I have verified the identity of the C7 opt-out leg evidence file.

| Property | Claimed Value | Live Value | Verdict |
| :--- | :--- | :--- | :---: |
| **Path** | `phase5-results/c7-optout-leg-s24.txt` | `phase5-results/c7-optout-leg-s24.txt` | ✅ |
| **SHA-256** | `7cf06505... la la` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | ✅ |
| **Size** | 1,256 bytes | 1,256 bytes | ✅ |
| **Lines** | 16 lines | 16 lines | ✅ |
| **Git State** | Tracked, Clean | Tracked, Clean | ✅ |

## 2. Header and Content Verification
I have verified the metadata and results recorded in the evidence file.

| Field | Claim | Live Evidence | Verdict |
| :--- | :--- | :--- | :---: |
| **Command** | `MEMDIO_PARITY_REQUIRE=1...` | `Command: MEMDIO_PARITY_REQUIRE=1...` | ✅ |
| **Versions** | `Python 3.11.2, pytest 9.2.0` | `Versions: Python 3.11.2, pytest 9.2.0` | ✅ |
| **UTC** | `Thu Dec 17 06:51:07 UTC 2026` | `UTC: Thu Dec 17 06:51:07 UTC 2026` | ✅ |
| **HEAD** | `64fae9b` | `HEAD: 64fae9b` | ✅ |
| **Manifest** | `dbaf5a1d...` | `Snapshot Manifest SHA256: dbaf5a1d...` | ✅ |
| **Progress** | 16 dots + `[100%]` | `................ [100%]` | ✅ |
| **Pass Count** | `16 passed in 14.72s` | `16 passed in 14.72s` | ✅ |
| **Exit Code** | `0` | `Exit Code: 0` | ✅ |

## 3. Context and Ancestry Verification
- **Git Ancestry**: Verified that `64fae9b` is an ancestor of the current HEAD (`e1b9066`) and is exactly **30 commits behind**.
- **Test Count**: Verified that `tests/test_codec_parity_matrix.py` contains 12 test functions and `tests/test_codec_determinism.py` contains 4, totaling **16**, which matches the recorded pass count.

## Conclusion
All 15 claims in `plans/work-p5-c7-optout-claims-s26.md` are **accurate and verified** against the live filesystem and git history. No discrepancies were found.
