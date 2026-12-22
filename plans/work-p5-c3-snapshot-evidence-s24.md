# Work report: Phase 5 C3 snapshot evidence — session 24

**Date:** 2026-12-17 UTC · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY (evidence capture only; no source edits, no git mutations)

## Task
Re-run criterion 3 from `/home/node/work/memdio` with `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`, fail on any skip, and record a header + full output + exit code in `phase5-results/c3-native-python-byte-parity-s24.txt`.

## Result: PASS
- **Exit code:** 0
- **Counts:** `11 passed`, 0 failed, **0 skipped**, 0 errors (`11 passed in 1.45s`).
- **No-skip requirement:** satisfied. `MEMDIO_PARITY_REQUIRE=1` forces native-extension parity, so a missing native extension would have skipped/failed; none did.

## Header facts recorded
| Field | Value |
|---|---|
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| Working dir | `/home/node/work/memdio` |
| Host | Linux `a7yr9xquq7` 7.0.0-38-generic x86_64 (Debian 12 userland; uname names the Ubuntu kernel build) |
| UTC | 2026-12-17T06:51Z |
| HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |
| Python / pytest | 3.11.2 / 9.2.0 |
| Native ext | `memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, `extension_version()=0.1.0`, distribution `memdio` 0.2.0 |
| Native sha256 | `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3` (8,983,984 B, built 2026-12-17T03:38:16Z) |
| Snapshot manifest sha256 | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| Snapshot identity digest | `07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55` (`p5-stable-s24-20261217T043400Z-07a76158`) |

## Notes / caveats
- The native `.so` sha256 matches the snapshot's preserved `native/` copy (`9db3e059…`), so the extension under test is the one captured in the stable snapshot.
- The only non-test output is a `PytestDeprecationWarning` from `pytest_asyncio` about an unset `asyncio_default_fixture_loop_scope`; it is a warning, not a failure, and is reproduced verbatim in the evidence file.
- No source file was edited and no git state was changed; the evidence file is a new untracked output.
