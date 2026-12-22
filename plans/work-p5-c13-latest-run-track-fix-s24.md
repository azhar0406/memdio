# P5-C13-LATEST-RUN-TRACK — FIX (s24)

**Task:** address all five CHANGES_REQUESTED items of `plans/review-p5-c13-latest-run-track-s24.md` against `plans/work-p5-c13-latest-run-track-s24.md`.
**Mode:** READ-ONLY. Only this file was written in the workspace; no source, evidence, review or plan was edited, no GitHub mutation or credential was used, no Git mutation and no tests/benchmarks. Public unauthenticated GET requests were made to re-query the named runs and branch tip; raw bodies/headers were retained only under `/tmp/opencode/fixc13/`.
**Fresh API capture:** 2026-12-17T11:42:25Z–11:42:38Z UTC (per HTTP `date` headers; local start 11:42:25Z).

## 0. Scope and branch-tip correction

- This file **supersedes the query results/cells** of `plans/work-p5-c13-latest-run-track-s24.md`; the original file had no recorded API call time and is not treated as an immutable snapshot.
- At the fresh capture, `GET https://api.github.com/repos/azhar0406/memdio/branches/phase5-parity` returned branch tip **`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`** (commit time 2026-12-17T10:41:26Z, "wip(s24): final worker outputs and status before close"). The inspected commit **`c53a224015aa183161aeaf70db6a567ad420819e`** (commit time 08:51:30Z) is **not** the branch tip and is several commits behind it; it was also not proven to be the branch tip at the original file's 09:36Z mtime. A run's `head_sha` identifies what that run built, **not** the branch tip.
- Scope of the three runs below: runs whose `head_sha == c53a224...`; they are not described as the branch's latest commit.

## 1. Corrected job-ID attribution (RC1)

All IDs below come from `GET /actions/runs/<RUN_ID>/attempts/1/jobs?per_page=100` at 11:42:28–33Z; `total_count == len(jobs)` (16, 12, 3) and every `run_id`/`run_attempt`/`head_sha` matches its run (`run_attempt=1`, `head_sha=c53a2240...`). **31 unique job IDs overall (16+12+3); no ID appears in two runs or twice in one run.**

### 1.1 Run `50014301787` — Parity (16 jobs)

| Job ID | Job name | status | conclusion |
|---|---|---|---|
| `154171448479` | `macos-latest py3.11 rust=0` | queued | null |
| `154171448814` | `ubuntu-latest py3.12 rust=0` | completed | success |
| `154171448816` | `macos-latest py3.14 rust=0` | completed | success |
| `154171448834` | `ubuntu-latest py3.12 rust=1` | completed | success |
| `154171448866` | `macos-latest py3.13 rust=0` | queued | null |
| `154171448881` | `ubuntu-latest py3.11 rust=1` | completed | success |
| `154171448906` | `macos-latest py3.12 rust=0` | queued | null |
| `154171448911` | `macos-latest py3.13 rust=1` | queued | null |
| `154171448912` | `ubuntu-latest py3.13 rust=0` | completed | success |
| `154171448930` | `ubuntu-latest py3.14 rust=1` | completed | success |
| `154171448941` | `ubuntu-latest py3.13 rust=1` | completed | success |
| `154171448991` | `ubuntu-latest py3.14 rust=0` | completed | success |
| `154171448992` | `ubuntu-latest py3.11 rust=0` | completed | success |
| `154171449063` | `macos-latest py3.14 rust=1` | queued | null |
| `154171449119` | `macos-latest py3.12 rust=1` | queued | null |
| `154171449430` | `macos-latest py3.11 rust=1` | queued | null |

### 1.2 Run `50014301802` — Rust (12 jobs)

| Job ID | Job name | status | conclusion |
|---|---|---|---|
| `154171446982` | `cargo test (Python 3.12)` | completed | success |
| `154171447399` | `cargo test (Python 3.13)` | completed | success |
| `154171447470` | `build wheel (maturin, macos-latest, Python 3.13)` | completed | success |
| `154171447479` | `build wheel (maturin, macos-latest, Python 3.14)` | completed | success |
| `154171447480` | `build wheel (maturin, macos-latest, Python 3.11)` | completed | cancelled |
| `154171447502` | `build wheel (maturin, ubuntu-latest, Python 3.12)` | completed | success |
| `154171447512` | `build wheel (maturin, ubuntu-latest, Python 3.11)` | completed | success |
| `154171447534` | `build wheel (maturin, ubuntu-latest, Python 3.13)` | completed | success |
| `154171447545` | `cargo test (Python 3.11)` | completed | success |
| `154171447573` | `cargo test (Python 3.14)` | completed | success |
| `154171447574` | `build wheel (maturin, macos-latest, Python 3.12)` | completed | success |
| `154171447650` | `build wheel (maturin, ubuntu-latest, Python 3.14)` | completed | success |

