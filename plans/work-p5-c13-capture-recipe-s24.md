# P5 C13 — fail-closed CI evidence capture recipe (s24)

**Purpose:** exact read-only procedure to capture C13 after the latest eligible parity run is green.  
**Status at source observation:** blocked; no green `Parity` run existed in `plans/work-p5-c13-ci-runs-current-s24.md` at 2026-12-17T08:36:55Z. Re-query at execution time; this recipe does not claim a later status.  
**Mode:** recipe only. It performs no CI dispatch/push, source/workflow edit, or execution now.  
**Sources:** `plans/phase5-ci-capture-recipe-fix2-s24.md`, `.github/workflows/parity.yml`, `plans/work-p5-c13-ci-runs-current-s24.md`, `plans/phase5-ci-evidence-plan.md`.

## 1. Evidence deliverables and capture boundary

Criterion 13 requires the run conclusion **and** a complete job list to show that no matrix target was silently dropped. The evidence plan names:

- `phase5-results/c13-parity-ci-run.json` — primary run/job evidence;
- `phase5-results/ci/<run-id>/matrix-jobs.json` — complete jobs API response, retained as raw JSON;
- `phase5-results/ci/<run-id>/<job>.log` — raw CI logs, one per matrix job (not concatenated pytest transcripts);
- `phase5-results/c13-parity-ci-run.txt` — human-readable evidence metadata/sidecar, including exact commands, tools, host, UTC capture time, selected run SHA/attempt, request manifest and response/file hashes;
- in the run directory: raw API response bodies and headers, selected workflow-at-SHA, archive downloads, extracted artifacts, job logs, `artifact-inventory.json`, `requests.jsonl`, and machine-check results.

Use two stages with a hard gate. Stage A fetches public/unauthenticated metadata and establishes run selection, job inventory, and the artifact inventory. Stage B retrieves artifact archives and real raw job logs only after an approved, read-only GitHub Actions `read` credential exists, an authorized probe succeeds, and the rate-limit budget suffices. If no such credential is available, stop after Stage A; do not call Stage A a complete C13 capture, do not publish the primary JSON/sidecar, and do not substitute artifact contents or concatenated test logs for missing raw logs.

## 2. Run state and fail-closed selection

The current-runs report is time-scoped. At 08:36:55Z it found no green `Parity` run: the newest `Parity` run was queued (`50011811262`, SHA `e7c2381ffd96f4ae1d5177663639bd1d79624a24`); the newest CI run at that SHA was also queued (`50011811125`). Completed CI runs on newer pushes were failures. The prior successful Rust run was for a different SHA. No jobs payload had been fetched (`work-p5-c13-ci-runs-current-s24.md:50–86`). **Do not capture any of those as passing C13.** The branch moved rapidly; collect a fresh page and bind every artifact to the selected run's exact full SHA and attempt.

Before execution, obtain the 40-hex `EXPECTED_HEAD_SHA` from the approved evidence revision/decision, not from the local worktree or a short SHA. Do not proceed if it has not been approved. Use a fresh unique staging directory under `phase5-results/ci/.staging-<run-id>/`; never overwrite an existing final run directory or either final C13 file.

Select fail-closed from the endpoint below (or equivalently audited `gh` output): the response must be a JSON object with `workflow_runs` and integer `total_count`; require `total_count == len(workflow_runs)` and at most 100 results. Validate every row's unique positive integer `id`, 40-hex `head_sha`, timezone-aware `created_at`, `path == .github/workflows/parity.yml`, and `run_attempt >= 1`. Sort all returned matching workflow runs by `(created_at, id)` descending. The newest run must be `status=completed`, `conclusion=success`, `event=push`, `head_branch=phase5-parity`, and `head_sha == EXPECTED_HEAD_SHA`. **If it is queued, in progress, failed, cancelled, on another SHA/branch/workflow, or the page is incomplete, stop. Never fall back to an older green run.** Record selected id, attempt and complete SHA immediately in a selection record.

## 3. Workflow contract and exact matrix/job/artifact names

Verify the workflow file fetched at the selected run's `head_sha`, not the current worktree copy. The checked-in working file differed from `HEAD` in the fix2 observation; local content is not proof of what ran.

The expected workflow contract (reconfirm at the selected SHA) is:

