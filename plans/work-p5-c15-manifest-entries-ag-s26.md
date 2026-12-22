# P5-C15-MANIFEST-ENTRIES-AG-S26 Verification Report

**Task:** Verify `c15-parity-doc-set-equality.txt` entries in the `final-s24` manifest match live SHA-256 and size.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Manifest Entry Extraction
The entries for `c15-parity-doc-set-equality.txt` were extracted from `phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | Manifest Value |
| :--- | :--- |
| **Path** | `phase5-results/c15-parity-doc-set-equality.txt` |
| **Size** | 2,342 bytes |
| **SHA-256** | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |

## 2. Live File Verification
The live file `phase5-results/c15-parity-doc-set-equality.txt` was measured:

| Property | Live Value | Verdict |
| :--- | :--- | :---: |
| **Size** | 2,342 bytes | ✅ Match |
| **SHA-256** | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | ✅ Match |

## Conclusion
The entry for `c15-parity-doc-set-equality.txt` in the `final-s24` manifest is **accurate and matches the live file** in both size and SHA-256 hash.
