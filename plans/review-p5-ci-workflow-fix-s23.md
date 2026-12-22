# Review — P5 CI workflow fix (parity.yml) S23

**Verdict: APPROVED** (workflow changes only; criterion 13's green-run evidence remains a separate, CI-only gate)
**Review date:** 2026-12-17
**Scope:** Read-only review of `.github/workflows/parity.yml` and `plans/work-p5-parity-workflow-s23.md` against the blockers in `plans/review-phase5-ci-workflow-s23.md` (items 2, 3, 5, 6, 7). No source files were modified; no git-mutating commands were run.

## Independent verification performed

- **YAML parse:** PASS (PyYAML 6.0.5 via `uv run python`). Matrix is `os [ubuntu-latest, macos-latest] × python-version ["3.11"…"3.14"] × rust ["0","1"]`; `fail-fast: false`; job name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`.
- **Shell syntax:** `bash -n` on all 8 `run:` blocks → exit 0 for every block.
- **16 cell names unchanged vs HEAD:** job name expression and all three matrix arrays are byte-identical to `git show HEAD:.github/workflows/parity.yml`. 16 unique cells enumerated.
- **Item 5 (cargo byte_parity in every parity job):** new step `Rust byte parity (cargo test --locked --test byte_parity)` runs in every matrix cell, teed to `pytest-logs/rust-byte-parity.log`. Matches source-plan §3.2 requirement.
- **Item 6 (real JUnit/logs):** parity pytest emits `--junitxml="$PWD/junit.xml"` and tees `pytest-logs/parity-pytest.log`; golden check tees `golden-check.log`; cargo tees `rust-byte-parity.log`. Upload-on-failure keeps `tests/parity_vectors/` + `pytest-logs/`; always-upload keeps `junit.xml` + `pytest-logs/`. `.pytest_cache` removed from JUnit artifact path. Artifact names retained exactly.
- **Item 7 (R5 red leg):** red-leg step (`if: ubuntu-latest && 3.11 && rust==0`) now: copies only `memdio memdio_rs tests pyproject.toml` to `/tmp/parity-red-src`; fresh venv `/tmp/parity-empty`; empty `HOME=/tmp/parity-red-home`; `PYTHONPATH`/`MEMDIO_USE_RUST` unset. Asserts `find_extension() is None` via the actual locator. Runs `test_zlib_stream_c0_c5` with `MEMDIO_PARITY_REQUIRE=1`, captures `red-leg.log` + `red-leg-junit.xml`, and requires exit code exactly 1, `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`, `ERROR at setup of test_zlib_stream_c0_c5`, and rejects `ERROR collecting`/`ModuleNotFoundError`. Negative control (flag unset → exit 0, skipped) and positive control (native present → exit 0, 1 passed) both present with logs.
- **Item 2 (native locator discoverability):** `tests/_parity_native.py` (modified under a separate task, not this one) now searches the active interpreter's `sys.path` and validates ABI suffix; the workflow installs the wheel into the setup-python interpreter and the positive-control step proves load. The red-leg isolation confirms genuine absence via the same locator.
- **Item 3 (dependencies/isolation):** red-leg installs `pytest numpy reedsolo` in the scratch venv so collection succeeds; isolates from repo `.venv`, `target/wheels`, and uv cache. All scratch paths are under `/tmp/parity-*`.

## Notes (non-blocking)

- Criterion 13 (green 16-cell CI run) is not satisfied by a local workflow edit; it requires commit/push and a successful CI run. This is acknowledged in the work report and is outside the scope of this workflow-fix review.
- The red-leg `pip install` line uses `"$RED_VENV/bin/pip" install -q pytest numpy reedsolo` (confirmed present in the step text); the earlier grep false-negative was a parsing artifact, not a missing dependency.
- The red leg runs only in one cell (`ubuntu/3.11/rust=0`); source-plan §3.2 requires the gate proof, not a red leg in every cell. This matches the plan.
- `tests/_parity_native.py` is modified in the worktree (separate task); this review confirms the workflow's reliance on the active-interpreter locator behavior is consistent with that file's current implementation.

## Conclusion

All five blockers (items 2, 3, 5, 6, 7) are addressed in the workflow changes. YAML and shell syntax pass; matrix/names are unchanged; cargo byte_parity, real JUnit/logs, and the R5 red-leg controls with isolation, negative control, and positive control are all present and correct. The workflow fix is approved; criterion 13's green-run evidence remains a separate CI-only gate.
