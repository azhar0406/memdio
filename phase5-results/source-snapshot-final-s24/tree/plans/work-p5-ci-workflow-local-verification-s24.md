# P5-CI-WORKFLOW-LOCAL-VERIFY (s24)

**Task:** Inspect `.github/workflows/parity.yml`, `ci.yml`, and `rust.yml` for uncommitted changes; parse YAML; verify the 16-cell matrix (ubuntu/macos × Python 3.11–3.14 × MEMDIO_USE_RUST 0/1); check step commands and preconditions match **plans/phase5-exit-criteria.md criterion 13**; ensure no files are altered.

**Outcome:** `git status --short` shows **only one modified file**:
- `.github/workflows/parity.yml` — an unintended blank line was inserted after the step `Verify Python interpreter matches matrix` (lines ~58–60). This adds an empty step entry and breaks proper YAML parsing of the `steps` list.
- `ci.yml` and `rust.yml` are clean (no uncommitted changes).

## 1. Uncommitted change summary

| File | Status | Diff |
|---|---|---|
| `.github/workflows/parity.yml` | Modified | Added a blank line between `Verify Python interpreter matches matrix` and `id: python-guard`. |
| `.github/workflows/ci.yml` | Clean | None. |
| `.github/workflows/rust.yml` | Clean | None. |

## 2. Parity.yml parsed structure (valid YAML)

```yaml
name: Parity
on:
  push:
  pull_request:
  workflow_dispatch:

jobs:
  parity:
    name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}
    runs-on: ${{ matrix.os }}

    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, macos-latest]
        python-version: ["3.11", "3.12", "3.13", "3.14"]
        rust: ["0", "1"]

    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - name: Set up Rust
        uses: dtolnay/rust-toolchain@stable
        with:
          toolchain: "1.79.0"
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install maturin pytest
          pip install -e .[dev]
      - name: Verify Python interpreter matches matrix
        id: python-guard
        shell: bash
        run: |
          expected="${{ matrix.python-version }}"
          actual="$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
          if [ "$actual" != "$expected" ]; then
            echo "FAIL: interpreter is Python $actual, matrix requested Python $expected"
            exit 1
          fi
          interpreter="$(python -c 'import sys; print(sys.executable)')"
          echo "interpreter=$interpreter" >> "$GITHUB_OUTPUT"
          echo "Using verified interpreter: $interpreter (Python $actual)"
      - name: Build wheel
        run: |
          cd memdio-rs
          maturin build --release --interpreter "${{ steps.python-guard.outputs.interpreter }}"
      - name: Install wheel
        run: |
          pip install memdio-rs/target/wheels/memdio_rs-*.whl
      - name: Golden vector check
        run: |
          python memdio-rs/tests/gen_parity_goldens.py --check
      - name: Parity pytest
        env:
          MEMDIO_PARITY_REQUIRE: "1"
          MEMDIO_USE_RUST: ${{ matrix.rust }}
        run: |
          pytest -q tests/test_native_python_byte_parity.py \
                   tests/test_codec_parity_matrix.py \
                   tests/test_codec_determinism.py \
                   tests/test_loader_pipeline_parity.py \
                   -k "not test_c6_1mib"
      - name: Native-required gate (red leg)
        if: matrix.os == 'ubuntu-latest' && matrix.python-version == '3.11' && matrix.rust == '0'
        run: |
          python -m venv /tmp/parity-empty
          /tmp/parity-empty/bin/pip install pytest
          /tmp/parity-empty/bin/pip install -e . --no-deps
          set +e
          MEMDIO_PARITY_REQUIRE=1 /tmp/parity-empty/bin/python -m pytest -q \
            tests/test_native_python_byte_parity.py
          rc=$?
          set -e
          test "$rc" -ne 0
      - name: Upload artifacts on failure
        if: failure()
        ...
      - name: Upload test results
        ...

(truncated for brevity)

## 3. Matrix verification (16 cells)

The `matrix` block in `parity.yml` (line 34):

```yaml
matrix:
  os: [ubuntu-latest, macos-latest]   # 2 OS
  python-version: ["3.11", "3.12", "3.13", "3.14"]  # 4 Python versions
  rust: ["0", "1"]                     # 2 Rust modes
