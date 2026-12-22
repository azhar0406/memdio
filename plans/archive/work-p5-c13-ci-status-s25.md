# P5 criterion-13 — fresh CI status for `origin/phase5-parity` tip (s25)

**Mode:** READ-ONLY GitHub REST query. No GitHub mutation, no push/tag/dispatch, no credential used
or stored (unauthenticated public API). No git mutation. The only file written is this report;
pre-existing working-tree changes (`status.md` modified, an untracked `plans/review-*.md`) were left
untouched.

**Capture window:** requests made 2026-12-17 ~11:32–11:35Z. Fresh single-run recheck at
**2026-12-17T11:34:25Z** (`date -u`). Final rate-limit read immediately after.

**Target tip:** `origin/phase5-parity` = `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
("wip(s24): final worker outputs and status before close", committed 2026-12-17T10:41:26Z).
Local `phase5-parity` tracks it with no ahead/behind divergence.

## Method / exact commands

`gh` is **not installed** on this host (`gh: command not found`), so all reads used `curl` against
the public GitHub REST API with an `Accept: application/vnd.github+json` header only. Raw bodies
were saved under `/home/node/tmp/opencode/p5c13/` and parsed with Python; only summaries are kept
here.

```bash
API=https://api.github.com/repos/azhar0406/memdio
curl -s -H 'Accept: application/vnd.github+json' "$API" -o repo.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/workflows?per_page=30" -o workflows.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/runs?branch=phase5-parity&per_page=20" -o runs_branch.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/workflows/451454227/runs?branch=phase5-parity&per_page=100" -o parity_runs_all.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/runs/<id>" -o runfresh_<id>.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/runs/<id>/jobs?per_page=100" -o jobs_<id>.json
curl -s -H 'Accept: application/vnd.github+json' "$API/actions/workflows/451454227/runs?status=success&per_page=5" -o parity_success.json
```

Repo verified public (`private: false`, default branch `main`).

## Rate limit (respected)

| Quantity | Value |
|---|---|
| Limit / remaining / used (core) | 60 / **43** / 17 |
| Reset | `1797507546` = **2026-12-17T11:39:06Z** |
| Requests used by this task | 17 core GETs (`/rate_limit` itself is unmetered) |
| Headroom | 43 requests left; no authenticated/artifact/log downloads attempted |

The initial read showed 60/57; all calls were spaced and stopped well before the reset. No retries
or bulk pagination beyond what was needed.

## Workflows on the repo

| id | name | path |
|---:|---|---|
| 307448051 | CI | `.github/workflows/ci.yml` |
| 451454227 | Parity | `.github/workflows/parity.yml` |
| 448439663 | Rust | `.github/workflows/rust.yml` |

## Runs at the tip (`e1b9066`)

All three were created 2026-12-17T10:41:32Z, `event=push`, `run_attempt=1`.

| run id | workflow | # | status (fresh 11:34Z) | conclusion | updated (UTC) |
|---:|---|---:|---|---|---|
| 50034005090 | CI | 109 | completed | **failure** | 10:42:18 |
| 50034004995 | Parity | 31 | **queued** (no conclusion) | — | 10:41:32 (unchanged on recheck) |
| 50034005302 | Rust | 64 | **queued** (no conclusion) | — | 10:41:32 |

URLs: CI https://github.com/azhar0406/memdio/actions/runs/50034005090 ·
Parity https://github.com/azhar0406/memdio/actions/runs/50034004995 ·
Rust https://github.com/azhar0406/memdio/actions/runs/50034005302

## Jobs at the tip

**CI `50034005090` — 3 jobs, all failed** (10:42:08–10:42:17Z):
`test (3.11)` `154238778335`, `test (3.12)` `154238778174`, `test (3.13)` `154238778237` —
every one `completed / failure`.

**Parity `50034004995` — 16 jobs, split 8 success / 8 stuck:**
- `completed / success`: `ubuntu-latest py3.11/3.12/3.13/3.14` × `rust=0/1` (finished 10:42:56–10:43:39Z).
- `queued`, never started (`completed_at` null): the matching 8 `macos-latest` jobs
  (`py3.11..3.14` × `rust=0/1`). These hold the run open, so it never reaches a conclusion.

**Rust `50034005302` — 12 jobs, split 8 success / 4 stuck:**
- `completed / success`: `cargo test (Python 3.11..3.14)` and `build wheel (maturin, ubuntu-latest, Python 3.11..3.14)`.
- `queued`, never started: `build wheel (maturin, macos-latest, Python 3.11/3.12/3.13/3.14)`.

## Parity workflow history on the branch

30 Parity runs on `phase5-parity`: **29 `queued` with no conclusion** (created 2026-12-17
08:28:19Z–10:41:32Z) and **1 completed** run:

- `49016910869` on `8a16badee49ac874dcc51eecb162cc4f638e57c5c` (2026-12-12T19:34:12Z),
  conclusion **failure** — all 16 matrix jobs failed. This is not the current tip.

The queue pattern is consistent, not unique to the tip: a second recent run, `50033704164`
(`e97064c1`), also has exactly 8 ubuntu jobs `success` and 8 macOS jobs `queued`.

## Verdict: is there a green Parity run?

**NO.**
- At the tip: the Parity run is still `queued` with 8 macOS jobs never started; it has no green
  conclusion (~53 minutes after creation).
- On the branch: the only Parity run that ever completed was a failure; the other 29 are
  conclusion-less.
- Repo-wide check: `GET /actions/workflows/451454227/runs?status=success&per_page=5` returned
  `total_count: 0` — there is no successful Parity run on any branch.

So criterion-13 cannot currently point at a green Parity run for `origin/phase5-parity`.

## Reading / caveats

1. Snapshot only: statuses can change; the numbers above are time-scoped to the capture window.
2. The stuck state is specifically the **macOS matrix legs**; ubuntu legs of Parity and Rust pass at
   the tip, while all three CI test jobs fail. Likely runner availability/backlog for macOS on a
   public repo is the cause, but that is a **hypothesis** — runner diagnostics were not queried.
3. GitHub reports these runs as `status: queued` even though some jobs completed; this report
   records the API values verbatim rather than inferring `in_progress`.
4. No log or artifact bodies were downloaded (that would need an authenticated `Actions: read`
   credential); therefore no step-level failure reason is claimed, only job-level conclusions.
5. The prior s24 capture (`plans/work-p5-c13-ci-runs-current-s24.md`, tip `e7c2381`) showed the same
   pattern; this is a fresh check against the newer tip `e1b9066`, not a reuse of those numbers.

*Read-only CI status capture. No credential stored, no dispatch, no git mutation.*
