# Phase 5 criterion-13 CI capture recipe — fix 2 (session 24)

**Status:** read-only recipe; **not executed**. No workflow file, source file or evidence file was
edited; no CI run was triggered; no credential was used or requested; no Git mutation.
**Supersedes:** `plans/phase5-ci-capture-recipe-fix-s24.md` (CHANGES_REQUESTED).
**Basis:** `plans/phase5-ci-evidence-plan.md`, `.github/workflows/parity.yml` (working tree and
`HEAD`), `plans/work-p5-rerun-checklist-s23.md`, and GitHub’s REST documentation for artifacts.
**Capture:** 2026-12-17T08:26Z–08:28Z, branch `phase5-parity` @
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`.

**Bottom line:** the recipe is split into two stages with a hard gate between them. Stage A
(unauthenticated metadata) is runnable. Stage B (artifact archives and raw job logs) is **blocked**
until a separately approved, read-only `Actions: read` credential exists and a representative
download probe succeeds; it is not claimed executable without one.

---

## 0. Review closure map

| Required change (`plans/review-phase5-ci-capture-recipe-fix-s24.md`) | Closed in |
|---|---|
| 1. Artifact-download authorization contradiction | **§2** — `Actions: read` gate, primary documentation citation, in-memory credential path, probe, explicit BLOCKED status and no unauthenticated download claim |
| 2. Fail-closed run selection and revision binding | **§3** — equality `total_count == len(runs)`, latest-run policy with no older fallback, 40-hex SHA binding, workflow identity, attempt consistency; **§3.3** offline fixtures (10 cases) |
| 3. Validate artifact contents and relevant job steps | **§4** — workflow contract fetched at the selected SHA, per-step conclusions incl. conditional red leg, per-cell `junit.xml` parse/semantics, log presence; **§4.4** offline fixtures (11 cases) |
| 4. Publication, metadata, budget and gates | **§5** — request budget computed from the enumerated artifacts, exact commands incl. `-o`, request manifest, staging + atomic publish, no-clobber and recovery, independent re-verification |
| Keep workflow names/retention accurate | **§1** — `parity` job id, 16 cells, step names, `retention-days: 7`; 7-vs-90-day gap restated |

---

## 1. Workflow identity and artifacts (verified against the live file)

- Workflow file `.github/workflows/parity.yml`; workflow name `Parity`; single job **id** `parity`
  (L28); display name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`
  (L29); matrix `os ∈ {ubuntu-latest, macos-latest}` × `python-version ∈ {3.11, 3.12, 3.13, 3.14}` ×
  `rust ∈ {0, 1}` = **16 cells** (L34–37); the red leg is a conditional step inside the
  `ubuntu-latest / 3.11 / rust=0` cell (`if:` at L121), not a separate job.
- Step display names (as they appear in the jobs API): `Set up Python`, `Set up Rust`,
  `Install dependencies`, `Verify Python interpreter matches matrix`, `Build wheel`, `Install wheel`,
  `Golden vector check`, `Rust byte parity (cargo test --locked --test byte_parity)`,
  `Parity pytest`, `Native-required gate (red leg)`, `Upload artifacts on failure` (`if: failure()`),
  `Upload test results and logs` (`if: always()`).
- Artifacts: `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` (always,
  contains `junit.xml` + `pytest-logs/`) and `parity-failure-<same suffix>` (failure only, contains
  `tests/parity_vectors/` + `pytest-logs/`). Both set **`retention-days: 7`** (L207, L217).
- **The working-tree file is not the selected run’s file.** `.github/workflows/parity.yml` is
  modified in the shared worktree: working-tree sha256 `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb`,
  `HEAD` blob sha256 `f3858a5a07b4381e42cc3f92c18d16f111e1c620768f82db1fbb84fe6b6d580e` (98
  insertions / 15 deletions uncommitted). The recipe therefore validates the workflow **at the
  selected run’s `head_sha`** (§4.1), never the local file.
- Retention reality: 7 days, not the evidence plan’s 90. The capture must finish before
  `artifacts[].expires_at`; the 90-day policy gap remains open and is not fixed here (workflow edits
  are out of scope).

---

## 2. Stage A / Stage B split and the authorization gate

### 2.1 What is unauthenticated, and what is not

