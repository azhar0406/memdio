# P5-CI-WORKFLOW-FIX — parity.yml changes report

Date: 2026-12-17 UTC. File edited: `.github/workflows/parity.yml` only (plus this report). No destructive git commands were run.

## Changes per review item

### Item 2 — native locator discoverability in CI
- `parity.yml` continues to install the built wheel into the setup-python interpreter (`pip install memdio-rs/target/wheels/memdio_rs-*.whl`); it does not rely on repo `.venv`.
- This workflow now expects the active-interpreter locator behavior in `tests/_parity_native.py` (the working-tree locator searches the active interpreter's `sys.path` package locations and validates the ABI suffix). That file was worked on under the separate native-locator task and was **not** modified here (ownership: parity.yml only).
- Positive-control step proves the wheel-installed setup-python interpreter can load and pass a native-dependent test.

### Item 3 / classification item 7 — R5 red leg proves the reason
`Native-required gate (red leg)` now:
1. Copies only `memdio`, `memdio_rs`, `tests`, `pyproject.toml` to `/tmp/parity-red-src` (no repo `.venv`, no `memdio-rs/target/wheels`), uses a fresh `/tmp/parity-empty` venv and empty `HOME=/tmp/parity-red-home` (no uv cache), with `PYTHONPATH`/`MEMDIO_USE_RUST` unset.
2. Installs needed dependencies `pytest numpy reedsolo` so collection/import succeeds (`tests/conftest.py` needs `numpy`, parity tests need `reedsolo`).
3. Confirms genuine absence through the actual locator: prints and asserts `tests._parity_native.find_extension() is None` (log: `pytest-logs/red-leg-locator.log`).
4. Runs the identified native-dependent test `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` with `MEMDIO_PARITY_REQUIRE=1`, captures `pytest-logs/red-leg.log` and `pytest-logs/red-leg-junit.xml`, and asserts:
   - pytest exit code `1` (not arbitrary nonzero; not collection/usage error),
   - `NativeExtensionRequired`,
   - `compiled memdio_rs_native extension not found`,
   - `ERROR at setup of test_zlib_stream_c0_c5`,
   - no `ERROR collecting` and no `ModuleNotFoundError`.
5. Negative control: same isolated test with `MEMDIO_PARITY_REQUIRE` unset exits `0`, reports skipped, no collection/import error (`pytest-logs/red-leg-negative-control.log`).
6. Native-present positive control: same test in the main matrix interpreter with the wheel installed exits `0` and reports `1 passed` (`pytest-logs/red-leg-positive-control.log`).

### Item 5 — Rust byte parity in every parity job
- Added `Rust byte parity (cargo test --locked --test byte_parity)` step running `(cd memdio-rs && cargo test --locked --test byte_parity)`, tee'd to `pytest-logs/rust-byte-parity.log`.

### Item 6 — real JUnit and actual logs/artifacts
- Parity pytest now emits real `--junitxml="$PWD/junit.xml"` and tees `pytest-logs/parity-pytest.log`.
- Golden vector check tees `pytest-logs/golden-check.log`.
- All run steps use `shell: bash` with `set -euo pipefail` where teeing logs.
- Upload-on-failure keeps `tests/parity_vectors/` + `pytest-logs/`; upload-always (name unchanged `junit-...`) uploads real `junit.xml` + `pytest-logs/` (including red-leg logs and red-leg JUnit). Removed `.pytest_cache/` from the JUnit artifact path so it is not presented as JUnit. Artifact names retained exactly; retention-days kept at 7 (unchanged).

## Matrix / names invariant
- Job unchanged: `parity`; job display name unchanged: `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`.
- Matrix unchanged: `os [ubuntu-latest, macos-latest] × python-version ["3.11","3.12","3.13","3.14"] × rust ["0","1"]` (16 cells).
- Red-leg condition unchanged: `ubuntu-latest && python-version == '3.11' && rust == '0'`.

## Validation performed
- YAML parse: **PASS** (PyYAML via existing env site-packages) — `YAML OK`, matrix and step list verified.
- Shell syntax: `bash -n` on every `run:` block in `parity.yml` — **all PASS**.
- Local simulation of the exact extracted red-leg `run:` script (run from repo root with `.venv/bin` on PATH; logs cleaned afterward):
  - locator probe: `find_extension() -> None` (PASS),
  - red leg: exit `1`, `NativeExtensionRequired`, `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5`, no collection/import error (PASS),
  - flag-unset negative control: exit `0`, `1 skipped` (PASS),
  - native-present positive control: exit `0`, `1 passed` (PASS),
  - script overall exit `0`.
- Not run locally: full 16-cell CI matrix (requires commit/push and CI; criterion 13 remains open), full wheel build inside Actions. Local simulation artifacts (`pytest-logs/`, `/tmp/parity-*`) removed; verified no repo residue.

## Files touched
- `.github/workflows/parity.yml` (modified)
- `plans/work-p5-parity-workflow-s23.md` (new report)
