# Work report: Phase 5 C13 script draft S23

**Date:** 2026-12-17 UTC  
**Task:** Provide an executable script for criterion 13 (parity.yml matrix green on every claimed target) using only `curl` and `python3` as required by `plans/phase5-ci-capture-recipe.md` (no `gh`, no `jq`, no auth token). No network calls were executed for this revision; this is an offline-corrected draft.

## 1. Inputs and contract

- **Repo:** `azhar0406/memdio`
- **Workflow / branch / API base:** `parity.yml`, `phase5-parity`, `https://api.github.com`
- **Evidence output:** `phase5-results/c13-parity-ci-run.json`
- **GET budget:** exactly 3 GETs — rate-limit preflight, runs list, jobs list.
- **Selection rule:** latest **completed** run by `(created_at, id)` descending; fail closed unless `head_branch == phase5-parity`, `conclusion == success`, `status == completed`, full 40-character `head_sha`, allowed `event` (`push`, `pull_request`, or `workflow_dispatch`), and a valid run `html_url`. There is **no fallback** to a failed or incomplete run.
- **Matrix validation:** 16 unique job names from `itertools.product(["ubuntu-latest","macos-latest"], ["11","12","13","14"], ["0","1"])`, all completed/successful, `total_count` consistent with the returned array.
- **Step validation:** every job has exactly one `Parity pytest` step with conclusion `success`; the `Native-required gate (red leg)` step has conclusion `success` in exactly `ubuntu-latest py3.11 rust=0` and is either absent or `skipped` in the other 15 jobs.
- **Evidence validation:** the candidate JSON is written only after the API checks pass, then re-read and independently revalidated before it is moved to the final path.

## 2. Complete executable script (curl + python3; no jq)

Save the block below as a `.sh` file and run it with `bash` (or make it executable with `chmod +x`). There are no placeholder values and no `eval`.

