# P5-C8-GREEN-HEADER-EXACT-AU-S26 Verification Report

**Task:** Quote all 11 lines verbatim of `c8-native-green-run.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Header Lines
The first 11 lines of `phase5-results/c8-native-green-run.txt` are as follows:

```text
#UTC 2026-12-17T03:34:42Z
# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py
# --- successful native run (memdio_rs wheel installed) ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
........................................................................ [ 88%]
.........                                                                [100%]
81 passed in 38.12s
# exit: 0
```

## Conclusion
The first 11 lines of `phase5-results/c8-native-green-run.txt` have been recorded verbatim.