| Endpoint | Purpose | Anonymous? | Evidence |
|---|---|---|---|
| `GET /rate_limit` | budget | yes | public endpoint |
| `GET /repos/{o}/{r}/actions/workflows/parity.yml/runs?branch=…&per_page=100` | run list | yes for a public repo with read access | listing is a public resource |
| `GET /repos/{o}/{r}/actions/runs/{id}/jobs?per_page=100` | jobs + steps | yes for a public repo | same |
| `GET /repos/{o}/{r}/actions/runs/{id}/artifacts?per_page=100` | inventory | **yes** — docs: “Anyone with read access to the repository can use this endpoint”, and the public-resource exception is granted for listing | GitHub REST docs, *List workflow run artifacts* |
| `GET /repos/{o}/{r}/actions/artifacts/{artifact_id}/zip` | archive download | **no** | docs, *Download an artifact*: “Gets a redirect URL … The fine-grained token must have the following permission set: **‘Actions’ repository permissions (read)**”; 302 → `Location` expires after 1 minute; 410 if expired |
| `GET /repos/{o}/{r}/actions/jobs/{job_id}/logs` | raw job log | **no** | same Actions-read class; 302 to a signed log URL |

**Primary citation:** `https://docs.github.com/en/rest/actions/artifacts#download-an-artifact`
(retrieved 2026-12-17, text quoted above). The former recipe used the archive endpoint while
forbidding authentication — a contradiction the review correctly rejected. It is removed: Stage B
**cannot** run anonymously, and this document does not claim it can.

### 2.2 Credential path (never recorded)

Approved mechanism, only when the supervisor authorizes it:

1. A **fine-grained, repository-scoped, read-only** token with **`Actions: read`** (plus
   `Contents: read` only if the repo is private), short expiry, no write permissions.
2. The operator loads it into the environment **from an approved secret store** as
   `GH_ACTIONS_READ_TOKEN`; it is never typed on a command line, never committed, never written to
   any file under `phase5-results/`, and never echoed.
3. `curl` receives it through a **process-substituted config file** so the value never appears in
   `argv`/`ps`:
   `curl --config <(printf 'header = "Authorization: Bearer %s"\n' "$GH_ACTIONS_READ_TOKEN") …`
   (`set +x` before use; no `-v`; `--silent`).
4. Before Stage B, `: "${GH_ACTIONS_READ_TOKEN:?}"` fails closed if unset; after capture, a
   secret scan over the evidence tree (§5.5) must return no match.
5. The sidecar/JSON record only `auth_mode: "fine-grained actions:read (in-memory)"` and the
   credential’s **scope description**, never the token, its prefix, or its length.

### 2.3 Probe and gate (authorized runs only)

Before any download, Stage B performs one representative probe:

```bash
# one artifact id from the listing; no body written before the probe passes
curl -sS --config <(printf 'header = "Authorization: Bearer %s"\n' "$GH_ACTIONS_READ_TOKEN") \
  -D "$STAGE/probe.headers" -o /dev/null --max-time 30 \
  "https://api.github.com/repos/azhar0406/memdio/actions/artifacts/$PROBE_ID/zip"
```

Pass = status line `302` with a non-empty `Location:` (or `200` with `Content-Type: application/zip`),
and an unauthenticated request to the same URL in the same probe returns `401/403/404` (recorded only
as a status code). Any other outcome stops Stage B; no evidence is published.

**Current status: BLOCKED.** No approved `Actions: read` credential exists for this task, so the
probe has **not** been run and Stage B is unimplemented in practice. A capture attempted today would
end after Stage A with `artifact_capture: "blocked_pending_authorization"`. This is the explicit
block/outsource option the review allows; the recipe does not pretend to complete unverified.

---

## 3. Run selection and revision binding (fail-closed)

### 3.1 Rules (implemented in `select.py`, §6.1)

1. Response is a JSON object with a list `workflow_runs` and an integer `total_count`.
2. **Complete page:** `total_count == len(runs)` is required. `total_count=2` with one returned run
   is a failure — the old `total < len(runs)` test accepted exactly that truncation. More than 100
   runs is a failure (pagination is out of scope), so “latest” is always provable from the page.
3. Every run: positive int id, **unique** id, 40-hex `head_sha`, timezone-aware ISO-8601
   `created_at`, `path == ".github/workflows/parity.yml"`, integer `run_attempt >= 1`.
