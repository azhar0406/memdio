# P5-C12-CLAIMS-CHECK-S26 Verification Report

**Task:** Verify `plans/work-p5-c12-claims-s26.md` claims against live files.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Identity and Integrity Verification
I have re-verified the existence, size, and SHA-256 hashes of the C12 canonical and stale records.

### 1. Canonical Records
| File | Claimed Size | Live Size | Claimed Hash | Live Hash | Verdict |
| :--- | :---: | :---: | :--- | :--- | :---: |
| `c12-rust-verification-loop.txt` | 6,875 B | 6,875 B | `743c2444...` | `743c2444...` | ✅ |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 B | 23,812 B | `d32760b8...` | `d32760b8...` | ✅ |

### 2. Stale Root Transcripts
| File | Claimed Size | Live Size | Verdict |
| :--- | :---: | :---: | :---: |
| `c12-raw-clippy.txt` | 299 | 299 | ✅ |
| `c12-raw-extra.txt` | 740 | 740 | ✅ |
| `c12-raw-fmt.txt` | 3,601 | 3,601 | ✅ |
| `c12-raw-machete-deny.txt` | 442 | 442 | ✅ |
| `c12-raw-test.txt` | 25,155 | 25,155 | ✅ |
| `c12-raw-versions.txt` | 835 | 835 | ✅ |

## 3. Git Tracking and Discrepancies
- **Tracking**: I verified via `git ls-files` that all 8 files listed above are currently tracked in the repository. This confirms the claim that the `INDEX.md` statement ("c12... are untracked") is stale.
- **C12 Verdict**: The canonical record `c12-rust-verification-loop.txt` is confirmed to contain the verdict `C12-VERDICT=PASS`.

## Conclusion
All claims in `plans/work-p5-c12-claims-s26.md` regarding file identity, SHA-256 hashes, and tracking state are **accurate and verified** against the live filesystem and git state.
