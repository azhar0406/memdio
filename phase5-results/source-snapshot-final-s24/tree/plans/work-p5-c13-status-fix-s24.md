# P5 criterion 13 — CI status recheck, fix (session 24)

**Re-captured:** 2026-12-17T07:49:00Z UTC (read-only; unauthenticated GitHub REST).
**Branch:** `phase5-parity` · **Repo:** `azhar0406/memdio` · **Local HEAD:** `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (unpushed).
**Mode:** read-only. No push, commit, tag, workflow trigger/dispatch, or source edit. `gh` is not installed; all data comes from `curl` + `jq` against `https://api.github.com`.

This revision answers `plans/review-p5-c13-status-s24.md` (CHANGES_REQUESTED) and supersedes `plans/work-p5-c13-status-s24.md` while keeping its verified tables.

## 0. Review items → resolution

| Required change | Resolution |
|---|---|
| 1. Explicit evidence-based criterion-13 conclusion | §1: **BLOCKED / NOT GREEN**, with the criterion text, both required evidence paths checked absent, and the failed-run facts |
| 2. Self-contained, fail-closed command transcript | §3: `mkdir -p` first, HTTP-200 + API-error guards, per-response size/sha256 recorded (§4) so the tables stay auditable after `/tmp` cleanup |
| 3. Keep the caveat that `rust.yml` success does not validate local HEAD | §1.4 and §5 |
| 4. Do not mint a green c13 evidence JSON | §1.3: explicitly forbidden from this run; §6 lists the promotion gate |

## 1. Criterion 13 disposition — **BLOCKED / NOT GREEN**

### 1.1 The criterion and its required evidence

From `phase5-results/INDEX.md:23`:

> | 13 | CI parity matrix green | `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | **CI-ONLY** | Only CI-produced criterion; needs `gh run view <id> --json jobs`. Requires GitHub REST access (no secrets/tokens needed). |

`phase5-results/INDEX.md:50,54` already classify c13 as **entirely missing** and **CI-ONLY**. Checked again at capture:

```
$ ls -l phase5-results/c13-parity-ci-run.json phase5-results/ci/
ls: cannot access 'phase5-results/c13-parity-ci-run.json': No such file or directory
ls: cannot access 'phase5-results/ci/': No such file or directory
```

**Both required evidence locations are absent.** There is no run-level JSON and no per-run matrix-jobs JSON, so criterion 13 has no evidence of a green matrix.

### 1.2 Latest CI state (captured 2026-12-17T07:49Z)

| Workflow | Run id | head_sha | status | conclusion | created_at | updated_at |
|---|---|---|---|---|---|---|
| Parity (`parity.yml`) | `49016910869` | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | completed | **failure** | 2026-12-12T19:34:12Z | 2026-12-12T19:37:47Z |
| CI (`ci.yml`) | `49016910833` | `8a16bade…` | completed | **failure** | 2026-12-12T19:34:12Z | 2026-12-12T19:34:54Z |
| Rust (`rust.yml`) | `49016911088` | `8a16bade…` | completed | **success** | 2026-12-12T19:34:12Z | 2026-12-12T19:42:58Z |

- `total_count = 1` for each workflow on `phase5-parity`; the remote branch tip is `8a16bade…` (`protected: false`), so these are the latest runs for the current remote head.
- **Parity: 16 jobs, 16 failed, all at step 9 “Golden vector check”** (`total_count = 16`, fetched 16, unique failing step `Golden vector check`).
- **CI: 3 jobs, 3 failed at step 5 “Ruff”** (py3.11/3.12/3.13).
- **Rust: 12 jobs, 0 failed**, no failing steps.

Full job tables are unchanged from `plans/work-p5-c13-status-s24.md` §3 (re-verified identical: same job ids, names, conclusions; 16/3/12 counts equal `total_count`).

### 1.3 Conclusion

**Criterion 13 = BLOCKED, not green.**

1. The only branch-head run of `parity.yml` concluded `failure`; 16/16 matrix cells failed before parity assertions (golden-vector check).
2. No `c13-parity-ci-run.json` and no `ci/<run-id>/matrix-jobs.json` exist; without validated captured evidence the criterion cannot be claimed even if a run had passed.
3. **No green c13 JSON may be derived from run `49016910869`.** Fabricating a pass summary from a failed run would be false evidence.

### 1.4 Why the `rust.yml` success does not help

`rust.yml` run `49016911088` succeeded at the same SHA, but that workflow exercises only `cargo test`/wheel builds, not the parity matrix. More importantly, **all three runs target remote SHA `8a16bade…`, while this checkout's HEAD is `64fae9be…`** (local commits are unpushed). A success at `8a16bade…` cannot validate the local tree, and no CI result exists for `64fae9be…`.

### 1.5 Why it cannot be unblocked from this session

- Promotion needs a *completed successful* `parity.yml` run on the branch head with all 16 unique matrix jobs successful **and** captured evidence (run JSON + matrix-jobs JSON).
- Producing such a run requires pushing the local commits. **D-011 (`decisions.md` L19) forbids push/tag/release without authorization**, so this session cannot trigger the necessary run even if the workflow is now fixed.
- Therefore c13 stays **BLOCKED** on (a) an authorized push of the fixed workflow/source, (b) a green 16/16 parity run, and (c) validated evidence capture. Any one missing keeps it blocked.

## 2. Evidence-file determination

| Required path | Present? | Determination |
|---|---|---|
| `phase5-results/c13-parity-ci-run.json` | **No** | absent — must be produced only from a later green run |
| `phase5-results/ci/<run-id>/matrix-jobs.json` | **No** (`phase5-results/ci/` absent) | absent — same condition |
| `phase5-results/INDEX.md` row 13 | present, status “entirely missing”, CI-ONLY | consistent with this report |
| `plans/work-p5-c13-status-s24.md` | present | prior read-only status report (superseded by this file, kept as history) |

No other file in `phase5-results/` is named `c13*` or lives under `ci/` (directory does not exist).

## 3. Self-contained, fail-closed command transcript

Rerunnable in a clean scratch directory. Every response is checked for HTTP 200 and for an API `message` error before any conclusion is drawn; any failure exits non-zero immediately.

```bash
#!/usr/bin/env bash
# Criterion 13 CI status capture (read-only; unauthenticated GitHub REST).
set -euo pipefail
OUT="${OUT:-/tmp/opencode/p5c13fix}"
mkdir -p "$OUT"                      # required: the -o targets below do not exist otherwise

