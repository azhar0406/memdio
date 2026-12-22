# P5-C15-EVIDENCE-FACTS-AR-S26 Verification Report

**Task:** Verify `c15-parity-doc-set-equality.txt` size, SHA-256, line count, and exit markers.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Evidence Identity Verification
The properties of the C15 evidence file were measured live.

| Property | Live Value |
| :--- | :--- |
| **Path** | `phase5-results/c15-parity-doc-set-equality.txt` |
| **Size** | 2,342 bytes |
| **Line Count** | 41 lines |
| **SHA-256** | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |

## Exit Marker Verification
The trailing lines of the file were audited to verify the execution results.

- **Primary Check (Set Equality)**: `SET EQUALITY: PASS` and `Exit code 1: 0`.
- **Secondary Check (Forbidden Wording)**: `Exit code 2: 1` (correctly recording no matches for forbidden terms).
- **Final Verdict**: `Verdict: PASS`

## Conclusion
The identity markers (size, lines, SHA-256) and the result markers of `c15-parity-doc-set-equality.txt` have been recorded and verified as matching a passing result.
