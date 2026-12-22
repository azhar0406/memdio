# WORK — P5-C8-READY-CHECK-FIX2 (session 24)

**Task:** revise the S23 C8 ready-check in response to
`plans/review-p5-c8-ready-check-fix-s23.md` (verdict: CHANGES_REQUESTED), using
`plans/work-p5-c8-ready-check-fix-s23.md` as the prior work record. **Scope:** documentation only;
no source edits, tests, benchmarks, or Git-mutating commands. **Date:** 2026-12-17.

## Result

This revision corrects all three required items. It distinguishes the one-file C8 red leg from the
two-file CI parity job, removes the destructive/incomplete reproduction recipe, and requires an
identifiable, content-preserved snapshot and binary provenance for final paired evidence. Existing
pairing and final-gate qualifications are retained.

## Required revisions

### 1. G6 — distinguish the test sets; the selector is not the cause

The workflow selector `-k "not test_c6_1mib"` is a no-op for the relevant IDs: neither
`tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib` nor
`tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib` contains the contiguous substring
`test_c6_1mib`. The actual comparison is:

- The C8 red-leg invocation runs **only** `tests/test_native_python_byte_parity.py`.
- The CI parity job runs **both** `tests/test_native_python_byte_parity.py` and
  `tests/test_codec_parity_matrix.py`, selecting both 1 MiB IDs.
- The selector does not exclude the shared native-file 1 MiB test. The matrix-file test is outside the
  red-leg invocation because that file is not invoked there; the selector is not the cause of this
  file-set difference.

The prior collect-only observation of 39 tests across four files may remain as context, but does not
establish equal CI and red-leg test sets.

### 2. Reproduction — remove the unsafe/incomplete recipe

Remove the purported exact recipe, including all commands that delete or reuse fixed historical scratch
paths. The prior recipe's `rm -rf` of `/tmp/opencode/p5-c8-rerun-repo`, the venv, home, and log directory
could destroy evidence or interfere with concurrent work. It also failed to capture/check every command's
exit status and omitted required checks, including the actual `sys.path` assertion and log checks.

The transcript alone is **insufficient for bit-for-bit reproduction**; no rerun is known to fail
identically. Do not represent the historical driver/transcript as an exact reproduction specification.
If describing requirements for a future authorized rerun, specify only that it use newly allocated unique
scratch paths (for example a fresh `mktemp` run directory), never delete, overwrite, or reuse
historical/shared paths, and preserve stdout/stderr plus the individual exit code for every setup, probe,
red-leg, and control command. Require the recorded locator checks (`sys.path` exclusion,
`find_spec`/`find_extension` absence, and `load_native()` raising `NativeExtensionRequired`), the exact
missing-extension diagnostic, checks rejecting unrelated collection/import errors, and the actual
flag-unset negative-control and native-present positive-control outputs and exit codes. These describe
future rerun requirements, not omitted historical details.

### 3. Stable paired snapshot — require content identity and preservation

A dirty-state path inventory alone is not a stable snapshot: it does not identify changed contents,
untracked inputs, or relevant submodule state. Require one of these verifiable forms for regenerated
paired evidence:

1. A **content-addressed manifest** covering the complete source/input state—including tracked, modified,
   untracked, and relevant submodule contents—with the exact contents preserved alongside the manifest; or
2. A **committed or archived complete snapshot** whose identity can be independently verified.

For either form, preserve and record the exact native extension binary's hash and its build provenance,
including the maturin build command, locked dependencies, interpreter ABI tag, and relevant build inputs.
Tie both c8 and c3 records to the same snapshot and binary identity. Until this is done, shared-snapshot
pairing and native-binary hash/build identity remain **unverified for final acceptance**. The current c8/c3
artifacts remain historical observations, not proof of final acceptance.

## Qualifications retained

- Review readiness is not acceptance: this document does not certify criterion 8, approve the Phase 5
  gate, or approve `scripts/phase5_verify.sh`.
- The existing `run_criterion8_red` concern remains open: arbitrary nonzero pytest exits can still be
  accepted without asserting the expected `NativeExtensionRequired` diagnostic and rejecting unrelated
  collection/import failures.
- The c8/c3 pairing remains observed/partial; shared-snapshot identity and c8's native binary hash/build
  identity are unverified for final acceptance. A common HEAD, filenames, environment, test count, or
  partial hash corroboration does not establish identical complete source contents or identical binary.
- Historical transcript observations (red nonzero exit with missing-extension diagnostic, flag-unset
  skip control, and native-present green control) remain observations only; this revision does not claim
  they were rerun or independently reproduced.

## Files and verification

| Path | Status |
|---|---|
| `plans/work-p5-c8-ready-check-fix2-s24.md` | This revised work document |
| `plans/review-p5-c8-ready-check-fix-s23.md` | Read only |
| `plans/work-p5-c8-ready-check-fix-s23.md` | Read only; prior work record |
| Existing ready-check, evidence, source, and test files | Not modified |

Documentation-only work. No tests, benchmarks, or Git-mutating commands were run.
