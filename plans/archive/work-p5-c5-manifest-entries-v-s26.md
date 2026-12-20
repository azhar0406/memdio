# P5-C5-MANIFEST-ENTRIES-V-S26 Verification Report

**Task:** Verify `c5-codec-determinism-s24.txt` entries in the `final-s24` manifest match live SHA-256 and size.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Manifest Entry Extraction
The entry for `c5-codec-determinism-s24.txt` was extracted from `phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | Manifest Value |
| :--- | :--- |
| **Path** | `phase5-results/c5-codec-determinism-s24.txt` |
| **Size** | 858 bytes |
| **SHA-256** | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |

## 2. Live File Verification
The live file `phase5-results/c5-codec-determinism-s24.txt` was measured:

| Property | Live Value | Verdict |
| :--- | :--- | :---: |
| **Size** | 858 bytes | ✅ Match |
| **SHA-256** | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | ✅ Match |

## Conclusion
The entry for `c5-codec-determinism-s24.txt` in the `final-s24` manifest is **accurate and matches the live file** in both size and SHA-256 hash.
