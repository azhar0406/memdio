# P5 C13 Capture Acceptance — FIX (session 24)

**Task:** address the three required changes in
`plans/review-p5-c13-capture-acceptance-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c13-capture-acceptance-s24.md`, the recipe
`plans/work-p5-c13-capture-recipe-s24.md`, `.github/workflows/parity.yml`, and the live
read-only API observations.

**Measured (UTC):** local read `2026-12-17T09:35:45Z`; read-only GitHub API requests at
`2026-12-17T09:35:03Z`. **Branch / HEAD at measurement:** `phase5-parity` @
`247412e387676cc0f71b90ed9de1ebdb94fe47e2`.

**Mode:** READ-ONLY. Only this fix file was written. No workflow/source/evidence/plan edit,
no credential use, no CI dispatch, no Git mutation, no benchmark. The unauthenticated GETs
used for status verification were read-only; no token or secret was recorded.

This fix supersedes the prior document's run/attempt binding rows (A2/A3/A6), content and
workflow gate rows (A8–A12), and the time-scoped status paragraph. The 16-cell, step,
conclusion, and fail-closed structure is retained and made executable below.

---

## 0. Review required changes and closure

| Review required change | Disposition in this fix |
|---|---|
| **1. Make run/attempt selection and artifact binding executable.** Define workflow/branch scope before expected-SHA/event filters; stop on newest pending/failed/different-SHA/unexpected-event with no older fallback; complete pagination or fail closed; use attempt-specific jobs endpoint; do not require nonexistent `workflow_run.run_attempt`; require independently verifiable attempt provenance or block ambiguous rerun captures; recheck selected run/attempt and latest-run state before publication. | **Closed in §2 and §3.1.** Selection scope is fixed to workflow `parity.yml` + branch `phase5-parity`; sorting is over all returned rows before any event/SHA/conclusion check; complete pagination is mandatory (or stop). Jobs are fetched from `/actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs` and each job's `run_id`/`run_attempt`/`head_sha` is checked. The artifact-list `workflow_run` object is not required to contain `run_attempt`; attempt provenance is bound as attempt 1 only when the selected run has exactly one attempt, and **any rerun (`run_attempt > 1`) is a hard stop pending an approved independent provenance method**. A pre-publication recheck of the latest-run list, selected run/attempt, jobs and artifacts is mandatory. |
| **2. Specify actual content, workflow and authorization gates.** Verify workflow-at-SHA triggers, exact matrix and relevant step commands/conditions; require per-cell golden, Rust parity, pytest and conditional red-leg control logs; validate JUnit totals and executed tests (not all-skipped); define separately authorized Actions-read credentials and safe probe, or block archives/raw logs; require safe extraction, artifact expiry/availability, request provenance; distinguish 7-day retention from unresolved 90-day policy. | **Closed in §3 and §4.** The workflow-at-SHA contract now names triggers, matrix, step commands/conditions and artifact paths/retention, not just step names. Per-cell logs and exact content markers are specified, including the five red-leg control logs in the Ubuntu/Python 3.11/Rust 0 cell only. JUnit totals, executed-test count and module evidence are checked. Separate Actions-read authorization and safe archive/log download probes are gates; if absent, Stage B (archives and raw logs) is explicitly blocked and C13 is unpublishable. Safe ZIP extraction, artifact `expired`/`expires_at`, request provenance/redaction, and the 7-day vs 90-day gap are explicit. |
| **3. Fix time-scoped status.** Run 49016910869 is an old failed observation, not the latest known parity run; refresh newest branch-run facts at 09:20:40Z and avoid the unqualified “no green run exists” assertion. | **Closed in §1.** Status is presented as a timestamped observation table: the old failed run (2026-12-12), the review's 09:20:40Z observation (run 50018575849 queued; nine returned), and this fix's fresh 09:35:03Z query (newest run 50021707989 at `247412e…` queued; 10 returned). It states only what those snapshots observed and requires a fresh query at capture time; it makes no claim about any unobserved later run. |