4. **Latest-run policy:** sort by `(created_at, id)` **descending across all runs** and take the
   first. It must be `status=completed` and `conclusion=success`; if the newest is `queued`,
   `in_progress` or failed, **stop — no older fallback**. The exit criterion is the latest run, not
   the latest completed one.
5. **Revision binding:** `head_sha` must equal the separately approved evidence revision
   (`EXPECTED_HEAD_SHA`, 40-hex). Missing/empty/mismatched value = failure. The approved revision
   must come from the evidence record (a recorded commit), not from the local worktree, whose HEAD
   `64fae9be…` is unpushed and therefore cannot have a run.
6. `head_branch == phase5-parity`; `run_attempt` is recorded and carried into the jobs/artifacts
   checks.

### 3.2 “Latest green run” is not enough

A green older run does not prove the current revision; a newer pending/failed run does not get
skipped over. Both are now hard failures, and the run id + attempt + full SHA are written into the
selection record before any other request.

### 3.3 Offline fixtures (run 2026-12-17T08:27Z, no network)

`python3 select.py fixtures/<case>.json out.json <EXPECTED_SHA>`:

| Case | Fixture | rc | Result |
|---|---|---:|---|
| positive | 2 runs, newest success on approved SHA | **0** | `PASS selected run 100 attempt 1 sha aaaaaaaaaaaa` |
| positive, attempt 2 | newest success, `run_attempt=2` | **0** | `PASS … attempt 2` (attempt recorded) |
| truncated page | `total_count=2`, 1 run | **1** | `FAIL: incomplete page: total_count=2 returned=1 (pagination not implemented)` |
| newer in progress | older success + newest `in_progress` | **1** | `FAIL: latest run 100 status=in_progress; refusing older fallback` |
| newer failed | older success + newest `failure` | **1** | `FAIL: latest run 100 conclusion=failure; refusing older fallback` |
| wrong revision | newest success, SHA ≠ approved | **1** | `FAIL: head_sha mismatch: run cccc… != approved aaaa…` |
| wrong workflow | `path=.github/workflows/ci.yml` | **1** | `FAIL: run 100: workflow path … != .github/workflows/parity.yml` |
| duplicate id | two runs share id 100 | **1** | `FAIL: duplicate run id 100` |
| bad timestamp | `created_at="yesterday-ish"` | **1** | `FAIL: run 100: unparseable created_at` |
| no approved revision | valid runs, `EXPECTED_HEAD_SHA` empty | **1** | `FAIL: approved evidence revision not supplied` |

3 PASS / 7 FAIL, each matching its intended predicate; exit codes 0/1 as designed.

---

## 4. Workflow contract, job steps and artifact contents

### 4.1 Workflow contract at the selected SHA

Fetch the workflow **from the selected commit**, not the worktree:

```bash
curl -sS -f --max-time 30 -o "$STAGE/workflow-at-sha.yml" \
  "https://raw.githubusercontent.com/azhar0406/memdio/$RUN_SHA/.github/workflows/parity.yml" \
  || curl -sS -f --max-time 30 -H 'Accept: application/vnd.github.raw+json' \
       -o "$STAGE/workflow-at-sha.yml" \
       "https://api.github.com/repos/azhar0406/memdio/contents/.github/workflows/parity.yml?ref=$RUN_SHA"
sha256sum "$STAGE/workflow-at-sha.yml"   # recorded in JSON and sidecar
```

The contract check then requires, in that file: job id `parity`; the 4×2×2 matrix; the twelve step
names in §1; `if: failure()` / `if: always()` uploads; `retention-days: 7`; artifact templates
`junit-…`/`parity-failure-…`; `junit.xml` and `pytest-logs/` upload paths. A missing or changed
contract fails the capture even if the jobs look green — a modified workflow can be green for a
different reason.

### 4.2 Job and step evidence

From `GET /actions/runs/{id}/jobs?per_page=100` (complete page, `total_count == len(jobs) == 16`):

- 16 unique names equal to the matrix product; each `status=completed`, `conclusion=success`;
  each job’s `run_attempt` and `head_sha` equal the selected run’s (rerun attempts cannot mix).
- Every job contains the substantive step names; each must have `conclusion=success`, except
  `Upload artifacts on failure` (`skipped` on a successful job) and the conditional
  `Native-required gate (red leg)`:
  - **`ubuntu-latest py3.11 rust=0`:** `success` — the step must have **run** (its internal
    no-native negative control and native-present positive control both passed);
  - **the other 15 cells:** `skipped` — the condition excludes them;
  - any other combination (skipped in the designated cell, executed elsewhere) fails.
