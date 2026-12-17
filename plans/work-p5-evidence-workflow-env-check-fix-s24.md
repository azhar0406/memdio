# WORK — P5 evidence workflow env check, FIX (session 24)

**Task:** resolve the two required changes in
`plans/review-work-p5-evidence-workflow-env-check-s24.md` (CHANGES_REQUESTED) on
`plans/work-p5-evidence-workflow-env-check-s24.md`: correct E1's endpoint-field claim and
make the red-leg env/flags table exact. This file supersedes the earlier env check where
they differ.

**Mode:** READ-ONLY. Only this fix file was written. No workflow/source/evidence edit, no CI
query, no Git mutation, no benchmark. Read-only inspection of `parity.yml`, the retained raw
JSON responses, and existing plan files.

**Capture:** 2026-12-17T10:20Z · branch `phase5-parity` ·
HEAD `97c5c8ca6181d8ee9cc3cec29737414a9c9d7f57` (shared worktree) ·
Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64.

**Verdict:** E1's endpoint-field rationale was factually wrong and is corrected below; the
fix2 attempt-endpoint acceptance rule stands. The red-leg env/flags table is now exact.
C16/C13 dispositions are unchanged.

---

## 0. Review required changes → disposition

| Review RC | Required outcome | Where addressed | Status |
|---|---|---|---|
| **RC1** — correct E1 endpoint-field claim | Replace the false statement that only the attempt endpoint returns per-job `run_attempt` with the retained raw evidence (run-level `/actions/runs/<RUN_ID>/jobs` responses in `/tmp/opencode/c13post/jobs-*.json` expose `run_attempt: 1` on every inspected job in all nine responses); keep fix2's attempt-endpoint acceptance rule and correct the rationale and "no factual contradiction" conclusion | §5 E1, §5 conclusion | **Addressed** |
| **RC2** — make red-leg env table exact | Record `HOME="$RED_HOME"` on locator, red, negative and positive; `-u PYTHONPATH -u MEMDIO_USE_RUST` on all four; negative additionally `-u MEMDIO_PARITY_REQUIRE`; locator/red/negative use scratch `"$RED_VENV/bin/python"` while positive returns to `$WORKSPACE` and uses the verified matrix `python` | §3 | **Addressed** |

---

## 1. Criterion 13 requirement

`plans/phase5-ci-evidence-plan.md:36`: "CI parity matrix green on every claimed target —
parity.yml, all 16 jobs green, job list dump proves no silent target drop". Evidence:
`c13-parity-ci-run.json` and `ci/<run-id>/matrix-jobs.json`.

## 2. Matrix cells (`parity.yml` L13-14, L32-37)

- `os` ∈ {`ubuntu-latest`, `macos-latest`} × `python-version` ∈ {`3.11`, `3.12`, `3.13`,
  `3.14`} × `rust` ∈ {`"0"`, `"1"`} = **16 cells**, `fail-fast: false`.
- Job id `parity`; display name
  `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`.
- `rust` is the `MEMDIO_USE_RUST` value, not a Rust compiler selector.

## 3. Exact env/flags per step

| Step | Exact env / flags |
|---|---|
| `Set up Rust` (L47-50) | `dtolnay/rust-toolchain@stable` with `toolchain: "1.85.0"` |
| `Parity pytest` (L105-118) | `env:` `MEMDIO_PARITY_REQUIRE: "1"`, `MEMDIO_USE_RUST: ${{ matrix.rust }}`; `pytest -q` on four files: `tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`; `-k "not test_c6_1mib"`; `--junitxml="$PWD/junit.xml" 2>&1 \| tee "$PWD/pytest-logs/parity-pytest.log"` |
| `Native-required gate (red leg)` (L120-197, only `ubuntu-latest` py3.11 rust=0) | See exact per-control table below. |
| `Golden vector check` (L91-96) | `python memdio-rs/tests/gen_parity_goldens.py --check 2>&1 \| tee "$PWD/pytest-logs/golden-check.log"` |
| `Rust byte parity` (L98-103) | `(cd memdio-rs && cargo test --locked --test byte_parity) 2>&1 \| tee "$PWD/pytest-logs/rust-byte-parity.log"` |

"Strict" is the checker's flag (`--strict`), not a parity.yml env; parity.yml has no strict
flag. The native-required gate is `MEMDIO_PARITY_REQUIRE=1`.

### 3.1 Red-leg setup (L125-137)

```bash
WORKSPACE="$PWD"
LOG_DIR="$WORKSPACE/pytest-logs"
mkdir -p "$LOG_DIR"
RED_SRC="/tmp/parity-red-src"
RED_VENV="/tmp/parity-empty"
RED_HOME="/tmp/parity-red-home"
rm -rf "$RED_SRC" "$RED_VENV" "$RED_HOME"
mkdir -p "$RED_SRC" "$RED_HOME"
cp -a memdio memdio_rs tests pyproject.toml "$RED_SRC/"
python -m venv --clear "$RED_VENV"
"$RED_VENV/bin/pip" install -q pytest numpy reedsolo
cd "$RED_SRC"
```

