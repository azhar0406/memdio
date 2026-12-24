# Task AI (s68) — CI cell for the native `MEMDIO_USE_RUST` opt-in

Date: 2026-12-24. Branch `phase6-archive`. Local commit only; nothing pushed,
tagged, released, or published.

## What changed

1. `.github/workflows/rust.yml`: added ONE blocking Linux job `native-optin`
   (`runs-on: ubicloud-standard-4`, no `continue-on-error`).
   - Python 3.12 via pinned `actions/setup-python`; Rust 1.92.0 via the existing
     pinned `dtolnay/rust-toolchain` SHA (`e3de266d...`); a guard step fails if
     the delivered interpreter is not 3.12 or `rustc` is not 1.92.0.
   - Creates a throwaway venv under `$RUNNER_TEMP`, installs pip + maturin, builds
     the native wheel from `memdio-rs` with
     `maturin build --release --interpreter "$VENV/bin/python" --out "$WHEELS"`,
     asserts a `cp312` wheel exists, installs that wheel plus
     `pip install -e '.[search,dev]'`, and asserts `import memdio_rs_native`.
   - Runs the AG native/opt-in tests with `MEMDIO_USE_RUST=1` and
     `MEMDIO_PARITY_REQUIRE=1` (step env, no `${{ }}` in any `run:`):
     `tests/test_rust_mc3m_wiring_s66.py` (T1-T5 + golden T4),
     `tests/test_rust_loader_optin.py`, `tests/test_docs_optin_wired.py` (T7),
     `tests/test_rust_loader_selfcheck.py`, `tests/test_golden_decode.py`,
     `tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`,
     `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`.
   - Writes JUnit XML and a Python gate asserts: all 9 modules actually collected
     tests; zero failures/errors; `test_rust_mc3m_wiring_s66` has >=40 tests and
     zero skips; T3 (`test_t3_native_active_under_optin_and_silent_cli`), T5
     (`test_t5_cli_byte_parity_and_cross_decode`), and >=16 unskipped T4 golden
     parity cases all ran; the three golden/parity modules had zero skips. This
     makes the skip-everything failure mode impossible.
   - No wheel publishing, no uploads, no secrets; workflow keeps `permissions:
     contents: read` and the shared `concurrency` block. All `uses:` remain 40-hex
     SHA pins (checkout, setup-python, rust-toolchain — all pre-existing).
2. `tests/test_rust_mc3m_wiring_s66.py`: added the T2 post-decode import-log
   assertion (after `decode`, the blocked `memdio_rs`/`memdio_rs_native` import
   log must still be absent/empty).

## Verification performed

- YAML parse: `yaml.safe_load` succeeds on all 3 workflows; new job has
  `runs-on: ubicloud-standard-4`, no `continue-on-error`, 7 steps.
- `zizmor 1.33.1` on `.github/workflows/`:
  `No findings to report. Good job! (5 suppressed)` — 0 findings.
- No `${{ }}` in any `run:` across ci.yml, parity.yml, rust.yml (scripted check).
- All `uses:` in workflows are `owner/action@<40 hex>` (only existing pinned
  checkout / setup-python / rust-toolchain / upload-artifact SHAs).
- `actionlint` (local copy in `/home/node/tmp/opencode/actionlint/actionlint`):
  no syntax/expression errors; only the pre-existing `runner-label` diagnostic
  for custom label `ubicloud-standard-4` (all 3 workflows).
- Focused native run (existing repo `.venv`, Python 3.11, with pre-installed
  `memdio_rs_native`; `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1`, temp HOME):
  9 target files -> **118 passed, 1 skipped, 0 failed** in 33.72s. The single skip
  is the intentional `test_rust_loader_optin.py:190` ("native extension present;
  notice not expected"). JUnit gate check on that run: 119 collected, wiring
  module 43 tests / 0 skips, T4 16 cases / 0 skips -> gate OK.
- Focused non-native run on the 4 core files without wheel installed (earlier
  repo `.venv` state): only T2 edited test verified separately (3 passed) and
  native-dependent tests still skip cleanly outside CI.
- Fresh-clone full suite at commit final: see "Fresh-clone result" below.

## Fresh-clone result

- Branch tip commit under test: `0e39110` (this note's content-only amend does
  not change code/tests or the job).
- Throwaway clone `/home/node/tmp/opencode/s68-fresh-clone`, throwaway Python 3.11
  venv `/home/node/tmp/opencode/s68-fresh-venv`, `pip install -e '.[search,dev]'`
  (no native wheel), `HOME=$(mktemp -d) pytest -q -m "not slow"`:
  **3443 passed, 133 skipped, 0 failed** in 127.36s. Matches the recorded baseline.
- After that baseline, installed the prebuilt cp311 `memdio_rs` wheel into the
  same throwaway venv and reran the 9-file focused command with
  `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1`: **118 passed, 1 skipped, 0 failed**
  in 58.81s (same single intentional native-present skip). Tests needing the
  native wheel skip cleanly without it (133 skips in baseline).

## Not verified in CI / local limits

- GitHub Actions cannot be executed locally: the new job's runner provisioning,
  setup-python 3.12, dtolnay 1.92.0 install, and matrix behavior were verified by
  YAML parse + zizmor + actionlint and by simulating its test command with the
  already-installed Python 3.11 native wheel. No Python 3.12 interpreter or exact
  `rustc 1.92.0` is available on this host.
- A fresh maturin build in a throwaway venv was not repeated here (existing
  `memdio_rs_native` in `.venv` came from the same crate); the build command
  matches the already-passing `rust-wheel` / `parity.yml` steps plus pinned
  `--out`.
- Tests needing the native wheel still skip cleanly when it is absent (full-suite
  skipped count expected 133, unchanged).

## How to reproduce locally

```bash
# Build + install wheel into a throwaway venv (do NOT publish):
python3 -m venv /home/node/tmp/opencode/s68-venv
/home/node/tmp/opencode/s68-venv/bin/python -m pip install --upgrade pip maturin
(cd memdio-rs && /home/node/tmp/opencode/s68-venv/bin/maturin build --release \
  --interpreter /home/node/tmp/opencode/s68-venv/bin/python \
  --out /home/node/tmp/opencode/s68-wheels)
/home/node/tmp/opencode/s68-venv/bin/python -m pip install \
  /home/node/tmp/opencode/s68-wheels/memdio_rs-*.whl
/home/node/tmp/opencode/s68-venv/bin/python -m pip install -e '.[search,dev]'

# Focused AG native tests (what the CI job runs):
HOME=$(mktemp -d) MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 \
  /home/node/tmp/opencode/s68-venv/bin/python -m pytest -q -rs \
  tests/test_rust_mc3m_wiring_s66.py tests/test_rust_loader_optin.py \
  tests/test_docs_optin_wired.py tests/test_rust_loader_selfcheck.py \
  tests/test_golden_decode.py tests/test_native_python_byte_parity.py \
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py \
  tests/test_loader_pipeline_parity.py

# Full suite without wheel (fresh clone):
HOME=$(mktemp -d) .venv/bin/python -m pytest -q -m "not slow"
```