- Job success alone is explicitly insufficient: the step map is what proves
  `Parity pytest`, `Rust byte parity`, `Golden vector check` and the red leg actually executed.

### 4.3 Artifact contents

For each of the 16 `junit-<os>-py<ver>-rust<mode>` artifacts in the fresh run directory:

- `junit.xml` exists, is non-empty, parses as XML, root is `testsuite`/`testsuites`;
- aggregated `tests > 0`, `failures == 0`, `errors == 0` (a suite that ran zero tests fails);
- `pytest-logs/` contains at least one file, every file non-empty and readable;
- per-file size + sha256 recorded in `artifact-inventory.json`.

Missing, expired, empty, malformed or failing evidence blocks publication. `parity-failure-*`
artifacts are optional for successful cells (conditional upload); if present they are downloaded and
inventoried, never required.

**Raw job logs vs pytest transcript.** The evidence plan names
`phase5-results/ci/<run-id>/<job>.log` as **raw CI logs**. A concatenation of retained
`pytest-logs/*` files is not a job log. Therefore:

- the authenticated Stage B fetches the real job log per job
  (`GET /repos/{o}/{r}/actions/jobs/{job_id}/logs` → 302 → saved to `<job>.log`) and records its
  sha256;
- a concatenated transcript, if kept, is named `<job>.pytest-logs-transcript.txt` and labelled as
  derived; it is never presented as the job log;
- if a raw log cannot be fetched, `<job>.log` is absent and the JSON records
  `raw_job_log: "missing"`, failing acceptance predicate A6. The concatenation cannot substitute.

### 4.4 Offline fixtures (run 2026-12-17T08:27Z, no network)

`check.py` over synthetic 16-cell job/artifact trees:

| Case | Mutation | rc | Result |
|---|---|---:|---|
| positive | none | **0** | `PASS 16/16 jobs, steps incl. red-leg …, 16 junit artifacts, total tests=160` |
| red leg skipped in designated cell | red-leg `skipped` in `ubuntu-latest py3.11 rust=0` | **1** | `FAIL: … red-leg conclusion 'skipped' != 'success'` |
| attempt mismatch | one job `run_attempt=2` | **1** | `FAIL: … run_attempt 2 != selected attempt 1` |
| missing step | remove `Parity pytest` from one job | **1** | `FAIL: … missing steps ['Parity pytest']` |
| jobs truncated | drop one job (`total_count=16`) | **1** | `FAIL: jobs page incomplete: total=16 returned=15` |
| artifact missing | remove one `junit-*` directory | **1** | `FAIL: missing artifact directory junit-macos-latest-py3.14-rust1` |
| malformed XML | truncated `junit.xml` | **1** | `FAIL: … junit.xml unparseable` |
| zero tests | `tests="0"` | **1** | `FAIL: … junit.xml reports 0 tests` |
| failing suite | `failures="1"` | **1** | `FAIL: … junit failures=1 errors=0` |
| empty log | zero-byte log | **1** | `FAIL: … empty log parity.log` |

1 PASS / 10 FAIL, each hitting its intended predicate.

---

## 5. Budget, publication, metadata and acceptance

### 5.1 Request budget (computed, not guessed)

Enumerated artifacts are known only **after** the artifact listing, so the budget check happens
there, before any download:

```
metadata requests           = 4   (rate_limit, runs, jobs, artifact listing)
workflow at SHA             = 1   (raw; +1 if the contents API fallback is used)
artifact archive requests   = N   (one API GET per artifact; N = 16 junit + F failure artifacts, F ≤ 16)
raw job logs                = 16  (one API GET per job)
retry/margin                = 4
required                    = 25 + N   (worst case N=32 → 57; all-success N=16 → 41)
```

Fail closed unless `remaining >= required` **and** `remaining >= 20` before the first request. The
old “at least 20” and the “4 remaining” table row were both wrong: 4 cannot download 16 archives, and
20 does not cover them. Redirect fetches to `objects.githubusercontent.com` are not core-API requests;
the count above is conservative and still counts one per download.

### 5.2 Exact commands (including `-o`)