### 3.2 Exact env/flags/interpreter for the four red-leg controls

| Control (lines) | Working dir / interpreter | Exact `env` invocation | Exact pytest/stdin target | Expected outcome / outputs |
|---|---|---|---|---|
| **Locator** (L140-147) | `cd "$RED_SRC"`; scratch `"$RED_VENV/bin/python" -` (stdin script) | `env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME"` | stdin `from tests._parity_native import find_extension; found = find_extension(); print(...); assert found is None, found` | `find_extension() -> None` asserted; `"$LOG_DIR/red-leg-locator.log"` |
| **Red** (L151-166) | `cd "$RED_SRC"`; scratch `"$RED_VENV/bin/python" -m pytest` | `env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME" MEMDIO_PARITY_REQUIRE=1` | `-q "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5" --junitxml="$LOG_DIR/red-leg-junit.xml"` (stdout/stderr to `red-leg.log`) | rc **1**; log contains `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`, `ERROR at setup of test_zlib_stream_c0_c5`; not `ERROR collecting` or `ModuleNotFoundError`; `red-leg-junit.xml` |
| **Negative** (L170-182) | `cd "$RED_SRC"`; scratch `"$RED_VENV/bin/python" -m pytest` | `env -u PYTHONPATH -u MEMDIO_USE_RUST -u MEMDIO_PARITY_REQUIRE HOME="$RED_HOME"` | `-q "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5"` (stderr/stdout to `red-leg-negative-control.log`; no `--junitxml`) | rc **0**; `grep -qi "skipped"`; not `ERROR collecting` or `ModuleNotFoundError` |
| **Positive** (L185-197) | `cd "$WORKSPACE"`; verified matrix **`python` -m pytest** (not scratch venv) | `env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME" MEMDIO_PARITY_REQUIRE=1` | `-q "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5"` (stdout/stderr to `red-leg-positive-control.log`; no `--junitxml`) | rc **0**; `grep -q "1 passed"` |

Verbatim commands from `parity.yml:139-197` (all four controls; `set +e`/`rc`/`test`/`grep`
checks remain in the workflow):

```bash
# Locator (in $RED_SRC)
env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME" \
  "$RED_VENV/bin/python" - <<'PY' 2>&1 | tee "$LOG_DIR/red-leg-locator.log"
from tests._parity_native import find_extension

found = find_extension()
print(f"isolated locator find_extension() -> {found!r}")
assert found is None, found
PY

# Red leg (in $RED_SRC)
env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME" MEMDIO_PARITY_REQUIRE=1 \
  "$RED_VENV/bin/python" -m pytest -q \
  "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5" \
  --junitxml="$LOG_DIR/red-leg-junit.xml" \
  > "$LOG_DIR/red-leg.log" 2>&1

# Negative control (in $RED_SRC)
env -u PYTHONPATH -u MEMDIO_USE_RUST -u MEMDIO_PARITY_REQUIRE HOME="$RED_HOME" \
  "$RED_VENV/bin/python" -m pytest -q \
  "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5" \
  > "$LOG_DIR/red-leg-negative-control.log" 2>&1

# Native-present positive control (back in $WORKSPACE)
cd "$WORKSPACE"
env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME" MEMDIO_PARITY_REQUIRE=1 \
  python -m pytest -q \
  "tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5" \
  > "$LOG_DIR/red-leg-positive-control.log" 2>&1
```

Summary of required env distinctions (explicit):

- `HOME="$RED_HOME"` is set on **all four** controls (locator, red, negative, positive).
- `-u PYTHONPATH -u MEMDIO_USE_RUST` applies to **all four** controls.
- Only the **negative** control additionally unsets `MEMDIO_PARITY_REQUIRE`
  (`-u MEMDIO_PARITY_REQUIRE`); red and positive set `MEMDIO_PARITY_REQUIRE=1`.
- Locator, red and negative use the scratch interpreter `"$RED_VENV/bin/python"` in
  `$RED_SRC`; positive `cd`s to `$WORKSPACE` and uses the verified matrix `python`.
- Only red writes `--junitxml="$LOG_DIR/red-leg-junit.xml"`; none of the other three writes a
  JUnit file.

## 4. Artifact paths/names and retention (L199-217)

| Upload | Condition | Name | Paths | Retention |
|---|---|---|---|---|
| `Upload artifacts on failure` | `if: failure()` | `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` | `tests/parity_vectors/`, `pytest-logs/` | 7 days |
| `Upload test results and logs` | `if: always()` | `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` | `junit.xml`, `pytest-logs/` | 7 days |

