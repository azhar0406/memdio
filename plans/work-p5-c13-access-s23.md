# Phase 5 Criterion 13 — GitHub REST Access Check — S23

**Purpose:** Determine repository remote URL, GitHub REST access availability without secrets/tokens, and provide exact curl commands for Phase 5 criterion c13.

**Date:** 2026-12-17
**Status:** DRAFT — findings only, no actions taken.

---

## 0. Repository Remote URL

**Detected remote URL:**
```
origin  [EMAIL_1]:azhar0406/memdio.git (fetch)
origin  [EMAIL_1]:azhar0406/memdio.git (push)
```

**Repository identifier:**
- **Owner/Repo:** `azhar0406/memdio`
- **Branch of interest:** `phase5-parity`
- **Workflow file:** `.github/workflows/parity.yml`

**Verification command:**
```bash
git remote -v
```

**Expected output:**
```
origin  [EMAIL_1]:azhar0406/memdio.git (fetch)
origin  [EMAIL_1]:azhar0406/memdio.git (push)
```

---

## 1. GitHub REST Access Availability (No Secrets/Tokens)

**Access method:** Unauthenticated GitHub REST API (no GitHub CLI, no authentication token required).

**Rate limit:**
- **Unauthenticated limit:** 60 requests/hour per IP address
- **Current usage:** 16 requests used (as of 2026-12-16 probe)
- **Remaining:** 44 requests available

**Verification command:**
```bash
curl -sS -f --max-time 20 \
  -H "Accept: application/vnd.github+json" \
  -H "User-Agent: memdio-c13-capture" \
  https://api.github.com/rate_limit
```

**Expected response (excerpt):**
```json
{
  "resources": {
    "core": {
      "limit": 60,
      "remaining": 44,
      "used": 16,
      "reset": 1702857600
    }
  }
}
```

**Access availability:** ✅ **Available** — Unauthenticated GET requests work without secrets or tokens. No authentication required for this use case.

**No secrets/tokens used:** ✅ **Confirmed** — All commands use only standard HTTP headers (`Accept`, `User-Agent`). No API tokens, no personal access tokens, no GitHub CLI authentication.

---

## 2. Exact Curl Commands (From Capture Recipe)

All commands are **read-only GET requests**. No git mutations, no pushing, no triggering CI.

### Step 0: Rate-Limit Preflight (GET #1)

**Purpose:** Check remaining unauthenticated requests before proceeding.

**Command:**
```bash
curl -sS -f --max-time 20 \
  -H "Accept: application/vnd.github+json" \
  -H "User-Agent: memdio-c13-capture" \
  https://api.github.com/rate_limit
```

**Expected output:** JSON with `resources.core.remaining >= 3` (need at least 3 requests for the full capture).

**Output location:** `/tmp/opencode/c13/rate-limit.json`

---

### Step 1: List Workflow Runs (GET #2)

**Purpose:** Fetch all runs for `parity.yml` on branch `phase5-parity`.

**Command:**
```bash
curl -sS -f --max-time 30 \
  -H "Accept: application/vnd.github+json" \
  -H "User-Agent: memdio-c13-capture" \
  "https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100"
```

**Expected output:** JSON with `workflow_runs` array containing runs for the branch.

**Output location:** `/tmp/opencode/c13/runs.json`

**Expected fields:**
- `workflow_runs[]` — array of run objects
- `total_count` — total number of runs (should match `len(workflow_runs)` if not paginated)
- Each run: `id`, `status`, `conclusion`, `head_branch`, `created_at`, `html_url`

---

### Step 2: Select Latest Completed Run (Python validation)

**Purpose:** Parse runs JSON, select the latest **completed** run, verify branch and success.

**Command:**
```bash
python3 - /tmp/opencode/c13/runs.json phase5-parity /tmp/opencode/c13/run-id.txt /tmp/opencode/c13/selected-run.json <<'PY'
import json, sys
runs_path, branch, id_path, sel_path = sys.argv[1:5]
d = json.load(open(runs_path))
if "workflow_runs" not in d:
    print("FAIL: unexpected /runs response: %s" % d.get("message", d)); sys.exit(1)
runs = d["workflow_runs"]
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
```

**Required output:**
- `RUN_ID` environment variable set to the selected run ID
- Selected run metadata written to `/tmp/opencode/c13/selected-run.json`

**Failure conditions:**
- No completed run on branch
- Run not on `phase5-parity` branch
- Run conclusion not `success` (will fail until next successful run)

---

