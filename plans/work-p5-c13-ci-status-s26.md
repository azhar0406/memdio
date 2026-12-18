# P5 criterion 13 — fresh CI status for `phase5-parity` (session 26)

**Task:** P5-C13-CI-STATUS-S26 — query the GitHub Actions read-only API for the latest
`phase5-parity` runs (Parity / Rust / CI) and record workflow statuses, conclusions and job
summaries.
**Mode:** READ-ONLY. No GitHub mutation (no push/tag/re-run/dispatch/cancel), no credential used
or stored (unauthenticated public API), no git mutation, no test/build/benchmark. The only file
written is this report; raw API bodies were kept in scratch under
`/home/node/tmp/opencode/p5c13-s26/`.
**Capture windows:** initial reads 2026-12-17T12:55:47Z-12:56:00Z; status re-check
2026-12-17T12:56:31Z. **Worktree:** `/home/node/work/memdio`, branch `phase5-parity` @
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); `git status` = 98 entries (1 modified
`status.md`, 97 untracked plan/review files).
**Criterion source:** `plans/phase5-exit-criteria.md:17` — `.github/workflows/parity.yml` must hold
the 16-cell matrix and `gh run list --workflow=parity.yml --limit 1` must identify a successful run
with all matrix jobs successful, with no target silently dropped.

---

## 0. Method and budget

`gh` is not installed on this host, so all reads used `curl` against the public GitHub REST API
with `Accept: application/vnd.github+json` and no `Authorization` header.

```bash
API=https://api.github.com/repos/azhar0406/memdio
curl -s -H 'Accept: application/vnd.github+json' "$API" -o repo.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/workflows?per_page=50" -o workflows.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/runs?branch=phase5-parity&per_page=30" -o runs_branch.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/runs/<id>" -o run_<id>.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/runs/<id>/jobs?per_page=100" -o jobs_<id>.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/workflows/451454227/runs?branch=phase5-parity&per_page=100" -o parity_all.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/workflows/451454227/runs?status=success&per_page=5" -o parity_success.json
```

| Rate-limit field (core) | Before | After |
|---|---|---|
| limit / remaining / used | 60 / 60 / 0 | 60 / **43** / **17** |
| reset | 1797515749 (2026-12-17T13:15:49Z) | 1797515753 (2026-12-17T13:15:53Z) |

17 core GETs; no authenticated call, no artifact or log-body download. Repo verified
`private: false`, default branch `main`, `pushed_at` 2026-12-17T10:41:29Z.

Workflows (all `active`):

| id | name | path |
|---:|---|---|
| 307448051 | CI | `.github/workflows/ci.yml` |
| 451454227 | Parity | `.github/workflows/parity.yml` |
| 448439663 | Rust | `.github/workflows/rust.yml` |

---

## 1. Runs at the tip `e1b9066`

All three were created 2026-12-17T10:41:32Z by `push`, `run_attempt=1`.

| run id | workflow | # | status (12:56:31Z re-check) | conclusion | jobs | updated (UTC) |
|---:|---|---:|---|---|---|---|
| 50034005090 | CI | 109 | completed | **failure** | 3/3 failed | 10:42:18 |
| 50034004995 | Parity | 31 | **queued** | — (none) | 8 success / 8 queued | 10:41:32 |
| 50034005302 | Rust | 64 | **queued** | — (none) | 8 success / 4 queued | 10:41:32 |

URLs: https://github.com/azhar0406/memdio/actions/runs/50034005090 ·
https://github.com/azhar0406/memdio/actions/runs/50034004995 ·
https://github.com/azhar0406/memdio/actions/runs/50034005302

### 1.1 CI run 109 (`50034005090`) — completed / failure

| job id | job | status | conclusion | started | completed |
|---:|---|---|---|---|---|
| 154238778174 | `test (3.12)` | completed | failure | 10:41:35 | 10:42:08 |
| 154238778237 | `test (3.13)` | completed | failure | 10:41:47 | 10:42:17 |
| 154238778335 | `test (3.11)` | completed | failure | 10:41:45 | 10:42:15 |

All three fail within 33-45 s of start; step-level causes were not fetched (log bodies require an
authenticated `Actions: read` credential and were deliberately not requested).

### 1.2 Parity run 31 (`50034004995`) — queued, 16 jobs