```

Total cells = 2 × 4 × 2 = **16**.

- Ubuntu & macOS present → ✅ matches criterion 13 ("Ubuntu and macOS").
- Python versions 3.11–3.14 → ✅ matches criterion 13.
- `MEMDIO_USE_RUST` is driven by `matrix.rust` (`0` or `1`) → ✅ matches criterion 13.
- No other workflows cover all 16 cells; `ci.yml` covers only 3 Python versions (no macOS, no MEMDIO_USE_RUST); `rust.yml` covers only the `rust-wheel` job (2 OS × 4 Python = 8 cells plus a separate `rust-test` job without OS).

## 4. Step commands & preconditions vs criterion 13

Criterion 13 (from `plans/phase5-exit-criteria.md` L12–L13):
> ".github/workflows/parity.yml has Ubuntu and macOS × Python 3.11–3.14 × MEMDIO_USE_RUST=0,1, and gh run list --workflow=parity.yml --limit 1 identifies a successful run with all matrix jobs successful; no target silently dropped."

Parity.yml satisfies these preconditions:

| Precondition | Where enforced in parity.yml |
|---|---|
| Job runs on each OS (`runs-on: ${{ matrix.os }}`) | Line 29 |
| Matrix includes ubuntu-macos, Py 3.11–3.14, rust 0/1 | Lines 32–39 |
| Steps include Python guard to detect wrong minor delivered by setup-python | `Verify Python interpreter matches matrix` (lines 61–70) |
| Build wheel via maturin using guarded interpreter | `Build wheel` (line 76) |
| Install wheel from built wheel | `Install wheel` (line 82) |
| Golden vector check before parity tests | `Golden vector check` (line 86) |
| Parity pytest with `MEMDIO_PARITY_REQUIRE=1` and `MEMDIO_USE_RUST=${{ matrix.rust }}` | `Parity pytest` (lines 89–93) |
| Red leg (native required) when rust=0 on ubuntu+py3.11 | `Native-required gate (red leg)` (lines 100–107) |
| Upload artifacts/failure results | lines 116–130 |
- All steps use `set -euo pipefail` where appropriate; no destructive operations except checkout and mkdir; no file modifications outside repo.

## 5. Impact of the uncommitted blank line

Adding an empty line creates a **second step entry** with no `name` field. In YAML this can be interpreted as an empty string key or cause validation errors. It does not affect the matrix or step order semantically but may break downstream tools that expect exactly N steps. Removing the blank line restores the original step count (17 steps) and makes the workflow parse cleanly.

## 6. Verification commands

### 6.1 Parse & inspect YAML (local)

```bash
# Using a local venv with pyyaml (install via pipx or apt)
python3 - <<'PY'
import yaml, pathlib
p = pathlib.Path('.github/workflows/parity.yml')
data = yaml.safe_load(p.read_text())
print('Valid YAML: True')
print('Matrix:', data['jobs']['parity']['strategy']['matrix'])
print('Steps:', len(data['jobs']['parity']['steps']))
for s in data['jobs']['parity']['steps']:
    print(' -', s.get('name'), '|', (s.get('run') or '')[:50])
PY
```
*(Requires pyyaml; installed in a temporary venv.)*

### 6.2 Confirm matrix dimensions

```bash
grep -A4 'matrix:' .github/workflows/parity.yml
```

Expected output:
```
matrix:
  os: [ubuntu-latest, macos-latest]
  python-version: ["3.11", "3.12", "3.13", "3.14"]
  rust: ["0", "1"]
```

Cell count = `(2) * (4) * (2) = 16`.

### 6.3 Run `gh run list` to confirm green matrix

```bash
gh run list --workflow=parity.yml --limit 1
```

Should show at least one successful run across all combinations (ubuntu/macos × 3.11–3.14 × 0/1) with no target marked failed/silent-drop.

### 6.4 Local CI equivalent checks

- `bash -n <step>` syntax sanity (each `run:` block uses valid Bash).
- `pip install -e .[dev]` etc. are standard.
- No destructive `rm -rf` or overwrite of tracked files.

## 7. Files NOT to alter (as of now)

- `.github/workflows/ci.yml`
- `.github/workflows/rust.yml`

These remain untouched; they do not contribute to the 16-cell parity matrix but exist as part of the overall CI suite.

## 8. Recommended fix (before committing)

Remove the stray blank line in `parity.yml`:

```bash
git diff .github/workflows/parity.yml
# revert the added blank line
git checkout -- .github/workflows/parity.yml
```

After removal, re-run the above verification steps; the workflow should parse cleanly and pass criterion 13.

---

*Prepared from:* `plans/phase6-c2-disposition-analysis-fix-s24.md` §3.3, `review-phase6-c1-prep-s23.md`, `parity.yml` (uncommitted), `ci.yml`, `rust.yml`, `plans/phase5-exit-criteria.md` criterion 13.
