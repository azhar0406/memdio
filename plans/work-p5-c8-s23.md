# P5-C8-EVIDENCE — criterion 8 red-leg evidence report

Date: 2026-12-16 UTC.

## Deliverable

`phase5-results/c8-red-leg-scratch-venv.txt` — begins with exact command, tool version, host OS, UTC timestamp; contains full pytest output and exit code.

## Procedure

- Created scratch repo copy `/tmp/opencode/p5-c8-repo` (`memdio`, `memdio_rs`, `tests`; no `.venv`, no `memdio-rs/target/wheels`), so the native locator's candidate paths had no built extension.
- Created scratch venv `/tmp/opencode/p5-c8-venv` (system python3), installed `pytest numpy reedsolo`; confirmed `import memdio_rs_native` -> `ModuleNotFoundError` (exit 1).
- Ran verbatim criterion-8 command in scratch repo with scratch venv:
  `MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-venv/bin/pytest -q tests/test_native_python_byte_parity.py`
- Result: exit code 1, `3 passed, 8 errors`; errors are `tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found ... parity cannot be verified` at `tests/_parity_native.py:141` via the module-scoped `rust` fixture (`tests/test_native_python_byte_parity.py:131`).
- Counterpart green leg in repo `.venv` (native wheel present): `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` -> `11 passed in 1.63s`, exit 0.
- Paired reference recorded in evidence: `phase5-results/c3-native-python-byte-parity.txt` (expected path; currently MISSING in `phase5-results/INDEX.md`, to be produced by criterion 3).

## Cleanup

Scratch venv and repo copy under `/tmp/opencode` removed after capture; verified `ls -d /tmp/opencode/p5-c8-*` finds nothing.

## Files touched

Only `phase5-results/c8-red-leg-scratch-venv.txt` and `plans/work-p5-c8-s23.md`. No source edits.