| job id | job | status | conclusion | started | completed |
|---:|---|---|---|---|---|
| 154238777849 | `ubuntu-latest py3.11 rust=0` | completed | success | 10:41:35 | 10:42:56 |
| 154238778179 | `macos-latest py3.11 rust=0` | **queued** | — | 10:41:32 | — |
| 154238778200 | `ubuntu-latest py3.14 rust=0` | completed | success | 10:41:34 | 10:43:14 |
| 154238778215 | `ubuntu-latest py3.12 rust=1` | completed | success | 10:41:35 | 10:43:14 |
| 154238778266 | `macos-latest py3.12 rust=0` | **queued** | — | 10:41:32 | — |
| 154238778274 | `macos-latest py3.13 rust=1` | **queued** | — | 10:41:32 | — |
| 154238778305 | `ubuntu-latest py3.13 rust=1` | completed | success | 10:41:40 | 10:43:31 |
| 154238778336 | `ubuntu-latest py3.13 rust=0` | completed | success | 10:41:40 | 10:43:20 |
| 154238778373 | `macos-latest py3.12 rust=1` | **queued** | — | 10:41:32 | — |
| 154238778399 | `macos-latest py3.14 rust=0` | **queued** | — | 10:41:32 | — |
| 154238778402 | `ubuntu-latest py3.12 rust=0` | completed | success | 10:41:36 | 10:43:08 |
| 154238778403 | `macos-latest py3.11 rust=1` | **queued** | — | 10:41:32 | — |
| 154238778410 | `ubuntu-latest py3.14 rust=1` | completed | success | 10:41:35 | 10:43:30 |
| 154238778477 | `ubuntu-latest py3.11 rust=1` | completed | success | 10:41:56 | 10:43:39 |
| 154238778514 | `macos-latest py3.14 rust=1` | **queued** | — | 10:41:32 | — |
| 154238778599 | `macos-latest py3.13 rust=0` | **queued** | — | 10:41:32 | — |

- Completed: 8/8 `ubuntu-latest` jobs, all `success` (every Python 3.11-3.14 x `rust=0/1` cell).
- Stuck: 8/8 `macos-latest` jobs, `queued`, `completed_at: null`, unchanged for ~2 h 15 min
  (created 10:41:32Z; re-check 12:56:31Z). GitHub reports a non-null `started_at` equal to the
  queue start; the jobs never ran.
- The run has no conclusion because the macOS legs hold it open.

### 1.3 Rust run 64 (`50034005302`) — queued, 12 jobs

| job id | job | status | conclusion | started | completed |
|---:|---|---|---|---|---|
| 154238781145 | `build wheel (maturin, macos-latest, Python 3.14)` | **queued** | — | 10:41:33 | — |
| 154238781152 | `cargo test (Python 3.14)` | completed | success | 10:42:34 | 10:43:19 |
| 154238781189 | `cargo test (Python 3.11)` | completed | success | 10:42:17 | 10:42:58 |
| 154238781223 | `build wheel (maturin, ubuntu-latest, Python 3.13)` | completed | success | 10:42:08 | 10:42:45 |
| 154238781278 | `cargo test (Python 3.13)` | completed | success | 10:41:58 | 10:42:36 |
| 154238781415 | `build wheel (maturin, ubuntu-latest, Python 3.11)` | completed | success | 10:42:10 | 10:42:42 |
| 154238781432 | `build wheel (maturin, macos-latest, Python 3.12)` | **queued** | — | 10:41:33 | — |
| 154238781443 | `cargo test (Python 3.12)` | completed | success | 10:42:20 | 10:43:02 |
| 154238781451 | `build wheel (maturin, ubuntu-latest, Python 3.12)` | completed | success | 10:42:01 | 10:42:31 |
| 154238781453 | `build wheel (maturin, macos-latest, Python 3.13)` | **queued** | — | 10:41:33 | — |
| 154238781521 | `build wheel (maturin, ubuntu-latest, Python 3.14)` | completed | success | 10:42:09 | 10:42:46 |
| 154238783025 | `build wheel (maturin, macos-latest, Python 3.11)` | **queued** | — | 10:41:33 | — |

- Completed: all 4 `cargo test (Python 3.11-3.14)` and all 4 `ubuntu-latest` wheels = 8 success.
- Stuck: all 4 `macos-latest` wheels, `queued`, `completed_at: null` since 10:41:33Z.

---

## 2. Parity history on `phase5-parity`

`GET /actions/workflows/451454227/runs?branch=phase5-parity&per_page=100` returns
`total_count: 30` (all 30 returned). Distribution at 12:56Z:

| status / conclusion | count |
|---|---|
| `queued` / none | **28** |
| `completed` / `failure` | **2** |
| `completed` / `success` | **0** |

The two completed runs:

| run id | # | head | created | completed | conclusion | jobs |
|---:|---:|---|---|---|---|---|
| 50010370782 | 2 | `dfdef82` | 2026-12-17T08:28:19Z | 2026-12-17T12:36:36Z | **failure** | 12 success / 4 cancelled |
| 49016910869 | 1 | `8a16bad` | 2026-12-12T19:34:12Z | 2026-12-12T19:37:47Z | failure | 16 failures |

