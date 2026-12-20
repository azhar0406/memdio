# P5-C3 NATIVE PARITY S25 (read-only)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ HEAD `e1b9066`
**Mode:** READ-ONLY. No source edits, no git mutation, no untrusted file write, no network.
**Task:** run the native-python byte-parity parity test read-only with `MEMDIO_PARITY_REQUIRE=1` and record the output and exit code.

---

## 0. Executed command

```
.venv/bin/pytest tests/test_native_python_byte_parity.py -v
MEMDIO_PARITY_REQUIRE=1
```

**Exit code:** `0` (green).  Wall time: `1.68s`.

---

## 1. Environment

| Fact | Value |
|---|---|
| Python | `3.11.2` (system `/usr/bin/python3`) — venv `.venv` used for `pytest` |
| pytest | `9.2.0` |
| Active interpreter (from `require_native()`) | `/home/node/work/memdio/.venv/bin/python` |
| Native artifact | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` — **found** (no skip; `MEMDIO_PARITY_REQUIRE=1` does not skip on absence) |
| pytest-asyncio deprecation | `PytestDeprecationWarning: asyncio_default_fixture_loop_scope unset` — informational, does not affect exit code |

---

## 2. Result summary

```
============================= test session starts ==============================
collected 11 items

tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5                   PASSED
tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib                 PASSED
tests/test_native_python_byte_parity.py::test_crc32_c0_c6                         PASSED
tests/test_native_python_byte_parity.py::test_rs_blocks_three_way                 PASSED
tests/test_native_python_byte_parity.py::test_ecc_reedsolo_equals_handrolled      PASSED
tests/test_native_python_byte_parity.py::test_header_surface_c0_c6                PASSED
tests/test_native_python_byte_parity.py::test_mem3_frame_three_way_text           PASSED
tests/test_native_python_byte_parity.py::test_mc3m_framing_and_slots              PASSED
tests/test_native_python_byte_parity.py::test_normalized_signal_three_way         PASSED
tests/test_native_python_byte_parity.py::test_r1_authority_register_rows_are_live PASSED
tests/test_native_python_byte_parity.py::test_r1_pymc_is_never_a_format_authority  PASSED

============================== 11 passed in 1.68s ==============================
```

**11 / 11 PASSED.** Exit code 0. No failures, no errors.

---

## 3. Extension status

`MEMDIO_PARITY_REQUIRE=1` was set. The pytest run did **not** skip any test (the extension
`memdio_rs_native` is present). All 11 tests of `test_native_python_byte_parity.py` passed,
including the three authority-register row tests (`r1_authority_register_rows_are_live`,
`r1_pymc_is_never_a_format_authority`) and the cross-language equality tests
(`rs_blocks_three_way`, `normalized_signal_three_way`, `mem3_frame_three_way_text`).

---

## 4. Context — s24 prior on this test

The s24 native parity evidence at `plans/work-p5-c1-snapshot-evidence-s24.md` records a green
native-python byte-parity run; this s25 run is a re-verification at the current HEAD. No delta is
expected. This is a **pass** consistent with the s24 result.

---

## 5. Method

`pytest` was invoked from `/home/node/work/memdio` as:

```bash
MEMDIO_PARITY_REQUIRE=1 .venv/bin/pytest tests/test_native_python_byte_parity.py -v
```

The venv is at `.venv` (project-local). No external or third-party host is touched.
`tests/_parity_native.py` is the shared gate; it does not modify any source file, and pytest
does not write to the source tree in `-v` mode (only `.pytest_cache` inside `.venv`-related
paths).

---

## 6. Verdict

- **Native extension present** (no skip): YES
- **MEMDIO_PARITY_REQUIRE=1 enforced**: YES (no skip, no fall-through to "clearly via pytest.skip")
- **11 / 11 passed**: YES
- **Exit code 0**: YES
- **Green gate**: **PASS**

---

## 7. Raw output (verbatim)

```
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope to "function". Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
============================= test session starts ==============================
platform linux -- Python 3.11.2, pytest-9.2.0, pluggy-1.7.0 -- /home/node/work/memdio/.venv/bin/python
cachedir: .pytest_cache
rootdir: /home/node/work/memdio
configfile: pyproject.toml
plugins: anyio-4.16.0, asyncio-1.5.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 11 items

tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 PASSED   [  9%]
tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib PASSED [ 18%]
tests/test_native_python_byte_parity.py::test_crc32_c0_c6 PASSED         [ 27%]
tests/test_native_python_byte_parity.py::test_rs_blocks_three_way PASSED [ 36%]
tests/test_native_python_byte_parity.py::test_ecc_reedsolo_equals_handrolled PASSED [ 45%]
tests/test_native_python_byte_parity.py::test_header_surface_c0_c6 PASSED [ 54%]
tests/test_native_python_byte_parity.py::test_mem3_frame_three_way_text PASSED [ 63%]
tests/test_native_python_byte_parity.py::test_mc3m_framing_and_slots PASSED [ 72%]
tests/test_native_python_byte_parity.py::test_normalized_signal_three_way PASSED [ 81%]
tests/test_native_python_byte_parity.py::test_r1_authority_register_rows_are_live PASSED [ 90%]
tests/test_native_python_byte_parity.py::test_r1_pymc_is_never_a_format_authority PASSED [100%]

============================== 11 passed in 1.68s ==============================
```

---

*Read-only: no checker edit, no test edit, no source edit, no git mutation, no untrusted file
write, no network. Single file: `plans/work-p5-c3-native-parity-s25.md`.*