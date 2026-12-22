# Review: phase5 CI audit correction (session 23)

**Verdict: APPROVED**

The correction in `plans/phase5-ci-workflow-audit.md` (plus its record
`plans/work-p5-ci-audit-correction-s23.md`) accurately applies
`plans/review-phase5-ci-workflow-s23.md`. No blocker. One advisory note below.

## Verified against the review

1. **Item 5 correction is accurate.** Checked at HEAD in
   `tests/test_loader_pipeline_parity.py`: `test_non_opt_in_values_always_fallback`
   is at `:243-255`, iterates `unset`/`0`/`foo`, and asserts
   `using_rust() is False` and `backend == "python-fallback"`; `_run_probe`
   (`:155`) runs `sys.executable -c`, so these are subprocess assertions.
   `test_framed_bytes_match_golden_for_every_case_and_payload` is at `:303` and
   covers the same cases. `test_opt_in_values_use_native_when_available` is at
   `:258-270` and permits fallback, so the residual gap is indeed the native
   opt-in case only. `parity.yml:94-97` (HEAD) runs the loader test in every cell.
   This matches review item 4 and the classification "incorrect as written;
   corrected".
2. **Classifications 1-10 match the review exactly.** 1-3 blocking with
   qualification; 4 non-blocking; 5 corrected; 6 non-blocking but artifact
   conformance gap; 7 blocking for R5; 8-10 non-blocking hardening (8 hardening,
   9 non-blocking for literal criterion 13, 10 non-blocking given evidence
   access).
3. **Section 7 is narrowed correctly.** Recommendation 4 now limits the loader
   action to the native-present opt-in case and states rust=0 is already covered;
   recommendation 5 adds the red-leg reason proof (item 7).
4. **Correction note is accurate.** It references the review and records the
   source-plan conformance gaps: at HEAD parity.yml has no
   `cargo test --test byte_parity` step and no JUnit/diagnostic logs, and
   `tests/_parity_native.py:84-107` searches repo `.venv`, uv site-packages and
   `target/wheels` but not the active interpreter's installed package. The
   second-pass note states no further edits were required, which the file
   confirms.

## Advisory (not a blocker)

- The audit's line citations are anchored to HEAD (`64fae9b`/`8a16bad`). The
  working tree has since changed: `parity.yml`, `tests/_parity_native.py` and
  `tests/test_loader_pipeline_parity.py` are modified (e.g. the loader tests moved
  to `:293`/`:308`/`:414`, and parity.yml now has a Rust byte-parity step and
  pytest-log capture). The claims remain true, but the cited line numbers will
  drift; consider citing function names rather than lines when the audit is next
  refreshed.

Read-only review: no file other than this report was written. No git-mutating
command was run.
