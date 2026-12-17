# Phase 3 CI matrix analysis

## Finding

The `rust-wheel` matrix in `.github/workflows/rust.yml` declares two OS values and four Python minor values (`3.11`–`3.14`), but the job name includes only `matrix.os` and the build command addresses `python${{ matrix.python-version }}` by name. The archived run shows that `actions/setup-python@v5` put Python 3.13 on every macOS leg and Python 3.14 on every Ubuntu leg; all eight wheel jobs passed, but they covered only two distinct OS/interpreter cells. See workflow lines 58–73 and 83–87, and the observed job results at `.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` lines 38–49 and 57–67.

The `rust-test` matrix is separate and did exercise all four Python minors on Ubuntu; its job name includes the minor and setup uses that matrix value (`.github/workflows/rust.yml` lines 23–38). The wheel evidence must not be inferred from those test results.

## Interpreter-selection bug and exact fix

The failure is a matrix/interpreter identity mismatch: the wheel job claims its cell is the requested `matrix.python-version`, while the interpreter actually selected by setup-python can differ. The build then names the requested minor instead of verifying and using the selected executable. The archived record establishes the mismatch; its original cause is not proven.

Update `rust-wheel` as follows:

1. Name every job with both OS and Python minor, for example `build wheel (${{ matrix.os }}, Python ${{ matrix.python-version }})`, so logs and artifacts identify the claimed cell.
2. Immediately after `Set up Python`, verify the interpreter that setup placed on `PATH`. Log its implementation, full version, and executable; fail unless it is CPython and its major/minor equals `matrix.python-version`.
3. Pass that verified executable explicitly to maturin rather than reconstructing its name. Insert the verification step after setup and replace the existing build step with the following (keep Rust setup, maturin installation, and link checks in their existing order):

```yaml
      - name: Verify matrix interpreter
        id: wheel-python
        shell: bash
        env:
          EXPECTED_PYTHON: ${{ matrix.python-version }}
        run: |
          python - <<'PY'
          import os
          import sys

          expected = os.environ["EXPECTED_PYTHON"]
          observed = f"{sys.version_info.major}.{sys.version_info.minor}"
          impl = sys.implementation.name
          print(f"Expected CPython {expected}; observed {impl} {sys.version} at {sys.executable}")
          if impl != "cpython" or observed != expected:
              raise SystemExit("Wheel matrix interpreter mismatch")
          with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
              print(f"executable={sys.executable}", file=output)
          PY

      # Keep Rust setup and maturin installation before the build.
      - name: Build wheel
        working-directory: memdio-rs
        env:
          WHEEL_PYTHON: ${{ steps.wheel-python.outputs.executable }}
        run: maturin build --release --interpreter "$WHEEL_PYTHON"
```

The matrix currently lives at `.github/workflows/rust.yml` lines 58–65; setup and wheel selection are at lines 70–73 and 83–87. The Phase 3 wheel plan already calls for OS+minor job names, interpreter identity capture and a mismatch failure, and explicit use of the selected executable (`plans/phase3-wheel-matrix.md` lines 23–34, especially line 32).

## Target evidence status

Based on the Phase 3 target list (`plans/phase3-wheel-matrix.md` lines 5–13) and archived CI observations:

| Wheel target | Status | Evidence |
|---|---|---|
| Linux x86_64 CPython 3.11 (`cp311`) | Already valid historical wheel evidence; candidate must be re-verified | Phase 3 plan lines 9 and 42; E4 fingerprint at `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` line 81 |
| Linux x86_64 CPython 3.12 (`cp312`) | Unverified | No corresponding archived Linux wheel cell; Phase 3 plan line 10 marks evidence pending |
| Linux x86_64 CPython 3.13 (`cp313`) | Unverified | No corresponding archived Linux wheel cell; Phase 3 plan line 11 marks evidence pending |
| macOS arm64 CPython 3.12 (`cp312`) | Already valid historical wheel evidence; candidate must be re-verified | Phase 3 plan lines 12 and 43; E4 fingerprint at `.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` line 77 |

The archived workflow run itself built Linux `cp314` and macOS `cp313` only (job-level rows at `.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` lines 40–49). Those are the two historical CI cells, not proof for the four proposed release targets above. A green eight-job count does not fill the missing Linux `cp312`/`cp313` evidence. The plan's matrix table at `plans/phase3-wheel-matrix.md` lines 27–34 records this limitation and requires fresh, distinct receipts for the candidate SHA.
