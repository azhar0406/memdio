# P5-C3-L41-73-FW-S26 Verification Report

**Task:** Quote lines 41-73 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Extraction
The lines 41-73 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` are as follows:

```text
#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a
# Versions:
#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])
#   Python executable: /home/node/work/memdio/.venv/bin/python
#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)
#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)
#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   maturin: maturin 1.16.0
#   pytest: pytest 9.2.0
# Commands to run:
#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)
#
================================================================================
RUN 1
command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
cwd: /home/node/work/memdio
env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:13Z
UTC end: 2026-12-17T07:52:14Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
...........                                                              [100%]
11 passed in 1.29s

================================================================================
VERIFY SUMMARY:
  run 1: exit code 0; output_bytes=793
  C3-VERDICT=PASS
```

## Conclusion
Lines 41-73 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` have been recorded verbatim.