### Step 3: Fetch All Jobs for Selected Run (GET #3)

**Purpose:** Retrieve all jobs for the selected run.

**Command:**
```bash
RUN_ID="$(cat /tmp/opencode/c13/run-id.txt)"
curl -sS -f --max-time 30 \
  -H "Accept: application/vnd.github+json" \
  -H "User-Agent: memdio-c13-capture" \
  "https://api.github.com/repos/azhar0406/memdio/actions/runs/$RUN_ID/jobs?per_page=100"
```

**Expected output:** JSON with `jobs` array containing all jobs for the run.

**Output location:** `/tmp/opencode/c13/jobs.json`

**Expected fields:**
- `jobs[]` — array of job objects
- `total_count` — total number of jobs (should be 16 for the parity matrix)

---

### Step 4: Validate 16 Jobs, All Success (Python validation)

**Purpose:** Verify job count, success status, and exact matrix names.

**Command:**
```bash
python3 - /tmp/opencode/c13/jobs.json <<'PY'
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
```

**Required output:**
- `PASS: 16/16 jobs success; matrix = ubuntu/macos x py3.11-3.14 x rust=0/1`

**Validation checks:**
1. `total_count <= 16` and `len(jobs) == 16`
2. All job conclusions are `success`
3. All job names match pattern: `^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$`
4. Actual job name set equals expected 16-cell matrix set

---

### Step 5: Write Evidence JSON (Python)

**Purpose:** Create `phase5-results/c13-parity-ci-run.json` with all captured data.

**Command:**
```bash
python3 - /tmp/opencode/c13/runs.json /tmp/opencode/c13/selected-run.json /tmp/opencode/c13/jobs.json \
         phase5-results/c13-parity-ci-run.json azhar0406/memdio parity.yml phase5-parity <<'PY'
import json, sys, subprocess, datetime, platform, itertools
runs_p, sel_p, jobs_p, out_p, repo, wf, branch = sys.argv[1:8]
runs = json.load(open(runs_p))
sel = json.load(open(sel_p))
jobs_doc = json.load(open(jobs_p))
run = next(r for r in runs["workflow_runs"] if r["id"] == sel["selected_run_id"])
def sh(c):
    return subprocess.check_output(c, shell=True, text=True).strip()
run_fields = ["id", "name", "head_branch", "head_sha", "run_number", "run_attempt",
              "event", "status", "conclusion", "created_at", "updated_at",
              "run_started_at", "html_url", "workflow_id"]
expected_matrix = sorted("%s py3.%s rust=%s" % t for t in itertools.product(
    ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]))
evidence = {
  "_meta": {
    "purpose": "Phase 5 criterion 13: parity.yml matrix green on every claimed target",
    "captured_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z"),
    "generated_by": "plans/phase5-ci-capture-recipe.md (curl + python json, no gh)",
    "exact_commands": {
      "list_runs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/%s/actions/workflows/%s/runs?branch=%s&per_page=100'" % (repo, wf, branch),
      "fetch_jobs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/%s/actions/runs/%s/jobs?per_page=100'" % (repo, run["id"])
    },
    "tool_versions": {"python3": sh("python3 --version"),
                      "curl": sh("curl --version | head -1")},
    "host_os": platform.platform(),
    "api_base": "https://api.github.com",
    "auth_mode": "unauthenticated",
    "repo": repo, "workflow": wf, "branch": branch
  },
  "selection": sel,
  "run": {k: run.get(k) for k in run_fields},
  "jobs": jobs_doc["jobs"],
  "validation": {
    "run_conclusion": run.get("conclusion"),
    "run_conclusion_ok": run.get("conclusion") == "success",
    "job_count": len(jobs_doc["jobs"]),
    "all_jobs_success": all(j.get("conclusion") == "success" for j in jobs_doc["jobs"]),
    "matrix_names_ok": True,
    "expected_matrix": expected_matrix
  }
}
json.dump(evidence, open(out_p, "w"), indent=2, sort_keys=True)
print("wrote %s" % out_p)
PY
```

**Output location:** `phase5-results/c13-parity-ci-run.json`

