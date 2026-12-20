# Phase 5 C13 Stage B capture task (s33)

**Task:** Finish C13 evidence capture for Parity run `50458577521` and publish atomically only if every recipe gate passes.

**Run tuple:** run id `50458577521`, attempt `1`, SHA `788ce2c4bcb543b22ade3d06d7262cb0febc92bd`, branch `phase5-parity`, workflow `.github/workflows/parity.yml`, 16/16 jobs completed/success, 16 `junit-*` artifacts.

**Read first:**
- `plans/work-p5-c13-capture-recipe-s24.md` sections 4-7
- `plans/work-p5-c13-capture-acceptance-fix3-s24.md`
- `plans/work-p5-c13-capture-blocked-run50458577521-s24.md`
- `phase5-results/ci/.staging-50458577521/capture-status.json` and `selection.json`

**Staging:** continue in the existing unique staging directory `phase5-results/ci/.staging-50458577521/`; verify its hashes and request manifest first. Do not overwrite existing final files.

**Credential:** read-only token is in `/home/node/tmp/opencode/.gh_token_memdio` (mode 600, outside repo). Load it only into an in-memory environment variable; **never print, copy, log, or write the token value** into any repo file, plan, header, evidence file, or output.

**Stage B steps (fail-closed per recipe):**
1. Perform one representative artifact download probe to a disposable staging path using the authenticated header; require valid HTTP status, safe redirect, ZIP content-type and valid ZIP; stop on any error.
2. Download all 16 `junit-*` archives using the selected-run artifact listing `archive_download_url`; save under `_archives/` with record of archive SHA-256; extract without overwrite into `artifacts/<cell>/`.
3. Validate every extracted `junit.xml`: parseable root `testsuite` or `testsuites`, `tests > 0`, `failures == 0`, `errors == 0`; require readable nonempty `pytest-logs/` content per cell. Record all extracted files size + SHA-256.
4. Fetch real raw logs for all 16 job ids via `GET https://api.github.com/repos/azhar0406/memdio/actions/jobs/<job_id>/logs` with auth; save nonempty bodies to `job-logs/<job>.log` with job id/name mapping.
5. Append request manifest entries with method, URL, UTC time, HTTP status, headers file, body path, byte count and exact response-byte SHA-256; preserve auth-free headers. Update `response-sha256.json`, inventory and machine-check outputs.
6. Run all recipe section 6 and fix3 acceptance checks, including secret scan (zero token values anywhere). Preflight that `phase5-results/ci/50458577521/`, `phase5-results/c13-parity-ci-run.json`, and `.txt` do not exist.
7. Only if every predicate passes: atomically rename staging to `phase5-results/ci/50458577521/` and atomically write `phase5-results/c13-parity-ci-run.json` and `.txt` per recipe section 7.
8. If any predicate fails: keep staging, publish nothing, write a short blocked note naming the exact predicate.

**Acceptance check:** final JSON/.txt and run directory exist with 16 raw job logs and 16 required junit artifacts; hashes recompute; secret scan clean. Report done with paths and sha256s, or blocked with exact predicate.
