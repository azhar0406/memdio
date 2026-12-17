# P5 C13 capture acceptance, FIX2 (session 24)

**Task:** fix the three required changes of `plans/review-c13-capture-acceptance-fix-s24.md`
(**CHANGES_REQUESTED**) on top of `plans/work-p5-c13-capture-acceptance-fix-s24.md`.
**Mode:** READ-ONLY. No workflow/source/evidence edit, no credential use, no CI dispatch, no git
mutation, no benchmark. This file is the only write.
**Capture:** 2026-12-17T09:45Z · branch `phase5-parity` @ `c53a224`.
**Supersedes:** the fix's §2.3 rows 6 and 9, its §3.3 budget sentence, its §3.2 JUnit row and its
`N` uses. Everything else in the fix (selection, pagination, workflow-at-SHA, red-action gates,
authorization, extraction, provenance, hard stops) stands.

---

## 1. RC1 — which raw jobs response is the evidence

**Explicit supersession of the prior §1 row** (`plans/work-p5-c13-capture-acceptance-s24.md:19`,
which required `matrix-jobs.json` to be the exact body of `/actions/runs/<RUN_ID>/jobs?per_page=100`):

- The single authoritative jobs response is
  `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100` (all pages). It is the only
  jobs endpoint that returns `run_attempt` per job, so it is the one bound to the selected attempt.
- `matrix-jobs.json` is the **exact saved response bytes of that endpoint's page containing all
  16 jobs** (the final page; no reserialization: no pretty-printing, key reordering or
  `json.loads`→`json.dumps`), alongside `matrix-jobs.headers` (redacted) and
  `matrix-jobs.page-meta.json` with per-page `url`, `page`, `per_page`, `total_count`, Link header
  and SHA-256.
- The run-level `/jobs` response, if fetched, is **not** evidence: store it only as
  `supplemental/run-jobs-<RUN_ID>.json`; it never substitutes for `matrix-jobs.json`.
- **Binding to attempt 1:** the primary JSON `c13-parity-ci-run.json` records `run_id`,
  `run_attempt` (from the attempt endpoint), `head_sha`, the per-page hashes, and the artifact/job
  ids; it is derived only from saved bytes and never from the run-level endpoint.
- **Fail closed:** if the 16-job response is not one complete raw page (pagination, truncation,
  `total_count != len(jobs) != 16`, duplicate ids), stop; do not assemble a page from parts or
  reserialize a subset.

---

## 2. RC2 — workflow and download validation, unambiguous and safe

### 2.1 Checkout definition and mandatory steps

- Expected first step: `uses: actions/checkout@v4` with **no** `with:` inputs that change its
  meaning (or exactly `ref: ${{ github.sha }}` and `repository: ${{ github.repository }}` if the
  workflow sets them); any `fetch-depth`, `submodules`, `persist-credentials` or other override
  must be listed and its effect validated. The step must have `success` in **every** cell, and
  the checked-out commit is the selected SHA (asserted from the workflow and, where a log line
  exists, from the log).
- Every step in §3.1's list is mandatory: a `skipped` step fails unless §3.1 explicitly expects
  it skipped (the red-leg step in 15 cells; the failure-upload in successful cells).
- Unexpected steps: any step not in §3.1's list stops capture pending review, unless the
  workflow-at-SHA parse shows it is a no-op (e.g. a comment/annotation step with `if: false`);
  never silently continue.
- Steps with `if:` conditions or `continue-on-error` must have their condition evaluated
  explicitly against the cell's matrix values; `continue-on-error: true` is a hard stop.

### 2.2 Single-page Link header

- A **missing** `Link` header is allowed only when the response is complete in one page:
  `total_count` equals the validated unique row count, no duplicate ids, and every returned row
  was validated. This is the normal case for the parity.yml runs, the 16 jobs and the artifacts.
- If a `Link` header is present, every `rel="next"` URL must parse, use the same repository and
  endpoint, and be followed in order; a malformed, looped or cross-endpoint next link stops.
