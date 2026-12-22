# Review — P5 C13 artifact names FIX (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c13-artifact-names-fix-s25.md` (SHA-256 `b3d9b7de6a93d2de6344d9d3b03a35862a9d2521a6a5e04efe845cbe5085040a`) read-only against the
live 217-line `.github/workflows/parity.yml`, its byte-identical final-snapshot copy, and
`plans/review-work-p5-c13-artifact-names-s25.md`.

## Verified corrections

All six prior required changes are applied: the matrix arithmetic and summary title say 16; the table
has 16 rows with the correct alternating rust values; the macOS footnote covers both rust modes; both
example-list ellipses say 16 cells; and Source now names the actual snapshot/live file paths rather
than calling a nested path a branch. The matrix values, every expanded failure/JUnit artifact name,
both path sets, `failure()`/`always()`, `actions/upload-artifact@v4`, and seven-day retention match
`parity.yml:35-37,199-217`. Exactly two upload steps exist.

## Required changes

1. **Correct both allegedly exact artifact templates** (`work-p5-c13-artifact-names-fix-s25.md:14-17,32-33`).
   The report uses `parity-failure-${matrix.os}-py${matrix.python-version}-rust${matrix.rust}` and
   the analogous JUnit string, but live `parity.yml:203,213` uses GitHub's double-brace expressions:
   `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` and
   `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`. Either copy
   those exact expressions under the “exact, as written” heading or explicitly label the current
   strings as shorthand. The fully expanded 16-row table is already correct.
2. **Correct the matrix/environment causality and red-leg description** (`:78`). Live
   `parity.yml:108` sets `MEMDIO_USE_RUST: ${{ matrix.rust }}`; the matrix cell drives the
   environment variable, not the reverse. `MEMDIO_PARITY_REQUIRE: "1"` is set for Parity pytest at
   `:105-108`, while the native-required red-leg step is selected separately by its exact one-cell
   `if` at `:120-122` (Ubuntu, Python 3.11, rust=0). Rewrite the note to preserve those distinct
   roles rather than saying the variable drives the rust cell or that the environment value triggers
   the red-leg step.

No source, workflow, snapshot, plan, or Git state was modified; no workflow, test, or benchmark was
run. This review file is the only file written.
