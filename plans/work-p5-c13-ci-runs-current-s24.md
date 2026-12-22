# P5 criterion-13 — current CI runs on `origin/phase5-parity` (session 24)

**Mode:** READ-ONLY network query. No GitHub mutation, no push/tag/dispatch, no credential used
(unauthenticated API). Only this report file was written.
**Capture:** 2026-12-17T08:36:55Z (`date -u` immediately before the request), branch `phase5-parity`.
**Local HEAD at capture:** `e7c2381ffd96f4ae1d5177663639bd1d79624a24`
(“wip(s24): checkpoint checker audit, disposition table and phase5 report draft”, committed
08:36:39Z and pushed; its runs were created at 08:36:45Z). The task brief named `2ec4c70` as latest
pushed; a newer commit `e7c2381` was pushed about a minute before this capture, and `387ac31` /
`dfdef82` are the two previous pushed commits.

## Exact command

```bash
mkdir -p /tmp/opencode/c13current && cd /tmp/opencode/c13current
curl -sS --max-time 30 -D runs.headers \
  -H 'Accept: application/vnd.github+json' -H 'User-Agent: memdio-c13-current' \
  'https://api.github.com/repos/azhar0406/memdio/actions/runs?branch=phase5-parity&per_page=15' \
  -o runs.json
# exit 0; body 186,495 B; HTTP/2 200
```

Response headers (rate limit):

```
HTTP/2 200
x-ratelimit-limit: 60
x-ratelimit-remaining: 38
x-ratelimit-used: 22
x-ratelimit-resource: core
x-ratelimit-reset: 1797497336        # = 2026-12-17T08:48:56Z
```

Parse used for the table (`/home/node/work/memdio/.venv/bin/python`):

```python
import json
d = json.load(open("runs.json"))
print("total_count", d["total_count"], "returned", len(d["workflow_runs"]))
for r in d["workflow_runs"]:
    print(r["id"], r["name"], r["event"], r["head_sha"], r["status"], r["conclusion"],
          r["created_at"], r["updated_at"], r["run_attempt"], r["jobs_url"])
```

**Page completeness:** `total_count` is **18**, the page returned **15** (`per_page=15`). The three
oldest runs (the 2026-12-12 `8a16bad` trio: `49016911088` Rust success, `49016910869` Parity failure,
`49016910833` CI failure) fell off this page. For “latest runs” the page is sufficient; it is **not**
a complete run history.

## Runs returned (15 newest, newest first)

| run id | workflow | event | head_sha | status | conclusion | created (UTC) | updated (UTC) | attempt | jobs URL |
|---|---|---|---|---|---:|---|---|---|---:|---|
| 50011811232 | Rust | push | `e7c2381ffd96f4ae1d5177663639bd1d79624a24` | queued | — | 08:36:45 | 08:36:45 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50011811232/jobs |
| 50011811125 | CI | push | `e7c2381ffd96f4ae1d5177663639bd1d79624a24` | queued | — | 08:36:45 | 08:36:45 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50011811125/jobs |
| 50011811262 | Parity | push | `e7c2381ffd96f4ae1d5177663639bd1d79624a24` | queued | — | 08:36:45 | 08:36:45 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50011811262/jobs |
| 50011616752 | CI | push | `2ec4c702fd78e026eff4211adf811d6901a62d2a` | completed | **failure** | 08:35:35 | 08:36:12 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50011616752/jobs |
| 50011616784 | Parity | push | `2ec4c702fd78e026eff4211adf811d6901a62d2a` | queued | — | 08:35:35 | 08:35:35 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50011616784/jobs |
| 50011616758 | Rust | push | `2ec4c702fd78e026eff4211adf811d6901a62d2a` | queued | — | 08:35:35 | 08:35:35 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50011616758/jobs |
| 50010982689 | Parity | push | `387ac31fa45069b437ff7d47cb100afa133f1846` | queued | — | 08:31:53 | 08:31:53 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010982689/jobs |
| 50010982749 | Rust | push | `387ac31fa45069b437ff7d47cb100afa133f1846` | queued | — | 08:31:53 | 08:31:53 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010982749/jobs |
| 50010982677 | CI | push | `387ac31fa45069b437ff7d47cb100afa133f1846` | completed | **failure** | 08:31:53 | 08:33:07 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010982677/jobs |
| 50010727197 | CI | push | `d468cfc521fa4dc4585dc77243c09093387bfe8d` | completed | **failure** | 08:30:25 | 08:31:07 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010727197/jobs |
| 50010727122 | Rust | push | `d468cfc521fa4dc4585dc77243c09093387bfe8d` | queued | — | 08:30:25 | 08:30:25 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010727122/jobs |
| 50010727234 | Parity | push | `d468cfc521fa4dc4585dc77243c09093387bfe8d` | queued | — | 08:30:25 | 08:30:25 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010727234/jobs |
| 50010370720 | Rust | push | `dfdef82edec067880cca8b6592adbfaa01eddc3f` | queued | — | 08:28:19 | 08:28:19 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010370720/jobs |
| 50010370782 | Parity | push | `dfdef82edec067880cca8b6592adbfaa01eddc3f` | queued | — | 08:28:19 | 08:28:19 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010370782/jobs |
| 50010370698 | CI | push | `dfdef82edec067880cca8b6592adbfaa01eddc3f` | completed | **failure** | 08:28:19 | 08:28:59 | 1 | https://api.github.com/repos/azhar0406/memdio/actions/runs/50010370698/jobs |

All 15 runs: `event=push`, `run_attempt=1`, branch `phase5-parity`.

## Reading

1. **No green `Parity` run exists at capture.** Every `Parity` run on the page is `queued`
   (`e7c2381`, `2ec4c70`, `387ac31`, `d468cfc5`, `dfdef82`); none has a conclusion. The only
   `Parity` conclusion in the 18-run history is the 2026-12-12 failure (`49016910869`), which is
   outside this page.
2. **Every `CI` run that finished failed**: `2ec4c70` at 08:36:12, `387ac31` at 08:33:07,
   `d468cfc5` at 08:31:07, `dfdef82` at 08:28:59. The `e7c2381` CI run is still queued.
3. **`Rust` runs on the four newest commits are queued**; the 2026-12-12 Rust run was a success, but
   it is for `8a16bad`, not the current branch tip.
4. Run creation follows the push times closely (08:28:19, 08:30:25, 08:31:53, 08:35:35, 08:36:45Z).
   The branch tip moved four times in eight minutes; a criterion-13 capture must bind to the exact
   `head_sha` it selects, and the tip at this capture is `e7c2381`.
5. The `jobs_url` values are recorded per run; no jobs payload was fetched, so no job/step evidence
   is claimed here (and queued runs have no executed jobs to inspect).

## Rate limit

| Quantity | Value |
|---|---|
| Limit / remaining / used | 60 / **38** / 22 (core) |
| Reset | `1797497336` = **2026-12-17T08:48:56Z** |
| Requests used by this task | 1 |
| Budget headroom | 38 unauthenticated requests; artifact/raw-log downloads still require an authenticated `Actions: read` credential and are not attempted here |

*Read-only status capture; numbers time-scoped at 2026-12-17T08:36:55Z. No GitHub mutation.*
