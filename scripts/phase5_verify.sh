#!/usr/bin/env bash
# scripts/phase5_verify.sh — full local Phase 5 verification (tasks V1 + GATE-FIX/GATE-FIX2).
#
# Runs every local parity gate from the repository root and stops on the first
# failure with a clear step label. Prints a PASS/FAIL summary at the end.
# No benchmarks, no remote hosts, no git operations.
set -u

cd "$(dirname "$0")/.."

PY=.venv/bin/python
# Step 4: the five parity test files.
PARITY_TESTS=(
  tests/test_native_python_byte_parity.py
  tests/test_codec_determinism.py
  tests/test_codec_parity_matrix.py
  tests/test_loader_pipeline_parity.py
  tests/test_rust_dsp_cross_language.py
)
# Step 5: exit-criterion-9 file set, VERBATIM from plans/phase5-exit-criteria.md L9:
# `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
#  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
#  memdio-rs/tests/byte_parity.rs`
# (the `tests/test_rust_dsp_cross_language.py` DSP file is OUT of this scope per
# the supervisor note in decisions.md, so its `abs(denom) > 1e-10` guard never
# matches and no allowlist filter is needed).
CRIT9_FILES=(
  tests/test_native_python_byte_parity.py
  tests/test_loader_pipeline_parity.py
  tests/test_codec_parity_matrix.py
  tests/test_codec_determinism.py
  memdio-rs/tests/byte_parity.rs
)

STEPS=()
FAILED_STEP=""

print_summary() {
  echo ""
  echo "==================== Phase 5 verification summary ===================="
  for s in "${STEPS[@]}"; do echo "  $s"; done
  if [ -n "$FAILED_STEP" ]; then
    echo "  RESULT: FAIL (first failure: $FAILED_STEP)"
  else
    echo "  RESULT: PASS (all steps green)"
  fi
  echo "======================================================================"
}

run_step() {
  local label="$1"; shift
  echo ""
  echo "=== [$label] ==="
  echo "    \$ $*"
  if "$@"; then
    STEPS+=("PASS  $label")
    echo "--- [$label] PASS"
  else
    rc=$?
    STEPS+=("FAIL  $label (exit $rc)")
    echo "--- [$label] FAIL (exit $rc)"
    FAILED_STEP=$label
    return 1
  fi
}

echo "Phase 5 local verification — $(date -u '+%Y-%m-%dT%H:%M:%SZ')"

run_step "1. golden-generator drift check" \
  $PY memdio-rs/tests/gen_parity_goldens.py --check || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "2. cargo test --locked (memdio-rs)" \
  cargo test --locked --manifest-path memdio-rs/Cargo.toml || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "3. maturin develop --locked (rebuild native wheel)" \
  sh -c 'cd memdio-rs && ../.venv/bin/maturin develop --locked' || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "4. parity pytest (5 files, MEMDIO_PARITY_REQUIRE=1)" \
  env MEMDIO_PARITY_REQUIRE=1 $PY -m pytest -q "${PARITY_TESTS[@]}" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 9, verbatim scope (exit-criteria.md L9). test_*parity*.py expands to
# the native-python and loader parity files; emptiness tested via captured output.
run_step "5. criterion-9 zero-tolerance grep gate (verbatim scope)" \
  sh -c "test -z \"\$(grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs || true)\"" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "6. parity.yml YAML parse" \
  $PY -c "import yaml; yaml.safe_load(open('.github/workflows/parity.yml')); print('parity.yml parses')" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 7 — opt-out/fallback leg preserves parity (USE_RUST=0).
run_step "7. criterion-7 opt-out leg (MEMDIO_USE_RUST=0)" \
  env MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 $PY -m pytest -q \
    tests/test_codec_parity_matrix.py tests/test_codec_determinism.py || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 8 — native-required gate must FAIL when the wheel is absent
# (scratch venv, no memdio_rs wheel installed; nonzero exit is the PASS condition).
SCRATCH_VENV="$PWD/.venv-scratch-crit8"
run_step "8. criterion-8 red leg (scratch venv, native absent -> nonzero)" \
  sh -c "
    set -e
    rm -rf '$SCRATCH_VENV'
    $PY -m venv --clear '$SCRATCH_VENV'
    '$SCRATCH_VENV/bin/pip' install -q pytest numpy >/dev/null 2>&1
    if MEMDIO_PARITY_REQUIRE=1 '$SCRATCH_VENV/bin/python' -m pytest -q \
         tests/test_native_python_byte_parity.py >/dev/null 2>&1; then
      echo 'red leg unexpectedly PASSED without the native wheel'; exit 1
    fi
    echo 'red leg exited nonzero as required (native module absent)'
    rm -rf '$SCRATCH_VENV'
  " || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 10 — no `_PyMC` framing authority (excluding DSP mentions).
run_step "10. criterion-10 no _PyMC framing authority" \
  sh -c "if grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md 2>/dev/null | grep -v 'DSP' | grep -q .; then
           echo 'FORBIDDEN _PyMC framing references found:'
           grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md 2>/dev/null | grep -v 'DSP'
           exit 1
         fi" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 11 — no conditional ECC wire-format path in the shipped encoder.
run_step "11. criterion-11 no conditional ECC path" \
  sh -c "if grep -n 'except ImportError' memdio/core/encoder.py | grep -q .; then
           echo 'FORBIDDEN conditional ECC path found:'
           grep -n 'except ImportError' memdio/core/encoder.py
           exit 1
         fi" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 15 — PARITY.md test-file list set-equals the parity test files;
# no "approximate parity" wording anywhere in PARITY.md.
run_step "15. criterion-15 PARITY.md set-equality + wording" \
  $PY -c "
import re, sys, glob
from pathlib import Path
md = Path('PARITY.md').read_text()
listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))
actual = set(glob.glob('tests/test_*parity*.py'))
missing = actual - listed
# Only parity-suite files count for set-equality: PARITY.md may legitimately
# mention non-parity files (determinism, DSP cross-language) that are not
# members of the tests/test_*parity*.py set.
import fnmatch
extra = [f for f in listed if f not in actual and fnmatch.fnmatch(f, 'tests/test_*parity*.py')]
missing = set(missing)
if missing or extra:
    print(f'PARITY.md set-equality FAILED: missing={sorted(missing)} extra={sorted(extra)}')
    sys.exit(1)
if re.search(r'approximate parity', md, re.IGNORECASE):
    print('PARITY.md contains forbidden \"approximate parity\" wording')
    sys.exit(1)
print(f'PARITY.md lists exactly the {len(actual)} parity test files; no approximate-parity wording')
" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

print_summary
[ -z "$FAILED_STEP" ]
