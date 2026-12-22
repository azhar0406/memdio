# P5-C13 — CI status recheck (session 24)

**UTC timestamp:** 2026-12-17T04:38:04Z (captured at the start of the API queries; all results
below are from that snapshot).
**Branch:** `phase5-parity`. **Repository:** `azhar0406/memdio`.
**Mode:** READ-ONLY. `gh` is not installed; GitHub data was read with `curl` + `jq` against
`https://api.github.com` as an unauthenticated client. No push, commit, tag, workflow trigger,
code change or git-mutating command was performed.

---

## 1. Exact commands executed

Rate limit / connectivity:

```bash
date -u '+%Y-%m-%dT%H:%M:%SZ'                                   # -> 2026-12-17T04:38:04Z
curl -sS "https://api.github.com/rate_limit" | jq '{rate: .resources.core, reset_utc: (.resources.core.reset|todate)}'
```

Latest run per workflow file on `phase5-parity` (one request each; raw JSON saved to
`/tmp/opencode/p5c13/<workflow>_runs.json` for exact re-parsing without refetching):

```bash
for wf in parity.yml ci.yml rust.yml; do
  curl -sS -w '\nHTTP_STATUS:%{http_code}\n' \
    "https://api.github.com/repos/azhar0406/memdio/actions/workflows/${wf}/runs?branch=phase5-parity&per_page=1" \
    -o "/tmp/opencode/p5c13/${wf}_runs.json"
  jq '{total_count, message,
       runs: [.workflow_runs[]? | {id, name, head_sha, status, conclusion, event,
              created_at, run_started_at, updated_at, head_branch, html_url}]}' \
    "/tmp/opencode/p5c13/${wf}_runs.json"
done
```

Jobs and failing steps for each run (raw JSON in `/tmp/opencode/p5c13/<workflow>_jobs.json`):

```bash
for pair in "parity.yml:49016910869" "ci.yml:49016910833" "rust.yml:49016911088"; do
  wf="${pair%%:*}"; rid="${pair##*:}"
  curl -sS -w '\nHTTP_STATUS:%{http_code}\n' \
    "https://api.github.com/repos/azhar0406/memdio/actions/runs/${rid}/jobs?per_page=100" \
    -o "/tmp/opencode/p5c13/${wf}_jobs.json"
  jq '{total_count, fetched: (.jobs|length),
       jobs: [.jobs[] | {id, name, status, conclusion, started_at, completed_at,
              failed_steps: [.steps[]? | select(.conclusion=="failure") | {number, name, conclusion}]}]}' \
    "/tmp/opencode/p5c13/${wf}_jobs.json"
done
```

Head-SHA context and final rate-limit check:

```bash
git rev-parse --abbrev-ref HEAD          # -> phase5-parity   (read-only)
git rev-parse HEAD                       # -> 64fae9be3e4e729893fcbe87dc66d3e42e71062e
curl -sS "https://api.github.com/repos/azhar0406/memdio/branches/phase5-parity" \
  | jq '{name, commit_sha: .commit.sha, protected}'
curl -sS "https://api.github.com/rate_limit" | jq '{remaining: .resources.core.remaining, used: .resources.core.used}'
```

---

## 2. Results — latest runs

All three endpoints returned **HTTP 200**, `total_count: 1`, no API error message.

| workflow | run id | head sha | status | conclusion | event | created_at (UTC) | updated_at (UTC) |
|---|---|---|---|---|---|---|---|
| `parity.yml` (name "Parity") | **49016910869** | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | `completed` | **failure** | `push` | 2026-12-12T19:34:12Z | 2026-12-12T19:37:47Z |
| `ci.yml` (name "CI") | **49016910833** | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | `completed` | **failure** | `push` | 2026-12-12T19:34:12Z | 2026-12-12T19:34:54Z |
| `rust.yml` (name "Rust") | **49016911088** | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | `completed` | **success** | `push` | 2026-12-12T19:34:12Z | 2026-12-12T19:42:58Z |

Run URLs:
- https://github.com/azhar0406/memdio/actions/runs/49016910869
- https://github.com/azhar0406/memdio/actions/runs/49016910833
- https://github.com/azhar0406/memdio/actions/runs/49016911088

All three runs were triggered by the same push event and carry the same head SHA.

---

## 3. Results — jobs and failing steps

### 3.1 `parity.yml` run 49016910869 — 16 jobs, 16 failed (`total_count: 16`, fetched 16)

Every job failed on **step 9, "Golden vector check"** (all other steps non-failing).

