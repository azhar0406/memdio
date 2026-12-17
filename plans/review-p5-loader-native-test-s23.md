# Review — P5 loader native opt-in test S23

**Verdict: APPROVED**  
**Date:** 2026-12-17  
**Scope:** Review of `tests/test_loader_pipeline_parity.py` and `plans/work-p5-loader-native-test-s23.md` against item 4 of `plans/review-phase5-ci-workflow-s23.md`. Read-only; no source files or git state were changed.

## Findings

- **Existing rust=0 fallback assertions remain intact.** The diff is additions only (`111 insertions`, no deletions). `test_non_opt_in_values_always_fallback` remains and explicitly checks `MEMDIO_USE_RUST=0` (and unset/invalid values) produce `backend == "python-fallback"`, `using_rust is False`, and a non-empty fallback reason. The surrounding opt-in and environment-isolation tests are also unchanged.
- **The new native-present assertion exercises the actual loader.** `test_native_present_opt_in_selects_rust_and_frames_match` probes `memdio_rs_native` importability, then runs the existing loader probe for each opt-in value (`1`, `true`, `yes`, `on`) and every frame payload. When the extension imports, it requires `backend == "rust"`, `using_rust is True`, and `fallback_reason is None`; silent fallback fails. It validates each resulting frame against the pure-Python golden.
- **Interpreter/environment are verified.** Both probes execute through `_run_probe` using `[sys.executable, "-c", ...]` and `_clean_env`; the test checks executable and prefix identity against the parent test process and confirms each loader probe sees exactly the injected `MEMDIO_USE_RUST` value. The native-presence probe and loader probes therefore use the test interpreter and its inherited environment, with only the documented control keys reset/injected.
- **Missing-native behavior is not a false pass.** When the extension is absent, each opt-in case must report honest Python fallback and a non-empty reason; the test then explicitly skips with the import error. When native is present, no fallback path is allowed.
- **Independent focused verification:** `.venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` → **12 passed**.

## Conclusion

The work closes item 4: rust=0 fallback proof is preserved, and a native-present opt-in case now proves the actual loader selects Rust and emits byte-identical framed data in the test interpreter/environment. No required changes remain.
