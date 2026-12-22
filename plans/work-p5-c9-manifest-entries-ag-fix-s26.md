# P5-C9-MANIFEST-ENTRIES-AG-S26 Verification Report

**Task:** Verify `c9-no-tolerance-grep.txt` entries in the `final-s24` manifest match live SHA-256 and size.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Manifest Entry Extraction
Two entries in `phase5-results/source-snapshot-final-s24/manifest.json` (1,542 entries total) have paths containing `c9-no-tolerance-grep.txt`:

| # | Field | Manifest Value |
| :--- | :--- | :--- |
| 1 | **Path** | `phase5-results/c9-no-tolerance-grep.txt` |
| 1 | **Snapshot path** | `tree/phase5-results/c9-no-tolerance-grep.txt` |
| 1 | **Size** | 720 bytes |
| 1 | **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| 2 | **Path** | `phase5-results/source-snapshot-s24/tree/phase5-results/c9-no-tolerance-grep.txt` |
| 2 | **Snapshot path** | `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c9-no-tolerance-grep.txt` |
| 2 | **Size** | 720 bytes |
| 2 | **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |

## 2. Live File Verification
Both snapshot-tree files corresponding to the two manifest entries, plus the direct live path file, were measured:

| Entry | Live File (relative to repo root) | Size | SHA-256 | Verdict |
| :--- | :--- | :--- | :--- | :---: |
| 1 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c9-no-tolerance-grep.txt` | 720 bytes | `a3e5cb748...09e1d` | Match |
| 2 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c9-no-tolerance-grep.txt` | 720 bytes | `a3e5cb748...09e1d` | Match |
| — | `phase5-results/c9-no-tolerance-grep.txt` (direct live path) | 720 bytes | `a3e5cb748...09e1d` | Match |

## Conclusion
Both `c9-no-tolerance-grep.txt` entries in the `final-s24` manifest (direct-path entry 1 and nested source-snapshot-s24 entry 2) are **accurate and match the live files** — each 720 bytes with SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`. The direct live path `phase5-results/c9-no-tolerance-grep.txt` also matches.