- Workflow: `Parity`; job **id** `parity`; display name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`.
- 16 cells: OS `{ubuntu-latest, macos-latest}` × Python `{3.11, 3.12, 3.13, 3.14}` × Rust `{0, 1}`. Canonical job display names are:

```text
ubuntu-latest py3.11 rust=0    ubuntu-latest py3.11 rust=1
ubuntu-latest py3.12 rust=0    ubuntu-latest py3.12 rust=1
ubuntu-latest py3.13 rust=0    ubuntu-latest py3.13 rust=1
ubuntu-latest py3.14 rust=0    ubuntu-latest py3.14 rust=1
macos-latest py3.11 rust=0    macos-latest py3.11 rust=1
macos-latest py3.12 rust=0    macos-latest py3.12 rust=1
macos-latest py3.13 rust=0    macos-latest py3.13 rust=1
macos-latest py3.14 rust=0    macos-latest py3.14 rust=1
```

- Required step names: `Set up Python`, `Set up Rust`, `Install dependencies`, `Verify Python interpreter matches matrix`, `Build wheel`, `Install wheel`, `Golden vector check`, `Rust byte parity (cargo test --locked --test byte_parity)`, `Parity pytest`, `Native-required gate (red leg)`, `Upload artifacts on failure`, and `Upload test results and logs`.
- The native-required red-leg step is conditional within `ubuntu-latest py3.11 rust=0`, not a seventeenth job. Require it executed successfully in that cell and skipped in the other 15.
- Every job uploads `junit-${os}-py${python}-rust${mode}` via `Upload test results and logs` (`if: always()`), containing `junit.xml` and `pytest-logs/`. On failure only, `Upload artifacts on failure` (`if: failure()`) uploads `parity-failure-${os}-py${python}-rust${mode}`, containing parity vectors and pytest logs. Both are configured for **7-day** retention. Failure artifacts are not required for a successful run; if present, inventory them. Do not describe 7 days as the 90-day retention requirement being met.

## 4. Capture procedure

Commands below are run only after the gating decisions above. Set `EXPECTED_HEAD_SHA` from the approved record. `STAGE` must be a new path for this run and `RUN_ID` must come only from the validated selection. Keep all response data in staging until every predicate in §6 passes.

### Stage A — metadata, selection, jobs, artifacts listing

1. Record UTC start, repository/branch, exact commands, `gh`, `curl`, Python and OS/tool versions. Record the approved expected SHA and the request budget before calls.
2. Fetch the rate-limit response and the complete runs list, retaining headers and exact response bytes. Use `per_page=100`; do not silently follow an incomplete/truncated page. The API URL is:

```text
GET https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100
```

3. Validate and select using §2. The fix2 plan's `select.py` contract covers truncated pages, newest in-progress/failure (no older fallback), SHA mismatch, wrong workflow, duplicate ids, malformed timestamp and missing approved SHA. A real capture must use the validated implementation or equivalent checks and preserve its exit/output; do not copy an unvalidated selection by hand.
4. Fetch the complete jobs page for the selected run and save response bytes as both the retained raw response and required `matrix-jobs.json`:

```text
GET https://api.github.com/repos/azhar0406/memdio/actions/runs/<RUN_ID>/jobs?per_page=100
```

Require `total_count == len(jobs) == 16`, no pagination, 16 unique job ids, all names exactly the canonical set in §3, all jobs `completed`/`success`, each job's `run_attempt` and `head_sha` consistent with the selected run. Check step conclusions against the contract in §3. If the API payload does not provide a required field, do not infer it; record it as a failure requiring another evidence source or recipe update.
5. Fetch and preserve the selected-run artifact listing:

```text
GET https://api.github.com/repos/azhar0406/memdio/actions/runs/<RUN_ID>/artifacts?per_page=100
```

Require exactly one expected `junit-*` artifact for each matrix cell, no duplicate/missing cell mapping, and `workflow_run`/expiry metadata consistent with this run. Enumerate any `parity-failure-*` artifacts separately. Compute `N = number of archives to fetch` only after the listing; before Stage B require API remaining budget `>= 25 + N` **and** `>= 20`. Record artifact `expires_at`; the full capture must finish before expiry.
6. Fetch `.github/workflows/parity.yml` from `<RUN_SHA>` via raw-content URL, with documented contents-API fallback if needed. Hash it and verify the job id, 16-cell matrix, steps, conditional logic, artifact names and retention against §3. Any contract mismatch stops capture pending review.
7. Record Stage A response metadata and body SHA-256 values as specified in §5. Stage A by itself is not publishable C13 evidence.

### Stage B — authorized archive and raw-log downloads

8. Require a separately approved read-only `Actions: read` credential. Never put its value in this plan, shell history, process arguments, logs, request manifest, evidence JSON/sidecar, or downloaded files. First perform a single representative artifact download probe to a disposable staging path using a protected in-memory/header configuration. If authorization, HTTP status, redirect, expiry, content type or ZIP validation is wrong, stop before the download loop. No credential means Stage B remains blocked.
9. Download every required `junit-*` archive using the `archive_download_url` in the selected-run artifact listing, save each archive under a unique staging filename, and record the archive SHA-256. Extract without overwrite into its matching `artifacts/junit-<os>-py<version>-rust<mode>/` directory. Do not accept partial downloads or preexisting extraction targets. Download and inventory failure-only artifacts if listed; they are supplemental.
10. For each of the 16 jobs, fetch the real job log from `GET /repos/azhar0406/memdio/actions/jobs/<job_id>/logs` and save to `job-logs/<job>.log` (final path `phase5-results/ci/<run-id>/<job>.log`). Check HTTP response and non-empty body; hash it. A concatenation of `pytest-logs/` files is a derived transcript and never substitutes for this raw CI log.
11. Validate each required archive contains non-empty parseable `junit.xml` with root `testsuite` or `testsuites`, aggregate `tests > 0`, `failures == 0`, `errors == 0`; require at least one readable, non-empty `pytest-logs/` file per cell. Record every extracted file's path, size and SHA-256 in `artifact-inventory.json`. Missing, expired, malformed, empty, failing or wrong-run artifacts stop publication.

## 5. Response SHA-256 audit and provenance record

The request manifest must include for **each** metadata/body request: method, full URL, UTC timestamp, HTTP status, response headers file path, response body file path, body byte count and SHA-256 of the exact saved response-body bytes. Never hash parsed/re-serialized JSON as a substitute for the raw response hash. Hashes should be generated from the saved bytes, e.g. `sha256sum <response-body-file>`, and independently recomputed before publication.

At minimum the audit covers the rate-limit response, runs response, jobs response (`matrix-jobs.json`), artifacts-list response, workflow-at-SHA bytes, each downloaded archive, each raw job log, and each extracted artifact file. Include artifact IDs/names and job IDs/names so every digest binds to the selected run and matrix cell. For each HTTP response, preserve relevant response headers separately, excluding any authorization header or token. Do not record secrets in `requests.jsonl` or sidecar. Store the audit as `phase5-results/ci/<run-id>/response-sha256.json` (or an unambiguous `response_sha256` section in the request manifest) with paths relative to the run directory.

Required cross-checks:

- `matrix-jobs.json` byte SHA-256 equals its `response_sha256` manifest entry; parse from those same bytes and independently verify 16 jobs.
- Every `requests.jsonl` response entry's byte count and SHA-256 recomputes exactly from the referenced file; non-2xx responses are retained and fail the corresponding acceptance check (do not hide them by retrying over the same output).
- Every archive, raw log, workflow file and extracted file inventory digest recomputes from disk and matches the recorded value. Archive hashes are recorded before extraction; extracted-file hashes are separate.
- `selection.json`, `matrix-jobs.json`, artifact listing, workflow-at-SHA, downloaded artifacts/logs, primary JSON and sidecar agree on repository, run ID, run attempt, full SHA and branch. Store response headers without credentials.

The response-hash record is an audit trail, not evidence that a response was successful or belonged to the right run unless status, URL, parsed identity fields and all cross-checks pass too.

## 6. Acceptance gate — all checks required

Do not publish `c13-parity-ci-run.json` or `.txt` unless every applicable check below passes. A missing field, failed command, unverified response, mismatch, incomplete page, unavailable log, or uncertain binding is a failure (not a warning).

| Gate | Accept only if… |
|---|---|
| Run selection | Complete page; globally latest relevant run is completed/success; no older fallback; event/branch/workflow are correct. |
| Revision/attempt binding | Approved 40-hex SHA equals run `head_sha`; `phase5-parity` branch; run ID and attempt recorded and consistent throughout. |
| Workflow contract | Workflow fetched at selected SHA and matches job id, matrix, step logic, uploads, artifact names and actual 7-day retention. |
| Matrix completeness | Exactly 16 unique expected display names and job IDs, all successful, all same run/attempt/SHA; no missing/extra cell. |
| Step conclusions | Substantive steps succeeded; red leg succeeded only in Ubuntu/Python 3.11/Rust 0 and was skipped elsewhere; failure upload skipped on successful cells; results/log upload succeeded in all 16. |
| JUnit/artifact content | Exactly 16 required `junit-*` artifacts; each JUnit parses and reports `tests > 0`, zero failures/errors; each `pytest-logs/` tree has readable nonempty content. Optional failure artifacts, if present, are recorded. |
| Raw job logs | Exactly 16 actual nonempty `<job>.log` responses exist and match job IDs; derived pytest transcripts do not count. |
| Response/file integrity | Request URL/status/headers/body bytes/body SHA recorded; hashes independently recompute; `matrix-jobs.json` matches the raw jobs response; all archive and unpacked content hashes match inventory. |
| Download budget/expiry | Before download, API `remaining >= 25 + N` and `>=20`; all downloads complete before `expires_at`; no partial set published. |
| Metadata | JSON and `.txt` contain commands, exact URLs and output paths, tool versions, host, UTC, approved/run SHA, run id/attempt, artifact retention and manifest/hash references. |
| Secret scan | No token/credential values anywhere in staging or final files; scan is clean. |
| Reverification/publication | Independent verifier reopens JSON, sidecar, raw responses and every file; rederives statuses and values rather than trusting stored booleans; no-clobber and atomic publication succeed. |

The fix2 acceptance set maps to A1–A12: latest-run selection; approved SHA/branch/attempt; workflow-at-SHA; 16 successful jobs; step contract; JUnit/log content and raw logs; independently recomputed hashes; budget/no partial publish; metadata; expiry/7-day constraint; secret scan; independent verifier and atomic no-clobber publish. Any failed predicate means **no C13 evidence**.

## 7. Fail-closed publication and stop rules

1. Preflight that all final paths do not exist: `phase5-results/ci/<run-id>/`, `phase5-results/c13-parity-ci-run.json`, and `phase5-results/c13-parity-ci-run.txt`. Any existing path stops; do not overwrite or merge.
2. Work only under `phase5-results/ci/.staging-<run-id>/` with separated `raw/`, `headers/`, `_archives/`, `artifacts/`, `job-logs/`, workflow file, selection, checks, inventories and request/response-hash manifests. Use `curl -f` or equivalent and explicit `-o` for every response; preserve command exit codes and HTTP statuses.
3. Run independent validation against the staged bytes and the exact run tuple (id, attempt, full SHA). Run the secret scan. Do not publish on any error.
4. Recheck all final paths are still absent. Atomically rename the complete staging directory to `phase5-results/ci/<run-id>/` on the same filesystem; write JSON and `.txt` to temporary files, flush/validate them, then atomically replace into final names. Never leave a final-looking JSON pointing at missing raw evidence.
5. If a pre-publication step fails, only the unique staging directory may be removed/restarted; never remove or overwrite a published run directory or evidence file. A later attempt uses a new run id and fresh selection/requests.
6. Record that workflow retention is 7 days and the 90-day evidence-policy gap remains open. A successful capture does not resolve that policy gap or authorize workflow changes.

Immediate stop conditions include: no current green latest run; branch tip/run SHA changes before selection is bound; no approved expected SHA; incomplete/ambiguous API page; absent Actions: read authorization or failed probe; rate budget shortfall; missing/expired artifact; unexpected matrix/job/step/artifact; hash mismatch; nonempty/secret scan; output-path collision; or failed verifier. Do not downgrade any stop to “partial PASS.”

## 8. Read-only boundary and execution-time refresh

The current-run report says the freshest `Parity` job was queued and the associated `CI` job was queued; it is not a green state. It also records failures for earlier CI runs and explicitly did not fetch job payloads or artifacts. Before any later authorized capture, refresh the runs/status/rate-limit data and re-validate against the exact approved SHA. This document only specifies future steps; it did not query GitHub, use a credential, start a run, or create any evidence output.

*End of recipe. No workflow/source/evidence input was changed.*