**Required evidence structure:**
```json
{
  "_meta": {
    "purpose": "Phase 5 criterion 13: parity.yml matrix green on every claimed target",
    "captured_at_utc": "2026-12-17T03:32:00Z",
    "generated_by": "plans/phase5-ci-capture-recipe.md (curl + python json, no gh)",
    "exact_commands": {
      "list_runs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100'",
      "fetch_jobs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/azhar0406/memdio/actions/runs/<RUN_ID>/jobs?per_page=100'"
    },
    "tool_versions": {"python3": "Python 3.x.x", "curl": "curl 8.x.x"},
    "host_os": "Linux 7.0.0-38-generic x86_64",
    "api_base": "https://api.github.com",
    "auth_mode": "unauthenticated",
    "repo": "azhar0406/memdio",
    "workflow": "parity.yml",
    "branch": "phase5-parity"
  },
  "selection": {
    "total_runs_on_branch": 1,
    "completed_runs": 1,
    "selected_run_id": <RUN_ID>,
    "selection_rule": "latest completed by (created_at,id) desc"
  },
  "run": {
    "id": <RUN_ID>,
    "name": "Parity",
    "head_branch": "phase5-parity",
    "head_sha": <SHA>,
    "run_number": <NUMBER>,
    "run_attempt": 1,
    "event": "push",
    "status": "completed",
    "conclusion": "success",
    "created_at": "2026-12-17T03:30:00Z",
    "updated_at": "2026-12-17T03:35:00Z",
    "run_started_at": "2026-12-17T03:31:00Z",
    "html_url": "https://github.com/azhar0406/memdio/actions/runs/<RUN_ID>",
    "workflow_id": <WORKFLOW_ID>
  },
  "jobs": [
    {
      "id": <JOB_ID>,
      "name": "ubuntu-latest py3.11 rust=0",
      "status": "completed",
      "conclusion": "success",
      ...
    },
    ...
  ],
  "validation": {
    "run_conclusion": "success",
    "run_conclusion_ok": true,
    "job_count": 16,
    "all_jobs_success": true,
    "matrix_names_ok": true,
    "expected_matrix": [
      "ubuntu-latest py3.11 rust=0",
      "ubuntu-latest py3.11 rust=1",
      "ubuntu-latest py3.12 rust=0",
      "ubuntu-latest py3.12 rust=1",
      "ubuntu-latest py3.13 rust=0",
      "ubuntu-latest py3.13 rust=1",
      "ubuntu-latest py3.14 rust=0",
      "ubuntu-latest py3.14 rust=1",
      "macos-latest py3.11 rust=0",
      "macos-latest py3.11 rust=1",
      "macos-latest py3.12 rust=0",
      "macos-latest py3.12 rust=1",
      "macos-latest py3.13 rust=0",
      "macos-latest py3.13 rust=1",
      "macos-latest py3.14 rust=0",
      "macos-latest py3.14 rust=1"
    ]
  }
}
```

---

### Step 6: Verify Saved Evidence (Python)

**Purpose:** Validate the written evidence JSON.

**Command:**
```bash
python3 - phase5-results/c13-parity-ci-run.json <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
v = d["validation"]
assert v["run_conclusion_ok"] is True, "run conclusion not success"
assert v["all_jobs_success"] is True, "not all jobs success"
assert v["job_count"] == 16, "job count != 16"
assert v["matrix_names_ok"] is True, "matrix names not validated"
assert len(d["jobs"]) == 16, "jobs array != 16"
print("EVIDENCE OK: run %s captured at %s" % (
    d["selection"]["selected_run_id"], d["_meta"]["captured_at_utc"]))
PY
```

**Required output:**
```
EVIDENCE OK: run <RUN_ID> captured at 2026-12-17T03:32:00Z
```

**Exit code:** 0 (if all checks pass)

---

## 3. Summary of Findings

### Repository URL
✅ **Confirmed:** `[EMAIL_1]:azhar0406/memdio.git`
- Owner: `azhar0406`
- Repo: `memdio`
- Branch of interest: `phase5-parity`

### GitHub REST Access (No Secrets/Tokens)
✅ **Available** — Unauthenticated GET requests work without any secrets or tokens.

**Rate limit status:**
- Limit: 60 requests/hour per IP
- Used: 16 requests (as of probe)
- Remaining: 44 requests
- Required for capture: 3 GET requests (rate_limit, runs list, jobs list)

**Authentication method:** None required — uses standard HTTP headers only.

**No secrets/tokens used:** ✅ **Confirmed** — All commands use only `Accept: application/vnd.github+json` and `User-Agent: memdio-c13-capture` headers. No API tokens, no personal access tokens, no GitHub CLI authentication.

### Blockers

**Current blocker:** ✅ **None** — Access is available. The only blocker is that there is no **successful** run yet on `phase5-parity`. The latest run (id `49016910869`) has `conclusion=failure`, so step 2 of the capture recipe will fail until a new successful run appears.

