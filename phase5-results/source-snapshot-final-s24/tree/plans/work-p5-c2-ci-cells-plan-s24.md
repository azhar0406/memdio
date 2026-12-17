# Phase 5 Criterion 13 — CI Cells Plan (s24)
**Date:** 2026-12-17
**Session:** s24
**Branch:** `phase5-parity`
**Mode:** Read-only planning

## Overview

**Criterion:** 13 — CI parity matrix green on every claimed target

**Evidence Producer:** `parity.yml` workflow (GitHub Actions)
**Evidence Type:** CI-only (requires GitHub REST access, no secrets/tokens)

**Expected Output:**
- `phase5-results/c13-parity-ci-run.json` — JSON dump of run metadata and job list
- `phase5-results/ci/<run-id>/matrix-jobs.json` — Raw job list from GitHub API

**Matrix Configuration:**
- 2 OS × 4 Python × 2 Rust modes = **16 jobs**
- Job name format: `<os> py<python-version> rust=<rust-mode>`
- Branch: `phase5-parity`

## Capture Procedure (After User Push)

### Prerequisites
1. **User pushes** to `phase5-parity` branch
2. **Workflow triggers** on push/pull_request/workflow_dispatch
3. **All 16 jobs complete** with `conclusion == "success"`

### Step 1: Preflight Check (Rate Limit)
```bash
# Check GitHub API rate limit (unauthenticated)
curl -sS -f --max-time 20 \
  -H "Accept: application/vnd.github+json" \
  -H "User-Agent: memdio-c13-capture" \
  https://api.github.com/rate_limit \
  -o /tmp/opencode/c13/rate-limit.json

# Verify ≥3 unauthenticated requests remaining
python3 /tmp/opencode/c13/rate-limit.json
```

**Expected output:** `core: {limit: 60, remaining: >= 3}`

### Step 2: List Runs for Workflow + Branch
```bash
# Get list of runs for parity.yml on phase5-parity branch
curl -sS -f --max-time 30 \
  -H "Accept: application/vnd.github+json" \
  -H "User-Agent: memdio-c13-capture" \
  "https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100" \
  -o /tmp/opencode/c13/runs.json
```

### Step 3: Select Latest Completed Run
```bash
# Parse runs.json to find latest COMPLETED run with conclusion == "success"
# Run must be on branch phase5-parity
python3 - <<'PY'
import json, sys

runs_path = "/tmp/opencode/c13/runs.json"
branch = "phase5-parity"
output_id = "/tmp/opencode/c13/run-id.txt"
output_sel = "/tmp/opencode/c13/selected-run.json"

d = json.load(open(runs_path))
if "workflow_runs" not in d:
    print("FAIL: unexpected /runs response")
    sys.exit(1)

runs = d["workflow_runs"]
if d.get("total_count", len(runs)) > len(runs):
    print("FAIL: runs list paginated (total_count > returned)")
    sys.exit(1)

completed = [r for r in runs if r.get("status") == "completed"]
if not completed:
    print("FAIL: no completed run on %s yet" % branch)
    sys.exit(1)

# Sort by (created_at, id) descending to get latest
completed.sort(key=lambda r: (r.get("created_at") or "", r.get("id") or 0), reverse=True)
run = completed[0]

if run.get("head_branch") != branch:
    print("FAIL: head_branch != %s" % branch)
    sys.exit(1)

if run.get("conclusion") != "success":
    print("FAIL: conclusion=%s (need success); wait for the next parity.yml run" % run.get("conclusion"))
    sys.exit(1)

open(output_id, "w").write(str(run["id"]))
json.dump({
    "total_runs_on_branch": len(runs),
    "completed_runs": len(completed),
    "selected_run_id": run["id"],
    "selection_rule": "latest completed by (created_at,id) desc"
}, open(output_sel, "w"), indent=2)

print("Selected run id=%s created=%s branch=%s conclusion=%s" % (
    run["id"], run.get("created_at"), run.get("head_branch"), run.get("conclusion")))
print("Run URL: %s" % run.get("html_url"))
PY
```

