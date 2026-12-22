# P5 parity test collection check — session 24

**Date:** 2026-12-17 · **Mode:** read-only. No source edits or test bodies were run.

## PARITY.md filename check

The four byte-parity pytest modules named in `PARITY.md` §4 all exist under `tests/`:

| File | Exists |
|---|---|
| `tests/test_native_python_byte_parity.py` | yes |
| `tests/test_codec_determinism.py` | yes |
| `tests/test_codec_parity_matrix.py` | yes |
| `tests/test_loader_pipeline_parity.py` | yes |

The same §4 list also names `tests/test_parity_native_locator.py`; it exists as well, but was not part of
the requested four-file collection command.

## Collection command and result

Command:

```text
.venv/bin/python -m pytest --collect-only -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py tests/test_native_python_byte_parity.py tests/test_loader_pipeline_parity.py
```

Exit code: **0**. Pytest collected **39 tests** in **0.06s**. No tests were executed. Pytest emitted a
`PytestDeprecationWarning` that `asyncio_default_fixture_loop_scope` is unset; collection completed
successfully despite the warning.

Output:

```text
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid the warning. Valid fixture loop scopes are: "function", "class", "module", "package", "session".
  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
tests/test_codec_parity_matrix.py::test_p_c01_c0_empty
tests/test_codec_parity_matrix.py::test_p_c02_c1_single_byte
tests/test_codec_parity_matrix.py::test_p_c03_c2_block_aligned
tests/test_codec_parity_matrix.py::test_p_c04_c3_random
tests/test_codec_parity_matrix.py::test_p_c05_c4_clean
tests/test_codec_parity_matrix.py::test_p_c06_c4_corruption
tests/test_codec_parity_matrix.py::test_p_c06_c4_malformed_rejected
tests/test_codec_parity_matrix.py::test_p_c07_c5_unicode
tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib
tests/test_codec_parity_matrix.py::test_mc3m_framing_byte_identical
tests/test_codec_parity_matrix.py::test_mem3_signal_normalization_pinned
tests/test_codec_parity_matrix.py::test_no_numeric_tolerance_predicates
tests/test_codec_determinism.py::test_ecc_reedsolo_equals_handrolled
tests/test_codec_determinism.py::test_codec_fresh_processes_have_identical_sha256
tests/test_codec_determinism.py::test_bench_ordering_matches_h1_goldens
tests/test_codec_determinism.py::test_native_ecc_matches_both_python_implementations
tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib
tests/test_native_python_byte_parity.py::test_crc32_c0_c6
tests/test_native_python_byte_parity.py::test_rs_blocks_three_way
tests/test_native_python_byte_parity.py::test_ecc_reedsolo_equals_handrolled
tests/test_native_python_byte_parity.py::test_header_surface_c0_c6
tests/test_native_python_byte_parity.py::test_mem3_frame_three_way_text
tests/test_native_python_byte_parity.py::test_mc3m_framing_and_slots
tests/test_native_python_byte_parity.py::test_normalized_signal_three_way
tests/test_native_python_byte_parity.py::test_r1_authority_register_rows_are_live
tests/test_native_python_byte_parity.py::test_r1_pymc_is_never_a_format_authority
tests/test_loader_pipeline_parity.py::test_backend_identity_is_contractual
tests/test_loader_pipeline_parity.py::test_using_rust_consistent_with_backend
tests/test_loader_pipeline_parity.py::test_fallback_reason_matches_mode
tests/test_loader_pipeline_parity.py::test_non_opt_in_values_always_fallback
tests/test_loader_pipeline_parity.py::test_opt_in_values_use_native_when_available
tests/test_loader_pipeline_parity.py::test_native_present_opt_in_selects_rust_and_frames_match
tests/test_loader_pipeline_parity.py::test_opt_in_aliases_share_backend_outcome
tests/test_loader_pipeline_parity.py::test_non_opt_in_aliases_share_backend_outcome
tests/test_loader_pipeline_parity.py::test_framed_bytes_match_golden_for_every_case_and_payload
tests/test_loader_pipeline_parity.py::test_frame_is_a_real_mem3_header
tests/test_loader_pipeline_parity.py::test_parent_environment_is_not_polluted
tests/test_loader_pipeline_parity.py::test_subprocess_does_not_inherit_parent_opt_in
39 tests collected in 0.06s
```