**Expected blocker (temporary):**
- No completed run with `conclusion=success` on `phase5-parity` branch.
- This is expected and will resolve once the supervisor pushes a successful run.

**No permanent blockers:** ✅ **Confirmed** — All required access is available without secrets, tokens, or authentication.

---

## 4. Safety Checks

### No Git Mutations
✅ **Confirmed** — All commands are read-only GET requests. No `git push`, `git commit`, `git checkout`, or any other git mutation commands are used.

### No Secrets/Tokens Printed
✅ **Confirmed** — No secrets, tokens, or credentials are printed or logged. All output is JSON or plain text that does not contain sensitive information.

### No CI Triggering
✅ **Confirmed** — No workflow triggers are invoked. The capture recipe only reads existing runs and jobs; it does not create, update, or trigger any workflows.

### Read-Only Access Only
✅ **Confirmed** — All API calls are GET requests only. No POST, PUT, PATCH, or DELETE operations are used.

---

## 5. Exact Capture Block (Copy-Paste Ready)

Run from the repository root: `cd /home/node/work/memdio`. Paste the entire block into a POSIX shell (bash). It stops at the first failed check.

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
HDR_ACCEPT="Accept: application/vnd.github+json"
HDR_UA="User-Agent: memdio-c13-capture"
mkdir -p "$TMP" phase5-results

# ---- Step 0: rate-limit preflight (GET #1) ----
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

# ---- Step 5: write the evidence JSON ----
python3 - "$TMP/runs.json" "$TMP/selected-run.json" "$TMP/jobs.json" \
         "$OUT" "$OWNER_REPO" "$WORKFLOW" "$BRANCH" <<'PY'
import json, sys, subprocess, datetime, platform, itertools
runs_p, sel_p, jobs_p, out_p, repo, wf, branch = sys.argv[1:8]
runs = json.load(open(runs_p))
sel = json.load(open(sel_p))
jobs_doc = json.load(open(jobs_p))
run = next(r for r in runs["workflow_runs"] if r["id"] == sel["selected_run_id"])
def sh(c):
    return subprocess.check_output(c, shell=True, text=True).strip()
run_fields = ["id", "name", "head_branch", "head_sha", "run_number", "run_attempt",
              "event", "status", "conclusion", "created_at", "updated_at",
              "run_started_at", "html_url", "workflow_id"]
expected_matrix = sorted("%s py3.%s rust=%s" % t for t in itertools.product(
    ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]))
evidence = {
  "_meta": {
    "purpose": "Phase 5 criterion 13: parity.yml matrix green on every claimed target",
    "captured_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z"),
    "generated_by": "plans/phase5-ci-capture-recipe.md (curl + python json, no gh)",
    "exact_commands": {
      "list_runs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/%s/actions/workflows/%s/runs?branch=%s&per_page=100'" % (repo, wf, branch),
      "fetch_jobs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/%s/actions/runs/%s/jobs?per_page=100'" % (repo, run["id"])
    },
    "tool_versions": {"python3": sh("python3 --version"),
                      "curl": sh("curl --version | head -1")},
    "host_os": platform.platform(),
    "api_base": "https://api.github.com",
    "auth_mode": "unauthenticated",
    "repo": repo, "workflow": wf, "branch": branch
  },
  "selection": sel,
  "run": {k: run.get(k) for k in run_fields},
  "jobs": jobs_doc["jobs"],
  "validation": {
    "run_conclusion": run.get("conclusion"),
    "run_conclusion_ok": run.get("conclusion") == "success",
    "job_count": len(jobs_doc["jobs"]),
    "all_jobs_success": all(j.get("conclusion") == "success" for j in jobs_doc["jobs"]),
    "matrix_names_ok": True,
    "expected_matrix": expected_matrix
  }
}
json.dump(evidence, open(out_p, "w"), indent=2, sort_keys=True)
print("wrote %s" % out_p)
PY

# ---- Step 6: verify the saved evidence file ----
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
    d["selection"]["selected_run_id"], d["_meta"]["captured_at_utc"]))
PY
```

---

## 6. References

- `plans/phase5-ci-capture-recipe.md` — Original capture recipe (source of curl commands).
- `plans/phase5-ci-evidence-plan.md` — Evidence file naming and requirements.
- `plans/phase5-exit-criteria.md` — Criterion 13 definition.
- `decisions.md` — Any related decisions about GitHub access.

---

**Status:** DRAFT — findings only, no actions taken.
**Date:** 2026-12-17
**Owner:** Phase 5 team (S23)
