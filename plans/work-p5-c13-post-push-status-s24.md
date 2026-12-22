# P5 criterion-13 — post-push GitHub Actions status (session 24)

**Mode:** READ-ONLY network query. No repository file written except this report; no push, no
Git/GitHub mutation, no workflow dispatch, no secret used (unauthenticated API).
**Capture:** 2026-12-17T08:31:32Z (first runs call) – 08:31:55Z (re-query), branch `phase5-parity`.
**Local HEAD:** moved twice during this task by concurrent sessions — `dfdef82e…` (08:28:07Z) →
`d468cfc5…` (08:30:13Z) → `387ac31f…` (08:31:46Z, `git rev-parse HEAD` after the API capture).
GitHub had runs for `d468cfc5` but **none for `387ac31f`** at capture. `origin/phase5-parity` was
not fetched (stale local ref `387ac31f…`).

## Exact commands

```bash
cd /tmp/opencode   # all paths below are as run from here
# 1. runs on the branch (unauthenticated)
curl -sS --max-time 30 -D c13post/runs.headers \
  -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-status' \
  'https://api.github.com/repos/azhar0406/memdio/actions/runs?branch=phase5-parity&per_page=10' \
  -o c13post/runs.json
# rc=0, HTTP/2 200, body 111,867 B

# 2. jobs count per run (one call each; per_page=1 is enough for total_count)
for ID in 50010727122 50010727234 50010727197 50010370720 50010370782 50010370698 49016911088 49016910869 49016910833; do
  curl -sS --max-time 30 -H 'Accept: application/vnd.github+json' \
    -H 'User-Agent: memdio-c13-status' \
    "https://api.github.com/repos/azhar0406/memdio/actions/runs/$ID/jobs?per_page=1" \
    -o "c13post/jobs-$ID.json"
done

# 3. re-query the runs list 23 s later to detect status drift
curl -sS --max-time 30 -D c13post/c13post.req.headers \
  -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-status' \
  'https://api.github.com/repos/azhar0406/memdio/actions/runs?branch=phase5-parity&per_page=10' \
  -o c13post/runs2.json

# parsing (performed with /home/node/work/memdio/.venv/bin/python)
python3 - <<'PY'
import json
d=json.load(open('c13post/runs.json'))
for r in d['workflow_runs']:
    print(r['id'], r['name'], r['event'], r['head_sha'], r['status'], r['conclusion'],
          r['created_at'], r['updated_at'], r['html_url'])
PY
```

## Output: 9 runs (`total_count=9`, `per_page=10` page complete)

| run id | workflow | event | head_sha | status | conclusion | created (UTC) | updated (UTC) | jobs | html_url |
|---|---|---|---:|---|---|---|---|---:|---|
| 50010727122 | Rust | push | `d468cfc521fa4dc4585dc77243c09093387bfe8d` | queued | — | 08:30:25 | 08:30:25 | 12 | https://github.com/azhar0406/memdio/actions/runs/50010727122 |
| 50010727234 | Parity | push | `d468cfc521fa4dc4585dc77243c09093387bfe8d` | queued | — | 08:30:25 | 08:30:25 | 16 | https://github.com/azhar0406/memdio/actions/runs/50010727234 |
| 50010727197 | CI | push | `d468cfc521fa4dc4585dc77243c09093387bfe8d` | completed | **failure** | 08:30:25 | 08:31:07 | 3 | https://github.com/azhar0406/memdio/actions/runs/50010727197 |
| 50010370720 | Rust | push | `dfdef82edec067880cca8b6592adbfaa01eddc3f` | queued | — | 08:28:19 | 08:28:19 | 12 | https://github.com/azhar0406/memdio/actions/runs/50010370720 |
| 50010370782 | Parity | push | `dfdef82edec067880cca8b6592adbfaa01eddc3f` | queued | — | 08:28:19 | 08:28:19 | 16 | https://github.com/azhar0406/memdio/actions/runs/50010370782 |
| 50010370698 | CI | push | `dfdef82edec067880cca8b6592adbfaa01eddc3f` | completed | **failure** | 08:28:19 | 08:28:59 | 3 | https://github.com/azhar0406/memdio/actions/runs/50010370698 |
| 49016911088 | Rust | push | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | completed | success | 2026-12-12 19:34:12 | 19:42:58 | 12 | https://github.com/azhar0406/memdio/actions/runs/49016911088 |
| 49016910869 | Parity | push | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | completed | **failure** | 2026-12-12 19:34:12 | 19:37:47 | 16 | https://github.com/azhar0406/memdio/actions/runs/49016910869 |
| 49016910833 | CI | push | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | completed | **failure** | 2026-12-12 19:34:12 | 19:34:54 | 3 | https://github.com/azhar0406/memdio/actions/runs/49016910833 |

Re-query at 08:31:55Z: identical statuses and `updated_at` values — **no drift in the 23-second
window**. The two `Parity` runs (`dfdef82`, `d468cfc5`) were still **queued**, so no matrix result
exists yet; the two new `CI` runs **failed** within ~45 s.

## Rate limits

| Check | Value |
|---|---|
| Header on call 1 | `x-ratelimit-limit: 60`, `x-ratelimit-remaining: 49`, `x-ratelimit-used: 11`, `x-ratelimit-resource: core` |
| `x-ratelimit-reset` | `1797497336` → **2026-12-17T08:48:56Z** |
| After 9 jobs calls + re-query | remaining **39** (each call consumed one; 10 more requests) |
| Budget used by this task | 11 requests total (1 runs + 9 jobs + 1 re-query) |

Unauthenticated core limit is 60/h; the remaining margin (39) is sufficient for a handful of follow-up
status queries but not for artifact downloads (which require authentication anyway — see
`plans/phase5-ci-capture-recipe-fix2-s24.md`).

## Reading of the result

1. The push of `dfdef82` (~08:27–08:28Z) produced three runs at 08:28:19Z: `CI` failed (08:28:59Z),
   `Parity` and `Rust` still queued at 08:31:55Z.
2. A **newer** commit `d468cfc521fa…` (local commit 08:30:13Z, “wip(s24): commit status log and
   dispatch work after first push”) was pushed and produced three more runs at 08:30:25Z: `CI` failed
   (08:31:07Z), `Parity`/`Rust` queued. The branch tip at GitHub is therefore **not** `dfdef82` at
   capture time; any later criterion-13 capture must bind to the current SHA, not this one.
3. **Criterion 13 remains unproven and blocked:** neither `Parity` run on either new commit has a
   conclusion yet, and both `CI` runs are failures. The only `Parity` conclusion is the 2026-12-12
   failure on `8a16bad`. A green badge is still absent.
4. `jobs` counts (16 Parity, 12 Rust, 3 CI) are the workflow-defined job totals reported even while
   queued; they are not evidence of execution.

*Read-only status capture; no GitHub mutation. Numbers above are time-scoped at
2026-12-17T08:31:32–08:31:55Z.*
