#!/usr/bin/env bash
# scripts/phase5_verify.sh — Phase 5 local verification subset (tasks V1 + GATE-FIX/GATE-FIX2).
#
# Runs the locally executable parity gates from the repository root and stops
# on the first failure with a clear step label. Prints a PASS/FAIL/UNRESOLVED
# summary at the end. No benchmarks, no remote hosts, no git operations.
#
# Scope honesty (plans/review-phase5-verify-scope-session21.md): a green run
# of this script is NOT Phase 5 exit approval. Exit criteria the script does
# not prove are listed on the RESULT block as NOT PROVEN:
#   - Criterion 13 (CI parity matrix green) is CI evidence. This script only
#     parses .github/workflows/parity.yml and validates its matrix structure;
#     a recorded successful CI run (phase5-results/c13-parity-ci-run.json) is
#     still required. Always listed as externally pending.
#   - Criterion 12 runs the complete fmt/clippy/test/machete/deny chain when
#     the host has those tools and records the transcript to
#     phase5-results/c12-rust-verification-loop.txt with a C12-VERDICT line.
#     On a tool-less host the named recorded artifact is required instead;
#     the criterion is marked UNRESOLVED when it is absent or not all-green.
#   - Criterion 16 (manual code-path divergence review) stays manual; this
#     script only requires and references its evidence artifact
#     (phase5-results/c16-divergence-review.md) and leaves the exit item
#     visibly UNRESOLVED when that artifact is absent.
#   - Criterion 8 retains both legs as files under phase5-results/ (red-leg
#     pytest output + the successful native run), not /dev/null.
set -u

cd "$(dirname "$0")/.."

PY=.venv/bin/python
EVID=phase5-results
# By default this script writes its evidence files to a scratch directory
# OUTSIDE the repo and never writes/modifies/deletes anything under
# phase5-results/ (the four read-only artifacts below still reference it).
# --update-evidence instead writes the four produced evidence files into
# phase5-results/ with the original filenames. Unknown flags are ignored with a
# warning and never trigger an evidence update.
UPDATE_EVIDENCE=0
for arg in "$@"; do
  case "$arg" in
    --update-evidence) UPDATE_EVIDENCE=1 ;;
    *) echo "WARNING: unknown flag '$arg' ignored; NOT updating evidence under $EVID" >&2 ;;
  esac
done
if [ "$UPDATE_EVIDENCE" -eq 1 ]; then
  OUT_EVID="$EVID"
else
  OUT_EVID="${TMPDIR:-/tmp}/phase5-verify-logs"
fi
mkdir -p "$EVID"
mkdir -p "$OUT_EVID"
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

# Named evidence artifacts (names per plans/phase5-ci-evidence-plan.md).
# These four are evidence files THIS SCRIPT WRITES; their destination is OUT_EVID
# (scratch by default, phase5-results/ only with --update-evidence).
C8_RED_LOG="$OUT_EVID/c8-red-leg-scratch-venv.txt"
C8_GREEN_LOG="$OUT_EVID/c8-native-green-run.txt"
C12_ARTIFACT="$OUT_EVID/c12-rust-verification-loop.txt"
C14_ARTIFACT="$OUT_EVID/c14-phase4-schema-fixture.json"
# These two are read-only artifacts referenced from phase5-results/ (not written
# by this script) and always stay under $EVID regardless of --update-evidence.
C13_ARTIFACT="$EVID/c13-parity-ci-run.json"
C16_ARTIFACT="$EVID/c16-divergence-review.md"

STEPS=()
UNPROVED=()
FAILED_STEP=""

