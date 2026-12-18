# P5-C7-EVIDENCE-SHA-CHECK-S26 Verification Report

**Task:** Verify C7 evidence SHA-256 and size claims live.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Target Artifact
The verification targeted the C7 opt-out leg evidence file:
- **Path:** `phase5-results/c7-optout-leg-s24.txt`

## 2. Live Verification Results
I have re-measured the file and compared the results against the la-claims often cited in P5-C7 reports (e.g., `plans/work-p5-c7-evidence-lines-s26.md`).

| Property | Claimed/Cited Value | Live Value | Verdict |
| :--- | :--- | :--- | :---: |
| **SHA-256** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | ✅ Match |
| **File Size** | 1,312 bytes (in some reports) | **1,256 bytes** | ❌ Mismatch |
| **Line Count** | 16 lines | 16 lines | ✅ Match |

## 3. Analysis of Size Discrepancy
While the SHA-256 hash and line count match exactly, there is a discrepancy in the reported file size.
- `plans/work-p5-c7-evidence-lines-s26.md` claims the size is **1,312 bytes**.
- The actual live filesystem size of `phase5-results/c7-optout-leg-s24.txt` is **1,256 bytes**.

The SHA-256 hash `7cf06505...` is the correct hash for the **1,256 byte** version of the file. The reported size of 1,312 bytes in some evidence reports is incorrect.

## Conclusion
The SHA-256 hash and line count for the C7 evidence file are correct. However, the file size claim of 1,312 bytes found in `plans/work-p5-c7-evidence-lines-s26.md` is **incorrect**; the true live size is **1,256 bytes**.