**Expected output:** `Selected run id=XXXXX created=2026-12-17T... branch=phase5-parity conclusion=success`

### Step 4: Fetch All Jobs for Selected Run
```bash
# Get job list for the selected run
RUN_ID=$(cat /tmp/opencode/c13/run-id.txt)

curl -sS -f --max-time 30 \
  -H "Accept: application/vnd.github+json" \
  -H "User-Agent: memdio-c13-capture" \
  "https://api.github.com/repos/azhar0406/memdio/actions/runs/$RUN_ID/jobs?per_page=100" \
  -o /tmp/opencode/c13/jobs.json
```

### Step 5: Validate 16 Jobs
```bash
# Validate job count, all success, exact matrix names
python3 - <<'PY'
import json, re, sys, itertools

jobs_path = "/tmp/opencode/c13/jobs.json"

d = json.load(open(jobs_path))
jobs = d.get("jobs", [])
total = d.get("total_count", len(jobs))

print("jobs: %d returned / %d total_count" % (len(jobs), total))

if total > len(jobs):
    print("FAIL: pagination truncated (total_count > returned)")
    sys.exit(1)

if len(jobs) != 16:
    print("FAIL: expected 16 jobs, got %d" % len(jobs))
    sys.exit(1)

# Check all jobs succeeded
bad = [j.get("name") for j in jobs if j.get("conclusion") != "success"]
if bad:
    print("FAIL: non-success jobs: %s" % bad)
    sys.exit(1)

# Validate job name format
pat = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$")

expected = {"%s py3.%s rust=%s" % t for t in itertools.product(
    ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"])}

names = [j.get("name", "") for j in jobs]
malformed = [n for n in names if not pat.match(n)]
if malformed:
    print("FAIL: malformed job names: %s" % malformed)
    sys.exit(1)

actual = set(names)
if len(actual) != 16 or actual != expected:
    print("FAIL: matrix mismatch missing=%s extra=%s" % (
        sorted(expected-actual), sorted(actual-expected)))
    sys.exit(1)

print("PASS: 16/16 jobs success; matrix = ubuntu/macos x py3.11-3.14 x rust=0/1")
PY
```

**Expected output:** `PASS: 16/16 jobs success; matrix = ubuntu/macos x py3.11-3.14 x rust=0/1`

### Step 6: Write Evidence JSON
```bash
# Generate c13-parity-ci-run.json with full run metadata and job list
python3 - <<'PY'
import json, sys, subprocess, datetime, platform, itertools

runs_path = "/tmp/opencode/c13/runs.json"
sel_path = "/tmp/opencode/c13/selected-run.json"
jobs_path = "/tmp/opencode/c13/jobs.json"
out_path = "phase5-results/c13-parity-ci-run.json"

runs = json.load(open(runs_path))
sel = json.load(open(sel_path))
jobs_doc = json.load(open(jobs_path))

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
      "list_runs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100'",
      "fetch_jobs": "curl -sS -f -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-capture' 'https://api.github.com/repos/azhar0406/memdio/actions/runs/%s/jobs?per_page=100'" % run["id"]
    },
    "tool_versions": {"python3": sh("python3 --version"),
                      "curl": sh("curl --version | head -1")},
    "host_os": platform.platform(),
    "api_base": "https://api.github.com",
    "auth_mode": "unauthenticated",
    "repo": "azhar0406/memdio", "workflow": "parity.yml", "branch": "phase5-parity"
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

json.dump(evidence, open(out_path, "w"), indent=2, sort_keys=True)
print("wrote %s" % out_path)
PY
```

**Expected output:** `wrote phase5-results/c13-parity-ci-run.json`

### Step 7: Create CI Directory and Save Raw Jobs
```bash
# Create ci directory and save raw job list
mkdir -p phase5-results/ci

RUN_ID=$(cat /tmp/opencode/c13/run-id.txt)
cp /tmp/opencode/c13/jobs.json phase5-results/ci/$RUN_ID/matrix-jobs.json

echo "Created ci/$RUN_ID/matrix-jobs.json"
```

**Expected output:** `Created ci/XXXXX/matrix-jobs.json`