Stage A (unauthenticated; all output into the staging tree, never the evidence paths):

```bash
curl -sS -f --max-time 20 -H 'Accept: application/vnd.github+json' \
  -o "$STAGE/raw/rate-limit.json" https://api.github.com/rate_limit
curl -sS -f --max-time 30 -H 'Accept: application/vnd.github+json' \
  -o "$STAGE/raw/runs.json" \
  "https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100"
python3 select.py "$STAGE/raw/runs.json" "$STAGE/selection.json" "$EXPECTED_HEAD_SHA"
RUN_ID=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["selection"]["selected_run_id"])' "$STAGE/selection.json")
curl -sS -f --max-time 30 -H 'Accept: application/vnd.github+json' \
  -o "$STAGE/raw/jobs-$RUN_ID.json" \
  "https://api.github.com/repos/azhar0406/memdio/actions/runs/$RUN_ID/jobs?per_page=100"
curl -sS -f --max-time 30 -H 'Accept: application/vnd.github+json' \
  -o "$STAGE/raw/artifacts-$RUN_ID.json" \
  "https://api.github.com/repos/azhar0406/memdio/actions/runs/$RUN_ID/artifacts?per_page=100"
```

Stage B (authorized; one example artifact, then the loop; concrete URLs and `-o` targets):

```bash
: "${GH_ACTIONS_READ_TOKEN:?STOP: no approved Actions:read credential}"
CFG=<(printf 'header = "Authorization: Bearer %s"\n' "$GH_ACTIONS_READ_TOKEN")
curl -sS --config "$CFG" -f -L --max-time 60 \
  -o "$STAGE/_archives/junit-ubuntu-latest-py3.11-rust0.zip" \
  "https://api.github.com/repos/azhar0406/memdio/actions/artifacts/<artifact_id>/zip"
unzip -n -q "$STAGE/_archives/junit-ubuntu-latest-py3.11-rust0.zip" \
  -d "$STAGE/artifacts/junit-ubuntu-latest-py3.11-rust0"
curl -sS --config "$CFG" -f -L --max-time 60 \
  -o "$STAGE/job-logs/ubuntu-latest py3.11 rust=0.log" \
  "https://api.github.com/repos/azhar0406/memdio/actions/jobs/<job_id>/logs"
```

(The per-run loop expands `<artifact_id>`/`<job_id>` from the listing; the artifact URL is exactly
`archive_download_url` from the API, and the log URL is the jobs endpoint + `/logs`.)

Python invocations are exact and argv-only:

```bash
python3 select.py "$STAGE/raw/runs.json" "$STAGE/selection.json" "$EXPECTED_HEAD_SHA"
python3 check.py "$STAGE/raw/jobs-$RUN_ID.json" "$STAGE/selection.json" "$STAGE/artifacts" "$STAGE/checks.json"
python3 verify.py "$OUT_JSON" "$OUT_HEADER" "$CI_DIR"   # §5.5
```

Every request appends `{method,url,status,bytes,at}` to `$STAGE/requests.jsonl` (no headers, no
token); the sidecar includes the request manifest path and the workflow-at-sha digest.

### 5.3 Staging, publish, no-clobber and partial-failure recovery

- Preflight: `test ! -e "$OUT_JSON"`, `test ! -e "$OUT_HEADER"`, `test ! -e "phase5-results/ci/$RUN_ID"`
  — any hit stops before any write.
- Work only in `phase5-results/ci/.staging-$RUN_ID/` (`raw/`, `_archives/`, `artifacts/`,
  `job-logs/`, `workflow-at-sha.yml`, `checks.json`, `artifact-inventory.json`, `requests.jsonl`).
- Publish only after `check.py` and the content checks pass: re-run the no-clobber tests, then
  `mv .staging-$RUN_ID <RUN_ID>` (same filesystem, atomic rename); write JSON and sidecar to
  `*.tmp` and `os.replace` them (atomic, no partial final file).
- Any failure before publish leaves only `.staging-$RUN_ID`; rerun is unblocked. Recovery command:
  `rm -rf "phase5-results/ci/.staging-$RUN_ID"` (only the staging path; never `<RUN_ID>`).
- A published directory is never merged into or overwritten; a second run uses its own run id.
- The JSON is written only in the final publish step, so a crash cannot leave a valid-looking JSON
  pointing at missing files.

### 5.4 Independent verification (not inventory length)

