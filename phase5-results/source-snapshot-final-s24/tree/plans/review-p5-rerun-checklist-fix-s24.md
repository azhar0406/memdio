# Review — Phase 5 rerun checklist fix, session 24

**Verdict: CHANGES_REQUESTED.** The corrected checklist is substantially improved and its c14 check works, but several remaining instructions cannot establish their claimed acceptance or violate project rules.

## Required changes

1. **Correct local versus CI acceptance** (`plans/work-p5-rerun-checklist-s23.md:93–112,256`). Exit criteria 4–7 are local-only (`plans/phase5-exit-criteria.md:8–11`), not 16/16/16/8 mandatory local records. Provide local evidence named for the true host and state that the 16 hosted cells are criterion 13 evidence; optional additional local cells must not become an unstated acceptance gate. Do not represent hosted CI logs as equivalent to complete local c4–c7 proofs: the current workflow excludes `test_c6_1mib` in its pytest step. Require the exact local full-file commands for local criteria and distinguish CI's filtered command.

2. **Finish stable-snapshot and native provenance** (`:9–36,69–86`). The hash list omits real inputs including `memdio-rs/build.rs`, `memdio-rs/bench/run_repeats.py` (imported by determinism tests), Cargo config and other build/test scripts; it silently ignores missing paths and `git diff` omits staged changes. Enumerate and hash all relevant exact inputs, include staged and unstaged changes and required missing-file errors, and capture versions/environment and the actual loaded native binary hash/path plus build-input identity. At c13 explicitly require the target SHA's source/workflow/fixtures to match the reviewed local snapshot or label CI as evidence for a different revision; a dirty local snapshot plus `headSha == EXPECTED_SHA` alone cannot establish this.

3. **Make c8 an executable causal recipe** (`:114–125`). Replace descriptive copy/install/probe instructions with exact commands for the fresh tree, complete required files/dependencies, hashes, clean environment, `find_spec` and locator probes, targeted and whole-file tests, captured exit codes and assertions. The listed sanitization does not unset an inherited `MEMDIO_PARITY_REQUIRE`, so the claimed flag-unset control can run with it still set; explicitly unset it for that control and set it only for red runs. Assert the expected specific setup error and exclude collection/import errors; retain paired c3 positive evidence for the matching snapshot and interpreter.

4. **Remove prohibited wrapper bypass** (`:131`). `RUSTC_WRAPPER= ...` directly conflicts with `rust-ai-tooling.md:25,79,85`, which prohibits setting/unsetting the wrapper or disabling kache. Diagnose wrapper failures with permitted tooling and leave the gate blocked if needed; do not offer a bypass.

5. **Harden evidence capture and c13 verification** (`:40–65,145–162`). The sample fails to reliably capture a failing command if invoked with inherited `set -e`; explicitly disable/handle errexit around the command, capture the exit and restore shell state. Add required metadata before the no-clobber publication, and provide actual no-clobber JSON/stdout/stderr capture with correct exits. For c13 supply executable validation of run conclusion, exact 16 target job identities/statuses, attempts and relevant guard/red-leg logs, plus non-overwriting artifact download commands. `gh run download` retrieves uploaded artifacts, not general job logs; fetch job logs separately when required. Missing CLI/auth/artifacts must remain BLOCKED.

## Verified

- The four c14 fixture/workload paths exist and their fields match the six checks with no flat decode-error field. Executing the exact embedded Python body with the selected `.venv` interpreter produced parseable JSON, four PASS fixture records, CLI PASS and exit 0; `--help` does not run a benchmark.
- Native setup now activates `.venv`, uses locked maturin and checks the locator; dependency/rerun map and all-five c12 acceptance are improved. C8's named target exists and uses `require_native()` in its fixture.
- `gh` is unavailable in this environment, so its commands were assessed against the documented workflow/procedure rather than authenticated execution. No source changes, Git mutations, test runs, native builds or local benchmarks were performed.
