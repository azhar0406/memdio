# P5-C12-CLAIMS-S26 Verification Report

**Task:** Verify C12 claims in `plans/work-p5-c12-evidence-paths-s26.md` live.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Canonical Record Verification
The report claims that the canonical record is `phase5-results/c12-rust-verification-loop.txt`.

| Claim | Live Value | Verdict |
| :--- | :--- | :---: |
| **Path** | `phase5-results/c12-rust-verification-loop.txt` | ✅ Present |
| **Size** | 6,875 bytes | ✅ Exact Match |
| **Lines** | 107 lines | ✅ Match |
| **SHA-256** | `743c2444...6fe79` | ✅ Exact Match |
| **Verdict** | `C12-VERDICT=PASS` | ✅ Verified in file |

## 2. Previous Canonical Verification
The report cites a previous canonical record: `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt`.

| Claim | Live Value | Verdict |
| :--- | :--- | :---: |
| **Path** | `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | ✅ Present |
| **Size** | 23,812 bytes | ✅ Exact Match |
| **SHA-256** | `d32760b8...` | ✅ Exact Match |

## 3. Stale Root Transcript Verification
The report verifies six "old raw" files against the sizes stated in `phase5-results/INDEX.md`.

| File Path | Claimed Size | Live Size | Verdict |
| :--- | :---: | :---: | :---: |
| `phase5-results/c12-raw-clippy.txt` | 299 | 299 | ✅ Match |
| `phase5-results/c12-raw-extra.txt` | 740 | 740 | ✅ Match |
| `phase5-results/c12-raw-fmt.txt` | 3,601 | 3,601 | ✅ Match |
| `phase5-results/c12-raw-machete-deny.txt` | 442 | 442 | ✅ Match |
| `phase5-results/c12-raw-test.txt` | 25,155 | 25,155 | ✅ Match |
| `phase5-results/c12-raw-versions.txt` | 835 | 835 | ✅ Match |

All six stale transcripts exist and match the byte sizes claimed in the report.

## 4. Discrepancy Verifications
The report identifies several discrepancies in `phase5-results/INDEX.md`.

- **Status Stale**: Confirmed. `INDEX.md` claims C12 is BLOCKED (due to missing tools), but the canonical records (`c12-rust-verification-loop.txt`) verify all tools are installed and the verdict is PASS.
- **Tracking Claim Stale**: Confirmed. `INDEX.md` claims C12 is untracked. Live `git ls-files` shows the canonical records and stale transcripts are all tracked.
- **Size Coverage**: Confirmed. `INDEX.md` lists sizes for the 6 stale transcripts but omits the size for the canonical record.

## Conclusion
All claims in `plans/work-p5-c12-evidence-paths-s26.md` are **accurate and verified** against the live filesystem and git state. The canonical C12 record is present and PASS, contrary to the stale information in `INDEX.md`.