api() {                              # api <name> <url>
  local name="$1" url="$2" code
  code=$(curl -sS -m 30 -w '%{http_code}' -o "$OUT/$name.json" "$url")
  printf '%s\t%s\t%s\t%s\n' "$name" "$code" "$(wc -c <"$OUT/$name.json")" \
    "$(sha256sum "$OUT/$name.json" | cut -d' ' -f1)" >> "$OUT/responses.tsv"
  if [ "$code" != "200" ]; then echo "STOP: $name HTTP $code" >&2; exit 2; fi
  if jq -e 'has("message")' "$OUT/$name.json" >/dev/null 2>&1; then
    echo "STOP: $name API error: $(jq -r .message "$OUT/$name.json")" >&2; exit 3
  fi
}

api rate_limit_start "https://api.github.com/rate_limit"
for wf in parity.yml ci.yml rust.yml; do
  api "${wf%%.*}_runs" "https://api.github.com/repos/azhar0406/memdio/actions/workflows/${wf}/runs?branch=phase5-parity&per_page=1"
done
for pair in parity:49016910869 ci:49016910833 rust:49016911088; do
  n="${pair%%:*}"; rid="${pair##*:}"
  api "${n}_jobs" "https://api.github.com/repos/azhar0406/memdio/actions/runs/${rid}/jobs?per_page=100"
done
api branch "https://api.github.com/repos/azhar0406/memdio/branches/phase5-parity"
api rate_limit_end "https://api.github.com/rate_limit"
date -u '+%Y-%m-%dT%H:%M:%SZ' > "$OUT/captured_utc.txt"
```

Inspection commands used for the tables (all read the saved files, no refetch):

```bash
for n in parity ci rust; do
  jq -c '{total_count, run: (.workflow_runs[0] | {id,name,head_sha,status,conclusion,event,created_at,updated_at})}' \
     /tmp/opencode/p5c13fix/${n}_runs.json
done
for n in parity ci rust; do
  jq -c '{total_count, fetched:(.jobs|length), failed:([.jobs[]|select(.conclusion=="failure")]|length),
          failed_steps:([.jobs[]|.steps[]?|select(.conclusion=="failure")|.name]|unique)}' \
     /tmp/opencode/p5c13fix/${n}_jobs.json
