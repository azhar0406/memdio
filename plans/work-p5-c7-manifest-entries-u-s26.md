# P5-C7-MANIFEST-ENTRIES-U-S26 Verification Report

**Task:** Verify `c7-optout-leg-s24.txt` entries in the `final-s24` manifest match live SHA-256 and size.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Manifest Entry Extraction
The entry for `c7-optout-leg-s24.txt` was extracted from `phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | Manifest Value |
| :--- | :--- |
| **Path** | `phase5-results/c7-optout-leg-s24.txt` |
| **Size** | 1,256 bytes |
| **SHA-256** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` |

## 2. Live File Verification
The live file `phase5-results/c7-optout-leg-s24.txt` was measured:

| Property | Live Value | Verdict |
| :--- | :--- | :---: |
| **Size** | 1,256 bytes | ✅ Match |
| **SHA-256** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | ✅ Match |

## Conclusion
The entries for `c7-optout-leg-s24.txt` in the `final-s24` manifest are **accurate and match the live file** in both size and SHA-256 hash.