### 1.3 Run `50014302037` — CI (3 jobs)

| Job ID | Job name | status | conclusion |
|---|---|---|---|
| `154171447872` | `test (3.13)` | completed | failure |
| `154171448069` | `test (3.12)` | completed | failure |
| `154171448137` | `test (3.11)` | completed | failure |

### 1.4 Old-cell corrections (what was wrong)

- `154171446982` is **Rust** `cargo test (Python 3.12)` (completed/success), not Parity; the old placements at `:29` (Parity table) and `:45` (Parity detail) are removed.
- `154171448814` is **Parity** `ubuntu-latest py3.12 rust=0` (completed/success); the duplicate `:48` "etc." placement is removed.
- `154171448479` is **Parity** `macos-latest py3.11 rust=0` (queued), not a build-wheel job; the old hybrid `:46` label is removed. The Rust `build wheel (maturin, macos-latest, Python 3.14)` is `154171447479` (completed/success) — a different ID (old text had the extra `8`).
- `154171447480` is **Rust** `build wheel (maturin, macos-latest, Python 3.11)`, now `completed`/`cancelled` (run updated 11:18:26Z); the old `:68` "queued" value is stale and removed. The old `:70` "all completed" is corrected to 11 success + 1 cancelled.
- `154171447502` is **Rust** `build wheel (maturin, ubuntu-latest, Python 3.12)` (completed/success).

## 2. Status/conclusion consistency with field sources (RC2)

| Run (workflow) | `run.status` / `run.conclusion` (run endpoint) | jobs endpoint summary | artifacts endpoint |
|---|---|---|---|
| `50014301787` (Parity) | **queued / null**; `updated_at=2026-12-17T08:51:36Z` | `total_count=16`: **9 completed/success + 7 queued/null**; each job has `run_attempt=1`, `head_sha=c53a2240...` | `total_count=9`, all `junit-*`, `expired=false`, `workflow_run.id=50014301787`, `head_sha=c53a2240...` |
| `50014301802` (Rust) | **completed / failure**; `updated_at=2026-12-17T11:18:26Z` | `total_count=12`: **11 completed/success + 1 completed/cancelled** (`154171447480`) | `total_count=0` |
| `50014302037` (CI) | **completed / failure**; `updated_at=2026-12-17T08:52:10Z` | `total_count=3`: **3 completed/failure** | `total_count=0` |

- The apparent contradiction in the old table is resolved by reporting each field from its own endpoint: Parity's run-level `status` is still `queued`/`conclusion=null`, while the jobs endpoint reports 9 completed/success jobs (all on ubuntu-latest plus `macos-latest py3.14 rust=0`) and 7 queued jobs, and the artifacts endpoint reports the 9 corresponding `junit-*` artifacts. These are not interchangeable fields; the run-level `queued` field is not rewritten as "all completed".
- Rust's run-level status at this capture is `completed`/`failure`, not `queued`; its jobs include one `completed`/`cancelled` job, not 12 successes. The old doc's "all completed" and "447480 queued" are superseded by these fresh field values.
- All figures are **as of 11:42Z**; a later query may differ (the tree/runs move concurrently).

## 3. Artifact IDs — placeholder removed (RC3)

`GET /actions/runs/50014301787/artifacts?per_page=100` returned `total_count=9`, all `expired=false`, `workflow_run.id=50014301787`, `head_sha=c53a2240...`:

