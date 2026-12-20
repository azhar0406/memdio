# Review — P5 C3 native facts (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Do not present the s25 pass as independently verified.** The fact-check's bottom line says the run claims are “sound” and its table marks the `11 passed in 1.68s / exit 0` outcome “VERIFIED as reported,” but the only exact-run source is the self-authored s25 report's embedded transcript. The cited s24 artifact is a distinct run (frozen HEAD `64fae9b`, 1.29s) and cannot corroborate the s25 run time or execution. The fact-check later admits it did not rerun the test and that the outcome rests on the s25 report plus s24 evidence. Reconcile this: label the exact s25 execution/exit/time as **reported, not independently verifiable from a separate raw capture**; distinguish that from the independently verified static 11-test inventory, gate semantics, live extension presence, and the separate s24 PASS. Keep the existing capture/raw-output gap explicit.

## Verified

- The test module has exactly 11 top-level `test_` functions, matching all names and cited line numbers. `tests/_parity_native.py` documents and implements the required-native failure (no skip) when `MEMDIO_PARITY_REQUIRE` is truthy.
- The current venv contains both the 147-byte `memdio_rs_native/__init__.py` shim and the compiled extension (`9,188,200 B`, SHA-256 `d70bd1e9…`); the recorded run output is not independently attributable to that live state solely from these current files.
- The cited C1 snapshot-evidence report is only 837 B / 17 lines and contains no native-parity mention. The correct s24 evidence is `phase5-results/c3-native-python-byte-parity-final-s24.txt` (5,516 B; 11 passed in 1.29s; `C3-VERDICT=PASS`). The mis-citation finding is correct.
- The target s25 report's transcript says `cachedir: .pytest_cache` and `rootdir: /home/node/work/memdio`; `.pytest_cache` exists at repository root and is ignored by `.gitignore:59`, not inside `.venv` paths. The cache-path correction is correct.
- No separate review naming `work-p5-c3-native-parity-s25.md` was found. The target's own header gives only the date/branch/HEAD and no exact UTC run window or durable raw-output file; the timestamped-capture gap is accurately identified.

The memdio search failed because its database was locked; review proceeded using live repository files. Only this review file was written.