```bash
#!/usr/bin/env bash
set -euo pipefail

OWNER_REPO="azhar0406/memdio"
WORKFLOW="parity.yml"
BRANCH="phase5-parity"
API="https://api.github.com"
OUT="phase5-results/c13-parity-ci-run.json"
CANDIDATE="phase5-results/.c13-parity-ci-run.tmp.$$"
HDR_ACCEPT="Accept: application/vnd.github+json"
HDR_UA="User-Agent: memdio-c13-capture"

mkdir -p /tmp/opencode phase5-results
TMP="$(mktemp -d /tmp/opencode/c13-script.XXXXXX)"
trap 'rm -rf "$TMP"; rm -f "$CANDIDATE"' EXIT

# ---- Step 0: rate-limit preflight (GET #1) ----
curl -sS -f --max-time 20 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/rate_limit" -o "$TMP/rate-limit.json"
python3 - "$TMP/rate-limit.json" <<'PY'
import datetime
import json
import sys

d = json.load(open(sys.argv[1]))
core = d["resources"]["core"]  # documented path in the recipe
remaining = int(core["remaining"])
reset = datetime.datetime.fromtimestamp(
    int(core["reset"]), datetime.timezone.utc
).isoformat().replace("+00:00", "Z")
print("rate limit: %s/%s remaining (reset %s)" % (remaining, core["limit"], reset))
if remaining < 3:
    print("FAIL: need >=3 unauthenticated requests, have %s" % remaining)
    sys.exit(1)
PY

# ---- Step 1: list runs for the workflow + branch (GET #2) ----
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/repos/$OWNER_REPO/actions/workflows/$WORKFLOW/runs?branch=$BRANCH&per_page=100" \
  -o "$TMP/runs.json"

# ---- Step 2: select latest COMPLETED run and fail closed ----
python3 - "$TMP/runs.json" "$OWNER_REPO" "$BRANCH" \
         "$TMP/run-id.txt" "$TMP/selected-run.json" <<'PY'
import json
import re
import sys

runs_path, repo, branch, id_path, sel_path = sys.argv[1:6]
d = json.load(open(runs_path))
if "workflow_runs" not in d or not isinstance(d["workflow_runs"], list):
    print("FAIL: unexpected /runs response: %s" % d.get("message", d))
    sys.exit(1)
runs = d["workflow_runs"]
total_count = int(d.get("total_count", len(runs)))
if total_count > len(runs):
    print("FAIL: runs list paginated (total_count=%s > returned=%s)" % (total_count, len(runs)))
    sys.exit(1)

completed = [r for r in runs if r.get("status") == "completed"]
print("runs on branch: %d total, %d completed" % (len(runs), len(completed)))
if not completed:
    print("FAIL: no completed run on %s yet" % branch)
    sys.exit(1)

completed.sort(
    key=lambda r: (r.get("created_at") or "", int(r.get("id") or 0)),
    reverse=True,
)
run = completed[0]
run_id = run.get("id")
if run_id is None:
    print("FAIL: selected run has no id")
    sys.exit(1)
if run.get("status") != "completed":
    print("FAIL: selected run status=%s (need completed)" % run.get("status"))
    sys.exit(1)
if run.get("head_branch") != branch:
    print("FAIL: head_branch=%s (need %s)" % (run.get("head_branch"), branch))
    sys.exit(1)
if run.get("conclusion") != "success":
    print("FAIL: latest completed run conclusion=%s (need success); fail closed, no fallback"
          % run.get("conclusion"))
    sys.exit(1)
if not re.match(r"^[0-9a-f]{40}$", str(run.get("head_sha", ""))):
    print("FAIL: head_sha is not a full 40-char lowercase SHA: %r" % run.get("head_sha"))
    sys.exit(1)
allowed_events = {"push", "pull_request", "workflow_dispatch"}
if run.get("event") not in allowed_events:
    print("FAIL: event=%r not in %s" % (run.get("event"), sorted(allowed_events)))
    sys.exit(1)
html_url = run.get("html_url")
expected_url_part = "https://github.com/%s/actions/runs/%s" % (repo, run_id)
if not isinstance(html_url, str) or expected_url_part not in html_url:
    print("FAIL: html_url=%r does not contain %r" % (html_url, expected_url_part))
    sys.exit(1)

print("selected run id=%s created=%s branch=%s conclusion=%s" % (
    run_id, run.get("created_at"), run.get("head_branch"), run.get("conclusion")))
print("run URL: %s" % html_url)
open(id_path, "w").write(str(run_id))
selection = {
    "total_runs_on_branch": len(runs),
    "completed_runs": len(completed),
    "selected_run_id": run_id,
    "selected_head_sha": run.get("head_sha"),
    "selected_html_url": html_url,
    "selected_status": run.get("status"),
    "selected_conclusion": run.get("conclusion"),
    "selection_rule": (
        "latest completed run by (created_at, id) descending; fail closed unless "
        "head_branch, event, full head_sha, html_url, status and conclusion all pass"
    ),
}
json.dump(selection, open(sel_path, "w"), indent=2, sort_keys=True)
PY
RUN_ID="$(cat "$TMP/run-id.txt")"

# ---- Step 3: fetch ALL jobs for the selected run (GET #3) ----
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/repos/$OWNER_REPO/actions/runs/$RUN_ID/jobs?per_page=100" \
  -o "$TMP/jobs.json"

# ---- Step 4: validate jobs, exact matrix, and required step conclusions ----
python3 - "$TMP/jobs.json" <<'PY'
import itertools
import json
import re
import sys

d = json.load(open(sys.argv[1]))
if "jobs" not in d or not isinstance(d["jobs"], list):
    print("FAIL: unexpected /jobs response: %s" % d.get("message", d))
    sys.exit(1)
jobs = d["jobs"]
total_count = int(d.get("total_count", len(jobs)))
print("jobs: %d returned / %d total_count" % (len(jobs), total_count))
if total_count != len(jobs):
    print("FAIL: jobs pagination/total_count mismatch: total_count=%s returned=%s"
          % (total_count, len(jobs)))
    sys.exit(1)
if len(jobs) != 16:
    print("FAIL: expected 16 jobs, got %d" % len(jobs))
    sys.exit(1)

expected = sorted(
    "%s py3.%s rust=%s" % t
    for t in itertools.product(
        ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]
    )
)
pat = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$")
names = [j.get("name", "") for j in jobs]
malformed = [n for n in names if not pat.match(n)]
if malformed:
    print("FAIL: malformed job names: %s" % malformed)
    sys.exit(1)
if len(set(names)) != 16:
    print("FAIL: duplicate job names: %s" % names)
    sys.exit(1)
if set(names) != set(expected):
    print("FAIL: matrix mismatch missing=%s extra=%s"
          % (sorted(set(expected) - set(names)), sorted(set(names) - set(expected))))
    sys.exit(1)
if len({j.get("id") for j in jobs}) != 16:
    print("FAIL: job ids are not 16 unique values")
    sys.exit(1)
if any(j.get("status") != "completed" for j in jobs):
    print("FAIL: non-completed job(s): %s"
          % [j.get("name") for j in jobs if j.get("status") != "completed"])
    sys.exit(1)
bad = [j.get("name") for j in jobs if j.get("conclusion") != "success"]
if bad:
    print("FAIL: non-success jobs: %s" % bad)
    sys.exit(1)

parity_step = "Parity pytest"
red_step = "Native-required gate (red leg)"
red_cell = "ubuntu-latest py3.11 rust=0"
red_success_jobs = []
for j in jobs:
    steps = j.get("steps")
    if not isinstance(steps, list):
        print("FAIL: job %s has no steps array" % j.get("name"))
        sys.exit(1)
    parity = [s for s in steps if s.get("name") == parity_step]
    if len(parity) != 1 or parity[0].get("conclusion") != "success":
        print("FAIL: job %s: %s step missing/duplicate or conclusion=%r"
              % (j.get("name"), parity_step,
                 parity[0].get("conclusion") if parity else None))
        sys.exit(1)
    red = [s for s in steps if s.get("name") == red_step]
    if j.get("name") == red_cell:
        if len(red) != 1 or red[0].get("conclusion") != "success":
            print("FAIL: red-leg cell %s: %s step missing/duplicate or conclusion=%r"
                  % (red_cell, red_step,
                     red[0].get("conclusion") if red else None))
            sys.exit(1)
        red_success_jobs.append(j.get("name"))
    else:
        if len(red) > 1:
            print("FAIL: job %s has duplicate %s steps" % (j.get("name"), red_step))
            sys.exit(1)
        if red and red[0].get("conclusion") != "skipped":
            print("FAIL: non-red-leg job %s has %s conclusion=%r (must be absent or skipped)"
                  % (j.get("name"), red_step, red[0].get("conclusion")))
            sys.exit(1)
if red_success_jobs != [red_cell]:
    print("FAIL: red-leg success jobs=%s (expected only %s)"
          % (red_success_jobs, red_cell))
    sys.exit(1)
print("PASS: 16 unique jobs success; %s success x16; %s success only on %s"
      % (parity_step, red_step, red_cell))
PY

# ---- Step 5: write candidate evidence JSON from validated API payloads ----
python3 - "$TMP/runs.json" "$TMP/selected-run.json" "$TMP/jobs.json" \
         "$CANDIDATE" "$OWNER_REPO" "$WORKFLOW" "$BRANCH" <<'PY'
import datetime
import itertools
import json
import platform
import re
import subprocess
import sys

runs_p, sel_p, jobs_p, out_p, repo, wf, branch = sys.argv[1:8]
runs_doc = json.load(open(runs_p))
sel = json.load(open(sel_p))
jobs_doc = json.load(open(jobs_p))
run = next((r for r in runs_doc.get("workflow_runs", [])
            if r.get("id") == sel.get("selected_run_id")), None)
if run is None:
    print("FAIL: selected run not found in runs payload")
    sys.exit(1)

jobs = jobs_doc.get("jobs", [])
expected_matrix = sorted(
    "%s py3.%s rust=%s" % t
    for t in itertools.product(
        ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]
    )
)
pat = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$")
names = [j.get("name", "") for j in jobs]
unique_job_names_ok = len(names) == 16 and len(set(names)) == 16
matrix_names_ok = (
    len(jobs) == 16
    and unique_job_names_ok
    and all(pat.match(n) for n in names)
    and set(names) == set(expected_matrix)
)
all_jobs_success = all(j.get("conclusion") == "success" for j in jobs)
jobs_total_count_ok = (
    int(jobs_doc.get("total_count", len(jobs))) == len(jobs) and len(jobs) == 16
)
head_sha = run.get("head_sha")
head_branch = run.get("head_branch")
event = run.get("event")
html_url = run.get("html_url")
status = run.get("status")
conclusion = run.get("conclusion")
head_sha_ok = bool(re.match(r"^[0-9a-f]{40}$", str(head_sha or "")))
head_branch_ok = head_branch == branch
event_ok = event in {"push", "pull_request", "workflow_dispatch"}
html_url_ok = (
    isinstance(html_url, str)
    and ("https://github.com/%s/actions/runs/%s" % (repo, run.get("id"))) in html_url
)
status_ok = status == "completed"
run_conclusion_ok = conclusion == "success"
selection_ok = (
    sel.get("selected_run_id") == run.get("id")
    and sel.get("selected_head_sha") == head_sha
    and sel.get("selected_status") == status
    and sel.get("selected_conclusion") == conclusion
)

parity_pytest_ok = True
red_leg_ok = True
red_success_jobs = []
for j in jobs:
    steps = j.get("steps") or []
    parity = [s for s in steps if s.get("name") == "Parity pytest"]
    if len(parity) != 1 or parity[0].get("conclusion") != "success":
        parity_pytest_ok = False
    red = [s for s in steps if s.get("name") == "Native-required gate (red leg)"]
    if j.get("name") == "ubuntu-latest py3.11 rust=0":
        if len(red) == 1 and red[0].get("conclusion") == "success":
            red_success_jobs.append(j.get("name"))
        else:
            red_leg_ok = False
    else:
        if len(red) > 1:
            red_leg_ok = False
        if any(s.get("conclusion") != "skipped" for s in red):
            red_leg_ok = False
if red_success_jobs != ["ubuntu-latest py3.11 rust=0"]:
    red_leg_ok = False

flags = {
    "run_conclusion_ok": run_conclusion_ok,
    "all_jobs_success": all_jobs_success,
    "matrix_names_ok": matrix_names_ok,
    "head_branch_ok": head_branch_ok,
    "event_ok": event_ok,
    "head_sha_ok": head_sha_ok,
    "html_url_ok": html_url_ok,
    "status_ok": status_ok,
    "unique_job_names_ok": unique_job_names_ok,
    "jobs_total_count_ok": jobs_total_count_ok,
    "selection_ok": selection_ok,
    "parity_pytest_steps_ok": parity_pytest_ok,
    "red_leg_steps_ok": red_leg_ok,
}
if not all(flags.values()):
    print("FAIL: validation flags not all true: %s"
          % {k: v for k, v in flags.items() if not v})
    sys.exit(1)

python_version = subprocess.check_output(["python3", "--version"], text=True).strip()
curl_version = subprocess.check_output(["curl", "--version"], text=True).splitlines()[0].strip()
captured_at = datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z")
run_fields = [
    "id", "name", "head_branch", "head_sha", "run_number", "run_attempt",
    "event", "status", "conclusion", "created_at", "updated_at",
    "run_started_at", "html_url", "workflow_id",
]
api_base = "https://api.github.com"
evidence = {
    "_meta": {
        "purpose": "Phase 5 criterion 13: parity.yml matrix green on every claimed target",
        "captured_at_utc": captured_at,
        "generated_by": (
            "plans/phase5-ci-capture-recipe.md via "
            "plans/work-p5-c13-script-draft-s23.md (curl + python3 stdlib)"
        ),
        "exact_commands": {
            "rate_limit": (
                "curl -sS -f --max-time 20 -H 'Accept: application/vnd.github+json' "
                "-H 'User-Agent: memdio-c13-capture' '%s/rate_limit'" % api_base
            ),
            "list_runs": (
                "curl -sS -f --max-time 30 -H 'Accept: application/vnd.github+json' "
                "-H 'User-Agent: memdio-c13-capture' "
                "'%s/repos/%s/actions/workflows/%s/runs?branch=%s&per_page=100'"
                % (api_base, repo, wf, branch)
            ),
            "fetch_jobs": (
                "curl -sS -f --max-time 30 -H 'Accept: application/vnd.github+json' "
                "-H 'User-Agent: memdio-c13-capture' "
                "'%s/repos/%s/actions/runs/%s/jobs?per_page=100'"
                % (api_base, repo, run.get("id"))
            ),
        },
        "tool_versions": {
            "python3": python_version,
            "curl": curl_version,
        },
        "host_os": platform.platform(),
        "api_base": api_base,
        "auth_mode": "unauthenticated",
        "repo": repo,
        "workflow": wf,
        "branch": branch,
    },
    "selection": sel,
    "run": {k: run.get(k) for k in run_fields},
    "jobs": jobs,
    "validation": {
        "run_conclusion": conclusion,
        "run_conclusion_ok": run_conclusion_ok,
        "job_count": len(jobs),
        "all_jobs_success": all_jobs_success,
        "matrix_names_ok": matrix_names_ok,
        "expected_matrix": expected_matrix,
        "head_branch": head_branch,
        "head_branch_ok": head_branch_ok,
        "head_sha": head_sha,
        "head_sha_ok": head_sha_ok,
        "event": event,
        "event_ok": event_ok,
        "html_url": html_url,
        "html_url_ok": html_url_ok,
        "status": status,
        "status_ok": status_ok,
        "unique_job_names_ok": unique_job_names_ok,
        "jobs_total_count_ok": jobs_total_count_ok,
        "selection_ok": selection_ok,
        "parity_pytest_steps_ok": parity_pytest_ok,
        "red_leg_steps_ok": red_leg_ok,
        "red_leg_success_jobs": red_success_jobs,
    },
}
with open(out_p, "w", encoding="utf-8") as f:
    json.dump(evidence, f, indent=2, sort_keys=True)
    f.write("\n")
print("wrote candidate evidence to %s" % out_p)
PY

# ---- Step 6: independently re-read and validate candidate; publish only if clean ----
python3 - "$CANDIDATE" "$OWNER_REPO" "$WORKFLOW" "$BRANCH" <<'PY'
import itertools
import json
import re
import sys

path, repo, wf, branch = sys.argv[1:5]
d = json.load(open(path))
meta = d.get("_meta", {})
if meta.get("repo") != repo or meta.get("workflow") != wf or meta.get("branch") != branch:
    print("FAIL: _meta repo/workflow/branch mismatch: %r" % meta)
    sys.exit(1)
if not meta.get("captured_at_utc") or not meta.get("exact_commands") or not meta.get("tool_versions"):
    print("FAIL: _meta missing captured_at_utc/exact_commands/tool_versions")
    sys.exit(1)
v = d.get("validation", {})
required_true = [
    "run_conclusion_ok", "all_jobs_success", "matrix_names_ok",
    "head_branch_ok", "event_ok", "head_sha_ok", "html_url_ok", "status_ok",
    "unique_job_names_ok", "jobs_total_count_ok", "selection_ok",
    "parity_pytest_steps_ok", "red_leg_steps_ok",
]
for key in required_true:
    if v.get(key) is not True:
        print("FAIL: validation.%s is not true: %r" % (key, v.get(key)))
        sys.exit(1)
expected = sorted(
    "%s py3.%s rust=%s" % t
    for t in itertools.product(
        ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"]
    )
)
if v.get("job_count") != 16 or len(d.get("jobs", [])) != 16:
    print("FAIL: job_count/jobs length != 16")
    sys.exit(1)
if v.get("expected_matrix") != expected:
    print("FAIL: validation.expected_matrix does not match the pinned 16-cell matrix")
    sys.exit(1)
run = d.get("run", {})
selection = d.get("selection", {})
if run.get("id") != selection.get("selected_run_id"):
    print("FAIL: run.id != selection.selected_run_id")
    sys.exit(1)
if run.get("head_sha") != selection.get("selected_head_sha"):
    print("FAIL: run.head_sha != selection.selected_head_sha")
    sys.exit(1)
if run.get("head_branch") != branch:
    print("FAIL: run.head_branch != %s" % branch)
    sys.exit(1)
if not re.match(r"^[0-9a-f]{40}$", str(run.get("head_sha", ""))):
    print("FAIL: run.head_sha is not a full 40-char SHA")
    sys.exit(1)
if run.get("event") not in {"push", "pull_request", "workflow_dispatch"}:
    print("FAIL: run.event=%r" % run.get("event"))
    sys.exit(1)
html_url = run.get("html_url")
if not isinstance(html_url, str) or ("https://github.com/%s/actions/runs/%s" % (repo, run.get("id"))) not in html_url:
    print("FAIL: run.html_url=%r" % html_url)
    sys.exit(1)

jobs = d.get("jobs", [])
names = [j.get("name", "") for j in jobs]
if len(names) != 16 or len(set(names)) != 16 or set(names) != set(expected):
    print("FAIL: saved jobs names are not the exact 16-cell matrix")
    sys.exit(1)
for j in jobs:
    steps = j.get("steps") or []
    parity = [s for s in steps if s.get("name") == "Parity pytest"]
    if len(parity) != 1 or parity[0].get("conclusion") != "success":
        print("FAIL: saved job %s lacks successful Parity pytest step" % j.get("name"))
        sys.exit(1)
    red = [s for s in steps if s.get("name") == "Native-required gate (red leg)"]
    if j.get("name") == "ubuntu-latest py3.11 rust=0":
        if len(red) != 1 or red[0].get("conclusion") != "success":
            print("FAIL: saved red-leg cell lacks successful red-leg step")
            sys.exit(1)
    else:
        if len(red) > 1 or any(s.get("conclusion") != "skipped" for s in red):
            print("FAIL: saved job %s has unexpected red-leg step" % j.get("name"))
            sys.exit(1)
print("EVIDENCE OK: run %s SHA %s captured at %s"
      % (selection["selected_run_id"], run["head_sha"], meta["captured_at_utc"]))
PY

mv "$CANDIDATE" "$OUT"
echo "C13 evidence published at $OUT"
```

