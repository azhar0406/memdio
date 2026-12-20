# P5-C2-SNAPSHOT-DIFF-AB-S26 Verification Report

**Task:** Compare snapshot copies of `c2-byte-parity-s24.txt` and `c2-byte-parity-final-s24.txt` across trees and record sizes and SHA-256.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Search for Snapshot Copies
A search was performed across all `phase5-results/source-snapshot*` directories for the specified evidence files.

### Identified Snapshot Copies
| File Path | Size (Bytes) | SHA-256 Hash |
| :--- | :---: | :--- |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c2-byte-parity-s24.txt` | 4,249 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` |
| `c2-byte-parity-final-s24.txt` | Not Found | Not Found |

**Finding**: Only the initial `c2-byte-parity-s24.txt` artifact exists within the snapshot trees. The final frozen artifact `c2-byte-parity-final-s24.txt` is present in the `phase5-results/` worktree but was not included in the `final-s24` source snapshot.

## 2. Comparison with Live State
For completeness, the identity of the live final artifact was measured.

| Artifact | Path | Size (Bytes) | SHA-256 Hash |
| :--- | :--- | :---: | :--- |
| **Initial (Snapshot)** | `.../c2-byte-parity-s24.txt` | 4,249 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` |
| **Final (Live)** | `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |

## Conclusion
The `c2-byte-parity-s24.txt` file is present in the snapshot, but the `c2-byte-parity-final-s24.txt` file is missing from the snapshot trees. There is a significant difference in size and hash between the initial and final versions of the evidence.
