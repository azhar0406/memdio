# Review — P5 C8 evidence existence and size check (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct both byte-size claims.** The live files are `phase5-results/c8-red-leg-scratch-venv.txt` = **35,134 bytes** (not 35,840; 706 bytes lower) and `phase5-results/c8-native-green-run.txt` = **1,212 bytes** (not 1,232; 20 bytes lower). Correct every repeated size in §§3, 6, 7, 8 and the conclusion; the rounded “35K”/“1.2K” labels can remain only if explicitly treated as rounded.
2. **Do not present existence/metadata checks as criterion certification.** The task is accurately an existence-and-size check, but its final `PASS` and “Criterion 8 Evidence Files Status” wording can be read as proof that C8 itself passes. `plans/phase5-exit-criteria.md:12` requires the specified whole-file command in a scratch venv without the wheel, a nonzero result, and retention alongside successful native evidence. The two artifacts do contain the relevant red/green observations, but prior C8 review (`plans/review-p5-c8-ready-check-fix4-s24.md`, especially its retained §5 qualifications) says criterion 8 is not certified and final acceptance remains held. Mark this report’s result as “file existence/metadata check only”; explicitly preserve that acceptance status.

## Verified

- Both named files exist, are tracked, and have mode `0644` (`-rw-r--r--`). Their live mtimes are Dec 17 03:45:28 UTC and 03:35:21 UTC respectively, consistent with the report’s minute-level timestamps.
- The red transcript records the full required test-file command, `red_full_rc=1`, the expected `NativeExtensionRequired` diagnostic, and a paired green full-file run with `green_rc=0`; the green artifact records 81 passing tests and exit 0. No tests or benchmarks were run for this review.
- No source, evidence, or Git state was changed. Only this review file was written.
