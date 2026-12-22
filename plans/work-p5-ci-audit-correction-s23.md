# P5-CI-AUDIT-CORRECTION (session 23)

**Task:** correct `plans/phase5-ci-workflow-audit.md` per `plans/review-phase5-ci-workflow-s23.md`.
**File edited:** `plans/phase5-ci-workflow-audit.md` only.
**No git state commands were run** (no checkout/reset/restore/stash/clean/switch/commit).

## What was changed

1. **Item 5 corrected** (§6 old text was "`rust=0` cells are not proven to exercise the Python fallback").
   Verified in the tree: `tests/test_loader_pipeline_parity.py:243-255`
   (`test_non_opt_in_values_always_fallback`) runs a subprocess probe (`_run_probe` →
   `sys.executable -c _CASE_PROBE`) and asserts `backend == "python-fallback"` and
   `using_rust() is False` for `MEMDIO_USE_RUST` in {unset, `0`, `foo`}; the
   framed-byte test (`:303`) checks `frame_hex` for the same cases. `parity.yml:94-97`
   runs this file in every cell. The claim was therefore wrong; the residual gap is
   only that `test_opt_in_values_use_native_when_available` (`:258-270`) allows
   fallback when native is expected.
2. **Per-item classification added** for items 1-10, taken from the review:
   1-3 blocking (qualified), 4 non-blocking, 5 corrected, 6 non-blocking but
   artifact conformance gap, 7 blocking for R5, 8-10 non-blocking hardening.
3. **§7 recommendation for item 5 narrowed** to the opt-in case; red-leg reason
   proof added (see item 7).
4. **Correction note "Correction note (session 23)" added**, referencing
   `plans/review-phase5-ci-workflow-s23.md` and the source-plan conformance gaps
   (no `cargo test --test byte_parity` in parity jobs; no JUnit/logs; native locator
   does not search the active interpreter's installed package).

## Not changed

Workflow YAML, tests, and all other files. The audit's factual matrix/run evidence
(§1-§4) was not re-checked against the GitHub API in this session; it is unchanged.

## Second pass (same session; no additional edits to the audit)

Re-verification against the live tree confirmed the first-pass corrections are in
place and complete: item 5 now cites the real subprocess assertions
(`test_non_opt_in_values_always_fallback`, `:243-255`, verified in
`tests/test_loader_pipeline_parity.py`), per-item classifications 1-10 all match
review §Classification, and the correction note references the review. A short
"Correction note (session 23, second pass)" was appended to the audit recording this
re-verification. No further edits were required.
