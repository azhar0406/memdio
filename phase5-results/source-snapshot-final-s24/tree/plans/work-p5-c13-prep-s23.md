# Phase 5 criterion 13 — CI capture PREP (session 23, read-only)

**Task:** verify the exact GitHub REST `curl` capture commands (no `gh`) for criterion 13
and record them with the validation script in one file.
**Mode:** read-only. No workflow/test/source files changed; no git mutating commands
(no checkout/reset/restore/stash/clean/switch/commit).
**Inputs:** `plans/phase5-ci-capture-recipe.md`, `.github/workflows/parity.yml`,
`plans/phase5-exit-criteria.md:17`, live GitHub REST API probes (3 GETs) on 2026-12-17.

---

## 0. Verdict

The capture recipe at `plans/phase5-ci-capture-recipe.md` is **ready to run**: all three
curl commands, the run-selector logic, and the 16-job matrix validator were re-verified
against the live API today (2026-12-17), and they reproduce exactly against the current
tree. Nothing to fix in the recipe. State after today's probes is still "pre-green":
the only `parity.yml` run on `phase5-parity` is the stale failed run `49016910869`, so
recipe step 2 fails by design until the next successful run exists.

```
rate_limit  core: 60/60 remaining
runs        total_count=1 -> id=49016910869 conclusion=failure branch=phase5-parity (old, 2026-12-12)
jobs(id)    returned=16 / total_count=16, all conclusion=failure; exact 16-cell matrix names OK
```

---

## 1. What criterion 13 requires as evidence (plans/phase5-exit-criteria.md:17)

> "CI parity matrix is green for every claimed target." Proof: `.github/workflows/parity.yml`
> has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and … identifies a
> **successful run with all matrix jobs successful**; no target silently dropped. CI runners;
> no benchmark host.

Minimum required fields, mapped to what the capture stores in
`phase5-results/c13-parity-ci-run.json` (the naming mandated by
`plans/phase5-ci-evidence-plan.md` §3, referenced by `plans/phase6-release-checklist.md`):

