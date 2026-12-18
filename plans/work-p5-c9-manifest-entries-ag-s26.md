# P5-C9-MANIFEST-ENTRIES-AG-S26 Verification Report

**Task:** Verify `c9-no-tolerance-grep.txt` entries in the `final-s24` manifest match live SHA-256 and size.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Manifest Entry Extraction
The entries for `c9-no-tolerance-grep.txt` were extracted from `phase5-results/source-snapshot-final-s24/manifest.json`:

| Field | Manifest Value |
| :--- | :--- |
| **Path** | `phase5-results/c9-no-tolerance-grep.txt` |
| **Size** | 720 bytes |
| **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |

## 2. Live File Verification
The live file `phase5-results/c9-no-tolerance-grep.txt` was measured:

| Property | Live Value | Verdict |
| :--- | :--- | :---: |
| **Size** | 720 bytes | ✅ Match |
| **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | ✅ Match |

## Conclusion
The entry for `c9-no-tolerance-grep.txt` in the `final-s24` manifest is **accurate and matches the live file** in both size and SHA-256 hash.
