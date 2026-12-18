# P5-C10-LASTLINE-S26: C10 Evidence Last Line Verification (S26-Fix)

**Date:** Thu Dec 17 2026
**Task:** Verify the last line and exit markers of the C10 evidence file.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

---

## 1. Evidence File Identification
The verification targets the following evidence file:
- **Path:** `phase5-results/c10-no-pymc-grep.txt`
- **Live Size:** 447 bytes
- **Live Line Count:** 9 lines
- **Filesystem timestamps:**
    - Birth: 2026-12-16 18:20:02Z
    - Modify: 2026-12-16 18:45:20Z
- **Recorded timestamp (in header):** 2026-12-16T18:45:09Z

## 2. Header Compliance Audit
The evidence file was audited against the 4-field requirement in `plans/phase5-ci-evidence-plan.md`.

| Field | Observation in `c10-no-pymc-grep.txt` | Verdict |
| :--- | :--- | :---: |
| **Command** | Present: `! grep -rn '_PyMC' ... | grep -v 'DSP'` | ✅ |
| **Tool** | Present: `grep (GNU grep) 3.8; GNU bash 5.2.15...` | ✅ |
| **Host** | Present: `Debian GNU/Linux 12 (bookworm)...` | ✅ |
| **UTC** | Present: `2026-12-16T18:45:09Z` | ✅ |

All four required metadata fields are present in the evidence file. The previous claim that header fields were missing is withdrawn.

## 3. Pipeline Exit Analysis
The command executed was:
`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`

### Analysis of the Pipeline
- **The internal pipeline** (without the leading `!`) consists of `grep` followed by `grep -v`.
- **Internal Exit**: The first `grep` finds no matches (exit 1). The `grep -v` (invert-match) then processes an empty input, resulting in no output and an exit code of 1 (since no lines were matched by the inversion).
- **Negated Exit**: The leading `!` in the evidence command negates the entire pipeline's exit code.
- **Observed Evidence Result**: The evidence file records `Exit code: 0`. This is the correct result of the negated pipeline (`! (exit 1) -> exit 0`).

The report concludes that the evidence accurately records the negated result of the pipeline, though the unnegated form would have exited with code 1.

## 4. Last Line Verification
The file was read to verify the content of the final line.

- **Last Line Content:** `    (no output — empty match set)`
- **Verification:** This matches the required output for a successful forbidden-wording check.

## 5. Conclusion
The evidence file `phase5-results/c10-no-pymc-grep.txt` is compliant with the header requirements, accurately records the negated pipeline exit code of `0`, and concludes with the expected "empty match set" output. 

All previous discrepancies in the s26 report are corrected.