| # | Required datum | JSON field |
|---|---|---|
| 1 | workflow file = `parity.yml`, repo | `_meta.workflow`, `_meta.repo` |
| 2 | latest **successful** run (conclusion `success`) | `run.conclusion`, `run.status`, `validation.run_conclusion_ok` |
| 3 | run id, URL, SHA, branch, event, timestamps | `run.id`, `run.html_url`, `run.head_sha`, `run.head_branch`, `run.event`, `run.created_at`/`updated_at`/`run_started_at` |
| 4 | exactly 16 matrix jobs, all job `conclusion == success` | `jobs[].conclusion`, `validation.job_count`, `validation.all_jobs_success` |
| 5 | exact 16 names — no target dropped, no extras/duplicates (`ubuntu-latest|macos-latest py3.11|3.12|3.13|3.14 rust=0|1`) | every `jobs[].name`, `validation.matrix_names_ok`, `validation.expected_matrix` |
| 6 | per-job `steps[]` (each step's `name` + `conclusion`) for the full step evidence incl. `Parity pytest` | every `jobs[].steps[].{name,conclusion}` (full jobs array is stored) |
| 7 | reproducibility: exact commands + tool versions + UTC capture time | `_meta.exact_commands`, `_meta.tool_versions`, `_meta.captured_at_utc` |

Note on steps (6): after the current local `parity.yml` (which adds the
`cargo test --locked --test byte_parity` step at L99, `--junitxml` at L118 and the
hardened red-leg greps at L121–198 — all review-s23 fixes) is pushed, each of the
16 jobs will carry those steps; they ride inside the same `jobs[].steps[]` payload,
so no extra GET is needed.

---

## 2. Exact curl commands (verified today; the complete live traffic is 3 GETs)

```bash
cd /home/node/work/memdio
HDR_ACCEPT="Accept: application/vnd.github+json"
HDR_UA="User-Agent: memdio-c13-capture"
API="https://api.github.com"

# GET #1 — rate-limit preflight (need >=3 remaining; else abort)
curl -sS -f --max-time 20 -H "$HDR_ACCEPT" -H "$HDR_UA" "$API/rate_limit"

# GET #2 — latest runs for workflow + branch (pagination guard: total_count <= returned)
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100"

# GET #3 — ALL jobs of the selected green run (pagination guard: total_count <= returned)
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/repos/azhar0406/memdio/actions/runs/<RUN_ID>/jobs?per_page=100"
```

Verified 2026-12-17 with the same flags: all three returned HTTP 200 (`curl -f`), and the
job list came back with exactly the expected 16 names (exact-match check below passed).
No token, no `gh`, GET-only.

---

## 3. Step-by-step after a green parity.yml run

1. **Wait for the next `parity.yml` run on `phase5-parity` to finish green.**
   Polling (one-liner):
   ```bash
   curl -sS -f -H "Accept: application/vnd.github+json" -H "User-Agent: memdio-c13-capture" \
     "https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=5" \
     | python3 -c 'import sys,json;[print(r["id"],r["status"],r.get("conclusion"),r.get("head_sha")) for r in json.load(sys.stdin)["workflow_runs"]]'
   ```
   (allowed to repeat — cheap, GET-only; rate budget is 60/h.)

2. **Paste and run the recipe capture block** — `plans/phase5-ci-capture-recipe.md`,
   "Copy-pasteable capture block" (lines 54–214). With `set -euo pipefail` it stops at the
   first failed check; expected transcript on success:

   ```
   rate limit: <n>/60 remaining (…)
   runs on branch: <N> total, <N'> completed
   selected run id=<ID> created=… branch=phase5-parity conclusion=success
   run URL: https://github.com/azhar0406/memdio/actions/runs/<ID>
   jobs: 16 returned / 16 total_count
   PASS: 16/16 jobs success; matrix = ubuntu/macos x py3.11-3.14 x rust=0/1
   wrote phase5-results/c13-parity-ci-run.json
   EVIDENCE OK: run <ID> captured at <UTC>
   ```

   The block performs, in order: rate-limit preflight (step 0); runs list (step 1);
   latest-completed-by-`(created_at,id)`-desc selector with `head_branch == phase5-parity`
   and `conclusion == success` gates (step 2); jobs list (step 3); validators —
   `len(jobs) == 16`, all `conclusion == success`, every name matches
   `^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$`, and the actual name set
   equals the exact expected 16-cell set (catches duplicates/dropped targets) (step 4);
   writes the evidence JSON (§4 fields above, plus `_meta.exact_commands`) (step 5);
   re-reads the written file and asserts all four validation flags + `len(jobs) == 16`
   (step 6).

3. **Independent re-check of the saved evidence file** (run separately, read-only):
   ```bash
   python3 /tmp/opencode/c13-evidence-check.py phase5-results/c13-parity-ci-run.json
   ```
   (validator script — inline copy in §5; exits non-zero on any mismatch, prints the
   run id, job count, matrix OK, all-jobs-success, and the html_url).

4. **Done state:** `phase5-results/c13-parity-ci-run.json` on disk + the three lines of
   transcript above is criterion-13 evidence; report it. A green checkmark alone is not
   evidence (`plans/phase5-ci-evidence-plan.md` §4 item 4).

---

## 4. Failure modes and expected state before the next green run

| Situation | Behaviour |
|---|---|
| latest completed run is failed/pending (today: `49016910869` failure) | recipe step 2 exits non-zero: `"FAIL: conclusion=failure (need success); wait for the next parity.yml run"` — expected, not an error |
| HTTP 4xx/5xx or empty/short list | `curl -f` non-zero or the pagination guard fires; nothing is written |
| fewer than 3 unauthenticated requests left | step 0 aborts with the reset time; retry after reset (60/h per source IP) |
| run from another branch, or run name != 16-cell set | step 2 / step 4 FAIL with the diff (`missing=`/`extra=`) |
| green run exists but is an older run than a later red one | recipe verifies the **latest completed** run — still fails; that is the intended rule |

---

## 5. Standalone validation script (validator for the saved JSON)

```python
#!/usr/bin/env python3
"""c13-evidence-check.py — validate a captured criterion-13 evidence JSON.
Usage: python3 c13-evidence-check.py phase5-results/c13-parity-ci-run.json
Exits 0 only if every criterion-13 datum is present and green; prints one line per check."""
import json, re, sys, itertools

path = sys.argv[1]
e = json.load(open(path))

jobs = e.get("jobs", [])
names = [j.get("name", "") for j in jobs]
expected = {"%s py3.%s rust=%s" % t for t in itertools.product(
    ["ubuntu-latest", "macos-latest"], ["11", "12", "13", "14"], ["0", "1"])}
pat = re.compile(r"^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$")

checks = [
    ("workflow == parity.yml",            e.get("_meta", {}).get("workflow") == "parity.yml"),
    ("branch == phase5-parity",           e.get("run", {}).get("head_branch") == "phase5-parity"),
    ("run.status == completed",           e.get("run", {}).get("status") == "completed"),
    ("run.conclusion == success",         e.get("run", {}).get("conclusion") == "success"),
    ("validation flags all true",         all(e.get("validation", {}).get(k) is True
        for k in ("run_conclusion_ok", "all_jobs_success", "matrix_names_ok"))),
    ("job_count == 16",                   e.get("validation", {}).get("job_count") == 16),
    ("jobs array length == 16",           len(jobs) == 16),
    ("all job conclusions == success",    all(j.get("conclusion") == "success" for j in jobs)),
    ("every name matches pattern",        all(pat.match(n) for n in names)),
    ("name set == exact 16 cells",        set(names) == expected and len(names) == 16),
    ("every job has non-empty steps[]",   all(j.get("steps") for j in jobs)),
    ("run has html_url + head_sha",       bool(e.get("run", {}).get("html_url"))
        and bool(e.get("run", {}).get("head_sha"))),
    ("captured_at_utc recorded",          bool(e.get("_meta", {}).get("captured_at_utc"))),
    ("exact_commands recorded",           bool(e.get("_meta", {}).get("exact_commands"))),
]
bad = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS " if ok else "FAIL ") + n)
print("run id=%s url=%s" % (e.get("selection", {}).get("selected_run_id"),
                            e.get("run", {}).get("html_url")))
if bad:
    print("VERDICT: FAIL (%d check(s)): %s" % (len(bad), bad)); sys.exit(1)
print("VERDICT: ALL %d CHECKS PASS" % len(checks))
```

(The recipe's internal step 6 is an earlier weaker form of this; §5's script is the one
to keep and cite, since it also re-checks `jobs[].steps`, URL/SHA and the `_meta` fields.)

---

## 6. Notes / deltas noticed today (2026-12-17, no action needed for the recipe)

- Live probe: `rate_limit` 60/60; runs list has exactly the stale failed run `49016910869`
  (branch OK, all 16 job names exact, every conclusion `failure`) — consistent with the
  recipe's "expected pre-green" state; capture will start failing at recipe step 2.
- The old run's step rollup (16 jobs) has no cargo-parity step, and every `Parity pytest`
  was skipped — consistent with audit §4 (§3). The current **local** `parity.yml` already
  carries the review-s23 fixes (`cargo test --locked --test byte_parity` L99,
  `--junitxml` L118, hardened red-leg greps + positive/negative/negative-control runs
  L121–198); once it is pushed, new runs will show those steps inside `jobs[].steps[]` —
  no recipe change needed (job-level proof is name+conclusion; steps ride along).
- Rate budget: one full capture = 3 GETs (§2); polling one-liner = 1 GET each; 60/h
  unauthenticated per source IP — plenty of headroom.
