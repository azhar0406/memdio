# Review — P5 C4 header line numbers (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct both file sizes and the combined total.** The report states 2,835 B for each evidence file (lines 31, 69, 163), totaling 5,670 B (line 163). Live sizes are 2,818 B for `USE_RUST=0` and 2,817 B for `USE_RUST=1`, totaling 5,635 B. Use exact byte counts from `stat`/`wc -c`; the previously recorded 2,835 B appears to be an incorrect value, not a rounding convention.
2. **Resolve the field-count contradiction.** The report's overview says 18 fields (lines 17–18), while each inventory, comparison, and summary enumerates 19 (lines 38–58, 76–96, 104–124, 142, 245–246). Reconcile all totals; the enumerated inventories contain 19 fields per file.
3. **Remove or qualify the conclusion that C4 is “fully satisfied” (lines 232–234).** The live exit table reports C4 as locally PASS but G8 remains open: no current-HEAD re-execution, and the criterion review binds only the RUST0 file. The report's own cited current status says fresh evidence and a binding review for RUST1 are still needed. This header-line inventory cannot claim full C4 closure.

## Verified

- Both files exist, are 34 lines, tracked, and clean. Their line-numbered content matches the reported field locations and output/result lines (including line 23 exit code, line 25 summary, and lines 27–33 required-test/skip-policy section).
- The 12 passed / 0 failed / 0 skipped evidence output and line 8 commands match the files. Both carry the same field order and line numbers, with only the expected path and `USE_RUST` value differing.
- Criterion 4 text at `plans/phase5-exit-criteria.md:8` is correctly quoted. No source, evidence, or Git state was changed; no test, build, benchmark, or network call was run. Only this review file was written.
