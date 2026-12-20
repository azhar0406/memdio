# Review — P5 C8 green command lines AV (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct criterion 8 identification and the pass interpretation.** `plans/phase5-exit-criteria.md:12` defines C8 as the native-required gate **failing when the native extension is absent**, with a required nonzero exit from a scratch venv without the wheel, retained alongside the successful native run. This report only verifies the successful native leg (`81 passed`, exit 0); that alone does not establish C8 PASS. The report itself notes that the C8 command was not re-executed and the cited red companion file is absent. Do not call this “the green native leg of criterion 8” as if the captured run demonstrates the criterion; state narrowly that it is the successful-run artifact and that the required red leg is separate/unverified here.
2. **Remove unsupported test-scope inference.** The claim that the 81-test total is “consistent with the five-module pytest invocation” is not independently established by this text artifact: it records a pass count, but no collection inventory or proof that the recorded run included the stated modules beyond the command line. Rephrase as a recorded result, not a verified inference about expected test count or criterion coverage.
3. **Fix the red-run comparison.** The report says the earlier `c8-native-red-run…` task recorded a 35,134-byte/634-line distinct file, but no such `phase5-results/c8-native-red-run.txt` exists. The C8 required companion cited by the exit criterion is the scratch-venv red-leg artifact; use its actual name/path and verify it, or remove the comparative claim. The INDEX currently names `c8-red-leg-scratch-venv.txt`, which is also not present in the live tree.

## Verified

- `phase5-results/c8-native-green-run.txt` is 1,212 bytes / 11 LF-terminated lines, SHA-256 `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`, Git blob `441bd6c8e1c0a8465263fd37996988de96f41b47`, tracked and clean.
- The complete L1–L11 table matches the live file exactly. The line-8/9 dot counts (72 + 9), `81 passed in 38.12s`, and `# exit: 0` transcription are correct.
- `plans/phase5-exit-criteria.md:12` confirms the C8 red-leg requirement. `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.
