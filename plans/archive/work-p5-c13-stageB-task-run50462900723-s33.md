# Phase 5 C13 — corrected Stage A+B capture task (run 50462900723, s33)

**Owner:** single developer only. No other worker may touch this staging directory or the final C13 paths. A prior concurrent capture for run `50458577521` produced invalid evidence; do not repeat it.

## Run tuple / approval
- Repository `azhar0406/memdio`, workflow `.github/workflows/parity.yml` (Parity), branch `phase5-parity`, event `push`.
- Selected run `50462900723`, attempt `1`, full SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`.
- Approved expected SHA record: `plans/work-p5-c13-expected-sha-50462900723-s33.md`.
- Run observed completed/success with 16/16 matrix jobs success; re-verify fresh from API and bind selection before trusting.

## Required reading (follow exactly)
- `plans/work-p5-c13-capture-recipe-s24.md` §§1–8 (especially §§4, 5, 6, 7)
- `plans/work-p5-c13-capture-acceptance-fix3-s24.md` (all acceptance requirements)
- `plans/work-p5-c13-capture-acceptance-fix2-s24.md` and `plans/work-p5-c13-capture-acceptance-s24.md` where referenced by the recipe
- `plans/work-p5-c13-stageB-blocked-s33.md` (defects found in prior published evidence)

## Credential handling
Read-only GitHub token is in `/home/node/tmp/opencode/.gh_token_memdio` (mode 600, outside repo). Load it only into an in-memory process environment variable (for example `GH_TOKEN="$(cat /home/node/tmp/opencode/.gh_token_memdio)" python3 ...`). Never print, log, echo, pass as a command-line argument, save, or copy the token value into any repository file, plan, header file, requests manifest, evidence file, shell history, or output. Any headers stored must be auth-free.

## Staging and publication boundary
- Work ONLY under fresh `phase5-results/ci/.staging-50462900723/`. Do not create, modify, overwrite, move, or inspect-and-edit the existing published paths `phase5-results/ci/50458577521/`, `phase5-results/c13-parity-ci-run.json`, or `phase5-results/c13-parity-ci-run.txt`.
- Perform the complete capture and all checks in staging. **Do not publish** in this task; a separate decision governs quarantine/publication of prior invalid evidence. Report done when staging is complete and every gate passes (or report blocked with exact failing predicate and leave staging fail-closed).

## Stage A requirements (fresh)
1. Record UTC start, repository/branch, exact commands and tool versions; fetch fresh `/rate_limit`, workflow runs page, workflow-at-SHA, jobs pages, artifacts page, and preserve raw bodies + headers.
2. Fail-closed selection: globally newest Parity run on branch `phase5-parity` must be completed/success, event `push`, attempt >=1, full SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`; reject incomplete/ambiguous pages or older fallback.
3. Validate exact 16 canonical matrix cell names, unique positive integer job ids, 16/16 jobs completed/success, attempt/run/SHA binding, step contract.
4. Validate exact 16 `junit-*` artifacts, names/cell mapping, unique artifact ids, retention 7 days, none expired; record artifact ids and each artifact's exact `archive_download_url`.
5. Compute request budget from enumerated calls and require sufficient rate-limit remaining; record before/after remaining.

## Stage B requirements (fresh authenticated capture)
1. One representative artifact ZIP download probe to a disposable path under staging (`probe/`) using auth; require safe redirect/status, ZIP content-type/valid ZIP, nonempty; stop fail-closed on any error. Preserve probe response/headers.
2. Download all 16 artifact archives using each artifact's **exact `archive_download_url` from the artifacts API response (artifact id URL, never a job id URL)**. Save archives under `_archives/`; record exact request URL, HTTP status, headers path, body path, byte count and SHA-256; save all auth-free response headers.
3. Extract each archive without overwrite into `artifacts/<canonical-cell>/` using safe extraction (reject absolute paths, traversal, symlinks, encrypted entries, duplicates). Validate each required `junit.xml`: parseable testsuite/testsuites root, `tests > 0`, `failures == 0`, `errors == 0`; validate readable nonempty `pytest-logs/` content. Record file size and SHA-256 for every extracted file.
4. Fetch real raw job logs for all 16 job ids with `GET https://api.github.com/repos/azhar0406/memdio/actions/jobs/<job_id>/logs` using auth. Save each nonempty response to `job-logs/<canonical-cell>.log` with job id/name/cell mapping; record URL, status, bytes, SHA-256 and auth-free headers. Do not substitute artifact/pytest contents or concatenated logs.
5. Preserve full provenance: `raw/` responses, `headers/`, `requests.jsonl` (method, exact URL, UTC, HTTP status, headers path, body/archive/log path, byte count, response-byte SHA-256), `response-sha256.json`, `artifact-inventory.json`, `matrix-jobs.json`, selection record, workflow file at SHA, probe record, budget record, and check outputs.

## Required machine checks (all must pass before done)
- Re-derive every manifest/file/archive/extracted hash and byte count from disk; zero mismatches.
- Verify every archive manifest URL equals the artifact's API `archive_download_url` and artifact id (not job id); verify all 16 artifacts/logs/jobs present and unique.
- Run full secret scan over all staging files for token/credential strings; zero matches. Ensure headers/manifests contain no Authorization header or token.
- Run every recipe §6 and fix3 acceptance check and save machine-readable check results under staging `checks/` (including Stage A cardinality/selection, Stage B probe, budget, archive/log/junit validation, response audit, secret scan, acceptance summary).
- No-partial-fail rule: any failed predicate stops capture, publishes nothing, preserves staging, and reports blocked with exact predicate.

## Acceptance check / report
Writing only to staging (`phase5-results/ci/.staging-50462900723/` plus a short report file if needed); no final evidence paths touched. Acceptance: complete staging with all checks PASS, 16 archives extracted/validated, 16 real raw job logs nonempty, hashes re-derived, secret scan clean. Report done with staging path, counts, key hashes, and verification commands, or blocked with exact failing predicate.
