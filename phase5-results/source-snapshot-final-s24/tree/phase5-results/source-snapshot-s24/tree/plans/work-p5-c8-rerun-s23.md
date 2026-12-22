# P5-C8-RERUN — criterion 8 red-leg evidence report

Date: 2026-12-17 UTC. Branch `phase5-parity`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (pre-existing uncommitted source changes present).

## Deliverables (only files updated)

- `phase5-results/c8-red-leg-scratch-venv.txt` — regenerated full evidence: environment, current source hashes, isolation probe, red legs, negative control, paired green control, assertion checks and driver transcript.
- `plans/work-p5-c8-rerun-s23.md` — this report.

No source, script, test, or other plan file was edited. No git-mutating command was run.

## Review basis

Read `plans/review-phase5-ci-workflow-s23.md` required change 3 and classification item 7 (blocking for R5 / Phase 5 gate), plus the current `scripts/phase5_verify.sh` diff and `plans/work-p5-c8-s23.md`. Required: install needed Python deps (pytest, numpy, reedsolo), isolate all locator search paths from repo `.venv`/uv/wheel dirs, prove absence with the actual locator, assert `NativeExtensionRequired` / missing-native diagnostic for an identified native-dependent test without collection/import errors, require nonzero exit, show flag-unset skip negative control, and a paired native-present success.

## Controlled setup

- Scratch repo copy: `/tmp/opencode/p5-c8-rerun-repo` — copied `memdio`, `memdio_rs`, `tests`, `pyproject.toml` from the current worktree. No `.venv`, no `memdio-rs/target`, no `*.so`, no `memdio_rs_native` package.
- Scratch venv: `/tmp/opencode/p5-c8-rerun-venv` created with system `python3 -m venv --clear`, then `pip install -q pytest numpy reedsolo` (pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0; Python 3.11.2). Setup exit 0.
- Isolation env: `env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1` (plus `MEMDIO_PARITY_REQUIRE=1` for red/green legs). Working directory is the scratch repo.
- Current source/locator captured: `tests/_parity_native.py` sha256 `01aacb2c…baaa`, `tests/test_native_python_byte_parity.py` sha256 `1b7c3a75…5379`; scratch-copy hashes equal repo hashes.
- Locator probe result: `sys.path` has no repository `.venv` or `/target/wheels` entry; `importlib.util.find_spec('memdio_rs_native')` is `None`; `tests._parity_native.find_extension()` is `None`; `load_native()` raises `NativeExtensionRequired`. Probe exit 0.

## Results

| leg | exact pytest target | env | exit | observed |
|---|---|---|---:|---|
| Red leg A (identified native-dependent) | `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` | `MEMDIO_PARITY_REQUIRE=1` | 1 | `ERROR at setup` of that test; `tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found`; no collection/import error |
| Red leg B (whole file) | `tests/test_native_python_byte_parity.py` | `MEMDIO_PARITY_REQUIRE=1` | 1 | `3 passed, 1 warning, 8 errors`; all errors are setup `NativeExtensionRequired` for native-dependent tests; no collection/import error |
| Negative control | `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` | flag unset | 0 | `1 skipped, 1 warning` (missing extension skips only when flag is unset) |
| Paired green control | `tests/test_native_python_byte_parity.py` in repo `.venv` | `MEMDIO_PARITY_REQUIRE=1` | 0 | `11 passed`; repo locator finds `.venv/.../memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |

Paired c3 reference: `phase5-results/c3-native-python-byte-parity.txt` (2026-12-16T18:48Z, exact command, exit 0, `11 passed`). Because that artifact predates the current uncommitted locator edit, the 2026-12-17T03:44Z green control above re-confirms the same 11-test pass against current source with the installed wheel.

Assertion summary from evidence:
- Present: `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`, `ERROR at setup of test_zlib_stream_c0_c5`, `skipped`, `11 passed`.
- Absent in all four logs: `ERROR collecting`, `ModuleNotFoundError`, `ImportError while importing`.
- Red exits are 1, negative control exits 0, green exits 0.

## Script discrepancy (not edited here)

Current `scripts/phase5_verify.sh` `run_criterion8_red` (lines ~127-155) still creates `.venv-scratch-crit8` from repo `$PY` and installs only `pytest numpy` — no `reedsolo`, no env-isolation of repo `.venv`/target paths, and no locator probe/negative control. Running that function would repeat the old false positive/collection failure. This task's scope allowed only c8 evidence + this report, so the script was not modified; the evidence was produced with the controlled scratch setup above. A follow-up owner should align `run_criterion8_red` (or call a documented controlled runner) with item 3/item 7 before relying on the script for the red leg.

## Validation

- Evidence file contains full red/negative/green logs, locator probe, hashes, setup commands, assertions and driver transcript.
- Only `phase5-results/c8-red-leg-scratch-venv.txt` and `plans/work-p5-c8-rerun-s23.md` were written; scratch files stayed under `/tmp/opencode/`.
