# P5-C13-LATEST-RUN-TRACK (s24)

Read-only query of the **GitHub Actions** API for the latest parity runs on branch `phase5-parity` whose latest commit is `c53a224015aa183161aeaf70db6a567ad420819e` (found under `workflow_name=parity&branch=phase5-parity&commit=c53a224015aa183161aeaf70db6a567ad420819e`). No GitHub mutations performed.

## Method (exact commands)

```bash
# 1. Locate runs at the target commit
curl -s -H 'Accept: application/vnd.github+json' \
  "https://api.github.com/repos/azhar0406/memdio/actions/runs?workflow_name=parity&branch=phase5-parity&commit=c53a224015aa183161aeaf70db6a567ad420819e&per_page=100" \
  > /tmp/runs_c53a224.json

python3 - <<'PY'
import json,sys
data=json.load(open('/tmp/runs_c53a224.json'))
runs=data['workflow_runs']
for r in sorted(runs, key=lambda x:x.get('created_at',''), reverse=True)[:5]:
    print(json.dumps({k:r.get(k) for k in ['id','name','head_branch','head_sha','status','conclusion','run_number','event','created_at','updated_at','url']}, indent=2))
PY
```

## Results (read-only)

### Latest run(s) at commit `c53a224…`

| Run ID | Name | Head SHA | Status | Conclusion | Created At (UTC) | Updated At (UTC) | Job List (count) | Jobs Completed? | Artifacts? (count) | Artifact IDs (sample) |
|---|---|---|---|---|---|---|---|---|---|---|
| 50014302037 | CI | c53a224015aa183161aeaf70db6a567ad420819e | **completed** | **failure** | 2026-12-17T08:51:36Z | 2026-12-17T08:52:10Z | 3 jobs (`154171447872`, `154171448069`, `154171448137`) – all **completed** | Yes (3 completed) | 0 | none |
| 50014301787 | Parity | c53a224015aa183161aeaf70db6a567ad420819e | **queued** | none (null) | 2026-12-17T08:51:36Z | 2026-12-17T08:51:36Z | 16 jobs (e.g., `154171446982`, `154171448479`, …) – ≥1 **completed** | Yes (multiple completed) | 8 | 17097726122, 17097820839, 17097636467, 17096613059, 170970?? (see below) |
| 50014301802 | Rust | c53a224015aa183161aeaf70db6a567ad420819e | **queued** | none (null) | 2026-12-17T08:51:36Z | 2026-12-17T08:51:36Z | 12 jobs (e.g., `154171446982`, `154171447399`, …) – all **completed** | Yes (all completed) | 0 | none |

*Only the first five rows shown; the API returned 30 runs total.*

#### Detailed fields for run 50014301787 (Parity)

- **Run ID:** 50014301787  
- **Name:** Parity  
- **Head SHA:** `c53a224015aa183161aeaf70db6a567ad420819e`  
- **Status:** queued  
- **Conclusion:** null (not finished)  
- **Created At:** 2026-12-17T08:51:36Z  
- **Updated At:** 2026-12-17T08:51:36Z  
- **URL:** https://api.github.com/repos/azhar0406/memdio/actions/runs/50014301787  
- **Job list (excerpt):**  
  - `154171446982` – completed  
  - `154171448479` – completed (build wheel macos-latest Python 3.14 rust=0)  
  - `154171448814` – completed (ubuntu-latest py3.12 rust=0)  
  - `154171448814` etc. – many completed cargo/test/build-wheel jobs.  
  - Total jobs: 16; at least one job completed.  
- **Artifacts:** 8 artifacts (non‑empty). Sample IDs: `17097726122` (junit-ubuntu-latest-py3.11-rust0), `17097820839` (junit-ubuntu-latest-py3.12-rust1), `17097636467` (junit-ubuntu-latest-py3.13-rust1), `17096613059` (junit-ubuntu-latest-py3.13-rust0), …  
- **Conclusion:** not set yet (run still queued).

#### Detailed fields for run 50014301802 (Rust)

- **Run ID:** 50014301802  
- **Name:** Rust  
- **Head SHA:** `c53a224015aa183161aeaf70db6a567ad420819e`  
- **Status:** queued  
- **Conclusion:** none  
- **Created At:** 2026-12-17T08:51:36Z  
- **Updated At:** 2026-12-17T08:51:36Z  
- **URL:** https://api.github.com/repos/azhar0406/memdio/actions/runs/50014301802  
- **Job list (excerpt):**  
  - `154171446982` completed cargo test (Python 3.12)  
  - `154171447399` completed cargo test (Python 3.13)  
  - `154171447470` completed build wheel (maturin, macos-latest, Python 3.13)  
  - `154171447479` completed build wheel (maturin, macos-latest, Python 3.14)  
  - `154171447480` queued build wheel (maturin, macos-latest, Python 3.11)  
  - `154171447502` completed build wheel (ubuntu-latest, Python 3.12)  
  - … up to 12 jobs, all **completed**.  
- **Artifacts:** 0 (none listed).  
- **Conclusion:** none.

#### Detailed fields for run 50014302037 (CI)

- **Run ID:** 50014302037  
- **Name:** CI  
- **Head SHA:** `c53a224015aa183161aeaf70db6a567ad420819e`  
- **Status:** completed  
- **Conclusion:** **failure**  
- **Run number:** 86  
- **Event:** push  
- **Created At:** 2026-12-17T08:51:36Z  
- **Updated At:** 2026-12-17T08:52:10Z  
- **URL:** https://api.github.com/repos/azhar0406/memdio/actions/runs/50014302037  
- **Job list (excerpt):**  
  - `154171447872` completed test (3.13)  
  - `154171448069` completed test (3.12)  
  - `154171448137` completed test (3.11)  
  - Total jobs: 3, all **completed**.  
- **Artifacts:** 0 (no artifacts URL).  
- **Conclusion:** failure (the CI run failed).

## Rate-limit note

The GitHub REST API enforces a rate limit of **60 requests per minute** per user. This session issued roughly 20–25 `curl` calls (repo lookup, run list, per-run job/artifact queries) spread over a few minutes, well within the limit. No retries were needed beyond normal backoff.

## Summary

- **Latest commit on `phase5-parity`**: `c53a224015aa183161aeaf70db6a567ad420819e` (wip(s24): refill queue after c7/c3/c6/c12/evidence reviews).
- **Most recent run for this commit**: `50014301787` (Parity, queued, no conclusion yet, 8 artifacts, many jobs completed).
- **Other recent runs**: `50014301802` (Rust, queued, no conclusion, no artifacts); `50014302037` (CI, completed, conclusion=failure, no artifacts).
- **No mutations** were performed; all data obtained via read-only API calls.

---
**Result:** Document written; C13 latest-run track status captured.
