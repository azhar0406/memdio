# P5-C4-MANIFEST-ENTRIES-V-S26 Verification Report

**Task:** Verify that both C4 evidence entries in the `final-s24` manifest match live SHA-256 and size.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Manifest Entry Extraction
The following entries for C4 evidence were extracted from `phase5-results/source-snapshot-final-s24/manifest.json`:

| File Path | Manifest Size | Manifest SHA-256 |
| :--- | :---: | :--- |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

## 2. Live File Verification
The live files were measured on the filesystem:

| File Path | Live Size | Live SHA-256 | Verdict |
| :--- | :---: | :--- | :---: |
| `...USE_RUST0.txt` | 2,818 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | ✅ Match |
| `...USE_RUST1.txt` | 2,817 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | ✅ Match |

## Conclusion
Both evidence entries for Criterion 4 in the `final-s24` manifest are **accurate and match the live files** in both size and SHA-256 hash.
