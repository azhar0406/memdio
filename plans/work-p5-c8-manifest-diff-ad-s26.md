# P5-C8-MANIFEST-DIFF-AD-S26 Verification Report

**Task:** Compare s24 and final-s24 manifest entries for `c8*.txt` files and list differences.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Manifest Entry Comparison
The entries for C8 evidence files were extracted from the `s24` and `final-s24` snapshot manifests.

### Comparison Table (Original Paths)
| File Path | s24 Size | s24 SHA-256 | final-s24 Size | final-s24 SHA-256 | Verdict |
| :--- | :---: | :--- | :---: | :--- | :---: |
| `phase5-results/c8-native-green-run.txt` | 1,212 B | `49e127...` | 1,212 B | `49e127...` | ✅ Identical |
| `phase5-results/c8-red-leg-scratch-venv.txt` | 35,134 B | `c2c29c...` | 35,134 B | `c2c29c...` | ✅ Identical |

### Detailed Hashes
- **`c8-native-green-run.txt`**:
  - s24: `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`
  - final-s24: `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`
- **`c8-red-leg-scratch-venv.txt`**:
  - s24: `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`
  - final-s24: `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`

## 2. Observations
The `final-s24` manifest also contains redundant entries for these files because it includes the `source-snapshot-s24` directory as part of its untracked content:
- `phase5-results/source-snapshot-s24/tree/phase5-results/c8-native-green-run.txt`
- `phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt`
These redundant entries match the s24 values exactly.

## Conclusion
There are **no differences** in the size or SHA-256 of the C8 evidence files between the `s24` and `final-s24` snapshot entries.
