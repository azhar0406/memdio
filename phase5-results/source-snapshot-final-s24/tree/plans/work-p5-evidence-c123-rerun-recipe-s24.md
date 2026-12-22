# Plan S3 — P5 Evidence C1-3 Rerun Recipe
**Status:** DRAFT
**Owner:** Developer Agent
**Date:** 2026-12-17
**Target:** `plans/work-p5-evidence-c123-rerun-recipe-s24.md`

## 1. Objective
Provide an exact, reproducible recipe to re-verify Phase 5 Criteria 1, 2, and 3 against a stable, content-addressed source snapshot to establish the parity gate. This addresses CHANGES_REQUESTED from `plans/review-p5-evidence-c123-s23.md` and `plans/review-p5-c8-ready-check-fix-s23.md` by eliminating worktree drift and binary ambiguity.

## 2. Source Identity & Environment
All commands must be executed against the isolated snapshot directory provided by the environment.

- **Target Root:** `phase5-results/source-snapshot-s24/`
- **Identity Capture:**
  - Record the git HEAD commit SHA: `git rev-parse HEAD`
  - Record the SHA-256 checksum of the snapshot manifest: `sha256sum <manifest_file>`
  - Record host identity: `uname -a`
  - Record tool versions:
    - `python --version`
    - `uv --version`
    - `pytest --version`
    - `maturin --version`

## 3. Execution Recipe

The following sequence must be performed in order. Every command's full STDOUT/STDERR and exact exit code must be captured in the resulting transcript.

### Step 1: Criterion 1 (Golden Vector Integrity)
Verify that the parity goldens are up-to-date and not drifting.
```bash
cd phase5-results/source-snapshot-s24/
uv run python memdio-rs/tests/gen_parity_goldens.py --check
```
**Pass Condition:** Exit code `0`.

### Step 2: Native Extension Build & Provenance
To ensure Criterion 3 is not attesting a stale binary, the extension must be built from the current snapshot.
```bash
# Build the native extension in the current environment
uv run maturin develop --locked

# Capture provenance and identity of the resulting binary
python3 -c "import tests._parity_native; print(f'Extension Path: {tests._parity_native.find_extension()}')"
# (Note: Replace the path below with the output from the previous command)
sha256sum <extension_path_from_above>
```
**Required Record:** The exact filesystem path and SHA-256 hash of the `.so`/`.pyd` file used for C3.

### Step 3: Criterion 2 (Codec Parity)
Verify broad parity across the codec matrix.
```bash
uv run pytest memdio-rs/tests/test_codec_parity_matrix.py
```
**Pass Condition:** All tests in the matrix pass (historically 72). Record the total count of passed tests.

### Step 4: Criterion 3 (Native-Python Byte Parity)
Verify strict byte-level parity between Python and the native implementation.
```bash
export MEMDIO_PARITY_REQUIRE=1
uv run pytest memdio-rs/tests/test_native_python_byte_parity.py
```
**Pass Condition:** All parity tests pass (historically 11). Record the total count of passed tests.

## 4. Evidence Packaging
The final report must include:
1. **The Full Transcript:** All command outputs, interleaved with timestamps.
2. **The Provenance Block:** HEAD SHA, Manifest SHA, Host/Tool versions, and Binary SHA-256.
3. **Exit Code Summary:** A table mapping each step to its exit code.
4. **Verdict:** A clear statement on whether C1, C2, and C3 are established on the identified source state.