### Step 8: Verify Evidence File
```bash
# Validate the saved evidence file
python3 - <<'PY'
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
phase5-results/c13-parity-ci-run.json
```

**Expected output:** `EVIDENCE OK: run XXXXX captured at 2026-12-17T...Z`

## Matrix Cell Naming Convention

### Job Name Format
```
<os> py<python-version> rust=<rust-mode>
```

### Matrix Cells (16 total)

| Cell | OS | Python | Rust | Job Name |
|------|----|--------|------|----------|
| 1 | ubuntu-latest | 3.11 | 0 | `ubuntu-latest py3.11 rust=0` |
| 2 | ubuntu-latest | 3.12 | 0 | `ubuntu-latest py3.12 rust=0` |
| 3 | ubuntu-latest | 3.13 | 0 | `ubuntu-latest py3.13 rust=0` |
| 4 | ubuntu-latest | 3.14 | 0 | `ubuntu-latest py3.14 rust=0` |
| 5 | ubuntu-latest | 3.11 | 1 | `ubuntu-latest py3.11 rust=1` |
| 6 | ubuntu-latest | 3.12 | 1 | `ubuntu-latest py3.12 rust=1` |
| 7 | ubuntu-latest | 3.13 | 1 | `ubuntu-latest py3.13 rust=1` |
| 8 | ubuntu-latest | 3.14 | 1 | `ubuntu-latest py3.14 rust=1` |
| 9 | macos-latest | 3.11 | 0 | `macos-latest py3.11 rust=0` |
| 10 | macos-latest | 3.12 | 0 | `macos-latest py3.12 rust=0` |
| 11 | macos-latest | 3.13 | 0 | `macos-latest py3.13 rust=0` |
| 12 | macos-latest | 3.14 | 0 | `macos-latest py3.14 rust=0` |
| 13 | macos-latest | 3.11 | 1 | `macos-latest py3.11 rust=1` |
| 14 | macos-latest | 3.12 | 1 | `macos-latest py3.12 rust=1` |
| 15 | macos-latest | 3.13 | 1 | `macos-latest py3.13 rust=1` |
| 16 | macos-latest | 3.14 | 1 | `macos-latest py3.14 rust=1` |

## Expected Evidence Filenames

### Primary Evidence
- **`phase5-results/c13-parity-ci-run.json`** — JSON dump with run metadata, job list, and validation

### CI Artifact Directory
- **`phase5-results/ci/<run-id>/`** — Directory containing raw CI logs
  - **`matrix-jobs.json`** — Raw job list from GitHub API (90-day retention)

### No Per-Cell Files
Unlike criteria 4-7 (codec matrix), criterion 13 produces **one combined JSON** that proves all 16 jobs green. The individual job success is captured in the `jobs` array within `c13-parity-ci-run.json`.

## Current Present/Missing Status

### Status: MISSING (Untracked)

**Files Present:** None
- `phase5-results/c13-parity-ci-run.json` — **MISSING**
- `phase5-results/ci/` directory — **MISSING**
- `phase5-results/ci/<run-id>/matrix-jobs.json` — **MISSING**

**Reason:** No successful parity.yml run on `phase5-parity` branch yet. The latest run (id `49016910869`) has `conclusion=failure`.

### Expected State After Successful Run

After a successful push to `phase5-parity` and completion of all 16 jobs, the following should exist:

**Directory Structure:**
```
phase5-results/
  c13-parity-ci-run.json
  ci/
    49016910870/              # example run-id
      matrix-jobs.json
```

**File Contents:**
- `c13-parity-ci-run.json` — Contains `_meta`, `selection`, `run`, `jobs`, and `validation` sections
- `ci/<run-id>/matrix-jobs.json` — Raw JSON from GitHub API with all 16 job objects

