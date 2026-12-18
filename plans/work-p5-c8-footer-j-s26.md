# P5-C8-FOOTER-J-S26 Verification Report

**Task:** Verify footer lines of both C8 evidence files live.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Evidence Audit
The audit examined the trailing lines of the two recorded C8 evidence files in `phase5-results/`.

### 1. `c8-native-green-run.txt`
This file records a successful native parity run.
- **Final Result**: `81 passed in 38.12s`
- **Exit Marker**: `# exit: 0`
- **Verification**: The file concludes with a successful pass count and an explicit exit 0 marker.

### 2. `c8-red-leg-scratch-venv.txt`
This file records the "red leg" verification where the native extension is intentionally absent.
- **Summary Results**:
    - `11 passed in 3.59s` (green result subset)
    - `red_full_rc=1` and `red_single_rc=1` (expected failures)
    - `neg_rc=0` and `green_rc=0` (expected passes)
- **Greps**: Confirms `NativeExtensionRequired` errors in the red logs.
- **Forbidden Wording**: Confirms `forbidden_ABSENT` for all four logs.
- **Verification**: The file concludes with the results of the forbidden-wording check, confirming no prohibited terms were found.

## Conclusion
Both C8 evidence files are present. `c8-native-green-run.txt` correctly records a passing run (exit 0, 81 tests), and `c8-red-leg-scratch-venv.txt` correctly records the red-leg failure markers and the absence of forbidden wording.