print_summary() {
  echo ""
  echo "==================== Phase 5 verification summary ===================="
  for s in "${STEPS[@]}"; do echo "  $s"; done
  if [ -n "$FAILED_STEP" ]; then
    echo "  RESULT: FAIL (first failure: $FAILED_STEP)"
  elif [ ${#UNPROVED[@]} -eq 0 ]; then
    echo "  RESULT: PASS (all executed steps green; no exit criteria left unproven)"
  else
    echo "  RESULT: PASS (all executed steps green; ${#UNPROVED[@]} exit criteria NOT PROVEN, see list)"
  fi
  if [ ${#UNPROVED[@]} -gt 0 ]; then
    echo "  NOT PROVEN BY THIS SCRIPT (a script PASS is not Phase 5 exit approval):"
    for u in "${UNPROVED[@]}"; do echo "    - $u"; done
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

note_unresolved() {
  # $1 = criterion, $2 = reason. Visible in STEPS and in the NOT PROVEN list.
  STEPS+=("UNRESOLVED  $1 - $2")
  UNPROVED+=("$1: $2")
  echo "--- UNRESOLVED: $1 - $2"
}

# Criterion 8 green leg: run the five parity files with the wheel present and
# retain the FULL successful-run output (plus exit code) as an evidence file.
run_native_green() {
  {
    date -u '+#UTC %Y-%m-%dT%H:%M:%SZ'
    echo "# CMD: MEMDIO_PARITY_REQUIRE=1 $PY -m pytest -q ${PARITY_TESTS[*]}"
    echo "# --- successful native run (memdio_rs wheel installed) ---"
  } > "$C8_GREEN_LOG"
  local rc=0
  env MEMDIO_PARITY_REQUIRE=1 "$PY" -m pytest -q "${PARITY_TESTS[@]}" >> "$C8_GREEN_LOG" 2>&1 || rc=$?
  echo "# exit: $rc" >> "$C8_GREEN_LOG"
  cat "$C8_GREEN_LOG"
  return $rc
}

# Criterion 8 red leg: scratch venv without the wheel; nonzero pytest exit is
# the PASS condition. The full pytest output is retained in $C8_RED_LOG.
run_criterion8_red() {
  local venv="$PWD/.venv-scratch-crit8" rc=0
  rm -rf "$venv"
  {
    date -u '+#UTC %Y-%m-%dT%H:%M:%SZ'
    echo "# CMD: MEMDIO_PARITY_REQUIRE=1 $venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py (scratch venv, no memdio_rs wheel)"
    echo "# --- scratch venv setup ---"
  } > "$C8_RED_LOG"
  if ! "$PY" -m venv --clear "$venv" >> "$C8_RED_LOG" 2>&1 \
     || ! "$venv/bin/pip" install -q pytest numpy >> "$C8_RED_LOG" 2>&1; then
    echo "# scratch venv setup FAILED" >> "$C8_RED_LOG"
    cat "$C8_RED_LOG"
    return 1
  fi
  echo "# --- pytest run with native wheel absent (nonzero exit required) ---" >> "$C8_RED_LOG"
  if env MEMDIO_PARITY_REQUIRE=1 "$venv/bin/python" -m pytest -q \
       tests/test_native_python_byte_parity.py >> "$C8_RED_LOG" 2>&1; then
    echo "# red leg unexpectedly PASSED without the native wheel" >> "$C8_RED_LOG"
    cat "$C8_RED_LOG"
    rm -rf "$venv"
    return 1
  else
    rc=$?
  fi
  echo "# red leg exited $rc (nonzero as required, native module absent); output retained" >> "$C8_RED_LOG"
  rm -rf "$venv"
  echo "red leg exited $rc as required; pytest output retained in $C8_RED_LOG"
  return 0
}

# Criterion 12: complete verification loop
# (cargo fmt --check && cargo clippy --all-targets -- -D warnings &&
#  cargo test --locked && cargo machete && cargo deny check), executed from
# memdio-rs. The transcript is recorded to $C12_ARTIFACT with a final
# C12-VERDICT line; the artifact is the proof of record on tool-less hosts.
run_criterion12() {
  local rc=0 part
  {
    date -u '+#UTC %Y-%m-%dT%H:%M:%SZ'
    echo '# CRITERION-12 RUST VERIFICATION LOOP (live run by scripts/phase5_verify.sh)'
    echo '# CMD: (cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)'
    echo '# --- tool versions ---'
    ( cd memdio-rs && rustc --version; cargo --version )
  } > "$C12_ARTIFACT.tmp"
  for part in \
    'cargo fmt --check' \
    'cargo clippy --all-targets -- -D warnings' \
    'cargo test --locked' \
    'cargo machete' \
    'cargo deny check'; do
    {
      echo ""
      echo "== \$ $part"
    } >> "$C12_ARTIFACT.tmp"
    if ( cd memdio-rs && eval "$part" ) >> "$C12_ARTIFACT.tmp" 2>&1; then
      echo "exit: 0" >> "$C12_ARTIFACT.tmp"
    else
      echo "exit: $?" >> "$C12_ARTIFACT.tmp"
      rc=1
    fi
  done
  if [ "$rc" -eq 0 ]; then
    echo "C12-VERDICT: PASS" >> "$C12_ARTIFACT.tmp"
  else
    echo "C12-VERDICT: FAIL" >> "$C12_ARTIFACT.tmp"
  fi
  mv "$C12_ARTIFACT.tmp" "$C12_ARTIFACT"
  tail -n 3 "$C12_ARTIFACT"
  return $rc
}

# Criterion 14: Phase 4 schema compatibility (plans/phase5-exit-criteria.md #14).
# 1. No `aggregate` CLI subcommand in memdio-rs/bench/run_repeats.py.
# 2. For each of the four committed Phase 4 fixtures: the committed
#    postfix-parity-v1 accuracy block passes the five accuracy checks, and the
#    re-aggregation via the pure function run_repeats.aggregate(round_docs)
#    reproduces the committed accuracy block exactly (checks 6 and 7 total per
#    workload; the criterion's seven numbered checks are covered per fixture).
# Evidence: $C14_ARTIFACT.
run_criterion14() {
  "$PY" - "$C14_ARTIFACT" <<'PYEOF'
import glob, json, subprocess, sys
sys.path.insert(0, "memdio-rs/bench")
import run_repeats as rr

out_path = sys.argv[1]
failures = []
report = {"command": "scripts/phase5_verify.sh criterion-14 gate", "fixtures": []}

src = open("memdio-rs/bench/run_repeats.py").read()
if "add_parser(" in src:
    failures.append("run_repeats.py CLI gained a subcommand (add_parser found)")
help_out = subprocess.run(
    [sys.executable, "memdio-rs/bench/run_repeats.py", "--help"],
    capture_output=True, text=True).stdout
if "aggregate" in help_out:
    failures.append("run_repeats.py --help exposes an aggregate subcommand")
for flag in ("--host", "--workload", "--rounds", "--seed", "--gate-dir",
             "--workdir", "--attestation", "--out", "--dry-run", "--selftest"):
    if flag not in help_out:
        failures.append(f"documented CLI flag missing from run_repeats.py --help: {flag}")

fixtures = {
    "phase4-results/mac2/results/short/postfix-parity-mac.json":
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r0*.json",
    "phase4-results/mac2/results/long/postfix-parity-mac.json":
        "phase4-results/mac2/results/long/postfix-timing-mac-long-r0*.json",
    "phase4-results/a37/results/short/postfix-parity-a37.json":
        "phase4-results/a37/results/short/postfix-timing-a37-short-r0*.json",
    "phase4-results/a37/results/long/postfix-parity-a37.json":
        "phase4-results/a37/results/long/postfix-timing-a37-long-r0*.json",
}
for fixture, rounds_glob in fixtures.items():
    doc = json.load(open(fixture))
    rounds = [json.load(open(p)) for p in sorted(glob.glob(rounds_glob))]
    if len(rounds) != 5:
        failures.append(f"{fixture}: expected 5 committed round docs, found {len(rounds)}")
    if doc.get("schema") != "postfix-parity-v1":
        failures.append(f"{fixture}: schema is {doc.get('schema')!r}, not postfix-parity-v1")
    regen = rr.aggregate(rounds)
    entry = {"fixture": fixture, "checks": []}
    def check(name, ok):
        entry["checks"].append({"check": name, "pass": bool(ok)})
        if not ok:
            failures.append(f"{fixture}: {name} FAILED")
    for wname, wblock in sorted(doc.get("workloads", {}).items()):
        acc = wblock.get("accuracy", {})
        pre = f"{wname}: "
        check(pre + 'accuracy.python.status == "PASS"',
              acc.get("python", {}).get("status") == "PASS")
        check(pre + 'accuracy.rust.status == "PASS"',
              acc.get("rust", {}).get("status") == "PASS")
        check(pre + "accuracy.wrong_fraction_max == 0.0",
              acc.get("wrong_fraction_max") == 0.0)
        check(pre + "accuracy.known_divergences == []",
              acc.get("known_divergences") == [])
        check(pre + "accuracy.python.decode_errors_total == 0",
              acc.get("python", {}).get("decode_errors_total") == 0)
        check(pre + "accuracy.rust.decode_errors_total == 0",
              acc.get("rust", {}).get("decode_errors_total") == 0)
        check(pre + "no flat accuracy.decode_errors_total field",
              "decode_errors_total" not in acc)
        rblock = regen.get("workloads", {}).get(wname, {}).get("accuracy", {})
        check(pre + "re-aggregated accuracy block equals committed block",
              rblock == acc)
    report["fixtures"].append(entry)

report["all_pass"] = not failures
report["failures"] = failures
with open(out_path, "w") as fh:
    json.dump(report, fh, indent=2, sort_keys=True)
    fh.write("\n")
if failures:
    print("criterion-14 gate FAILED:")
    for f in failures:
        print("  -", f)
    sys.exit(1)
nchecks = sum(len(e["checks"]) for e in report["fixtures"])
print(f"criterion-14 gate OK: 4 fixtures, no aggregate subcommand, "
      f"{nchecks} accuracy/re-aggregation checks PASS; evidence: {out_path}")
PYEOF
}

echo "Phase 5 local verification subset — $(date -u '+%Y-%m-%dT%H:%M:%SZ')"

run_step "1. golden-generator drift check" \
  $PY memdio-rs/tests/gen_parity_goldens.py --check || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "2. cargo test --locked (memdio-rs)" \
  cargo test --locked --manifest-path memdio-rs/Cargo.toml || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "3. maturin develop --locked (rebuild native wheel)" \
  sh -c 'cd memdio-rs && ../.venv/bin/maturin develop --locked' || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "4. parity pytest (5 files, MEMDIO_PARITY_REQUIRE=1; native-green log: $C8_GREEN_LOG)" \
  run_native_green || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 9, verbatim scope (exit-criteria.md L9). test_*parity*.py expands to
# the native-python and loader parity files; emptiness tested via captured output.
run_step "5. criterion-9 zero-tolerance grep gate (verbatim scope)" \
  sh -c "test -z \"\$(grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs || true)\"" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

run_step "6. parity.yml YAML parse (supporting syntax check; not criterion-13 proof)" \
  $PY -c "import yaml; yaml.safe_load(open('.github/workflows/parity.yml')); print('parity.yml parses')" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 7 — opt-out/fallback leg preserves parity (USE_RUST=0).
run_step "7. criterion-7 opt-out leg (MEMDIO_USE_RUST=0)" \
  env MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 $PY -m pytest -q \
    tests/test_codec_parity_matrix.py tests/test_codec_determinism.py || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi

# Criterion 8 — native-required gate must FAIL when the wheel is absent
# (scratch venv, no memdio_rs wheel installed; nonzero exit is the PASS
# condition). Both legs are retained as evidence files, not /dev/null.
run_step "8. criterion-8 red leg (scratch venv, native absent -> nonzero; red log: $C8_RED_LOG)" \
  run_criterion8_red || true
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

# Criterion 12 — complete Rust verification loop, or the named recorded
# artifact when this host lacks clippy/machete/deny. cargo test alone is not
# criterion-12 proof.
if ( cd memdio-rs && cargo fmt --version >/dev/null 2>&1 \
     && cargo clippy --version >/dev/null 2>&1 \
     && cargo machete --version >/dev/null 2>&1 \
     && cargo deny --version >/dev/null 2>&1 ); then
  run_step "12. criterion-12 rust verification loop (fmt+clippy+test+machete+deny; transcript: $C12_ARTIFACT)" \
    run_criterion12 || true
  if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi
elif [ -f "$C12_ARTIFACT" ] && grep -q '^C12-VERDICT: PASS$' "$C12_ARTIFACT"; then
  echo ""
  echo "criterion-12 tools (clippy/machete/deny) absent on this host; recorded artifact present:"
  STEPS+=("PASS  12. criterion-12 via recorded artifact $C12_ARTIFACT (C12-VERDICT: PASS)")
else
  echo ""
  if [ -f "$C12_ARTIFACT" ]; then
    note_unresolved "criterion 12" \
      "verification tools missing on this host and recorded artifact $C12_ARTIFACT is not all-green (no 'C12-VERDICT: PASS' line); a cargo-test-only pass is not criterion-12 proof"
  else
    note_unresolved "criterion 12" \
      "verification tools missing on this host and no recorded artifact $C12_ARTIFACT; required: cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check"
  fi
fi

# Criterion 13 — CI parity matrix. Structural matrix validation only; the
# proof of record is a recorded successful parity.yml run with every matrix
# job successful, which this local host cannot produce or verify.
run_step "13. parity.yml matrix structure check (supporting only; c13 proof is a recorded CI run)" \
  $PY -c "
import yaml
wf = yaml.safe_load(open('.github/workflows/parity.yml'))
m = wf['jobs']['parity']['strategy']['matrix']
oss = set(m['os']); pys = {str(p) for p in m['python-version']}; rusts = {str(r) for r in m['rust']}
missing = []
if not any('ubuntu' in o for o in oss): missing.append('ubuntu runner')
if not any('macos' in o for o in oss): missing.append('macOS runner')
for v in ('3.11', '3.12', '3.13', '3.14'):
    if v not in pys: missing.append('Python ' + v)
for r in ('0', '1'):
    if r not in rusts: missing.append('MEMDIO_USE_RUST=' + r)
if missing:
    print('parity.yml matrix incomplete, missing:', ', '.join(missing)); raise SystemExit(1)
print('parity.yml matrix covers ubuntu+macos x Python 3.11-3.14 x MEMDIO_USE_RUST 0/1 (%d cells); structural check only' % (len(oss) * len(pys) * len(rusts)))
" || true
if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi
echo ""
if [ -f "$C13_ARTIFACT" ]; then
  echo "criterion 13: recorded CI run present ($C13_ARTIFACT); still requires gh verification that every matrix job succeeded"
  UNPROVED+=("criterion 13: CI evidence required; recorded run $C13_ARTIFACT present but its all-jobs-success status must be verified against gh run list --workflow=parity.yml")
else
  echo "criterion 13: externally pending - no recorded CI run ($C13_ARTIFACT missing); a local YAML parse is not criterion-13 proof"
  UNPROVED+=("criterion 13: CI evidence required; recorded run $C13_ARTIFACT missing (gh run list --workflow=parity.yml --limit 1, all matrix jobs successful, no target silently dropped)")
fi
STEPS+=("EXTERNAL-PENDING  13. criterion-13 CI parity matrix (recorded CI run required)")

# Criterion 14 — Phase 4 schema compatibility via the committed fixtures.
run_step "14. criterion-14 phase-4 schema fixture gate (evidence: $C14_ARTIFACT)" \
  run_criterion14 || true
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

# Criterion 16 — manual code-path divergence review stays manual; the script
# only requires and references its evidence artifact.
echo ""
if [ -s "$C16_ARTIFACT" ] && grep -q 'decisions\.md' "$C16_ARTIFACT"; then
  echo "criterion 16: manual divergence review recorded; evidence referenced: $C16_ARTIFACT"
  STEPS+=("PASS  16. criterion-16 manual divergence review (recorded evidence: $C16_ARTIFACT)")
elif [ -s "$C16_ARTIFACT" ]; then
  note_unresolved "criterion 16" \
    "$C16_ARTIFACT exists but cites no decisions.md entry; every intentional deviation needs an approved decisions.md entry"
else
  note_unresolved "criterion 16" \
    "manual code-path divergence review not recorded; required evidence artifact $C16_ARTIFACT missing (review must tie every intentional deviation to an approved decisions.md entry and Phase 5 evidence)"
fi

print_summary
[ -z "$FAILED_STEP" ]