Per-cell logs: `golden-check.log`, `rust-byte-parity.log`, `parity-pytest.log`; the five
red-leg files (`red-leg-locator.log`, `red-leg.log`, `red-leg-junit.xml`,
`red-leg-negative-control.log`, `red-leg-positive-control.log`) only in ubuntu py3.11 rust=0.
7 days is the actual retention; the 90-day evidence-policy requirement remains an open gap.

## 5. Discrepancies with `work-p5-c13-capture-acceptance-fix2-s24.md`

| # | fix2 says | `parity.yml` / retained evidence says | Assessment |
|---|---|---|---|
| E1 | `matrix-jobs.json` is the exact bytes of `/actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100`; the run-level `/jobs` is supplemental only; fix2's rationale says the attempt endpoint is "the only jobs endpoint that returns `run_attempt` per job" (`plans/work-p5-c13-capture-acceptance-fix2-s24.md:19-34`, esp. `:20-21`) | Both endpoints exist. Retained raw **run-level** `/actions/runs/<RUN_ID>/jobs` responses in `/tmp/opencode/c13post/jobs-*.json` contain `run_attempt: 1` on every inspected job across all **nine** responses (`jobs-49016910833.json`, `jobs-49016910869.json`, `jobs-49016911088.json`, `jobs-50010370698.json`, `jobs-50010370720.json`, `jobs-50010370782.json`, `jobs-50010727122.json`, `jobs-50010727197.json`, `jobs-50010727234.json`; each retained file has one job plus `total_count` 3/12/16, and that job's `run_attempt` is `1` in all nine) | **E1 rationale contradicted; acceptance rule preserved.** For E1, fix2's sentence "the only jobs endpoint that returns `run_attempt` per job" is **false**: the run-level job response also carries `run_attempt` per job. The attempt endpoint is still required to select and bind the jobs list to the selected attempt and avoid rerun ambiguity, **not** because run-level lacks `run_attempt`. Fix2's acceptance rule (attempt endpoint is the sole authoritative `matrix-jobs.json`; run-level stored only as `supplemental/run-jobs-<RUN_ID>.json`; binding/fail-closed rules) stands; only the rationale and the discrepancy conclusion are corrected here. |
| E2 | Four-module JUnit coverage "in every cell" | `-k "not test_c6_1mib"` deselects only that test; all four files are passed in every cell | **Consistent**, but a module with all tests deselected/skipped would fail the acceptance even though the workflow ran it; acceptable as a fail-closed rule |
| E3 | `N = 34 + S + R` with probes 2 and 16 raw logs | Red-leg files are inside the `junit-*` artifact; raw logs are one per job | **Consistent** |
| E4 | 7-day retention recorded, 90-day gap open | `retention-days: 7` | **Consistent** |
| E5 | Red-leg JUnit `errors >= 1`, `failures == 0` | `red-leg-junit.xml` comes from a setup `ERROR`, which ElementTree records as an `error` element | **Consistent** |
| E6 | `parity-pytest.log` skipped count must match JUnit skipped | `-k "not test_c6_1mib"` deselects rather than skips; deselected tests are not in JUnit and not counted as skipped | **Consistent** if deselected ≠ skipped is understood; the doc says "expected skips (e.g. test_c6_1mib deselected)" — imprecise wording (deselection is not a skip) |
| E7 | Positive control expects `1 passed` | L197 `grep -q "1 passed"` | **Consistent** |
| E8 | Negative control `flag-unset control pytest exit code: 0` and `skipped` | L170-181 `test "$neg_rc" -eq 0`, `grep -qi skipped` | **Consistent** |

**Corrected conclusion:** the earlier blanket statement "No factual contradiction was found
between fix2 and the workflow" is **withdrawn**. E1's rationale was factually contradicted by
the retained run-level JSON responses (they do expose per-job `run_attempt`); E1 is corrected
above while preserving fix2's attempt-endpoint acceptance rule. With E1 corrected and the red-
leg env table exact, E2–E8 and the workflow/matrix/artifact facts remain consistent. The only
remaining wording issue is E6 (`test_c6_1mib` is **deselected**, not skipped).

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-evidence-workflow-env-check-fix-s24.md` | This fix (new; only write) |
| `.github/workflows/parity.yml`, `plans/work-p5-evidence-workflow-env-check-s24.md`, `plans/review-work-p5-evidence-workflow-env-check-s24.md`, `plans/work-p5-c13-capture-acceptance-fix2-s24.md`, `plans/phase5-ci-evidence-plan.md`, `/tmp/opencode/c13post/jobs-*.json` | Read only |

Read-only. No workflow edit, no CI query, no tests, no benchmark, no Git mutation.
