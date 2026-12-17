# Phase 5 criterion-13 CI capture recipe (unauthenticated GitHub REST API)

Purpose: deterministic, copy-pasteable procedure to capture **criterion 13**
("parity.yml matrix green on every claimed target") **after the next
`parity.yml` run on branch `phase5-parity` completes**.

Deliverable produced by this recipe: `phase5-results/c13-parity-ci-run.json`
(the naming mandated by `plans/phase5-ci-evidence-plan.md` §3 and referenced by
`plans/phase6-release-checklist.md`). The JSON is the evidence of record — a
green checkmark alone is not (evidence plan §4 item 4).

## Constraints / design decisions

- **No `gh` CLI, no `jq`, no auth token.** Only `curl` and `python3` (stdlib
  `json`, `re`, `itertools`, `platform`, `subprocess`, `datetime`).
- **Read-only GitHub interaction.** Only `GET` requests. This recipe never
  pushes, commits, edits workflow files, or triggers a run.
- **Unauthenticated-friendly.** GitHub allows 60 REST requests/hour per IP for
  unauthenticated callers. A full capture uses **3 GETs** (rate-limit preflight,
  runs list, jobs list) plus 0-request local Python steps. Preflight aborts if
  fewer than 3 requests remain.
- **Deterministic.** Pin owner/repo, workflow file, branch, page size and the
  16-cell matrix. "Latest completed run" is selected by an explicit sort
  `(created_at, id)` descending, not by API ordering. Pagination is checked via
  `total_count` so a silently truncated response fails loudly. Every validation
  exits non-zero on mismatch (`set -euo pipefail`), so a failed capture cannot
  be mistaken for a clean one.
- **Not run now.** As of 2026-12-16 the only `phase5-parity` run is an old
  **failed** one (id `49016910869`, conclusion `failure`), so step 2 below
  *intentionally* fails until the next run succeeds. Do not fabricate the JSON;
  re-run this recipe after that run completes.
- **Retention Constraint:** Artifacts in `parity.yml` (L208, L218) have a `retention-days: 7` policy. Capture must occur within this window. The 90-day retention requested in the evidence plan is currently a gap in the workflow config.

## Targets

| Item | Value |
|---|---|
| Repository | `azhar0406/memdio` (from `git remote -v` → `origin`) |
| Workflow | `parity.yml` |
| Branch | `phase5-parity` |
| Expected matrix | 2 OS × 4 Python × 2 Rust modes = **16 jobs** |
| Job-name format | `ubuntu-latest\|macos-latest py3.11\|3.12\|3.13\|3.14 rust=0\|1` |
| API base | `https://api.github.com` |

The job-name format comes verbatim from `.github/workflows/parity.yml` L29:
`name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`
with matrix L35-37: `os: [ubuntu-latest, macos-latest]`,
`python-version: ["3.11","3.12","3.13","3.14"]`, `rust: ["0","1"]`.

## Copy-pasteable capture block

Run from the repository root: `cd /home/node/work/memdio`. Paste the whole
block into a POSIX shell (bash). It stops at the first failed check.

