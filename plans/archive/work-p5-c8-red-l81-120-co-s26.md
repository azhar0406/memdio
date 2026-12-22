# P5-C8-RED-L81-120-CO-S26 Verification Report

**Task:** Quote lines 81-120 verbatim of `c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Extraction
The lines 81-120 of `phase5-results/c8-red-leg-scratch-venv.txt` are as follows:

```text
        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale
        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and
        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /
        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to
        ``require_native()``.
        """
        if so is None:
            so = find_extension()
        if so is None:
>           raise NativeExtensionRequired(
                "compiled memdio_rs_native extension not found (run 'maturin build' in "
                "memdio-rs or pip install the wheel); parity cannot be verified"
            )
E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified

tests/_parity_native.py:192: NativeExtensionRequired
=============================== warnings summary ===============================
../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636
  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...
1 warning, 1 error in 0.24s
# exit: 1 (red_single_rc=1; nonzero as required)
# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.

================================================================================
RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py
MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic
================================================================================
EEEE.EEEE..                                                              [100%]
==================================== ERRORS ====================================
___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________

    @pytest.fixture(scope="module")
    def rust():
        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
```

## Conclusion
Lines 81-120 of `phase5-results/c8-red-leg-scratch-venv.txt` have been recorded verbatim.