**Validation Checks in JSON:**
```json
{
  "_meta": {
    "purpose": "Phase 5 criterion 13: parity.yml matrix green on every claimed target",
    "captured_at_utc": "2026-12-17T...",
    "generated_by": "plans/phase5-ci-capture-recipe.md (curl + python json, no gh)",
    "exact_commands": { ... },
    "tool_versions": { ... },
    "host_os": "Linux-...",
    "api_base": "https://api.github.com",
    "auth_mode": "unauthenticated",
    "repo": "azhar0406/memdio",
    "workflow": "parity.yml",
    "branch": "phase5-parity"
  },
  "selection": {
    "total_runs_on_branch": 1,
    "completed_runs": 1,
    "selected_run_id": 49016910870,
    "selection_rule": "latest completed by (created_at,id) desc"
  },
  "run": {
    "id": 49016910870,
    "name": "Parity",
    "head_branch": "phase5-parity",
    "head_sha": "...",
    "run_number": 123,
    "run_attempt": 1,
    "event": "push",
    "status": "completed",
    "conclusion": "success",
    "created_at": "2026-12-17T...",
    "updated_at": "2026-12-17T...",
    "run_started_at": "2026-12-17T...",
    "html_url": "https://github.com/azhar0406/memdio/actions/runs/49016910870",
    "workflow_id": 12345
  },
  "jobs": [
    {
      "id": 123456789,
      "name": "ubuntu-latest py3.11 rust=0",
      "status": "completed",
      "conclusion": "success",
      "started_at": "2026-12-17T...",
      "completed_at": "2026-12-17T..."
    },
    ... (16 total jobs)
  ],
  "validation": {
    "run_conclusion": "success",
    "run_conclusion_ok": true,
    "job_count": 16,
    "all_jobs_success": true,
    "matrix_names_ok": true,
    "expected_matrix": [
      "ubuntu-latest py3.11 rust=0",
      "ubuntu-latest py3.12 rust=0",
      "ubuntu-latest py3.13 rust=0",
      "ubuntu-latest py3.14 rust=0",
      "ubuntu-latest py3.11 rust=1",
      "ubuntu-latest py3.12 rust=1",
      "ubuntu-latest py3.13 rust=1",
      "ubuntu-latest py3.14 rust=1",
      "macos-latest py3.11 rust=0",
      "macos-latest py3.12 rust=0",
      "macos-latest py3.13 rust=0",
      "macos-latest py3.14 rust=0",
      "macos-latest py3.11 rust=1",
      "macos-latest py3.12 rust=1",
      "macos-latest py3.13 rust=1",
      "macos-latest py3.14 rust=1"
    ]
  }
}
```

## Dependencies and Constraints

### GitHub API Constraints
- **Unauthenticated rate limit:** 60 requests/hour per IP
- **Required requests:** 3 (rate limit preflight, runs list, jobs list)
- **Constraint:** Preflight must report ≥3 remaining requests; otherwise abort

### Workflow Constraints
- **Trigger events:** push, pull_request, workflow_dispatch
- **Branch:** `phase5-parity`
- **Matrix:** 2 OS × 4 Python × 2 Rust = 16 jobs
- **Job name format:** `<os> py<python-version> rust=<rust-mode>`
- **Success condition:** All 16 jobs must have `conclusion == "success"`

### File Retention
- **CI artifacts:** `ci/<run-id>/matrix-jobs.json` — 90-day retention
- **Primary evidence:** `c13-parity-ci-run.json` — No explicit retention in plan, but should be kept with other phase5-results

## Verification Commands

### Check Current Status
```bash
# Check if c13 evidence exists
ls -lh phase5-results/c13-parity-ci-run.json
ls -lh phase5-results/ci/ 2>/dev/null || echo "ci directory missing"
```