---

## 1. Time-scoped status (RC3)

Status below is **historical observation only**. The branch moves rapidly; capture must
perform a fresh query under §2 immediately before selecting, and again before publishing.

| Observed at (UTC) | Observation | Meaning |
|---|---|---|
| 2026-12-12T19:34:12Z created / 19:37:47Z updated | Run **49016910869**, full SHA `8a16badee49ac874dcc51eecb162cc4f638e57c5`, `completed` / `failure`, event `push`, branch `phase5-parity`, run_attempt 1. | **Old failed observation.** Not the latest known parity run; must not be cited as current status or captured. |
| 2026-12-17T09:20:40Z (review observation) | Read-only workflow runs API showed **nine** returned runs; newest branch run **50018575849** at `fba10873a37b6ecf585b06e0208407b73e48578a` was **queued**. Evidence absent. | Snapshot only; not a statement about later runs. |
| 2026-12-17T09:35:03Z (this fix's read-only GET) | `total_count = 10`, 10 returned; newest branch run **50021707989** at `247412e387676cc0f71b90ed9de1ebdb94fe47e2` was **queued**, created `09:33:28Z`, event `push`, run_attempt 1. The nine newest returned runs were queued; the oldest returned run was 49016910869 (failed, 2026-12-12). | Snapshot only; no green run was observed in this snapshot. Fresh query required before capture; selection stops unless the then-newest relevant run is `completed`/`success` with the approved SHA. |

**Evidence status at 2026-12-17T09:35:03Z:** `phase5-results/c13-parity-ci-run.json`,
`phase5-results/c13-parity-ci-run.txt`, and `phase5-results/ci/` are all **absent**.
Do not treat these time-scoped observations as proof that no future green run will exist, and
do not publish from a queued or newer changing state.

---

## 2. Executable run/attempt selection and binding (RC1)

All API operations below are read-only GETs against
`https://api.github.com/repos/azhar0406/memdio`. Save exact URL, headers (secrets redacted)
and body bytes for every request.

### 2.1 Approved revision and workflow/branch scope

1. **A1 — Approved revision:** obtain a full 40-hex `EXPECTED_HEAD_SHA` from an approved
   record/decision (not the local worktree, not a short SHA). If none exists, stop.
2. **Selection scope (before any event/SHA filter):** scope is workflow `parity.yml` and
   branch `phase5-parity`. Fetch:
   `GET /actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100`.
   Do **not** add `event`, `status`, `conclusion`, or `head_sha` filters to the request, and
   do **not** discard rows by event, conclusion, SHA, or attempt before selecting the newest
   row. Doing so could silently select an older green run and bypass a newer pending/failed/
   wrong-SHA run.
3. **Complete pagination (fail closed):** for every list endpoint (runs, jobs, artifacts):
   - request `per_page=100`;
   - if a `Link` header contains `rel="next"`, follow every next page in order, saving each
     response's headers/body; stop on any loop, repeated page, missing/invalid `Link`, HTTP
     non-2xx, or missing/invalid integer `total_count`;
   - after the final page, require `total_count` consistent across pages and equal to the
     sum of unique rows; require no duplicate row ids; if `total_count` exceeds the returned
     rows, a page is truncated, or pagination cannot be completed, **stop**. Do not sort or
     validate a partial set.
   The current repo snapshot returns all rows in one page; the rule still applies generally.

### 2.2 Newest-run selection (fail closed, no older fallback)

4. Validate every returned row: positive integer unique `id`; full 40-hex `head_sha`;
   timezone-aware `created_at`; `path == ".github/workflows/parity.yml"`; `name == "Parity"`;
   integer `run_attempt >= 1`; `head_branch == "phase5-parity"`. Sort **all** rows by
   `(created_at, id)` descending and select the **single newest** row.
5. **A2 — Newest relevant run:** the selected newest row must satisfy **all** of:
   - `status == "completed"` and `conclusion == "success"`;
   - `event == "push"`;
   - `path == ".github/workflows/parity.yml"` and `name == "Parity"`;
   - `head_branch == "phase5-parity"`;
   - full `head_sha == EXPECTED_HEAD_SHA`;
   - integer `run_attempt >= 1`.

   If the newest row is queued, in_progress, failed, cancelled, skipped, neutral, on a
   different SHA, with an unexpected event, wrong workflow/branch, malformed, or from an
   incomplete page, **stop immediately**. Never fall back to an older green run. Record
   selected `RUN_ID`, `ATTEMPT = run_attempt`, full SHA, branch, event, `created_at` and the
   selection inputs in the staging selection record.

### 2.3 Attempt-specific jobs and artifact binding

6. **Attempt-specific jobs endpoint:** fetch
   `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100` with complete pagination
   (§2.1 step 3). Require `total_count == len(jobs) == 16` after pagination, 16 unique job
   ids, and each job:
   - `run_id == RUN_ID`,
   - `run_attempt == ATTEMPT` (present in this endpoint),
   - `head_sha == EXPECTED_HEAD_SHA`,
   - canonical display name in the 16-cell set (§4.1),
   - `status == "completed"`, `conclusion == "success"`.

   Missing required fields are failures; do not infer them. If the attempt-specific endpoint
   is unavailable or any job lacks/mismatches these fields, stop.
7. **Artifact listing:** fetch
   `GET /actions/runs/<RUN_ID>/artifacts?per_page=100` with complete pagination. Each
   required artifact must satisfy:
   - `workflow_run.id == RUN_ID`,
   - `workflow_run.head_sha == EXPECTED_HEAD_SHA`,
   - `workflow_run.head_branch == "phase5-parity"`,
   - `expired == false` and parsable `expires_at` strictly in the future at request time,
   - positive `size_in_bytes`; valid `id`, `name`, `archive_download_url`, `created_at`,
     `updated_at`, `expires_at`.

   **Do not require `workflow_run.run_attempt`.** The live artifact-list response exposes
   only `workflow_run` keys `id`, `repository_id`, `head_repository_id`, `head_branch`,
   `head_sha` (verified read-only against run 49016910869; that response had 16 artifacts and
   16 jobs). Requiring a nonexistent field on every artifact row is invalid.
8. **Attempt provenance rule (hard stop on ambiguity):**
   - If `ATTEMPT == 1`, the selected run has only one attempt. With the attempt-specific jobs
     endpoint confirming every job has `run_attempt == 1`, matching `workflow_run` run id/
     SHA/branch, exact one-per-cell artifact names and no duplicates, the artifacts are bound
     to attempt 1; record that basis in `selection.json` / `c13-parity-ci-run.json`.
   - If `ATTEMPT > 1` (a rerun), **stop**: the artifact-list response does not expose
     `run_attempt`, and run id/SHA/name alone cannot prove which attempt produced an
     artifact. Do not assume attempt provenance and do not select by timestamp guesswork.
     A capture is permitted on a rerun only if an independently verifiable attempt-provenance
     method is separately approved and added to this contract.
9. **Artifact mapping:** require exactly one `junit-<os>-py<version>-rust<mode>` artifact for
   each of the 16 cells, no missing/extra required name, no duplicate cell mapping, and no
   unexpected `junit-*` name. Enumerate any `parity-failure-*` artifacts separately; record
   their metadata and mark them supplemental (they never substitute for a required `junit-*`
   artifact). Compute `N` (archive downloads) only after this listing.

### 2.4 Pre-publication run/attempt/race recheck

Immediately before the atomic publication step, after all downloads and validation:

1. Re-run the full runs query of §2.1 (same scope and complete pagination) and recompute the
   newest row. Require the selected `RUN_ID` is still the newest relevant run, with the same
   `head_sha == EXPECTED_HEAD_SHA`, `event == "push"`, `path/name`, `head_branch`,
   `status == "completed"`, `conclusion == "success"`, and `run_attempt == ATTEMPT`. Any
   newer run (even queued), any rerun/attempt change, any status change, or a different
   newest SHA stops publication.
2. Re-fetch `GET /actions/runs/<RUN_ID>` and the attempt-specific jobs endpoint; require the
   run's `run_attempt == ATTEMPT`, completed/success, same job IDs/names/conclusions, and no
   new attempt or job mismatch.
3. Re-fetch the artifact listing; require the same artifact IDs/names/sizes/`expires_at`,
   none expired, and all still within the future expiry window.
4. Reconfirm final evidence paths are still absent, record the recheck timestamp and exact
   response files/headers/hashes in staging, and add the recheck requests to the request
   manifest and response-hash audit (§4.5). Any difference **stops**; never switch to a
   newer attempt under the same staging directory.

---

## 3. Workflow-at-SHA, content, authorization and integrity gates (RC2)

### 3.1 Workflow-at-SHA contract (not named step conclusions alone)

Fetch `.github/workflows/parity.yml` raw bytes at the selected `EXPECTED_HEAD_SHA` (record
URL, headers, byte count and SHA-256). Parse the YAML at that SHA and verify all of:

- **Triggers:** `on` keys are exactly `{push, pull_request, workflow_dispatch}`; `push` is
  present; record the complete trigger map. Any missing/extra/renamed trigger stops capture
  pending review.
- **Single job and matrix:** job id `parity`; display name expression exactly
  `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`; `runs-on`
  `${{ matrix.os }}`; `strategy.fail-fast: false`; matrix axes exactly
  `os: [ubuntu-latest, macos-latest]`,
  `python-version: ["3.11", "3.12", "3.13", "3.14"]`, `rust: ["0", "1"]`; no `include`/
  `exclude` altering the 16-cell cross-product.
- **Required steps and their actual definitions/conditions** (verify commands, env, `if:`
  conditions, and output/log paths, not merely names):
  - `actions/checkout@v4`.
  - `Set up Python`: `actions/setup-python@v5`, `python-version: ${{ matrix.python-version }}`.
  - `Set up Rust`: `dtolnay/rust-toolchain@stable`, `toolchain: "1.85.0"`.
  - `Install dependencies`: `set -euo pipefail`; `python -m pip install --upgrade pip`;
    `pip install maturin pytest`; `pip install -e .[dev]`; `mkdir -p "$PWD/pytest-logs"`.
  - `Verify Python interpreter matches matrix`: computes `major.minor` via
    `python -c` and exits 1 on mismatch with `${{ matrix.python-version }}`; emits the
    verified `interpreter` output.
  - `Build wheel`: `cd memdio-rs`; `maturin build --release --interpreter
    "${{ steps.python-guard.outputs.interpreter }}"`.
  - `Install wheel`: `pip install memdio-rs/target/wheels/memdio_rs-*.whl`.
  - `Golden vector check`: `python memdio-rs/tests/gen_parity_goldens.py --check`, teeing to
    `$PWD/pytest-logs/golden-check.log`.
  - `Rust byte parity (cargo test --locked --test byte_parity)`:
    `(cd memdio-rs && cargo test --locked --test byte_parity)`, teeing to
    `$PWD/pytest-logs/rust-byte-parity.log`.
  - `Parity pytest`: env `MEMDIO_PARITY_REQUIRE: "1"` and
    `MEMDIO_USE_RUST: ${{ matrix.rust }}`; shell bash; `set -euo pipefail`; `pytest -q`
    on the four files `tests/test_native_python_byte_parity.py`,
    `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`,
    `tests/test_loader_pipeline_parity.py`, with `-k "not test_c6_1mib"`, `--junitxml="$PWD/junit.xml"`,
    teeing to `$PWD/pytest-logs/parity-pytest.log`.
  - `Native-required gate (red leg)`: condition exactly
    `matrix.os == 'ubuntu-latest' && matrix.python-version == '3.11' && matrix.rust == '0'`;
    setUp of isolated source/venv/home and locator assertion that `find_extension()` is
    `None`; red-leg pytest with `MEMDIO_PARITY_REQUIRE=1` on
    `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` expects exit 1,
    `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`,
    `ERROR at setup of test_zlib_stream_c0_c5`, and no `ERROR collecting` and no
    `ModuleNotFoundError`; flag-unset negative control expects exit 0 with `skipped` and no
    collection/ModuleNotFoundError; native-present positive control expects exit 0 with
    `1 passed`; writes `pytest-logs/red-leg-locator.log`, `red-leg.log`,
    `red-leg-junit.xml`, `red-leg-negative-control.log`, `red-leg-positive-control.log`.
  - `Upload artifacts on failure`: `if: failure()`, `actions/upload-artifact@v4`, name
    `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`,
    paths `tests/parity_vectors/` and `pytest-logs/`, `retention-days: 7`.
  - `Upload test results and logs`: `if: always()`, `actions/upload-artifact@v4`, name
    `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`, paths
    `junit.xml` and `pytest-logs/`, `retention-days: 7`.

Any command/condition/name/path/retention mismatch at the fetched SHA stops capture pending
review. The local worktree file is not proof of what ran; lines 29–217 of the local file are
reference only.

**Step conclusions from the jobs API:** after verifying the workflow definitions, require in
each job's `steps`:
- success in all 16 cells for `Set up Python`, `Set up Rust`, `Install dependencies`,
  `Verify Python interpreter matches matrix`, `Build wheel`, `Install wheel`,
  `Golden vector check`, `Rust byte parity (cargo test --locked --test byte_parity)`,
  `Parity pytest`, and `Upload test results and logs`;
- `Native-required gate (red leg)` success **only** in `ubuntu-latest py3.11 rust=0` and
  `skipped` in the other 15;
- `Upload artifacts on failure` skipped in all 16 successful cells;
- all required step names present with expected order; any failed step or missing step
  fails, and a skipped mandatory step fails.

### 3.2 Per-cell JUnit and logs (all required, exact content)

For each of the 16 cells, inside that cell's `junit-<os>-py<version>-rust<mode>` artifact
(extracted files bound to the job/artifact id):

| Expected file | Required content/validation |
|---|---|
| `junit.xml` | Parses as XML with root `testsuite` or `testsuites`. Collect numeric `tests`, `failures`, `errors`, `skipped` from the root/`testsuite` attributes (no missing/negative values). Require `tests > 0`, `failures == 0`, `errors == 0`, and **executed** `tests - skipped - failures - errors > 0` (an all-skipped suite fails). Require at least one executed `<testcase>` attributable by `file` or `classname` to each of the four selected modules (`tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`) and no testcase for `test_c6_1mib`; no testcase has a failure/error child. |
| `pytest-logs/golden-check.log` | Non-empty readable log containing `--check OK: no drift`; must not contain `DRIFT:`, `INVALID JSON:`, `INVALID RUST GOLDENS:`, or `--check FAILED`. |
| `pytest-logs/rust-byte-parity.log` | Non-empty readable log containing a cargo summary matching `test result: ok.` with `N passed; 0 failed` and `N >= 1`; must contain no `test result: FAILED` or `FAILED`. |
| `pytest-logs/parity-pytest.log` | Non-empty readable log with a pytest summary containing `N passed` (`N > 0`), no failed/error count, and `N` equal to the JUnit executed count `tests - skipped - failures - errors`; if a skipped count appears it must match the JUnit `skipped` count (or fail on discrepancy). |
| `pytest-logs/red-leg-locator.log` (Ubuntu py3.11 rust=0 only) | Contains `isolated locator find_extension() -> None`. |
| `pytest-logs/red-leg.log` (same cell only) | Contains `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`, `ERROR at setup of test_zlib_stream_c0_c5`, `red-leg pytest exit code: 1`; contains no `ERROR collecting` and no `ModuleNotFoundError`. |
| `pytest-logs/red-leg-junit.xml` (same cell only) | Parseable JUnit with at least one error testcase for `test_zlib_stream_c0_c5` (`errors >= 1`, `failures == 0`, `tests >= 1`). |
| `pytest-logs/red-leg-negative-control.log` (same cell only) | Contains `flag-unset control pytest exit code: 0` and `skipped`; no `ERROR collecting` and no `ModuleNotFoundError`. |
| `pytest-logs/red-leg-positive-control.log` (same cell only) | Contains `native-present control pytest exit code: 0` and `1 passed`. |

- In the other 15 cells, the five red-leg files must be **absent** (the conditional step is
  skipped); presence is a mismatch and stops publication.
- Accepting any single non-empty log is explicitly insufficient: all required per-cell logs
  above must exist, be readable and non-empty, and pass their content checks. Failure-only
  `parity-failure-*` artifacts, if any, are supplemental and never substitute for these.
- **Raw job logs:** exactly 16 actual non-empty raw CI job logs, one per job id/name, fetched
  from `GET /actions/jobs/<JOB_ID>/logs` and bound to the selected attempt's job ids; derived
  concatenations of `pytest-logs/` do not count, and an HTML/login/error body is a failure.

### 3.3 Authorization, safe probe, extraction, availability and provenance

- **Authorization gate (hard gate):** Stage B (artifact archives and raw job logs) requires a
  **separately authorized** read-only GitHub Actions `Actions: read` credential: there must
  be an approved authorization record identifying the authorization and the credential's
  scope/owner; this plan does not grant that authorization. Supply the credential at runtime
  through a protected mechanism; never record its value in the plan, shell history, process
  arguments, logs, headers saved to disk, request manifest, evidence JSON/sidecar, or
  downloaded files. If the authorization/credential is absent, **explicitly block Stage B**:
  do not call the archive or raw-log endpoints, do not substitute artifact contents or
  pytest logs, and do not publish `c13-parity-ci-run.json`/`.txt`; Stage A metadata alone is
  not complete C13 evidence.
- **Safe download probe:** before any batch download, perform a probe with the authorized
  credential: one representative required `junit-*` archive via its
  `archive_download_url` and one representative raw job-log endpoint, into disposable
  staging paths. Require an acceptable HTTP success (following redirects only as needed),
  exact download URL/artifact/job identity, non-empty valid ZIP for the archive (not HTML/
  JSON error body), non-empty log text for the log endpoint, and no unexpected
  content-type/redirect/expiry error. Any 401/403/404/410/5xx, login page, invalid ZIP,
  empty body, expired artifact, or token exposure stops before the download loop. Record
  probe status/bytes/hashes with credential-bearing headers and signed query strings
  redacted.
- **Downloads and expiry:** download all 16 required `junit-*` archives and 16 raw logs,
  recording archive byte length/SHA-256 (verify against artifact `size_in_bytes` and, when
  present, its `digest`; mismatch fails), `artifact-inventory.json`, and every extracted
  file path/size/SHA-256. Require all required artifacts have `expired == false` and
  `expires_at` after completion; if any is expired/expires during capture, stop. Before
  publication require `API remaining >= 25 + N` and `>= 20` (where N is the number of
  planned Stage B downloads; stop if the budget falls below either bound), and recheck that
  the current UTC is before the earliest `expires_at`.
- **Safe archive extraction:** extract each archive only into a new empty directory under
  staging, without overwrite. Validate first: valid ZIP; reject encrypted entries, absolute
  paths, any `..` path component, duplicate entry names, symlinks/hardlinks/special files,
  and any target resolving outside the intended extraction directory; reject pre-existing
  extraction targets and unexpected extra files. Extract only regular files/directories;
  then verify every extracted file is readable/non-empty where required and hash it into
  `artifact-inventory.json`.
- **Request provenance:** `requests.jsonl` and `response-sha256.json` must cover every
  request, including pagination pages, the selected-run/jobs/artifact calls, workflow-at-SHA,
  probes, archive downloads, raw job logs, and pre-publication rechecks. Each entry records
  method, exact API request URL, UTC timestamp, HTTP status, response-headers file path
  (Authorization/Cookie/Set-Cookie and signed/token-bearing header or query values excluded/
  redacted), response-body file path, body byte count, SHA-256 of the exact saved bytes, and
  purpose/run/attempt/artifact/job identifiers. Non-2xx responses are retained in staging
  and fail the corresponding check; never retry over the same output file. All entries must
  agree on repository, run id, attempt, full SHA, branch and artifact/job identities.
- **7-day vs 90-day policy:** the workflow's configured artifact retention is **7 days**
  (`retention-days: 7` in §3.1). Record that actual 7-day retention. This does **not**
  satisfy the evidence plan's unresolved **90-day** requirement (`plans/phase5-ci-evidence-plan.md:70,83-84`);
  that policy gap remains open and a successful capture does not resolve it or authorize a
  workflow change.

---

## 4. Updated acceptance checks (A1–A14; replaces prior A1–A12 rows)

All checks apply before publication; any failure means **no C13 evidence**.

| # | Check | Accept only if |
|---|---|---|
| A1 | Approved revision | A full 40-hex `EXPECTED_HEAD_SHA` exists in an approved record (not a short SHA, not the local worktree). |
| A2 | Selection scope and newest run | Query workflow `parity.yml`, branch `phase5-parity` (no pre-filtering by event/SHA/conclusion); complete pagination; newest by `(created_at, id)` is `completed`/`success`, `event=push`, `path=.github/workflows/parity.yml`, `name=Parity`, `head_branch=phase5-parity`, `head_sha == EXPECTED_HEAD_SHA`, `run_attempt >= 1`; any pending/failed/wrong-SHA/unexpected-event/newest mismatch stops with no older fallback. |
| A3 | Attempt-specific job binding | `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs` complete; `total_count == len(jobs) == 16`; unique job ids; every job matches selected `run_id`, `run_attempt == ATTEMPT`, `head_sha == EXPECTED_HEAD_SHA`, canonical name, `completed`/`success`. |
| A4 | Workflow-at-SHA contract | Raw workflow fetched at selected full SHA parses and matches triggers `{push, pull_request, workflow_dispatch}`, exact 16-cell matrix, step definitions/commands/conditions, artifact names/paths and `retention-days: 7` in §3.1; any mismatch stops. |
| A5 | 16-cell completeness | Exactly 16 unique canonical display names and job ids; no missing, extra or duplicate cell; all same run, attempt and full SHA. |
| A6 | Step contract and conclusions | Workflow-defined step definitions verified; API `steps` show mandatory steps success in all 16; red leg success only in `ubuntu-latest py3.11 rust=0` and skipped in the other 15; failure upload skipped in all 16; results/log upload success in all 16; no failed or missing mandatory step. |
| A7 | Artifact mapping and attempt provenance | Exactly one required `junit-<os>-py<version>-rust<mode>` per cell, no duplicate/missing/extra required name; each artifact `workflow_run.id`, `head_sha`, `head_branch` match selected run; **no requirement for nonexistent `workflow_run.run_attempt`**; `ATTEMPT == 1` for provenance binding, while `ATTEMPT > 1` is a hard stop pending an approved independent provenance method; failure-only artifacts inventoried separately. |
| A8 | Authorization and probe | Separately approved read-only `Actions: read` credential exists and is supplied without recording secrets; successful safe probe of one archive and one raw job-log endpoint passes; otherwise Stage B is blocked and no C13 publication occurs. |
| A9 | JUnit and per-cell log content | Every cell's `junit.xml` parses with `tests > 0`, `failures == 0`, `errors == 0`, executed `tests - skipped - failures - errors > 0`, required four-module testcase coverage, no `test_c6_1mib`; `golden-check.log` has `--check OK: no drift`; `rust-byte-parity.log` has ok summary with `N >= 1` passed/0 failed; `parity-pytest.log` summary passes and matches JUnit executed count; red-leg five files present with required markers only in the applicable cell and absent in the other 15; all required files readable/non-empty; exactly 16 actual non-empty raw `<job>.log` responses. |
| A10 | Integrity and extraction | Every response/archive/raw-log/workflow/extracted file byte count and SHA-256 recomputes from disk and matches its manifest; `matrix-jobs.json` is the exact raw jobs response bytes and matches its manifest SHA; safe extraction rules hold (valid ZIP; no traversal/absolute/symlink/encrypted/duplicate/preexisting targets; fresh empty extraction dirs); non-2xx responses retained and fail. |
| A11 | Budget, expiry, retention | Before Stage B `remaining >= 25 + N` and `>= 20`; all downloads complete before earliest artifact `expires_at`; pre-publication recheck still unexpired; actual `retention-days: 7` recorded and the unresolved 90-day evidence-plan gap explicitly remains open (not claimed satisfied). |
| A12 | Provenance, metadata, secrets | `requests.jsonl`/`response-sha256.json` cover every request with method/URL/UTC/status/headers-path/body-path/bytes/SHA and artifact/job binding, with credentials/signed tokens redacted; JSON and `.txt` sidecar carry commands, exact URLs and output paths, tool versions, host, UTC, approved/run SHA, run id/attempt, retention (7 days), manifest/hash references; secret scan clean. |
| A13 | Pre-publication recheck | Immediately before publication, fresh runs query shows selected run is still newest with same SHA/event/status/conclusion/attempt; selected run, attempt-specific jobs and artifact IDs/names/expiries unchanged; final output paths still absent; recheck responses/hashes recorded; any newer run, rerun/attempt change or mismatch stops. |
| A14 | Independent verifier and publication | Independent verifier reopens JSON, sidecar, raw responses and every extracted/downloaded file and re-derives statuses/values from bytes (not stored booleans); atomic no-clobber publication succeeds only after all checks pass; a failed step leaves only unique staging removable and never publishes partial evidence. |

---

## 5. Fail-closed rules (updated)

- A missing required field, unverified response, mismatch, incomplete pagination, unavailable
  or expired artifact/log, uncertain attempt binding, unexpected event/SHA, or any failed
  command is a **failure**, not a warning. Do not infer absent fields.
- The artifact-list `workflow_run` has no `run_attempt`; do not require it, and do not use
  run id/SHA to prove attempt on a rerun. Attempt > 1 blocks capture unless an independently
  verifiable attempt-provenance method is separately approved.
- Do not filter the runs list before selecting the newest; a queued/in-progress/failed/
  cancelled/newest-SHA-mismatch/rerun/newer-run state is a stop; no older fallback and no
  capture of run 49016910869 or other prior failed observations.
- Stage A metadata alone is not complete C13 evidence; without the separately authorized
  Actions-read credential and successful safe probe, archives and raw job logs are blocked
  and nothing is published.
- Do not accept any single log; all per-cell golden/Rust/pytest logs, JUnit, raw job logs
  and the conditional red-leg control logs must pass their specified content checks.
- Never overwrite an existing run directory or C13 evidence file; preflight and
  pre-publication recheck must confirm all final paths are absent. A new attempt uses a new
  staging directory/run selection under the same rules; never mutate published evidence.
- A successful capture does not resolve the 90-day retention policy gap and does not
  authorize workflow or source changes.

---

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-capture-acceptance-fix-s24.md` | This fix (new; only file written) |
| `plans/work-p5-c13-capture-acceptance-s24.md` | Prior spec under fix (read only) |
| `plans/review-p5-c13-capture-acceptance-s24.md` | Governing review (read only) |
| `plans/work-p5-c13-capture-recipe-s24.md` | Recipe inputs (read only) |
| `.github/workflows/parity.yml`, `plans/phase5-ci-evidence-plan.md` | Read only |
| `phase5-results/c13-parity-ci-run.json`, `phase5-results/c13-parity-ci-run.txt`, `phase5-results/ci/` | Absent at 2026-12-17T09:35:03Z |

Read-only; no credential used, no CI dispatch, no workflow/source/evidence edit, no
benchmark, no Git mutation.