done
jq -c '{name, sha:.commit.sha, protected}' /tmp/opencode/p5c13fix/branch.json
jq -r '.resources.core|"limit=\(.limit) remaining=\(.remaining) used=\(.used)"' \
   /tmp/opencode/p5c13fix/rate_limit_end.json
```

Run: `OUT=/tmp/opencode/p5c13fix ./capture.sh` → exit 0.

## 4. Immutable response metadata (audit trail after `/tmp` is cleaned)

Captured 2026-12-17T07:49:00Z; all HTTP 200; no API error message. Byte sizes and sha256 let a reviewer confirm the quoted tables came from these exact responses.

| Response | HTTP | Bytes | sha256 |
|---|---|---|---|
| `rate_limit_start.json` | 200 | 678 | `63b3b2c07fce46ac71c6d4c914dfcc40b7bf72fdfc4cb49436513d4b5ee223d1` |
| `parity_runs.json` | 200 | 14704 | `c8b54bd079906f45f89c8a9fff73ea12cc525c085cb21481c071b151cf4e6eec` |
| `ci_runs.json` | 200 | 14697 | `933d66d4082b8b26c2b3867c845c89eac306410742f28a628fa294c649625726` |
| `rust_runs.json` | 200 | 14701 | `2d5d344575d056adfb5c62fa146cf5b10242623f4041dcaf9260e16f1a03cfec` |
| `parity_jobs.json` | 200 | 81992 | `972ebd49867fbe82941055b830e29055d49413e2ad3610b11ce485647d132e14` |
| `ci_jobs.json` | 200 | 9966 | `3f25bdbceb4b5b7028d0c7898eae8d9e62aec8146b00ce4b652ae9134d63c6cd` |
| `rust_jobs.json` | 200 | 49772 | `22e7edae94f8102372a1cd1b0c2187121a86cbd81646732204387b694d52e008` |
| `branch.json` | 200 | 4451 | `55bfb36ce0f4de6dfdb4ced8d7cc1fd1bcefd6d3cbc88c12d21d38e349b50c73` |
| `rate_limit_end.json` | 200 | 678 | `071055bcde42698292956d20c738a1ff2f218445dc39e21380339bdf029f8fdc` |

Rate limit: start `limit=60 remaining=60 used=0`; end `limit=60 remaining=53 used=7` (9 requests incl. the initial probe). The reset instant was `2026-12-17T08:48:56Z` (`resources.core.reset` in the immutable `rate_limit_start.json` above); no token was used or printed.

## 5. Caveats

- “Failing step” means `steps[].conclusion == "failure"` in the jobs API. Jobs with `conclusion: success` have zero failing steps.
- Pagination checked: `jobs | length == total_count` for all three runs (16/16, 3/3, 12/12).
- These are **remote** facts at `8a16bade…`, not a statement about the local `64fae9be…` tree; no fetch/pull was run (that would mutate refs).
- No workflow was triggered or re-run and no source/Git state was modified.
- The prior report's `04:38Z` snapshot is superseded by this `07:49Z` capture; all identifiers, conclusions, job ids and counts are identical, which is consistent with no new runs since 2026-12-12.

## 6. Environment note — `memdio` memory decode CRC failure

`memdio decode d5a418a2-698f-416b-96ca-74881e475bf9` fails reproducibly in this environment:

```
Error decoding memory: CRC mismatch: 0x375844d0 vs 0xd564683e
```

The same failure was reported by the reviewer. Consequence: `memdio` memory was **not** used as evidence for this report; every fact above comes from the repository and the captured GitHub API responses. `memdio encode`/`search`/`list` still work (the earlier write path succeeded), so the corruption appears limited to that stored record / its decode path. No secret was stored or printed.

## 7. Promotion gate checklist (for a later authorized session)

1. Authorized push of the fixed tree (D-011 gate) to `phase5-parity`.
2. `parity.yml` completes `success` **on that head**, with **16/16 unique matrix jobs** successful and no failing steps.
3. Capture, from the same run: `phase5-results/c13-parity-ci-run.json` (run object) and `phase5-results/ci/<run-id>/matrix-jobs.json` (jobs object), using the fail-closed script pattern in §3.
4. Record response HTTP status, byte size and sha256 for both artifacts (as in §4) so they are auditable offline.
5. Only then flip c13 in `phase5-results/INDEX.md` from “missing” to PASS, with the run id and head SHA cited.

Until steps 1–3 are satisfied, criterion 13 remains **BLOCKED / NOT GREEN**.