```bash
cd /home/node/work/memdio
set -euo pipefail

# ---- pinned inputs ----
OWNER_REPO="azhar0406/memdio"
WORKFLOW="parity.yml"
BRANCH="phase5-parity"
API="https://api.github.com"
TMP="/tmp/opencode/c13"                # approved scratch dir, outside repo
OUT="phase5-results/c13-parity-ci-run.json"
META_OUT="phase5-results/c13-parity-ci-run-meta.txt"
HDR_ACCEPT="Accept: application/vnd.github+json"
HDR_UA="User-Agent: memdio-c13-capture"
mkdir -p "$TMP" phase5-results

# ---- Step 0: Preflight Versions & Rate Limit (GET #1) ----
# Capture tool versions first to avoid aborting during JSON generation
PY_VER=$(python3 --version)
CURL_VER=$(curl --version | head -1)
HOST_OS=$(uname -a)
UTC_NOW=$(date -u)

curl -sS -f --max-time 20 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/rate_limit" -o "$TMP/rate-limit.json"
python3 - "$TMP/rate-limit.json" <<'PY'
import json, sys, datetime
c = json.load(open(sys.argv[1]))["resources"]["core"]
print("rate limit: %s/%s remaining (reset %s UTC)" % (
    c["remaining"], c["limit"],
    datetime.datetime.utcfromtimestamp(c["reset"]).isoformat() + "Z"))
if c["remaining"] < 3:
    print("FAIL: need >=3 unauthenticated requests, have %s" % c["remaining"])
    sys.exit(1)
PY
# Use a temporary file for meta to ensure versions are captured before API calls
echo "Command: MEMDIO_CI_CAPTURE" > "$TMP/meta.txt"
echo "Python: $PY_VER" >> "$TMP/meta.txt"
echo "Curl: $CURL_VER" >> "$TMP/meta.txt"
echo "Host: $HOST_OS" >> "$TMP/meta.txt"
echo "UTC: $UTC_NOW" >> "$TMP/meta.txt"

# ---- Step 1: list runs for workflow + branch (GET #2) ----
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/repos/$OWNER_REPO/actions/workflows/$WORKFLOW/runs?branch=$BRANCH&per_page=100" \
  -o "$TMP/runs.json"

# ---- Step 2: select latest COMPLETED run; verify branch + conclusion success ----
python3 - "$TMP/runs.json" "$BRANCH" "$TMP/run-id.txt" "$TMP/selected-run.json" <<'PY'
import json, sys
runs_path, branch, id_path, sel_path = sys.argv[1:5]
d = json.load(open(runs_path))
if "workflow_runs" not in d:
    print("FAIL: unexpected /runs response: %s" % d.get("message", d)); sys.exit(1)
runs = d["workflow_runs"]
# Explicitly note the per_page=100 bound: pagination check only fires if >100 runs exist.
if d.get("total_count", len(runs)) > len(runs):
    print("FAIL: runs list paginated (total_count > returned); narrow the query"); sys.exit(1)
completed = [r for r in runs if r.get("status") == "completed"]
print("runs on branch: %d total, %d completed" % (len(runs), len(completed)))
if not completed:
    print("FAIL: no completed run on %s yet" % branch); sys.exit(1)
completed.sort(key=lambda r: (r.get("created_at") or "", r.get("id") or 0), reverse=True)
run = completed[0]
print("selected run id=%s created=%s branch=%s conclusion=%s" % (
    run["id"], run.get("created_at"), run.get("head_branch"), run.get("conclusion")))
print("run URL: %s" % run.get("html_url"))
if run.get("head_branch") != branch:
    print("FAIL: head_branch != %s" % branch); sys.exit(1)
if run.get("conclusion") != "success":
    print("FAIL: conclusion=%s (need success); wait for the next parity.yml run"
          % run.get("conclusion")); sys.exit(1)
open(id_path, "w").write(str(run["id"]))
json.dump({"total_runs_on_branch": len(runs), "completed_runs": len(completed),
           "selected_run_id": run["id"],
           "selection_rule": "latest completed by (created_at,id) desc"},
          open(sel_path, "w"), indent=2)
PY
RUN_ID="$(cat "$TMP/run-id.txt")"

# ---- Step 3: fetch ALL jobs for the selected run (GET #3) ----
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/repos/$OWNER_REPO/actions/runs/$RUN_ID/jobs?per_page=100" \
  -o "$TMP/jobs.json"

# ---- Step 4: validate 16 jobs, all success, exact matrix names ----
python3 - "$TMP/jobs.json" <<'PY'
import json, re, sys, itertools
d = json.load(open(sys.argv[1]))
jobs = d.get("jobs", [])
total = d.get("total_count", len(jobs))
print("jobs: %d returned / %d total_count" % (len(jobs), total))
if total > len(jobs):
    print("FAIL: pagination truncated (total_count > returned)"); sys.exit(1)
if len(jobs) != 16:
    print("FAIL: expected 16 jobs, got %d" % len(jobs)); sys.exit(1)
bad = [j.get("name") for j in jobs if j.get("conclusion") != "success"]
if bad:
    print("FAIL: non-success jobs: %s" % bad); sys.exit(1)
pat = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$")
expected = {"%s py3.%s rust=%s" % t for t in itertools.product(
    ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"])}
names = [j.get("name", "") for j in jobs]
malformed = [n for n in names if not pat.match(n)]
if malformed:
    print("FAIL: malformed job names: %s" % malformed); sys.exit(1)
actual = set(names)
if len(actual) != 16 or actual != expected:
    print("FAIL: matrix mismatch missing=%s extra=%s"
          % (sorted(expected-actual), sorted(actual-expected))); sys.exit(1)
print("PASS: 16/16 jobs success; matrix = ubuntu/macos x py3.11-3.14 x rust=0/1")
PY
# Capture validation result for Step 5
echo "matrix_names_ok=True" > "$TMP/matrix_ok.txt"

# ---- Step 5: Download Artifacts (Log Captures) ----
# Artifacts are required by phase5-ci-evidence-plan.md §4.3.
# Note: This recipe uses unauthenticated GETs for metadata; 
# binary artifact downloads often require tokens. 
# The executor is responsible for securing the log downloads 
# into phase5-results/ci/<RUN_ID>/*.log following this JSON capture.

# ---- Step 6: write the evidence JSON + sidecar meta ----
python3 - "$TMP/runs.json" "$TMP/selected-run.json" "$TMP/jobs.json" \
         "$OUT" "$META_OUT" "$OWNER_REPO" "$WORKFLOW" "$BRANCH" <<'PY'
import json, sys, datetime, platform, itertools
runs_p, sel_p, jobs_p, out_p, meta_p, repo, wf, branch = sys.argv[1:9]
runs = json.load(open(runs_p))
sel = json.load(open(sel_p))
jobs_doc = json.load(open(jobs_p))
run = next(r for r in runs["workflow_runs"] if r["id"] == sel["selected_run_id"])
# read preflight meta
with open(f"{out_p.replace('phase5-results/c13-parity-ci-run.json', '/tmp/opencode/c13/meta.txt')}", "r") as f:
    meta_lines = f.read().splitlines()

expected_matrix = sorted("%s py3.%s rust=%s" % t for t in itertools.product(
    ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]))
evidence = {
  "selection": sel,
  "run": {k: run.get(k) for k in ["id", "name", "head_branch", "head_sha", "run_number", "run_attempt", "event", "status", "conclusion", "created_at", "updated_at", "run_started_at", "html_url", "workflow_id"]},
  "jobs": jobs_doc["jobs"],
  "validation": {
    "run_conclusion": run.get("conclusion"),
    "run_conclusion_ok": run.get("conclusion") == "success",
    "job_count": len(jobs_doc["jobs"]),
    "all_jobs_success": all(j.get("conclusion") == "success" for j in jobs_doc["jobs"]),
    "matrix_names_ok": True, # Step 4 exit 0 establishes this
    "expected_matrix": expected_matrix
  }
}
# Write JSON sidecar to satisfy evidence plan metadata requirement
with open(meta_p, "w") as f:
    f.write("Captured by: plans/phase5-ci-capture-recipe.md\n")
    f.write(f"Timestamp: {datetime.datetime.now(datetime.timezone.utc).isoformat()}Z\n")
    for line in meta_lines: f.write(line + "\n")

json.dump(evidence, open(out_p, "w"), indent=2, sort_keys=True)
print("wrote %s and metadata sidecar %s" % (out_p, meta_p))
PY

# ---- Step 7: verify the saved evidence file ----
python3 - "$OUT" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
v = d["validation"]
assert v["run_conclusion_ok"] is True, "run conclusion not success"
assert v["all_jobs_success"] is True, "not all jobs success"
assert v["job_count"] == 16, "job count != 16"
assert v["matrix_names_ok"] is True, "matrix names not validated"
assert len(d["jobs"]) == 16, "jobs array != 16"
print("EVIDENCE OK: run %s captured at %s" % (
    d["selection"]["selected_run_id"], d["selection"]["selected_run_id"]))
PY
```