## 3. What changed from the broken draft

- Removed all `jq` usage; every JSON operation and validation is in `python3` stdlib (`json`, `re`, `itertools`, `platform`, `subprocess`, `datetime`), matching `plans/phase5-ci-capture-recipe.md:14`.
- Replaced the invalid `sort_by` filter and the failed-run fallback with a Python selection over completed runs sorted by `(created_at, id)` descending; any missing/invalid run field or non-success conclusion exits non-zero, and no older successful run is substituted.
- Removed `eval`, `LATEST_HALLOW`, literal `...`, undefined `$sel`, invalid `${RATE | ...}`, raw unquoted `tool_versions`, and the malformed heredoc comments; evidence JSON is emitted by `json.dump` and its candidate is independently revalidated before publishing.
- Uses `.resources.core` for the rate-limit payload, as documented by the recipe.
- Enforces the exact 16 unique matrix jobs, `total_count` consistency, full 40-character lowercase `head_sha`, `head_branch`, allowed `event`, valid `html_url`, and completed/success run status.
- Reads `jobs[].steps[]` and enforces `Parity pytest` success in all 16 jobs and `Native-required gate (red leg)` success in exactly `ubuntu-latest py3.11 rust=0` (absent or skipped elsewhere).
- Final validation reads the saved candidate JSON and validates its structure, flags, matrix, run identity, and step conclusions again before `mv` to `phase5-results/c13-parity-ci-run.json`; failure leaves the final path untouched.
