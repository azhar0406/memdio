# P5 C13 — CI evidence capture runbook (s24) — DRAFT, READ-ONLY

**Task:** read `plans/work-p5-c13-capture-acceptance-fix2-s24.md` (137 lines) and
`.github/workflows/parity.yml` (217 lines); draft a read-only runbook for capturing the required C13
evidence (run-level jobs, artifacts, JUnit matrix) **when CI finishes**, including request budget and
fallback rules; no GitHub mutations.

**Mode:** READ-ONLY. This runbook is a future-execution specification only. No GitHub/API call, CI
dispatch, credential use, source/workflow/evidence edit, Git mutation, or benchmark was performed;
only this file was written. Drafted `2026-12-17T10:25:12Z`, live HEAD `97c5c8c` (branch
`phase5-parity` drifts rapidly — every value below is re-captured at execution time).

**Authority chain (read):** `work-p5-c13-capture-acceptance-fix-s24.md` (378 lines, governing
acceptance A1–A14) → `work-p5-c13-capture-acceptance-fix2-s24.md` (RC1/RC2/RC3 supersessions) →
`work-p5-c13-capture-recipe-s24.md` (141 lines, executable commands) → `parity.yml` (the workflow
contract) → `review-c13-capture-acceptance-fix-s24.md` (CHANGES_REQUESTED that fix2 closed) →
`work-p5-c13-acceptance-fix2-verify-s24.md` (110 lines, **textual verification only**; residual
ambiguities noted in §9).

---

## 0. Read this first — current state and the "run-level jobs" correction

- **C13 is not captured yet.** `phase5-results/ci/`, `phase5-results/c13-parity-ci-run.json` and
  `.txt` are all **absent** (re-checked live this draft). Stage B remains blocked on a separately
  authorized `Actions: read` credential (fix `:134–135`; fix2 supersession does not grant it), and
  the 90-day retention policy gap is open (workflow actually uploads with `retention-days: 7`,
  `parity.yml:207,217`). The latest parity run observed in the source docs was **queued**, not green
  (fix `:42`, 09:35:03Z; review at 09:40:19Z run `50022835593` at `a10cb349…`, queued).
- **Critical terminology correction:** the task's phrase "run-level jobs" does **not** name the C13
  evidence. Per fix2 RC1 (`:19–34`), the authoritative jobs response is the **attempt-specific**
  endpoint `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100` (the only jobs endpoint
  returning `run_attempt`). The run-level `GET /actions/runs/<RUN_ID>/jobs` response, if fetched, is
  **not** evidence — store it only as `supplemental/run-jobs-<RUN_ID>.json` (`:27–28`). What must be
  captured is: (a) the **complete jobs list for the selected attempt** (`matrix-jobs.json`),
  (b) the **artifact list** for the selected run, and (c) the **16-cell JUnit matrix** (one
  `junit-<os>-py<version>-rust<mode>` artifact per cell).

---

## 1. Prerequisites (hard gates before any request)

1. **P1 — CI finished green.** The newest relevant `Parity` run must be `completed`/`success`,
   `event=push`, branch `phase5-parity`, workflow `parity.yml` (A2, fix `:85–97`). A queued /
   in-progress / failed / cancelled / wrong-SHA / unexpected-event newest run is a **stop with no
   older fallback** (`:93–97`). "When CI finishes" means this condition is re-confirmed by a fresh
   query at execution time, not the queued snapshots in the docs.
2. **P2 — Approved full SHA.** A full 40-hex `EXPECTED_HEAD_SHA` from an approved record/decision
   (A1, fix `:59–60`; recipe `:24`). Not the local worktree, not a short SHA. If absent → stop.
   The selected run's `head_sha` must equal it exactly (A2/A3/A7).
3. **P3 — Attempt binding.** Bind to `ATTEMPT == 1` only (fix `:127–136`). A rerun
   (`run_attempt > 1`) is a **hard stop** — the artifact-list `workflow_run` object has no
   `run_attempt`, so artifact provenance cannot be proven without a separately approved method.
4. **P4 — Authorized credential for Stage B.** A separately approved read-only `Actions: read`
   credential with an authorization record identifying scope/owner (fix3 version: fix `:267–276`).
   Supply via a protected mechanism; never record its value. **No credential → Stage B blocked**;
   Stage A metadata alone is not C13 evidence and nothing is published.