| Artifact ID | Name | Size (bytes) |
|---|---|---:|
| `17102628863` | `junit-macos-latest-py3.14-rust0` | 3550 |
| `17097820839` | `junit-ubuntu-latest-py3.12-rust1` | 3498 |
| `17097726122` | `junit-ubuntu-latest-py3.11-rust0` | 6819 |
| `17097636467` | `junit-ubuntu-latest-py3.13-rust1` | 3502 |
| `17096613059` | `junit-ubuntu-latest-py3.13-rust0` | 3488 |
| `17095684404` | `junit-ubuntu-latest-py3.11-rust1` | 3492 |
| `17095669523` | `junit-ubuntu-latest-py3.14-rust0` | 3501 |
| `17095624638` | `junit-ubuntu-latest-py3.14-rust1` | 3502 |
| `17095354682` | `junit-ubuntu-latest-py3.12-rust0` | 3512 |

- The invalid placeholder `170970?? (see below)` is removed. The old four sample IDs exist in this list; the fresh listing has **9** artifacts (not 8), including the macOS py3.14 rust=0 artifact for the 9th completed job. No `parity-failure-*` artifacts are listed for this run.
- Runs `50014301802` and `50014302037` each have `total_count=0` artifacts.

## 4. Table footer (RC4)

The corrected table has **exactly 3 rows** — the three target runs `50014301787`, `50014301802`, `50014302037` inspected by `GET /actions/runs/<RUN_ID>`. It makes **no** "first five rows" / "30 runs total" claim. The original broad `/actions/runs?...&workflow_name=parity&commit=...` query is not a reliable filtered run-list count (it ignores/does not enforce the intended filters as assumed); one such extra query timed out and was discarded. This file asserts only the three run IDs and fields fetched individually.

## 5. Capture timestamp, branches and rate-limit evidence (RC5)

**Query time:** 2026-12-17T11:42:25Z–11:42:38Z UTC (HTTP `date` headers below). **Branch tip at 11:42:36Z:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (not `c53a224...`; see §0). **Authentication:** none; unauthenticated core rate limit.

| # | Request (base `https://api.github.com`) | HTTP | `date` header (UTC) | `x-ratelimit-remaining` |
|---:|---|---:|---|---:|
| 1 | `/rate_limit` | 200 | 11:42:25Z | 60 |
| 2 | `/repos/azhar0406/memdio/actions/runs/50014301787` | 200 | 11:42:26Z | 59 |
| 3 | `/repos/azhar0406/memdio/actions/runs/50014301787/attempts/1/jobs?per_page=100` | 200 | 11:42:28Z | 58 |
| 4 | `/repos/azhar0406/memdio/actions/runs/50014301787/artifacts?per_page=100` | 200 | 11:42:29Z | 57 |
| 5 | `/repos/azhar0406/memdio/actions/runs/50014301802` | 200 | 11:42:29Z | 56 |
| 6 | `/repos/azhar0406/memdio/actions/runs/50014301802/attempts/1/jobs?per_page=100` | 200 | 11:42:30Z | 55 |
| 7 | `/repos/azhar0406/memdio/actions/runs/50014301802/artifacts?per_page=100` | 200 | 11:42:31Z | 54 |
| 8 | `/repos/azhar0406/memdio/actions/runs/50014302037` | 200 | 11:42:32Z | 53 |
| 9 | `/repos/azhar0406/memdio/actions/runs/50014302037/attempts/1/jobs?per_page=100` | 200 | 11:42:33Z | 52 |
| 10 | `/repos/azhar0406/memdio/actions/runs/50014302037/artifacts?per_page=100` | 200 | 11:42:35Z | 51 |
| 11 | `/repos/azhar0406/memdio/branches/phase5-parity` | 200 | 11:42:36Z | 50 |

The headers report `x-ratelimit-limit: 60`, `x-ratelimit-resource: core`, reset `1797511346` = **2026-12-17T12:42:26Z**, i.e. the unauthenticated limit is **60 requests per hour**, not "60 requests per minute" as the old note asserted. The sequence confirms no requests were hidden; an extra broad runs query at 11:42:38Z (remaining 49) timed out and was discarded, not used for any figure.

## 6. Changed files and raw captures

- Workspace: `plans/work-p5-c13-latest-run-track-s24.md` is **read only** and untouched; this `plans/work-p5-c13-latest-run-track-fix-s24.md` is the only workspace write.
- Raw public GET responses/headers: `/tmp/opencode/fixc13/{rate,run_*,jobs_*,artifacts_*,branch}.{json,headers}` (source of all numbers above).
- No GitHub API mutation, credential, source/evidence edit, Git mutation, test, or benchmark was performed.
