# P5-C8-RED-L120-160-BN-FIX-S26 Verification Report

**Task:** Fix `plans/work-p5-c8-red-l120-160-bn-s26.md` per review.
**Mode:** READ-ONLY. Only write the assigned report file.

## Revised Verbatim Extraction
The lines 120-160 of `phase5-results/c8-red-leg-scratch-venv.txt` are as follows:

```text
        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
>       module = require_native()
                 ^^^^^^^^^^^^^^^^

tests/test_native_python_byte_parity.py:131: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
tests/_parity_native.py:237: in require_native
    return load_native()
           ^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

so = None

    def load_native(so: Optional[str] = None):
        """Load the compiled extension directly, bypassing the shadowing package.
    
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
__________________ ERROR at setup of test_zlib_stream_c6_1mib __________________

    @pytest.fixture(scope="module")
    def rust():
        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
>       module = require_native()
                 ^^^^^^^^^^^^^^^^

tests/test_native_python_byte_parity.py:131: 
```

## File Identity & ASCII Analysis
| Measure | Value |
|---|---|
| Non-ASCII | **none** in window L120–L160; **7 non-ASCII lines** in whole file |
| Window ASCII | Pure ASCII |
| File ASCII | Impure (contains U+2014 and U+00B7) |

## Conclusion
The quoted window L120-L160 is pure ASCII. The overall file is not. Line 152 has been corrected to exactly 18 underscores per side.
