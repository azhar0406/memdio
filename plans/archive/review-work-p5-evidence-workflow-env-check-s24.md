# Review — P5 evidence workflow env check (s24)

**Verdict: CHANGES_REQUESTED.** The 16-cell matrix, primary pytest flags, artifact names/paths and seven-day retention match `parity.yml`; two claims in the “exact” env/discrepancy audit need correction.

## Required changes

1. **Correct E1's endpoint-field claim** (`plans/work-p5-evidence-workflow-env-check-s24.md:42`). It is false that “only the attempt endpoint returns per-job `run_attempt`.” The retained raw **run-level** `/actions/runs/<RUN_ID>/jobs` responses in `/tmp/opencode/c13post/jobs-*.json` contain `run_attempt: 1` on every inspected job (all nine responses). The attempt-specific endpoint is required to select and bind the jobs list to the selected attempt and to avoid rerun ambiguity, not because the run-level job schema lacks `run_attempt`. Preserve fix2's attempt-endpoint acceptance rule while correcting this rationale and the “no factual contradiction” conclusion.
2. **Make the red-leg env table actually exact** (`:17–24`). The red-leg step also sets `HOME="$RED_HOME"` on locator, red, negative and positive controls; unsets `PYTHONPATH` and `MEMDIO_USE_RUST` on all four; and the negative control additionally unsets `MEMDIO_PARITY_REQUIRE`. The red/locator/negative commands use the scratch interpreter `"$RED_VENV/bin/python"`, while the positive control returns to `$WORKSPACE` and uses the verified matrix `python`. Record these omitted variables and interpreter distinctions (or include the verbatim commands), rather than presenting the current abbreviated entries as the exact env/flags.

## What verifies

- Matrix = 2 OS × 4 Python versions × 2 `MEMDIO_USE_RUST` values = **16**, `fail-fast: false`, job id `parity`, and the display-name template match.
- Toolchain `1.85.0`, four pytest modules, `MEMDIO_PARITY_REQUIRE=1`, `MEMDIO_USE_RUST=${{ matrix.rust }}`, `-k "not test_c6_1mib"`, and `--junitxml="$PWD/junit.xml"` match. E6 correctly distinguishes deselection from skipping.
- `parity-failure-*` uploads `tests/parity_vectors/` and `pytest-logs/` on failure; `junit-*` uploads `junit.xml` and `pytest-logs/` always; both retain seven days. The 90-day policy gap remains open. Golden/Rust/parity log paths, the five red-leg files, request-budget interpretation, and positive/negative control expectations otherwise match.

Read-only review of workflow, plan and retained raw JSON; no CI query, tests, benchmarks, edits or Git mutations.