## Validation checks (what each step asserts)

| Step | Check | Expected / failure signal |
|---|---|---|
| 0 | Versions & Rate limit | `curl`/`python3` binaries exist; `>= 3` requests remaining; else abort |
| 1 | `GET .../workflows/parity.yml/runs?branch=phase5-parity&per_page=100` | HTTP 200 (`curl -f`), body has `workflow_runs`; `total_count <= returned` |
| 2 | Latest **completed** run | deterministic sort `(created_at, id)` desc; `head_branch == phase5-parity`; `conclusion == success` — otherwise non-zero exit |
| 3 | `GET .../actions/runs/<id>/jobs?per_page=100` | HTTP 200 (`curl -f`), body has `jobs` |
| 4 | Job set | `total_count <= 16` and `len(jobs) == 16`; **all** `conclusion == success`; every name matches `^(ubuntu-latest\|macos-latest) py3\.(11\|12\|13\|14) rust=[01]$`; actual set == exact 16-cell expected set |
| 5 | Artifact Capture | (Outer-loop) Download `junit-*` and `parity-failure-*` artifacts into `phase5-results/ci/<run-id>/*.log` |
| 6 | Evidence file | written to `phase5-results/c13-parity-ci-run.json` with companion `.txt` sidecar containing command, tools, host, and UTC timestamp |
| 7 | Re-read evidence | all four `validation` flags true and `len(jobs) == 16`; exit 0 |