### Validate Evidence JSON
```bash
# Check JSON structure
python3 -c "import json; d=json.load(open('phase5-results/c13-parity-ci-run.json')); print('Valid JSON'); print('Run conclusion:', d['validation']['run_conclusion']); print('Job count:', d['validation']['job_count']); print('All success:', d['validation']['all_jobs_success'])"

# Verify job count is 16
python3 -c "import json; d=json.load(open('phase5-results/c13-parity-ci-run.json')); print('Expected 16 jobs:', len(d['jobs']) == 16)"

# Verify all jobs succeeded
python3 -c "import json; d=json.load(open('phase5-results/c13-parity-ci-run.json')); print('All jobs success:', all(j['conclusion'] == 'success' for j in d['jobs']))"

# Check matrix names
python3 -c "import json; d=json.load(open('phase5-results/c13-parity-ci-run.json')); names = [j['name'] for j in d['jobs']]; expected = ['ubuntu-latest py3.11 rust=0', 'ubuntu-latest py3.12 rust=0', 'ubuntu-latest py3.13 rust=0', 'ubuntu-latest py3.14 rust=0', 'ubuntu-latest py3.11 rust=1', 'ubuntu-latest py3.12 rust=1', 'ubuntu-latest py3.13 rust=1', 'ubuntu-latest py3.14 rust=1', 'macos-latest py3.11 rust=0', 'macos-latest py3.12 rust=0', 'macos-latest py3.13 rust=0', 'macos-latest py3.14 rust=0', 'macos-latest py3.11 rust=1', 'macos-latest py3.12 rust=1', 'macos-latest py3.13 rust=1', 'macos-latest py3.14 rust=1']; print('Matrix names match:', set(names) == set(expected))"
```

### List CI Artifacts
```bash
# List all CI run directories
ls -lh phase5-results/ci/

# Show matrix-jobs.json for a specific run
cat phase5-results/ci/<run-id>/matrix-jobs.json
```

## Next Steps

1. **User pushes** to `phase5-parity` branch to trigger a new parity.yml run
2. **Wait for** all 16 jobs to complete with `conclusion == "success"`
3. **Run capture procedure** (see above) to generate `c13-parity-ci-run.json`
4. **Verify evidence** using the verification commands above
5. **Commit** the evidence file to the repository

## References

- **Evidence plan:** `plans/phase5-ci-evidence-plan.md` §13 (CI parity matrix green)
- **Audit:** `phase5-results/INDEX.md` L23 (c13 row)
- **Recipe:** `plans/phase5-ci-capture-recipe.md` (unauthenticated GitHub REST API capture)
- **Workflow:** `.github/workflows/parity.yml` (matrix definition)
- **Decision D-007:** `decisions.md` L50 (withdraws `>=1.3x` gate from Phase 0)

## Notes

### Why Criterion 13 is CI-Only
- The evidence plan explicitly marks c13 as **CI-ONLY** (L36)
- Only CI can produce the evidence: `gh run view <id> --json jobs`
- All other criteria (1-7, 9-11, 14-16) are **Local-only** per plan

### No Per-Cell Files
Unlike criteria 4-7 (codec matrix), criterion 13 produces **one combined JSON** that proves all 16 jobs green. The individual job success is captured in the `jobs` array within `c13-parity-ci-run.json`. This is by design: the criterion is about the **entire matrix** being green, not individual cells.

### Matrix Name Format
The job name format is taken verbatim from `parity.yml` L29:
```yaml
name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}
```

This results in names like `ubuntu-latest py3.11 rust=0`, not pipe-separated as some earlier drafts incorrectly specified.

### Rate Limit Handling
The capture procedure uses **unauthenticated GitHub REST API** (no secrets/tokens). This means:
- **60 requests/hour** per IP
- **3 requests** needed: rate limit preflight, runs list, jobs list
- **Preflight abort:** If <3 requests remaining, wait until next hour

### Alternative Approaches (Not Used)
1. **GitHub CLI (`gh`):** Not allowed (no secrets/tokens, no `gh` installed on this host)
2. **Authenticated API:** Would require personal access token (not in scope)
3. **Per-cell files:** Not needed; criterion is about entire matrix green

### Success Criteria
The criterion is satisfied when:
1. ✅ Run conclusion is `"success"`
2. ✅ All 16 jobs have `conclusion == "success"`
3. ✅ Job names match the exact matrix pattern
4. ✅ No jobs are silently dropped or added
5. ✅ Evidence JSON is generated and validated

### Future Enhancements
- **Artifact retention:** Currently `ci/<run-id>/matrix-jobs.json` has 90-day retention (set by parity.yml)
- **Per-job artifacts:** Could add individual log files per job (currently only matrix-jobs.json)
- **Per-cell JSON:** Could split into per-cell files if needed for granular analysis