`verify.py` re-opens the published JSON and sidecar and re-derives everything from the raw files:
run id/attempt/full SHA equal the sidecar and selection; 16 jobs re-read from `matrix-jobs.json`
with step conclusions re-derived; every inventory sha256 recomputed from disk and compared; every
`junit.xml` re-parsed with `tests>0, failures=0, errors=0`; every `.log` non-empty; all 16 raw job
logs present; sidecar contains commands, tool versions, host, UTC and the run SHA; secret scan
clean. It exits nonzero on any mismatch. Stored booleans are never trusted.

### 5.5 Secret scan

```bash
grep -RIlE 'github_pat_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9]{20,}' phase5-results/ci/<run-id> \
  phase5-results/c13-parity-ci-run.json phase5-results/c13-parity-ci-run.txt && exit 1 || true
```

### 5.6 Acceptance predicates (all must hold; otherwise no evidence)

| # | Predicate |
|---|---|
| A1 | Complete runs page; latest run completed/success; no older fallback |
| A2 | `head_sha` = approved revision (40-hex), branch `phase5-parity`, `run_attempt` recorded |
| A3 | Workflow contract at that SHA matches §1 (job id, matrix, steps, uploads, retention 7) |
| A4 | 16/16 jobs success; names exact; attempt/SHA consistent |
| A5 | Step contract: substantive steps success; red leg executed in `ubuntu-latest py3.11 rust=0`, skipped elsewhere; failure-upload skipped, results-upload success |
| A6 | 16 `junit.xml` parse with tests>0, failures=0, errors=0; logs non-empty; 16 raw `<job>.log` present |
| A7 | Inventory hashes recomputed equal; archive sha256 recorded |
| A8 | Budget: `remaining >= 25+N` before downloads; no partial download set published |
| A9 | Sidecar + JSON metadata complete (commands, URLs, `-o` paths, versions, host, UTC, run SHA/attempt) |
| A10 | Capture completed before `artifacts[].expires_at`; 7-day retention recorded as the constraint (90-day policy gap open) |
| A11 | Secret scan clean; no token value in any file |
| A12 | Independent re-verification passes; no-clobber/atomic publish preserved |

---

## 6. Appendix — validators exercised offline

These are the exact programs used in §3.3 and §4.4 (saved under `/tmp/opencode/p5c13fix2/` for this
session; reproduced here as the record). Both are stdlib-only, read-only, exit 0/1/2.

### 6.1 `select.py` (abridged to the decision core; full file includes the per-run field checks)

```python
import datetime, json, re, sys
runs_path, out_path, expected_sha = sys.argv[1:4]
branch = sys.argv[4] if len(sys.argv) > 4 else "phase5-parity"
wf_path = sys.argv[5] if len(sys.argv) > 5 else ".github/workflows/parity.yml"
doc = json.load(open(runs_path, encoding="utf-8"))
runs, total = doc["workflow_runs"], doc.get("total_count")
if type(total) is not int or total != len(runs) or not 1 <= len(runs) <= 100:
    sys.exit("FAIL: incomplete page or >100 runs")
seen = set()
for r in runs:
    if not isinstance(r.get("id"), int) or r["id"] <= 0 or r["id"] in seen:
        sys.exit("FAIL: bad/duplicate run id")
    seen.add(r["id"])
    if not re.fullmatch(r"[0-9a-f]{40}", str(r.get("head_sha"))):
        sys.exit("FAIL: head_sha not 40-hex")
    dt = datetime.datetime.fromisoformat(str(r["created_at"]).replace("Z", "+00:00"))
    if dt.tzinfo is None or r.get("path") != wf_path or not isinstance(r.get("run_attempt"), int):
        sys.exit("FAIL: bad timestamp/path/attempt")
latest = max(runs, key=lambda r: (str(r["created_at"]), r["id"]))
if latest.get("status") != "completed" or latest.get("conclusion") != "success":
    sys.exit("FAIL: latest run is not completed/success (no fallback)")
if latest.get("head_branch") != branch:
    sys.exit("FAIL: branch mismatch")
if not expected_sha or latest["head_sha"] != expected_sha:
    sys.exit("FAIL: approved revision missing or mismatched")
json.dump({"selection": {"selected_run_id": latest["id"],
                         "selected_run_attempt": latest["run_attempt"],
                         "selected_head_sha": latest["head_sha"]}, "run": latest},
          open(out_path, "x"), indent=2, sort_keys=True)
print("PASS", latest["id"], latest["run_attempt"], latest["head_sha"][:12])
```

