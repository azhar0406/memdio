# REVIEW — work-p5-c13-workflow-audit-s25.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only against `.github/workflows/parity.yml` (217 lines). No source, plan or evidence files were edited; this review file is the only write.

## Verified correct

- **Matrix (§1):** `os: [ubuntu-latest, macos-latest]`, `python-version: ["3.11","3.12","3.13","3.14"]`, `rust: ["0","1"]`. 16 combinations. Correct (parity.yml L34–37).
- **Failure artifacts (§2.1):** `if: failure()`, name `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`, paths `tests/parity_vectors/` + `pytest-logs/`, retention 7 days. Correct (L199–207).
- **Result artifacts (§2.2):** `if: always()`, name `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`, paths `junit.xml` + `pytest-logs/`, retention 7 days. Correct (L209–217).
- **`actions/upload-artifact@v4`:** Confirmed for both steps (L201, L211).

## Required changes

1. **§3 "Positive Control" is mislabeled/misdescribed.** The plan says the positive control "Verifies that the `native-present` control passes when `MEMDIO_USE_RUST=0` is NOT set and `MEMDIO_PARITY_REQUIRE=1` is set." The actual native-present positive control (L184–197) runs with `MEMDIO_PARITY_REQUIRE=1` but explicitly uses `env -u MEMDIO_USE_RUST` (unset), runs in the **main matrix interpreter** (not the isolated red-leg venv), and asserts exit 0 + `1 passed` in `red-leg-positive-control.log`. The phrasing "MEMDIO_USE_RUST=0 is NOT set" is confusing and technically wrong: the variable is *unset* (`-u MEMDIO_USE_RUST`), not set to a non-zero value. Correct to state the control runs with `MEMDIO_USE_RUST` unset and `MEMDIO_PARITY_REQUIRE=1`, in the main interpreter, asserting the test passes.

2. **§3 "Negative Control" is misdescribed.** The plan attributes the "ERROR collecting"/"ModuleNotFoundError" checks to the negative control. In the file, those two `! grep` checks appear in **both** the positive red-leg block (L165–166) and the negative-control block (L181–182). The plan only credits the negative control. Additionally, the negative control's primary assertion is `test "$neg_rc" -eq 0` and `grep -qi "skipped"` (L179–180) — i.e., the flag-unset run **passes with a skip**. The plan omits this skip-check, which is the defining behavior of the negative control. Correct the description to include the skip assertion and note both blocks carry the collection-error guards.

3. **§3 omits the primary red-leg positive assertion.** The plan's "Critical Path Steps" does not mention the actual red-leg positive check (L149–164): the native-dependent test must **fail with exit 1** and the log must contain `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`, and `ERROR at setup of test_zlib_stream_c0_c5` (L161–164). This is the core "red-leg" control (the step is literally named "Native-required gate (red leg)", L120). Its `if:` condition is also relevant — it only runs on `ubuntu-latest && python-version == '3.11' && rust == '0'` (L121). Add this as the primary control and note the conditional execution.

4. **§3 "Critical Path Steps" omits the native-absent locator assertion.** The red-leg step first asserts `find_extension()` returns `None` in the isolated tree (L141–147). This is the first-mile control confirming the environment is genuinely native-free. Include it for completeness.

5. **Conclusion (§4) overstates coverage.** The conclusion says "remains consistent with the required parity matrix" and "All artifacts are correctly named." The matrix and artifacts are indeed correct, but the conclusion does not acknowledge that the red-leg control runs on **only one matrix cell** (ubuntu/3.11/rust=0, L121), not the full matrix. If "consistent with the required parity matrix" implies full-matrix red-leg coverage, that is inaccurate. Qualify the conclusion.

## Minor

- The plan does not cite line numbers or step names from parity.yml. Adding step-name references (e.g., "Native-required gate (red leg)") would make the audit verifiable without re-reading the whole file.
- The plan does not mention `fail-fast: false` (L33), which is relevant to whether all 16 cells run. Not an error, but a relevant matrix-behavior fact for an audit.