5. **P5 — Fresh paths.** Final paths must all be absent: `phase5-results/ci/<run-id>/`,
   `phase5-results/c13-parity-ci-run.json`, `.txt` (recipe §7.1, `:128`). Use a fresh unique
   staging dir `phase5-results/ci/.staging-<run-id>/`; never overwrite or merge.
6. **P6 — Tooling recorded.** Record `gh`/`curl`/Python/OS versions and UTC start; use the
   validated `select.py` implementation (recipe `:65`) or equivalent checks — never hand-copy an
   unvalidated selection.

---

## 2. Stage A — public metadata, run selection, jobs, artifacts, workflow-at-SHA

All calls are read-only GETs against `https://api.github.com/repos/azhar0406/memdio`. For every
request save exact URL, redacted headers, and exact body bytes; log each in `requests.jsonl` /
`response-sha256.json` (fix `:302–310`; recipe §5).

| Step | Request | Accept only if / exact line ref |
|---|---|---|
| A0 | `GET /rate_limit` | Record `remaining` for the budget (recipe `:59`). |
| A1 | `GET /actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100` | **No** `event`/`status`/`conclusion`/`head_sha` filter; do not discard rows before selecting newest (fix `:61–67`). |
| A2 | Pagination of A1 | `per_page=100`; follow every `rel="next"` in order; stop on loop/repeated page/invalid Link/non-2xx/invalid `total_count`; require `total_count == sum(unique rows)`, no duplicate ids (fix `:68–77`; fix2 `:58–64` allows missing Link only when complete in one page). |
| A3 | Validate + select newest | Every row: positive unique `id`, 40-hex `head_sha`, tz-aware `created_at`, `path == .github/workflows/parity.yml`, `name == "Parity"`, `run_attempt >= 1`, `head_branch == phase5-parity`; sort `(created_at, id)` desc; select single newest (fix `:81–84`). Apply P1/P2/P3; record `RUN_ID`, `ATTEMPT`, full SHA (`:85–97`). |
| A4 | `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100` | **Authoritative jobs evidence.** Complete pagination; `total_count == len(jobs) == 16` (note: fix2 `:32–34`'s chained `!=` is a typo — use the correct equality from fix `:101–104` and fix2-verify RC1.2 `:22–27`); 16 unique job ids; each `run_id==RUN_ID`, `run_attempt==ATTEMPT`, `head_sha==EXPECTED_HEAD_SHA`, canonical display name, `completed`/`success` (fix `:101–112`). Save exact raw bytes as `phase5-results/ci/<run-id>/matrix-jobs.json` + redacted headers + `matrix-jobs.page-meta.json` (fix2 `:19–26`). **Fail closed** if the 16-job response is not one complete raw page; never assemble/reserialize a subset (fix2 `:32–34`). |
| A4b (optional) | `GET /actions/runs/<RUN_ID>/jobs?per_page=100` | Run-level jobs — **supplemental only**, store as `supplemental/run-jobs-<RUN_ID>.json`; never substitutes for `matrix-jobs.json` (fix2 `:27–28`). |
| A5 | `GET /actions/runs/<RUN_ID>/artifacts?per_page=100` | Complete pagination; each required artifact: `workflow_run.id==RUN_ID`, `head_sha==EXPECTED_HEAD_SHA`, `head_branch==phase5-parity`, `expired==false`, parsable future `expires_at`, positive `size_in_bytes`, valid id/name/`archive_download_url`/timestamps (fix `:113–126`). **Do not require** `workflow_run.run_attempt` (not present). |
| A6 | Artifact mapping | Exactly one `junit-<os>-py<version>-rust<mode>` per 16 cells, no missing/extra/duplicate/unexpected name; enumerate `parity-failure-*` separately as supplemental (fix `:137–141`). Compute N only after this listing. |
| A7 | `GET` raw `.github/workflows/parity.yml` at full SHA (raw-content URL; contents-API fallback, recipe `:80`) | Hash bytes (record count + SHA-256) and verify the full contract in §3 (fix `:169–225`). The local worktree copy (`sha256 1f46e543…` at draft time) is **reference only**, not proof of what ran (`:224–225`). |

**Stage A alone is not publishable evidence** (fix `:81`, `:275–276`).

---

## 3. Workflow contract to verify at the selected SHA (from `parity.yml`)

Exact definitions (fix §3.1 `:167–225`; local file lines are reference):

- **Triggers** `on`: exactly `{push, pull_request, workflow_dispatch}` (`parity.yml:3–6`).
- **Single job** id `parity`; display name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`; `runs-on: ${{ matrix.os }}`; `fail-fast: false`; matrix axes exactly `os:[ubuntu-latest,macos-latest]` × `python-version:["3.11","3.12","3.13","3.14"]` × `rust:["0","1"]`, no include/exclude (`:27–37`).
- **Steps** (`parity.yml:39–217`): `actions/checkout@v4` first (`:40`, success in every cell; fix2 `:42–47`); `setup-python@v5`; `dtolnay/rust-toolchain@stable` toolchain `1.85.0`; install deps; python-guard; build wheel (`maturin build --release`); install wheel; Golden vector check → `golden-check.log`; `cargo test --locked --test byte_parity` → `rust-byte-parity.log`; Parity pytest with `MEMDIO_PARITY_REQUIRE=1`, `MEMDIO_USE_RUST=${{ matrix.rust }}`, four test files, `-k "not test_c6_1mib"`, `--junitxml=$PWD/junit.xml`, tee `parity-pytest.log` (`:105–118`); conditional red leg (`:120–197`); `Upload artifacts on failure` `if: failure()` name `parity-failure-…`, paths `tests/parity_vectors/` + `pytest-logs/`, `retention-days:7` (`:199–207`); `Upload test results and logs` `if: always()` name `junit-…`, paths `junit.xml` + `pytest-logs/`, `retention-days:7` (`:209–217`).
- **Step conclusions via jobs API** (fix `:227–237`): mandatory steps success in all 16; red leg success **only** in `ubuntu-latest py3.11 rust=0` and skipped in other 15; failure upload skipped in all 16; no missing/failed/skipped mandatory step. Unexpected steps → stop unless a no-op is proven by workflow-at-SHA parse (fix2 `:50–52`). `continue-on-error: true` → hard stop (fix2 `:53–54`).
- **16 canonical display names** are enumerated in recipe `:37–46`.

---

## 4. Stage B — authorized downloads (only after P4 and a successful probe)

1. **Safe probe** (fix `:277–286`): one representative `junit-*` archive via `archive_download_url` and one representative raw log via `GET /actions/jobs/<JOB_ID>/logs`, to disposable staging paths. Require 2xx, exact identity, valid non-empty ZIP / non-empty log text, no unexpected redirect/content-type/expiry. Any 401/403/404/410/5xx, login page, invalid ZIP, empty body, expired artifact, or token exposure → **stop before the download loop**.
2. **Redirect trust boundary** (fix2 `:66–75`): follow redirects only to trusted HTTPS (GitHub API, `github.com`, `*.githubusercontent.com` / GitHub's signed object-storage hosts). Attach the Actions credential **only** to the original `api.github.com` request; drop `Authorization` on cross-origin redirects and re-send only to an allowlisted GitHub origin. Redact signed redirect URLs in every saved header/manifest/log; save archive/log bytes, not the signed URL.
3. **16 archives + 16 raw logs** (recipe §4 Stage B `:83–88`; fix `:287–301`): download every required `junit-*` archive, record byte length + SHA-256 (verify against artifact `size_in_bytes` and any `digest`), extract without overwrite into a fresh empty dir (reject encrypted/absolute/`..`/duplicate/symlink/special/pre-existing targets, fix `:295–301`); fetch exactly 16 real raw job logs and save `job-logs/<job>.log` — derived `pytest-logs/` concatenations never count (fix `:261–263`). Inventory every file's path/size/SHA in `artifact-inventory.json`.
4. **JUnit matrix validation** — use the single aggregation algorithm in §5.
5. **Per-cell log content** (fix §3.2 `:239–263`): `junit.xml` parses (`testsuite`/`testsuites`), `tests>0`, `failures==0`, `errors==0`, executed>0, four modules covered, no `test_c6_1mib`; `golden-check.log` has `--check OK: no drift`; `rust-byte-parity.log` has `test result: ok.` with `N passed;0 failed`, `N>=1`; `parity-pytest.log` summary passes and matches executed JUnit count; five red-leg files present only in the Ubuntu/3.11/rust=0 cell and absent in the other 15 (fix `:250–257`). `parity-failure-*` artifacts, if any, are supplemental.

---

## 5. JUnit aggregation algorithm (single definition, fix2 `:101–128`)

```python
import xml.etree.ElementTree as ET
def junit_counts(path):
    root = ET.parse(path).getroot()
    assert root.tag in ("testsuite", "testsuites"), root.tag
    cases = list(root.iter("testcase"))
    # counts come from leaf testcase elements, never summed wrapper totals
    tests = len(cases)
    skipped = sum(1 for c in cases if c.find("skipped") is not None)
    failures = sum(1 for c in cases if c.find("failure") is not None)
    errors = sum(1 for c in cases if c.find("error") is not None)
    return dict(tests=tests, skipped=skipped, failures=failures, errors=errors)
```

- Do **not** add `testsuites` wrapper aggregate attributes to nested totals (double-count) (`:117–118`).
- Cross-check each suite's numeric attributes against the outcomes of its own testcase children; mismatch is a **failure**, not a preferred number (`:119–121`).
- Per-cell acceptance: `failures==0`, `errors==0`, `tests>0`, executed `tests-skipped>0`, executed count equals the pytest passed count (call it `P_passed`, **not** `N` — fix2-verify RC3.10 `:81–85`).
- Across the 16 cells, each of the four modules (`test_native_python_byte_parity`, `test_codec_parity_matrix`, `test_codec_determinism`, `test_loader_pipeline_parity`) must have ≥1 executed testcase in every cell; record executed/skipped counts; expected skips (e.g. `test_c6_1mib` deselected by `-k`) must be explained (`:124–128`).

---

## 6. Request budget (fix2 `:81–99`)

`N = 34 + S + R` = total planned Stage B authenticated download requests:

| Component | Count |
|---|---:|
| `junit-*` archive downloads (16 required + supplemental `parity-failure-*` = S) | 16 + S |
| raw job-log downloads (`/actions/jobs/<id>/logs`, 16 jobs) | 16 |
| safe-download probes (1 archive + 1 raw log) | 2 |
| pre-publication recheck requests (runs query pages + run + attempt jobs pages + artifacts pages) | R |

- `R` counted from actual recheck pagination (minimum 4: one runs page, the run, one jobs page, one artifacts page; each extra page +1).
- **Checkpoint 1 — before Stage B starts (after probes):** `remaining >= 25 + N` **and** `remaining >= 20`.
- **Checkpoint 2 — immediately before publication:** `remaining >= 25 + R` (recheck requests only; do not re-count downloads already spent).
- Either bound failing → **stop** (fix2 `:94–99`; fix `:335` A11).
- **Open ambiguity (fix2-verify RC3.8/9, `:68–80`):** probes are included in N but checkpoint 1 is after probes — resolve whether N counts from before probes or only requests remaining, and whether retries/redirects/non-API signed object downloads consume API budget, before executing. Safe rule: treat budget conservatively (subtract probes if already spent).

---

## 7. Pre-publication recheck (fix §2.4 `:143–161`; A13 `:337`)

Immediately before atomic publication, after all downloads/validation:
1. Re-run the full runs query, recompute newest — selected `RUN_ID` must still be newest with same full SHA/event/path/name/branch/`completed`/`success`/`run_attempt == ATTEMPT`. Any newer run (even queued), rerun/attempt change, status change, or different newest SHA → stop.
2. Re-fetch `GET /actions/runs/<RUN_ID>` and the attempt-specific jobs endpoint — same `run_attempt`, conclusions, job ids/names; no new attempt.
3. Re-fetch the artifact listing — same ids/names/sizes/`expires_at`, none expired, all within the future window.
4. Reconfirm final evidence paths still absent; record recheck timestamp and response files/headers/hashes into the request manifest and hash audit (fix2 `:90` recheck requests count toward R).
5. Any difference → **stop**; never switch to a newer attempt under the same staging dir.

---

## 8. Publication, provenance, and fallback / stop rules

- **Provenance (fix `:302–316`; recipe §5):** `requests.jsonl` + `response-sha256.json` cover every request (method, URL, UTC, status, headers path, body path, byte count, SHA-256, run/attempt/artifact/job binding; credentials/signed tokens redacted). Recompute every hash from disk; `matrix-jobs.json` SHA must equal its manifest entry and parse to 16 jobs. Non-2xx retained and fail. JSON + `.txt` sidecar carry commands, URLs, tool versions, host, UTC, approved/run SHA, run id/attempt, retention (7 days), manifest/hash refs. Secret scan clean.
- **Atomic no-clobber publish (recipe §7 `:126–135`; A14 `:338`):** independent verifier reopens JSON/sidecar/raw responses/every file and **re-derives statuses from bytes**, not stored booleans. Then atomically rename staging → `phase5-results/ci/<run-id>/`, write JSON/`.txt` to temp files, validate, atomically replace final names. Never leave a final-looking JSON pointing at missing raw evidence.
- **Fallback rules / immediate stops** (recipe `:135`; fix §5 `:342–362`): no current green latest run; branch tip/run SHA changes before binding; no approved SHA; incomplete/ambiguous page; attempt > 1; absent credential or failed probe; budget shortfall; missing/expired artifact; unexpected matrix/job/step/artifact; hash mismatch; nonempty secret scan; output-path collision; failed verifier. **Do not downgrade a stop to "partial PASS"; no older-green fallback; no substitution of artifacts or concatenated logs for raw logs.**
- **On failure:** only the unique staging dir may be removed/restarted; never remove/overwrite a published run dir or evidence file. A later attempt uses a new run id and fresh selection/requests (recipe `:132`).
- **Retention truth:** record actual `retention-days: 7`; the evidence plan's **90-day** gap (`phase5-ci-evidence-plan.md:10–13,83–84`) stays **open**; a successful capture neither resolves it nor authorizes workflow changes (fix `:311–315`).

---

## 9. Residual ambiguities to resolve before operationalizing (from fix2-verify, 110 lines)

Fix2 is APPROVED-textually for RC coverage but the verification note says it is "not yet fully
unambiguous as an executable capture contract" (`:103–107`). Resolve, conservatively, at execution:
1. RC1.1 (`:18–23`): fix2 `-- "all pages"` + "final page" vs "one complete raw page" — require exactly one page with all 16 jobs and reject any `rel="next"`.
2. RC1.2 (`:24–27`): the `total_count != len(jobs) != 16` typo — use `total_count == len(jobs) == 16`.
3. RC1.3 (`:28–40`): state that parsing a *copy* of the raw page for validation is allowed while stored bytes stay untouched; define body vs header canonical values.
4. RC2.4–7 (`:42–64`): pin an exact checkout-field accept-list; bound "no-op" step narrowly; close the redirect host allowlist; make malformed Link / multiple `rel="next"` fail closed.
5. RC3.8–12 (`:66–97`): resolve probe double-count in N; define each request and when each threshold is evaluated; rename pytest passed count to `P_passed`; define "own children" vs descendants in JUnit; define four-module attribution/normalization and whether counts overlap.

---

## 10. Execution checklist (one line per gate, in order)

```
[ ] P1  fresh runs query: newest Parity run completed/success, push, phase5-parity, parity.yml
[ ] P2  full 40-hex EXPECTED_HEAD_SHA from approved record; run head_sha == it
[ ] P3  ATTEMPT == 1 (rerun => stop)
[ ] P4  approved read-only Actions: read credential available; never recorded
[ ] P5  final paths absent; fresh .staging-<run-id>/
[ ] A0-A3 Stage A metadata + selection; complete pagination; select newest
[ ] A4   matrix-jobs.json = exact raw attempt-specific 16-job response bytes (+ headers/meta)
[ ] A5-A6 artifact list mapped: exactly 16 junit-* + supplemental parity-failure-*
[ ] A7   workflow-at-SHA parsed and contract verified (§3)
[ ] B1   safe probe (1 archive + 1 raw log) passes; redirect trust / redaction enforced
[ ] B2   budget checkpoint 1: remaining >= 25+N and >= 20
[ ] B3   16 junit-* archives + 16 raw job logs downloaded; hashes/inventory recorded
[ ] B4   JUnit algorithm (§5) + per-cell log content (§3.2) all pass
[ ] R    pre-publication recheck (§7) passes; budget checkpoint 2: remaining >= 25+R
[ ] V    independent verifier re-derives from bytes; secret scan clean
[ ] PUB  atomic no-clobber publication; record 7-day retention + open 90-day gap
```

**End state:** C13 evidence (`c13-parity-ci-run.json`/`.txt`, `ci/<run-id>/` with jobs/artifacts/JUnit
matrix) exists **only if every gate above passes**. This draft performed no such capture.

---

*Prepared for P5-C13-CI-CAPTURE-RUNBOOK (s24). Read-only; no GitHub/API call, credential, dispatch, or mutation.*
