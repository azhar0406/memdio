# Review — P5 C16 ECC tests fix (s27, session 29)

**Verdict: APPROVED**

Both required changes from `plans/review-work-p5-c16-ecc-tests-s27.md:7-11` are resolved. No test or source change is required.

## RC1 — Scope / dirty set: resolved

The corrected accounting at `plans/work-p5-c16-ecc-tests-fix-s27.md:11-48` matches the live tree. `git diff --name-only` returns exactly the seven listed tracked files: `PARITY.md`, `decisions.md`, `memdio-issues.md`, `memdio-rs/README.md`, `memdio_rs/__init__.py`, `plans/phase5-exception-ledger.md`, and `status.md`; the index is empty. `tests/test_ecc_decode_contract.py` remains the separate untracked deliverable with SHA-256 `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd`. The live `PARITY.md` diff is one addition and zero deletions, adding the test listing at working-tree `PARITY.md:154`, exactly as recorded at `plans/work-p5-c16-ecc-tests-fix-s27.md:18-23`.

## RC2 — Baseline citations / nine-file evidence: resolved

The repaired references at `plans/work-p5-c16-ecc-tests-fix-s27.md:50-89` point to real evidence: the eight-file command is at `plans/work-p5-postfix-parity-run-s27.txt:4`, and its `5 failed, 101 passed, 1 skipped` result and five loader-optin failure names are at `:18-26`. The saved unmodified-HEAD loader and fallback hashes also match their corresponding Git blobs, supporting the pre-existing-failure attribution.

The complete 584-line raw log exists at `plans/work-p5-c16-ecc-tests-fix-s27-9file-run.txt`. Both recorded commands contain exactly the eight baseline paths plus `tests/test_ecc_decode_contract.py` (`:4`, `:349`). The clean-basetemp run records `5 failed, 143 passed, 1 skipped in 27.63s` and `EXIT=1` at `:583-584`; its five `FAILED` lines at `:578-582` are byte-identical to the baseline's five lines at `plans/work-p5-postfix-parity-run-s27.txt:20-24`. The attribution `143 = 101 + 42` therefore holds, with no new failure. Run A's four errors are the documented `/home/node/tmp/pytest-of-root` ownership problem, visible in the raw log at `:36`, `:62`, `:88`, and `:114`, and are not attributed to the new tests.