- `per_page=100` is always requested; a page larger than 100 or a `total_count` above the
  returned rows is a truncation stop.

### 2.3 Authenticated redirects

- Redirects are followed only to trusted HTTPS destinations (the GitHub API, `github.com`, and
  `*.githubusercontent.com` / the signed object-storage hosts that GitHub redirects to).
- The Actions credential is attached **only** to the original `api.github.com` request and is
  never forwarded to a different origin: on cross-origin redirects the `Authorization` header is
  dropped and re-sent only if the destination is an allowlisted GitHub origin.
- Signed redirect URLs (query tokens) are redacted in every saved header, manifest and log; the
  archive/log bytes are saved, the signed URL is not.
- The independent recheck (§2.4 of the fix) and all hard stops are preserved.

---

## 3. RC3 — request budget and JUnit aggregation

### 3.1 One definition of N and when the budget is checked

`N` is the **total number of Stage B authenticated download requests**, defined once:

| Component | Count |
|---|---:|
| `junit-*` archive downloads (16 required + any supplemental `parity-failure-*`) | 16 + S |
| raw job-log downloads (`/actions/jobs/<id>/logs`, 16 jobs) | 16 |
| safe-download probes (1 archive + 1 raw log) | 2 |
| pre-publication recheck requests (runs query pages + run + attempt jobs pages + artifacts pages) | R |
| **N** | **34 + S + R** |

`R` is counted from the actual pagination of the recheck (at least 4: one runs page, the run, one
jobs page, one artifacts page; each extra page adds 1). The rate-limit budget is checked **once
before Stage B starts** (after the probes) against `API remaining >= 25 + N` and `>= 20`, and
**again immediately before publication** against the remaining recheck requests only
(`remaining >= 25 + R`): the second check does not re-count downloads that already happened.
If either bound fails, stop. The fix's §2.3 wording "N (archive downloads)" and its §3.3 "N is
the number of planned Stage B downloads" are both replaced by this table.

### 3.2 JUnit aggregation algorithm (single definition)

```python
import xml.etree.ElementTree as ET
def junit_counts(path):
    root = ET.parse(path).getroot()
    assert root.tag in ("testsuite", "testsuites"), root.tag
    cases = list(root.iter("testcase"))
    # counts come from the leaf suites' testcase elements, never from summed wrapper totals
    tests = len(cases)
    skipped = sum(1 for c in cases if c.find("skipped") is not None)
    failures = sum(1 for c in cases if c.find("failure") is not None)
    errors = sum(1 for c in cases if c.find("error") is not None)
    return dict(tests=tests, skipped=skipped, failures=failures, errors=errors)
```

- **`testsuites` wrapper:** the wrapper's aggregate attributes are **not** added to the nested
  `testsuite` totals (that double-counts). Only the leaf testcase elements are counted, once.
- **Cross-check:** the numeric attributes of every suite must equal the counts of its own
  testcase children (`tests`, `failures`, `errors`, `skipped`); a mismatch between an attribute
  and the actual outcomes is a failure, not a preferred number.
- **Per-cell acceptance:** `failures == 0`, `errors == 0`, `tests > 0`, executed
  `tests - skipped > 0`, and executed count equals the `N passed` in `parity-pytest.log`.
- **Four modules:** across the 16 cells, assert each of the four parity modules
  (`test_native_python_byte_parity`, `test_codec_parity_matrix`, `test_codec_determinism`,
  `test_loader_pipeline_parity`) has at least one executed testcase in every cell and record
  each module's executed and skipped counts. Expected skips (e.g. `test_c6_1mib` deselected by
  `-k`) must be explained by the `-k` expression; any other skip is reviewed.

---

## 4. Remaining blockers

Stage B is still blocked on the separately authorized `Actions: read` credential, the 90-day
retention policy gap remains open, and the latest parity run at capture was not green.

*Read-only; no workflow/source/evidence edit, no credential use, no CI dispatch, no git mutation.*