Run `50010370782` (URL https://github.com/azhar0406/memdio/actions/runs/50010370782) is **new
information relative to `plans/work-p5-c13-ci-status-s25.md`**, which recorded 29 queued + 1
completed. Its 16 jobs:

| job | status | conclusion | started | completed |
|---|---|---|---|---|
| `ubuntu-latest py3.11 rust=1` | completed | success | 08:28:22 | 08:30:10 |
| `ubuntu-latest py3.14 rust=0` | completed | success | 08:28:22 | 08:30:09 |
| `macos-latest py3.11 rust=0` | completed | **cancelled** | 08:28:19 | 10:51:26 |
| `ubuntu-latest py3.13 rust=0` | completed | success | 08:28:22 | 08:29:54 |
| `ubuntu-latest py3.14 rust=1` | completed | success | 08:28:22 | 08:29:54 |
| `ubuntu-latest py3.12 rust=1` | completed | success | 08:28:22 | 08:29:36 |
| `macos-latest py3.11 rust=1` | completed | success | 08:28:57 | 08:31:07 |
| `ubuntu-latest py3.13 rust=1` | completed | success | 08:28:22 | 08:29:49 |
| `macos-latest py3.12 rust=1` | completed | success | 08:36:10 | 08:38:29 |
| `macos-latest py3.13 rust=0` | completed | success | 09:34:28 | 09:36:38 |
| `ubuntu-latest py3.12 rust=0` | completed | success | 08:28:22 | 08:29:42 |
| `ubuntu-latest py3.11 rust=0` | completed | success | 08:28:22 | 08:29:48 |
| `macos-latest py3.12 rust=0` | completed | **cancelled** | 08:28:19 | 12:25:57 |
| `macos-latest py3.13 rust=1` | completed | success | 08:38:52 | 08:41:05 |
| `macos-latest py3.14 rust=0` | completed | **cancelled** | 08:28:19 | 12:35:58 |
| `macos-latest py3.14 rust=1` | completed | **cancelled** | 08:28:19 | 12:36:35 |

Observed pattern: 12 jobs succeeded (all 8 ubuntu + 4 macOS), while 4 macOS cells
(`py3.11 rust=0`, `py3.12 rust=0`, `py3.14 rust=0`, `py3.14 rust=1`) were cancelled after
sitting ~2 h 23 min to ~4 h 8 min. The API response records `conclusion: cancelled` but not the
actor or reason; no cancellation request was made by this task.

Repo-wide green check: `GET /actions/workflows/451454227/runs?status=success&per_page=5` returns
`total_count: 0`.

---

## 3. Verdict for criterion 13

**NOT PROVEN — criterion 13 remains BLOCKED at this capture.**

- There is no successful Parity run on any branch (`total_count: 0`), and the only two completed
  runs on `phase5-parity` both failed.
- At the tip `e1b9066`, Parity run `50034004995` is still `queued` with 8/8 macOS jobs never
  started ~2 h 15 min after creation; it cannot be cited as green.
- The required evidence files remain absent: `phase5-results/c13-parity-ci-run.json` and
  `phase5-results/ci/<run-id>/matrix-jobs.json` (`ls` → No such file or directory). Nothing was
  minted by this task.

The workflow definition itself is consistent with the criterion: `.github/workflows/parity.yml`
declares `ubuntu-latest`/`macos-latest` x Python 3.11-3.14 x `MEMDIO_USE_RUST=0,1` = 16 cells
(previous audits: `plans/work-p5-c13-workflow-audit-s25.md`,
`plans/work-p5-c13-artifact-names-s25.md`); the failure is execution-level, not matrix-definition.

---

## 4. Reading caveats

1. **Time-scoped snapshot.** Statuses can change after 2026-12-17T12:56:31Z; re-query before citing.
2. **Job-level only.** No log bodies or artifacts were downloaded (they need an authenticated
   `Actions: read` credential). Step-level failure reasons for CI run 109 and for the four
   cancelled macOS jobs are not claimed.
3. **Queue/cancel cause is a hypothesis.** The consistent pattern (ubuntu green, macOS starved,
   some macOS jobs eventually running or being cancelled) is compatible with macOS runner
   availability/backlog on a public repo. No runner diagnostics or billing/queue data were queried.
4. **`started_at` on queued jobs** is non-null because GitHub sets it when the job enters the
   queue; `completed_at: null` and `conclusion: null` identify the never-run state. The report
   records API values verbatim rather than inferring `in_progress`.
5. **No success is inferred from the queued run's green ubuntu legs.** 8/16 cells green is not a
   matrix-green claim.
6. Difference from the s25 capture: one additional Parity run has completed (run 2, failure, with
   4 cancellations), and the queued count fell from 29 to 28. This does not change the verdict.

---

## 5. Read-only statement

The task performed GitHub REST **GET** requests only (17 core GETs, unauthenticated), wrote scratch
JSON under `/home/node/tmp/opencode/p5c13-s26/`, and wrote this one repository file. No push, tag,
re-run, dispatch, cancel or other GitHub mutation; no git mutation; no credential read, storage or
transmission; no test, build, benchmark or probe.

**File created:** `plans/work-p5-c13-ci-status-s26.md`.