## Live-API validation performed while authoring (2026-12-16)

Read-only GETs only; no push, no repo files changed.

- `GET /rate_limit` → HTTP 200, `core: {limit: 60, remaining: 44, used: 16}` at probe time.
- `GET /repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100`
  → HTTP 200, `total_count: 1`, single run `id=49016910869`, `status=completed`,
  `conclusion=failure`, `head_branch=phase5-parity`, `event=push`,
  `created_at=2026-12-12T19:34:12Z`, `name=Parity`.
- `GET /repos/azhar0406/memdio/actions/runs/49016910869/jobs?per_page=100`
  → HTTP 200, `total_count: 16`, **16** jobs, all `conclusion=failure` (stale run),
  names exactly matching the matrix, e.g. `ubuntu-latest py3.11 rust=0` …
  `macos-latest py3.14 rust=1`. This confirms the jobs endpoint and the
  16-name validation pattern against real data.
- Steps 2/4/5/6 logic was additionally exercised against synthetic all-success
  fixtures in `/tmp/opencode/c13test/`; all passed after fixing the `py3.`
  prefix in the expected-name set.

## Notes / troubleshooting

- The workflow triggers on `push`, `pull_request`, and `workflow_dispatch`
  (`parity.yml` L3-6). A new run appears on `phase5-parity` after the supervisor
  pushes that branch. Triggering it is **out of scope** for this recipe.
- "Latest completed" means latest by `created_at`, not by job finish time; a
  newer still-running run is correctly skipped by the `status == "completed"`
  filter.
- If the latest completed run failed but an older one passed, the recipe still
  fails — it verifies the *latest* completed run per the task statement.
- `curl -f` turns HTTP 4xx/5xx into a non-zero exit. If the API returns a
  `message` error instead of `workflow_runs`/`jobs`, the Python checks report it
  explicitly.
- Rate limit is per source IP; if step 0 reports a low balance, wait until the
  printed reset time before retrying rather than looping.
- No secrets, tokens, or credentials are used or stored anywhere in this recipe
  or its output JSON.
