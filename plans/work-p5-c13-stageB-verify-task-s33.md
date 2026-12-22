# Independent verification task — Phase 5 C13 evidence (s33)

**Goal:** Independently verify the published C13 evidence against `plans/work-p5-c13-capture-recipe-s24.md` §6 and `plans/work-p5-c13-capture-acceptance-fix3-s24.md`; produce `plans/review-c13-parity-ci-run-s33.md` with explicit verdict APPROVED or CHANGES_REQUESTED.

**Inputs (read-only; do not edit evidence or plans):**
- `phase5-results/c13-parity-ci-run.json`
- `phase5-results/c13-parity-ci-run.txt`
- `phase5-results/ci/50458577521/` (run directory: matrix-jobs.json, raw responses/headers, requests.jsonl, response-sha256.json, artifact-inventory.json, artifact archives, extracted junit/pytest logs, 16 job-logs)
- `plans/work-p5-c13-capture-recipe-s24.md` §6-§7 and `plans/work-p5-c13-capture-acceptance-fix3-s24.md`

**Verify by re-deriving from disk (do not trust stored booleans):**
1. Run tuple binding: repository, run id `50458577521`, attempt 1, full SHA `788ce2c4bcb543b22ade3d06d7262cb0febc92bd`, branch `phase5-parity`, workflow `.github/workflows/parity.yml`, status completed/success; no staging dir remains; final run dir and JSON/.txt agree.
2. 16 unique canonical matrix jobs, all completed/success, step contract; 16 junit-* artifacts and 16 raw `job-logs/*.log` nonempty; each artifact has parseable `junit.xml` with tests>0, failures=0, errors=0 and readable nonempty `pytest-logs/`.
3. Recompute every response/file/archive/extracted inventory SHA-256 and byte count from disk; confirm requests.jsonl, response-sha256.json, artifact-inventory.json, JSON and sidecar agree; confirm independent torn/no-clobber publication.
4. Run secret scan for credential/token values over evidence/staging/final files; must be clean.
5. Check recipe §6 acceptance gates and fix3 acceptance requirements; record exact commands/results/hashes in review.

**Output:** write only `plans/review-c13-parity-ci-run-s33.md` with verdict, findings, commands and hashes. Acceptance: review file exists with explicit verdict and live evidence. Report done with verdict/path or blocked with exact failing predicate.
