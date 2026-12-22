# Review — P5 C8 red-leg rerun S23

**Verdict: APPROVED**  
**Review date:** 2026-12-17  
**Scope:** Read-only review of `phase5-results/c8-red-leg-scratch-venv.txt`, `phase5-results/c8-native-green-run.txt`, and `plans/work-p5-c8-rerun-s23.md` against criterion 8 (`plans/phase5-exit-criteria.md`) and review item 7 (`plans/review-phase5-ci-workflow-s23.md`). No source files or git state were modified.

## Criterion 8 requirement

> **8. Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run.

Review item 7 adds blocking requirements: install needed Python deps (pytest, numpy, reedsolo), isolate all locator search paths from repo `.venv`/uv/wheel dirs, prove absence with the actual locator, assert `NativeExtensionRequired`/missing-native diagnostic for an identified native-dependent test without collection/import errors, require nonzero exit, show flag-unset skip negative control, and a paired native-present success.

## Independent verification

### Dependencies and isolation
- Scratch venv created with system `python3 -m venv --clear`; installed `pytest 9.2.0`, `numpy 2.4.6`, `reedsolo 1.7.0`. Setup exit 0.
- Scratch repo copy contains only `memdio`, `memdio_rs`, `tests`, `pyproject.toml` — no `.venv`, no `memdio-rs/target`, no `*.so`, no `memdio_rs_native` package.
- Isolation env unsets `PYTHONPATH`, `VIRTUAL_ENV`, `CONDA_PREFIX`, `PYTHONHOME`, `MEMDIO_PARITY_REQUIRE`; sets `HOME=/tmp/opencode/p5-c8-rerun-home`, `PYTHONNOUSERSITE=1`.
- Locator probe confirms: `sys.path` has no repo `.venv`/`target-wheels` entries; `importlib.util.find_spec('memdio_rs_native')` → `None`; `tests._parity_native.find_extension()` → `None`; `load_native()` raised `NativeExtensionRequired`. Probe exit 0.

### Red leg — identified native-dependent test
- Command: `MEMDIO_PARITY_REQUIRE=1 pytest tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5`
- Exit code: **1** (nonzero ✓)
- Diagnostic: `ERROR at setup of test_zlib_stream_c0_c5`; `tests._parity_native.NativeExtensionRequired`; "compiled memdio_rs_native extension not found"
- No collection/import errors: `ERROR collecting`, `ModuleNotFoundError`, `ImportError while importing` all **ABSENT** ✓

### Red leg — whole file
- Command: `MEMDIO_PARITY_REQUIRE=1 pytest tests/test_native_python_byte_parity.py`
- Exit code: **1** (nonzero ✓)
- Result: `3 passed, 1 warning, 8 errors` — 3 non-native tests passed; 8 native-dependent tests errored at setup with `NativeExtensionRequired`
- No collection/import errors ✓

### Negative control — flag unset
- Command: `pytest tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` (flag unset)
- Exit code: **0** ✓
- Result: `1 skipped` — missing extension skips only when flag is unset ✓

### Paired native-present green control
- Command: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest tests/test_native_python_byte_parity.py`
- Exit code: **0** ✓
- Result: `11 passed`; repo locator finds `.venv/.../memdio_rs_native.cpython-311-x86_64-linux-gnu.so` ✓
- Separate artifact `c8-native-green-run.txt` (2026-12-17T03:34:42Z): `81 passed` across 5 parity test files, exit 0 — broader native-present confirmation ✓

### Pairing with C3
- `phase5-results/c3-native-python-byte-parity.txt` exists, contains `11 passed`, exit 0 ✓
- C3 predates the current uncommitted locator edit (captured 2026-12-16T18:48Z); the rerun's green control (2026-12-17T03:44:22Z) re-confirms the same 11-test pass against current source with the installed wheel ✓
- Source hashes in the evidence file independently verified: all 4 match the live tree (`tests/_parity_native.py`, `tests/test_native_python_byte_parity.py`, `memdio/core/ecc.py`, `pyproject.toml`) ✓

### Secret handling
- Pattern scan for GitHub tokens, AWS keys, bearer tokens, private keys, and password assignments across all 3 files: **0 matches** for every pattern ✓

## Notes (non-blocking)

- The work report correctly flags that `scripts/phase5_verify.sh`'s `run_criterion8_red` remains unsuitable (installs only pytest+numpy, no reedsolo, no isolation, no negative control) and was not modified within this task's scope. The evidence was produced with a documented controlled setup instead. This is a known follow-up item for the script owner, not a deficiency in the evidence itself.
- All scratch paths are under `/tmp/opencode/`; no repository paths were mutated.

## Conclusion

Criterion 8 and review item 7 are fully satisfied by the evidence. The red leg fails correctly with `NativeExtensionRequired`, no collection/import errors, and nonzero exit; the negative control skips cleanly; the paired native-present green control passes. Isolation, dependencies, locator probe, and C3 pairing are all verified. No secrets are exposed. No required changes remain.
