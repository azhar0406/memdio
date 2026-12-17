# P5-NATIVE-LOCATOR-FINISH — report (session 23, 2026-12-17)

## Task
Complete/verify the native-extension locator fix in `tests/_parity_native.py`
per `plans/review-phase5-ci-workflow-s23.md` item 2: discover and validate the
actually installed extension for the active interpreter, without stale or
foreign-ABI artifacts; cover installed-present and genuinely-absent cases in
`tests/test_parity_native_locator.py`. Owners: the two files + this report.

## State found
A partial uncommitted change already implemented the core fix:
- `_compatible_extension_suffixes()` — accepts only the active interpreter's
  `sysconfig` EXT_SUFFIX plus advertised `.abi3.` suffixes; rejects generic
  `.so`.
- `_iter_candidates()` — searches only directories on the active interpreter's
  `sys.path` (package child `memdio_rs_native/memdio_rs_native<EXT_SUFFIX>` or
  top-level `memdio_rs_native<EXT_SUFFIX>`); no repo-.venv/uv/target-wheels
  globs, no legacy `memdio_rs` fallback.
- `find_extension()` — ABI-filtered, de-duplicated, newest mtime wins.
- `load_native()` — basename guard (renamed package) plus new ABI guard that
  refuses stale/foreign-ABI artifacts before binding.

## Verification performed
- Real-env probe: `find_extension()` returns
  `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
  (suffix list `['.cpython-311-x86_64-linux-gnu.so', '.abi3.so']`).
  The review's failure mode (installed wheel yet `find_extension()` -> None)
  is gone.
- Consumer diffs (`test_codec_determinism.py`, `test_native_python_byte_parity.py`)
  are unused-import cleanups only; no locator API divergence.

## Tests added to tests/test_parity_native_locator.py (7 new)
- Installed-present (synthetic, tmp dir injected into `sys.path`):
  package-child layout and top-level layout both discovered.
- Stale/foreign-ABI rejection: `memdio_rs_native.cpython-399-phantom.so`,
  untagged `memdio_rs_native.so`, and legacy `memdio_rs/memdio_rs<EXT_SUFFIX>`
  all ignored (`find_extension()` -> None).
- Genuinely absent: empty sys.path dir -> `find_extension()` None and
  `load_native()` raises `NativeExtensionRequired("... not found ...")`.
- `load_native()` guard tests: foreign ABI path -> "ABI-compatible" refusal;
  pre-rename `.so` -> "stale" refusal.
- Real-environment test: when `memdio_rs_native` is importable for the active
  interpreter, `find_extension()` must return an ABI-compatible path; skips
  only when the wheel is genuinely not installed.

## Results
- `python -m pytest -q tests/test_parity_native_locator.py` — 18 passed.
- `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
  tests/test_loader_pipeline_parity.py` — 39 passed (real wheel present).
- `python -m py_compile` clean on both owned files.
- No git-mutating commands used. Only `tests/_parity_native.py` (verified, no
  further edits needed) and `tests/test_parity_native_locator.py` (extended)
  touched by this task.
