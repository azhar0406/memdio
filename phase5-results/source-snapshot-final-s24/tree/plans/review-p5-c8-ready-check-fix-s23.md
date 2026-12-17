# Review — P5 C8 ready-check fix S23

**Verdict: CHANGES_REQUESTED.** The revision addresses the major pairing and acceptance qualifications, but introduces a false test-selection claim and a destructive, incomplete reproduction recipe.

## Required changes

1. **Correct the G6 test-set comparison.** `plans/work-p5-c8-ready-check-s23.md:111` correctly identifies the selector as a no-op, but then says CI and the red leg select the same two 1 MiB tests. The full C8 red leg runs only `tests/test_native_python_byte_parity.py`; it does not select `tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib`. The CI parity job runs both files and selects both IDs. Say the selector does not exclude the *shared native-file* 1 MiB test; distinguish the different overall file sets and the CI red leg's single-test invocation. No selector-caused exclusion is shown.
2. **Make the optional reproduction safe and accurately described.** `:113–171` calls the block an exact safe recipe and says to capture each exit, but it records none of the exit codes, omits the driver's actual `sys.path` assertion and log/forbidden-pattern checks, and does not reproduce the recorded output. Its `rm -rf` deletes the fixed scratch repository, venv, home and logs from the historical run; all four currently exist and may be needed for review or in concurrent use. Either remove the purported exact recipe and retain the already-correct statement that the transcript is insufficient, or use freshly allocated unique scratch paths, capture/check each command and the expected diagnostic and controls, and accurately describe any remaining differences. Never overwrite historical evidence or a shared fixed scratch path.
3. **Specify a genuinely identifiable stable snapshot.** `:96–99` treats a full dirty-state inventory alone as an alternative to a committed/archived source tree. A list of modified paths does not identify their content, untracked inputs or submodule state. Require a content-addressed manifest plus preserved exact contents, or a committed/archived complete snapshot, with binary hash and build provenance. Preserve the existing unverified-pairing and final-gate qualifications.

## Verified

The historical C8 whole-file run contains the native-file 1 MiB test, and CI names both test files. The cited unsafe `run_criterion8_red` still accepts arbitrary nonzero exits. No tests, benchmarks, source edits or Git-mutating commands were run.