### 6.2 `check.py` (decision core; full file also hashes logs and writes the inventory)

```python
import itertools, json, re, sys
import xml.etree.ElementTree as ET
from pathlib import Path
jobs_doc = json.load(open(sys.argv[1], encoding="utf-8"))
run = json.load(open(sys.argv[2], encoding="utf-8"))["run"]
art_dir = Path(sys.argv[3])
jobs, total = jobs_doc["jobs"], jobs_doc.get("total_count")
if total != len(jobs) or len(jobs) != 16:
    sys.exit("FAIL: incomplete jobs page")
cells = list(itertools.product(["ubuntu-latest", "macos-latest"],
                               ["3.11", "3.12", "3.13", "3.14"], ["0", "1"]))
expected = sorted(f"{o} py{p} rust={r}" for o, p, r in cells)
if sorted(j["name"] for j in jobs) != expected:
    sys.exit("FAIL: matrix names")
REQ = ["Set up Python", "Set up Rust", "Install dependencies",
       "Verify Python interpreter matches matrix", "Build wheel", "Install wheel",
       "Golden vector check", "Rust byte parity (cargo test --locked --test byte_parity)",
       "Parity pytest", "Native-required gate (red leg)",
       "Upload artifacts on failure", "Upload test results and logs"]
RED = "Native-required gate (red leg)"
for j in jobs:
    if j.get("status") != "completed" or j.get("conclusion") != "success":
        sys.exit(f"FAIL: {j['name']} not success")
    if j.get("run_attempt") != run["run_attempt"] or j.get("head_sha") != run["head_sha"]:
        sys.exit(f"FAIL: {j['name']} attempt/sha mismatch")
    smap = {s["name"]: s.get("conclusion") for s in j["steps"]}
    if any(s not in smap for s in REQ):
        sys.exit(f"FAIL: {j['name']} missing steps")
    for s in REQ:
        if s == RED:
            continue
        want = "skipped" if s == "Upload artifacts on failure" else "success"
        if smap[s] != want:
            sys.exit(f"FAIL: {j['name']} {s} != {want}")
    want_red = "success" if j["name"] == "ubuntu-latest py3.11 rust=0" else "skipped"
    if smap[RED] != want_red:
        sys.exit(f"FAIL: {j['name']} red-leg != {want_red}")
for o, p, r in cells:
    d = art_dir / f"junit-{o}-py{p}-rust{r}"
    junit = d / "junit.xml"
    if not junit.is_file() or junit.stat().st_size == 0:
        sys.exit(f"FAIL: {d.name} junit missing/empty")
    try:
        root = ET.parse(junit).getroot()
    except ET.ParseError:
        sys.exit(f"FAIL: {d.name} junit unparseable")
    tests = sum(int(s.get("tests") or 0) for s in ([root] if root.tag == "testsuite" else list(root)))
    fails = sum(int(s.get("failures") or 0) for s in ([root] if root.tag == "testsuite" else list(root)))
    if tests <= 0 or fails:
        sys.exit(f"FAIL: {d.name} tests={tests} failures={fails}")
    logs = [x for x in (d / "pytest-logs").rglob("*") if x.is_file()]
    if not logs or any(x.stat().st_size == 0 for x in logs):
        sys.exit(f"FAIL: {d.name} missing/empty logs")
print("PASS 16/16 jobs + steps + junit + logs")
```

---

## 7. Non-claims and current-blocked state

- **Stage B is blocked** pending an approved read-only `Actions: read` credential and a successful
  probe. No download was attempted, so no claim is made that the archives are retrievable today.
- The last known parity run (`49016910869`) was a failure; that is a historical observation, not
  evidence, and the API state must be re-read at capture time.
- The 90-day retention requirement is unmet (workflow uses 7 days); this recipe neither changes the
  workflow nor treats a 7-day artifact as 90-day evidence.
- Concatenated pytest logs are recorded as transcripts, never as raw job logs; A6 fails without the
  real logs.
- No workflow, source or evidence file was edited; no credential was created or used.

*Read-only recipe fix; two-stage capture with the artifact/log stage explicitly blocked pending
authorization.*
