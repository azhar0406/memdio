# P5-C8 RED L200–250 BA — FIX (s26)

**Task:** Correct `plans/work-p5-c8-red-l200-250-ba-s26.md` per `plans/review-work-p5-c8-red-l200-250-ba-s26.md` (CHANGES_REQUESTED, 2 changes).
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark; the C8 red-leg run was not re-executed. Only this report written.
**Capture:** 2026-12-18T03:33:20Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Bytes | 35,134 |
| Lines | 634 (all LF-terminated) |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git blob | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| Git state | tracked, clean |

L200–L250 is a 51-line interior window (file has 634 lines).

## 2. Corrections applied

| Item | Old claim | Live source (corrected) |
|---|---|---|
| L201, L233, L237 | "72 `_` + spacing" | **40 underscores + 40 spaces = 80 chars**, alternating `_ ` and ending with **one trailing space** |
| L207, L243 | table rendered five spaces | **exactly 4 spaces** (bare whitespace-only line) |
| Conclusion | "0 discrepancies / byte-exact" | removed; the earlier excerpt was not byte-exact |

Measured with Python on raw bytes: L201/233/237 each `len=80, underscores=40, spaces=40`; L207/243 each `len=4, spaces=4`.
(L232 was correct: 45 chars, 1 trailing space; kept.)

## 3. Lines 200–250 in lossless form

### 3a. Fenced block with original whitespace preserved exactly

Trailing whitespace is present in the block below, exactly as in the source (verified programmatically, see §4). Markdown renderers may not show it; use §3b for the whitespace-sensitive lines.

```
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
__________________ ERROR at setup of test_rs_blocks_three_way __________________

    @pytest.fixture(scope="module")
    def rust():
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
```

### 3b. Whitespace-sensitive lines, explicit encoding (`repr` of the raw line)

| Line | repr | Length |
|---:|---|---:|
| L201 | `b'_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ '` | 80 |
| L207 | `b'    '` | 4 |
| L232 | `b'tests/test_native_python_byte_parity.py:131: '` | 45 |
| L233 | `b'_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ '` | 80 |
| L237 | `b'_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ '` | 80 |
| L243 | `b'    '` | 4 |

## 4. Byte-exactness check

Programmatic check: every one of the 51 lines L200–L250 is found verbatim (as a full line, trailing whitespace included) in the §3a block of this report: **True**.
The block therefore reproduces the window exactly, including the 80-char separator lines and the four-space lines.

## 5. Reading of the window (unchanged conclusions)

- L200–L223: tail of the previous test's traceback: `load_native` source (L203–L220), then `E … NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` (L221), pointing at `tests/_parity_native.py:192` (L223).
- L224–L250: next test's banner `ERROR at setup of test_rs_blocks_three_way` (L224) and the start of the identical `rust()`/`require_native()`/`load_native()` dump. The `load_native` bodies L203–L220 and L239–L250 are byte-identical.
- Reason for the red leg: the scratch venv has no `memdio_rs_native` wheel, so every native-parity test hard-fails at setup.

## 6. Conclusion

The earlier report's L200–L250 excerpt was **not** byte-exact (separator length/counts and whitespace-only lines were misrepresented), so its "0 discrepancies / byte-exact" conclusion is withdrawn. The corrected §3 above is byte-exact and has been checked programmatically against the live file. The file itself is unchanged: 35,134 B, 634 LF lines, sha256 `c2c29cfb…97a46`, blob `5e45c44f`, tracked and clean.

*Read-only. No source, plan, decision or evidence file was edited; no Git mutation; no network; no benchmark; the C8 red-leg run was not re-executed.*