| # | job id | job name | conclusion | failing step |
|---|---|---|---|---|
| 1 | 150769089228 | ubuntu-latest py3.12 rust=1 | failure | 9 Golden vector check |
| 2 | 150769089399 | ubuntu-latest py3.12 rust=0 | failure | 9 Golden vector check |
| 3 | 150769089402 | macos-latest py3.11 rust=1 | failure | 9 Golden vector check |
| 4 | 150769089426 | ubuntu-latest py3.11 rust=1 | failure | 9 Golden vector check |
| 5 | 150769089441 | macos-latest py3.13 rust=1 | failure | 9 Golden vector check |
| 6 | 150769089446 | ubuntu-latest py3.13 rust=0 | failure | 9 Golden vector check |
| 7 | 150769089464 | macos-latest py3.13 rust=0 | failure | 9 Golden vector check |
| 8 | 150769089523 | macos-latest py3.11 rust=0 | failure | 9 Golden vector check |
| 9 | 150769089525 | ubuntu-latest py3.11 rust=0 | failure | 9 Golden vector check |
| 10 | 150769089528 | macos-latest py3.14 rust=1 | failure | 9 Golden vector check |
| 11 | 150769089556 | ubuntu-latest py3.13 rust=1 | failure | 9 Golden vector check |
| 12 | 150769089567 | ubuntu-latest py3.14 rust=0 | failure | 9 Golden vector check |
| 13 | 150769089572 | macos-latest py3.12 rust=0 | failure | 9 Golden vector check |
| 14 | 150769089573 | macos-latest py3.12 rust=1 | failure | 9 Golden vector check |
| 15 | 150769089594 | ubuntu-latest py3.14 rust=1 | failure | 9 Golden vector check |
| 16 | 150769089692 | macos-latest py3.14 rust=0 | failure | 9 Golden vector check |

**Unique failing step names:** `Golden vector check` (16/16 jobs).

### 3.2 `ci.yml` run 49016910833 — 3 jobs, 3 failed (`total_count: 3`, fetched 3)

| # | job id | job name | conclusion | failing step |
|---|---|---|---|---|
| 1 | 150769088843 | test (3.11) | failure | 5 Ruff |
| 2 | 150769089032 | test (3.12) | failure | 5 Ruff |
| 3 | 150769089212 | test (3.13) | failure | 5 Ruff |

**Unique failing step names:** `Ruff` (3/3 jobs).

### 3.3 `rust.yml` run 49016911088 — 12 jobs, 0 failed (`total_count: 12`, fetched 12)

All jobs `conclusion: success`; **no failing steps**.

| # | job id | job name | conclusion | failing step |
|---|---|---|---|---|
| 1 | 150769089589 | cargo test (Python 3.13) | success | — |
| 2 | 150769089778 | build wheel (maturin, ubuntu-latest, Python 3.14) | success | — |
| 3 | 150769089794 | build wheel (maturin, ubuntu-latest, Python 3.13) | success | — |
| 4 | 150769089811 | build wheel (maturin, macos-latest, Python 3.11) | success | — |
| 5 | 150769089824 | build wheel (maturin, macos-latest, Python 3.13) | success | — |
| 6 | 150769089832 | build wheel (maturin, ubuntu-latest, Python 3.12) | success | — |
| 7 | 150769089896 | cargo test (Python 3.14) | success | — |
| 8 | 150769089902 | cargo test (Python 3.11) | success | — |
| 9 | 150769089909 | build wheel (maturin, ubuntu-latest, Python 3.11) | success | — |
| 10 | 150769089937 | build wheel (maturin, macos-latest, Python 3.14) | success | — |
| 11 | 150769089957 | cargo test (Python 3.12) | success | — |
| 12 | 150769090026 | build wheel (maturin, macos-latest, Python 3.12) | success | — |

**Unique failing step names:** none.

---

## 4. Head-SHA context (read-only observation)

- All three runs report `head_sha = 8a16badee49ac874dcc51eecb162cc4f638e57c5`.
- The remote branch `phase5-parity` currently points at the **same** commit
  (`8a16bade…`), so these are genuinely the latest runs for that branch head.
- The local checkout's HEAD is `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, which **differs**
  from the remote branch head. No `git fetch`/`pull` was run to reconcile them (that would mutate
  refs), so this report describes the **remote** CI state at `8a16bade…`, not a freshly executed
  local state.

---

## 5. Notes / caveats

- Rate limit at the start: `60` limit, `60` remaining, `0` used, reset `2026-12-17T05:38:04Z`.
  After the queries: `7` used, `53` remaining. No authentication token was used or printed.
- "Failing step" is defined as a step with `conclusion == "failure"` in the jobs API response.
  Jobs with `conclusion: success` have zero such steps.
- Job lists were checked for pagination: `jobs | length` equalled `total_count` in all three
  responses (16/16, 3/3, 12/12), so the per_page=100 fetch captured the complete job set.
- No workflow was re-run or triggered; no push, commit, tag or code change occurred. Raw API
  responses are cached only in `/tmp/opencode/p5c13/`.
