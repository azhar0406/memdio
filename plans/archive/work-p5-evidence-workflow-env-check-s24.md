# WORK — P5 evidence workflow env check (session 24)

**Task:** list the exact env/flags, matrix cells, artifact paths/names and retention required for evidence capture from `.github/workflows/parity.yml` and criterion 13, and note discrepancies with `plans/work-p5-c13-capture-acceptance-fix2-s24.md`.
**Mode:** READ-ONLY. No workflow or source edit, no CI query, no Git mutation.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Criterion 13 requirement

`plans/phase5-ci-evidence-plan.md:36`: "CI parity matrix green on every claimed target — parity.yml, all 16 jobs green, job list dump proves no silent target drop". Evidence: `c13-parity-ci-run.json` and `ci/<run-id>/matrix-jobs.json`.

## 2. Matrix cells (parity.yml L13-14, L34-37)

- `os` ∈ {`ubuntu-latest`, `macos-latest`} × `python-version` ∈ {`3.11`, `3.12`, `3.13`, `3.14`} × `rust` ∈ {`"0"`, `"1"`} = **16 cells**, `fail-fast: false`.
- Job id `parity`; display name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`.
- `rust` is the `MEMDIO_USE_RUST` value, not a Rust compiler selector.

## 3. Exact env/flags per step

| Step | Env / flags |
|---|---|
| `Set up Rust` (L47-50) | `dtolnay/rust-toolchain@stable` with `toolchain: "1.85.0"` |
| `Parity pytest` (L105-112) | `MEMDIO_PARITY_REQUIRE: "1"`, `MEMDIO_USE_RUST: ${{ matrix.rust }}`; `pytest -q` on four files: `tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`; `-k "not test_c6_1mib"`; `--junitxml="$PWD/junit.xml"` |
| Red leg (L120-197, only ubuntu py3.11 rust=0) | Locator: `env -u PYTHONPATH -u MEMDIO_USE_RUST`, asserts `find_extension() is None`. Red: `MEMDIO_PARITY_REQUIRE=1`, expects rc 1 + `red-leg-junit.xml`. Negative control: `-u MEMDIO_PARITY_REQUIRE`, expects rc 0 + `skipped`. Positive control: `MEMDIO_PARITY_REQUIRE=1` in the matrix interpreter, expects rc 0 + `1 passed`. |
| `Golden vector check` | `python memdio-rs/tests/gen_parity_goldens.py --check` → `pytest-logs/golden-check.log` |
| `Rust byte parity` | `cargo test --locked --test byte_parity` → `pytest-logs/rust-byte-parity.log` |

"Strict" is the checker's flag (`--strict`), not a parity.yml env; parity.yml has no strict flag. The native-required gate is `MEMDIO_PARITY_REQUIRE=1`.

## 4. Artifact paths/names and retention (L199-217)

| Upload | Condition | Name | Paths | Retention |
|---|---|---|---|---|
| `Upload artifacts on failure` | `if: failure()` | `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` | `tests/parity_vectors/`, `pytest-logs/` | 7 days |
| `Upload test results and logs` | `if: always()` | `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` | `junit.xml`, `pytest-logs/` | 7 days |

Per-cell logs: `golden-check.log`, `rust-byte-parity.log`, `parity-pytest.log`; the five red-leg files only in ubuntu py3.11 rust=0. 7 days is the actual retention; the 90-day evidence-policy requirement remains an open gap.

## 5. Discrepancies with `work-p5-c13-capture-acceptance-fix2-s24.md`

| # | fix2 says | parity.yml / fix3 evidence says | Assessment |
|---|---|---|---|
| E1 | `matrix-jobs.json` is the exact bytes of `/actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100`; the run-level `/jobs` is supplemental only | Both endpoints exist; only the attempt endpoint returns per-job `run_attempt` | **Consistent** with fix3, which also uses the attempt endpoint. No discrepancy; it supersedes the older run-level rule in `work-p5-c13-capture-acceptance-s24.md`. |
| E2 | Four-module JUnit coverage "in every cell" | `-k "not test_c6_1mib"` deselects only that test; all four files are passed in every cell | **Consistent**, but a module with all tests deselected/skipped would fail the acceptance even though the workflow ran it; acceptable as a fail-closed rule |
| E3 | `N = 34 + S + R` with probes 2 and 16 raw logs | Red-leg files are inside the `junit-*` artifact; raw logs are one per job | **Consistent** |
| E4 | 7-day retention recorded, 90-day gap open | retention-days 7 | **Consistent** |
| E5 | Red-leg JUnit `errors >= 1`, `failures == 0` | `red-leg-junit.xml` comes from a setup `ERROR`, which ElementTree records as an `error` element | **Consistent** |
| E6 | `parity-pytest.log` skipped count must match JUnit skipped | `-k "not test_c6_1mib"` deselects rather than skips; deselected tests are not in JUnit and not counted as skipped | **Consistent** if deselected ≠ skipped is understood; the doc says "expected skips (e.g. test_c6_1mib deselected)" — imprecise wording (deselection is not a skip) |
| E7 | Positive control expects `1 passed` | L197 `grep -q "1 passed"` | **Consistent** |
| E8 | Negative control `flag-unset control pytest exit code: 0` and `skipped` | L170-181 `test "$neg_rc" -eq 0`, `grep -qi skipped` | **Consistent** |

No factual contradiction was found between fix2 and the workflow. The only wording issue is E6: `test_c6_1mib` is **deselected**, not skipped.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-evidence-workflow-env-check-s24.md` | This check (new) |
| `.github/workflows/parity.yml`, `plans/work-p5-c13-capture-acceptance-fix2-s24.md`, `plans/phase5-ci-evidence-plan.md` | Read only |

Read-only. No workflow edit, no CI query, no Git mutation.
