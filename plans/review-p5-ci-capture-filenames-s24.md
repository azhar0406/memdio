# Review — P5 CI capture filename cross-check (developer 14e5352a), s24

**Verdict: APPROVED.** Every filename, artifact pattern, line citation, and verdict in the
cross-check reproduces against the live workflow, recipe, evidence plan, and exit criteria. No
defects found.

## The workflow contract verifies

- `parity.yml`: job `parity` with display name `${{ matrix.os }} py${{ matrix.python-version }}
  rust=${{ matrix.rust }}` (L27–35); matrix = 2 OS × 4 Python × 2 Rust = 16 ✓.
- **junit artifact** `junit-<os>-py<version>-rust<mode>`: `if: always()`, `junit.xml` + `pytest-logs/`,
  `retention-days: 7` (L209–217) ✓.
- **failure artifact** `parity-failure-<os>-py<version>-rust<mode>`: `if: failure()`,
  `tests/parity_vectors/` + `pytest-logs/`, `retention-days: 7` (L199–207) ✓.
- Log paths cited (golden-check L96, rust-byte-parity L103, parity-pytest L105–118, red-leg
  L120–197) ✓; retention at L207/L217 ✓. The cross-check's "no literal artifact-name/path mismatch"
  holds: the recipe's `junit-*`/`parity-failure-*` patterns use the same axes and template.

## The recipe and plan cites verify

- Recipe: `OUT_JSON='phase5-results/c13-parity-ci-run.json'` (:38), sidecar (:74), jobs
  (:142–168/:198), inventory (:221–266/:347), 16-name validation (:181–188/:299–305), matrix
  axes (:12–15/:153–158), `_archives` cp (:217), expected-files table (:364) — all resolve ✓.
- Evidence plan: name pattern `.{txt,json}` (:17), C13 row with `c13-parity-ci-run.json` (:36,66),
  naming summary (:52–70, sidecar `.txt` absent, `artifact-inventory.json` absent), `gh run view
  --json jobs` (:85–87), c4 local-only filenames (:27,57), 90-day retention (:10–13, :83–84) ✓.
- Exit criteria: c4 local-only proof (:8), c13 matrix-green proof (:17) ✓.
- The documentation-gap verdicts are fair: the sidecar and inventory are real recipe outputs not
  individually named in the C13 row/summary, and the REST producer vs `gh run view` difference is
  real — while the central "no filename mismatch" claim stands ✓.
- Retention 7d (workflow) vs 90d (plan) is correctly labelled a policy mismatch, not a filename
  one, with the recipe's own flag (:34, :371) quoted ✓.

## Mode and scope are honest

- `parity.yml` is clean in `git status` and its last commit (`dfdef82`, 08:28:07Z) predates the
  audit — "pre-existing workflow modification left untouched" ✓. No CI triggered ✓.
- The scope statement (filename/path cross-check only; no CI-success or criterion-completion claim)
  is correct and the closing paragraph re-states it ✓.

*Read-only review: workflow, recipe, evidence plan, and exit criteria re-read; every cited line
spot-checked; no edits, no git mutations.*
