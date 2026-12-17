# Phase 5 verify-script scope review — session 21

Date: 2026-12-16  
Branch: `phase5-parity`  
Mode: read-only review; only this report was written.

## Verdict: CHANGES_REQUESTED

Criterion 9 now has the correct, amended file scope. The script does **not** cover all Phase 5 exit criteria, however: local-only criteria 12, 14, and 16 are absent, criterion 13 is only YAML-parsed rather than proven, and criterion 8 does not retain its evidence. The current full-verification wording therefore overstates what a green run proves.

## Required changes / blockers

1. **Criterion 12 is missing.** — `scripts/phase5_verify.sh:73-75`, `scripts/phase5_verify.sh:128-164`; `plans/phase5-exit-criteria.md:16`
   - Step 2 runs `cargo test --locked`, but no step runs `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo machete`, or `cargo deny check`. The step sequence jumps from criterion 11 to criterion 15.
   - Add the complete criterion-12 verification chain (or require and identify a recorded equivalent evidence artifact). A cargo-test-only pass is not criterion-12 proof.

2. **Criterion 13 is not checked by the YAML parse.** — `scripts/phase5_verify.sh:91-93`; `plans/phase5-exit-criteria.md:17`
   - Parsing `.github/workflows/parity.yml` does not establish Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, does not detect a silently dropped target, and does not identify a successful CI run with every matrix job successful.
   - This is CI evidence and need not be faked by a local command. Add structural matrix validation plus a reference to the qualifying recorded CI result, or explicitly report criterion 13 as externally pending rather than counting the parse as its proof.

3. **Criterion 14 is missing.** — `scripts/phase5_verify.sh:128-164`; `plans/phase5-exit-criteria.md:18`
   - There is no check that the `aggregate` CLI subcommand is absent, no validation of the four committed Phase 4 fixtures, and no enforcement of the seven required accuracy/re-aggregation checks.
   - Add this local-only fixture/schema gate, or require a named evidence artifact that records every required check. It cannot be inferred from the parity pytest or Rust test steps.

4. **Criterion 16 is missing.** — `scripts/phase5_verify.sh:137-164`; `plans/phase5-exit-criteria.md:20`
   - No step records or requires the manual code-path review, verifies that every intentional deviation has an approved `decisions.md` entry, or ties those deviations to Phase 5 evidence.
   - Keep the manual review manual, but require/reference its evidence and leave the exit item visibly unresolved when that evidence is absent.

5. **Criterion 8's required evidence retention is not implemented.** — `scripts/phase5_verify.sh:104-116`, `scripts/phase5_verify.sh:163-164`; `plans/phase5-exit-criteria.md:12`
   - The red-leg pytest output is redirected to `/dev/null`, the scratch venv is removed, and the script writes no result artifact for either this failure or the successful native run. The nonzero-exit behavior is checked, but “retain the result alongside the successful native run” is not.
   - Persist both results (or require/reference an external captured log containing both) instead of relying on transient terminal output.

6. **The full-verification claim and final PASS must be scoped to the missing items.** — `scripts/phase5_verify.sh:2-6`, `scripts/phase5_verify.sh:42-46`, `scripts/phase5_verify.sh:163-164`
   - “Full local Phase 5 verification” and “Runs every local parity gate” are inaccurate while local-only criteria 12, 14, and 16 are absent. `RESULT: PASS (all steps green)` also gives no list of unproved exit criteria.
   - After adding the missing gates, the claim can remain. Otherwise narrow the header and print explicit `NOT CHECKED`/external-evidence-required items so a script PASS cannot be mistaken for Phase 5 exit approval.

## Criterion 9: confirmed conforming

- The executed grep at `scripts/phase5_verify.sh:85-89` uses exactly `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, and `memdio-rs/tests/byte_parity.rs`, matching `plans/phase5-exit-criteria.md:13` and the amended supervisor ruling at `decisions.md:161-162`.
- `tests/test_rust_dsp_cross_language.py` appears only in the pytest execution list at `scripts/phase5_verify.sh:13-19`; it is not in the executed criterion-9 grep. The parity glob does not match that filename. Its `abs(denom) > 1e-10` guard therefore cannot trigger this gate, and no allowlist is needed or present.
- The current glob also includes `tests/test_parity_native_locator.py`, as the wording requires. The unused `CRIT9_FILES` array at `scripts/phase5_verify.sh:27-33` is not the executed gate; do not replace the verbatim command with that partial manual expansion.

## Other coverage checked

Criteria 1–7, 10, 11, and 15 have corresponding steps at `scripts/phase5_verify.sh:69-99` and `scripts/phase5_verify.sh:119-161`. Criterion 2 is covered more broadly by the full `cargo test --locked` invocation. Criterion 8's red-leg behavior exists, subject to the evidence-retention blocker above. Step 3 is native-wheel setup, and step 6 is only a supporting YAML syntax check.

No test suite, build, benchmark, remote CI command, or mutating verification command was run. `bash -n scripts/phase5_verify.sh` passed.
