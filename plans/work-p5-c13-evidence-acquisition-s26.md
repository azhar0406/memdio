# P5 C13 — read-only acquisition checklist for the four missing evidence records (s26)

**Purpose:** an ordered, fail-closed checklist for a future authorized C13 acquisition. The four
records mean the grouped items in the s26 absence audit: primary JSON, TXT sidecar, run capture
directory, and the set of 16 JUnit archives (`plans/work-p5-c13-evidence-absent-s26.md:31–35,136–145`).
**This task only documents steps.** No GitHub/API request, credential use, download, test, dispatch,
file publication, source/evidence change, Git mutation, or benchmark was performed.

## Status and ownership boundary

The four groups were **0/4 present** at the cited absence audit; its snapshot is time-bound
(`plans/work-p5-c13-evidence-absent-s26.md:6–12,96–112`). The s26 blockers report observed
`EXPECTED_HEAD_SHA` approval, a completed green latest run, authorized credential/probe, and
request budget as unmet or pending at its ~13:12–13:16Z capture (`plans/work-p5-c13-blockers-s26.md:36–48,73–79`).
Those observations are not current state; recheck at execution time.

**User-only gates (do not self-authorize):**

- **U1 — Approve the exact C13 `EXPECTED_HEAD_SHA`.** It must be a full 40-hex SHA in an approved
  record, not inferred from the current checkout or a short SHA (A1: `plans/work-p5-c13-capture-acceptance-fix-s24.md:325`).
- **U2 — Approve a read-only GitHub Actions `Actions: read` credential and its scope/owner.** Supply
  it only through an approved protected mechanism; never request, print, store, or place its value in
  this report or evidence (A8: `...capture-acceptance-fix-s24.md:332,353–355`; runbook
  `plans/work-p5-c13-ci-capture-runbook-s24.md:51–60`).
- **U3 — If the newest eligible run is not green, an authorized CI owner/user must arrange any
  required workflow run.** This checklist does not authorize dispatch, push, rerun, or fallback to an
  older run. The newest relevant run must itself meet A2 (`...capture-acceptance-fix-s24.md:326,350–352`).
- **U4 — Resolve or obtain a separately reviewed execution procedure for the runbook's open request
  budget ambiguity before Stage B.** The runbook says probe requests are included in `N` although
  checkpoint 1 occurs after probes, and calls for conservative accounting (`plans/work-p5-c13-ci-capture-runbook-s24.md:134–149`).
  Do not choose a favorable interpretation or bypass the budget gate.

Only proceed to the next step if its gate passes. Any mismatch, missing approval/field, expired
artifact, unsafe response, exhausted budget, or failed validation means **stop and publish none of
the four records** (`...capture-acceptance-fix-s24.md:342–362`). Stage A metadata alone is not complete
C13 evidence (`plans/work-p5-c13-capture-recipe-s24.md:18,81`).

## Ordered checklist

### 0. Refresh status and verify a clean acquisition target

- [ ] Recheck the current newest Parity run, approved SHA, credential authorization, rate budget,
  artifact retention/expiry, and required final paths. The blockers' historical queued-run status
  is not a substitute for this fresh check.
- [ ] Confirm all final targets are absent: `phase5-results/c13-parity-ci-run.json`,
  `phase5-results/c13-parity-ci-run.txt`, and `phase5-results/ci/<RUN_ID>/`. Never overwrite, merge,
  or reuse an existing target. Use a unique staging directory only after selection
  (`plans/work-p5-c13-capture-recipe-s24.md:22–26,58–60,128–132`).
- [ ] Record capture UTC start, repository, tool versions (`gh`/`curl`/Python/OS), commands, approved
  SHA, and pre-request budget. On the audit host `gh` was absent, so use only an already validated
  safe `curl` equivalent if authorized (`plans/work-p5-c13-blockers-s26.md:9–11,70–71`; recipe
  `:56–65`).

### 1. Pass the user-only revision and run-selection gates (A1–A3)

- [ ] **U1:** obtain the approved 40-hex SHA and retain its approval citation. If absent, stop.
- [ ] Fetch the complete unfiltered run list for `parity.yml` on `phase5-parity`; retain exact
  response bytes and redacted headers, and follow/validate pagination. Do not pre-filter by event,
  SHA, conclusion, or status (`plans/work-p5-c13-ci-capture-runbook-s24.md:73–78`).
- [ ] Select exactly the newest run by `(created_at, id)` descending. Require workflow path/name,
  branch `phase5-parity`, event `push`, status `completed`, conclusion `success`, and full
  `head_sha == EXPECTED_HEAD_SHA`. Never fall back to an older successful run. Record `RUN_ID`,
  attempt and full SHA (`plans/work-p5-c13-capture-recipe-s24.md:24–26`; acceptance
  `...capture-acceptance-fix-s24.md:325–327`).
- [ ] Require `ATTEMPT == 1`; attempt greater than 1 is a hard stop unless a separately approved,
  independently verifiable attempt-provenance method exists (`plans/work-p5-c13-ci-capture-runbook-s24.md:51–53`; acceptance `:331,347–349`).

### 2. Stage A: save the selected run's raw jobs, workflow and artifact listing

- [ ] Create only a unique staging location after confirming final paths are absent. For each
  request save exact URL, UTC, status, redacted headers and exact body bytes; record byte count and
  SHA-256 in `requests.jsonl` / `response-sha256.json`. Never hash parsed-and-reserialized JSON
  instead of original bytes (`plans/work-p5-c13-capture-recipe-s24.md:54–60,90–103`).
- [ ] Fetch attempt-specific jobs from
  `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100`. This exact page is the sole
  authoritative `matrix-jobs.json`; a run-level jobs response, if collected, is supplemental only
  (`plans/work-p5-c13-capture-acceptance-fix3-s24.md:54–74`).
- [ ] Accept `matrix-jobs.json` only if HTTP 200; exact raw bytes parse as one complete JSON object;
  page 1, `per_page=100`; `total_count == 16`, `len(jobs) == 16`; 16 unique integer IDs; no next page
  or malformed/untrusted pagination; matching run ID, attempt, SHA and exactly the 16 canonical
  names; all jobs completed/success. Preserve matching redacted headers and page metadata with the
  raw-body hash. Never assemble pages, select a subset or reserialize (`...acceptance-fix3-s24.md:76–101,103–129`; runbook `:78–80`).
- [ ] Fetch `.github/workflows/parity.yml` at the selected full SHA, not the local copy. Verify the
  exact 2 OS × 4 Python × 2 Rust matrix, required step outcomes, artifact names/paths and
  `retention-days: 7`; any mismatch stops (`plans/work-p5-c13-capture-recipe-s24.md:28–50,80`).
- [ ] Fetch the selected run's complete artifact listing. Require exactly one unexpired
  `junit-<os>-py<version>-rust<mode>` per cell, correct run ID/SHA/branch linkage, future
  `expires_at`, no duplicate/missing/extra required name. Record failure-only `parity-failure-*`
  separately if any; it is supplemental (`plans/work-p5-c13-artifact-checklist-s24.md:21–30,32–55`).
- [ ] Confirm all outputs and provenance remain bound to the same selected run tuple. Stage A is
  not publishable by itself (`plans/work-p5-c13-capture-recipe-s24.md:66–81`).

### 3. Gate Stage B on user approval, safe probes, and request budget

- [ ] **U2:** verify the separately approved read-only Actions credential's authorization record.
  No credential means stop; never place it in command arguments, shell history, logs, manifests,
  headers saved to disk, or evidence.
- [ ] Make one disposable safe probe for a representative archive and one for a raw job-log
  endpoint. Require 2xx, correct identity, unexpired/nonempty content and a valid nonempty ZIP/log.
  Follow only trusted HTTPS redirects; strip Authorization on every cross-origin redirect; redact
  signed URLs. Any auth, redirect, expiry, content or validation uncertainty means stop before bulk
  downloads (`plans/work-p5-c13-ci-capture-runbook-s24.md:101–105`).
- [ ] Resolve **U4** and calculate conservative budget: `N = 34 + S + R` (16 archives, 16 raw job
  logs, 2 probes, supplemental failure archives `S`, and recheck requests `R`). Before bulk Stage B,
  require `remaining >= 25 + N` **and** `remaining >= 20`; before publication require
  `remaining >= 25 + R`. Stop on either shortfall. Budget definitions and the probe-count ambiguity
  are in `...ci-capture-runbook-s24.md:134–149` and acceptance `...capture-acceptance-fix-s24.md:335`.

### 4. Download and validate record R4, then populate R3

- [ ] Download each of the exact 16 artifacts from its selected-run `archive_download_url` into a
  unique staging file; record size and SHA-256 **before extraction**. Complete before earliest
  expiry. Extract into a fresh empty per-artifact directory without overwrite; reject traversal,
  absolute paths, symlinks, encrypted/duplicate entries, special files, and preexisting targets
  (`plans/work-p5-c13-artifact-checklist-s24.md:32–55,57–81`; runbook `:103–107`).
- [ ] Validate each cell's `junit.xml`: parseable `testsuite`/`testsuites`, tests > 0, zero
  failures/errors, executed tests > 0, suite attributes consistent with testcase children, four
  required modules covered, and no `test_c6_1mib`. Validate per-cell golden-check, Rust byte parity,
  and pytest logs; the five red-leg files must be present only for `ubuntu-latest`, Python 3.11,
  Rust 0. Use the single child-testcase-count algorithm, not wrapper totals
  (`plans/work-p5-c13-artifact-checklist-s24.md:57–73`; runbook `:106–130`).
- [ ] Fetch exactly 16 real raw job logs from `/actions/jobs/<JOB_ID>/logs`, one per selected job;
  require nonempty correct responses and hash each. Extracted pytest transcripts do not substitute
  for raw job logs (`plans/work-p5-c13-capture-recipe-s24.md:85–88`).
- [ ] Inventory every archive and extracted file path/size/SHA in
  `artifact-inventory.json`; bind artifact IDs/names and job IDs/names to selected run. Recompute
  all digests from saved bytes (`...capture-recipe-s24.md:90–103`).

### 5. Prepare the other three grouped records from verified staging bytes

- [ ] **R1 — primary JSON:** prepare `phase5-results/c13-parity-ci-run.json` only from validated
  staged responses; include run ID, attempt, full SHA, conclusion, exact 16-job data and artifact
  bindings. Do not treat a green badge or derived summary as a replacement for the raw job list
  (`plans/phase5-ci-evidence-plan.md:36,85–87`; acceptance-fix3 `:68–74`).
- [ ] **R2 — TXT sidecar:** prepare `phase5-results/c13-parity-ci-run.txt` with exact commands/URLs,
  output paths, tool versions, host OS, UTC, approved/run SHA, run ID/attempt, request manifest and
  response/file hashes, retention and references. Never include secrets
  (`plans/work-p5-c13-capture-recipe-s24.md:15–16,90–103`; absence audit
  `plans/work-p5-c13-evidence-absent-s26.md:53–59`).
- [ ] **R3 — capture directory:** retain `phase5-results/ci/<RUN_ID>/` with exact raw
  `matrix-jobs.json`, matching headers/page metadata, selection, raw response bodies/headers,
  workflow-at-SHA, artifact inventory, all 16 job logs, request/hash manifests and extracted
  per-cell JUnit/log trees (`plans/work-p5-c13-evidence-absent-s26.md:61–74`).
- [ ] **R4 — JUnit archives:** ensure the 16 downloaded, hashed per-cell `junit-*` archives are
  accounted for in R3's archive/inventory records and extracted under matching artifact names
  (`...evidence-absent-s26.md:76–92`; exact 16 names at `:78–89`).

### 6. Pre-publication recheck, independent verification, and no-clobber publication

- [ ] Immediately before publication, re-query and prove the selected run remains newest with the
  same full SHA/event/status/conclusion/attempt; re-fetch and compare run, attempt jobs and artifact
  IDs/names/expiry; confirm all final paths remain absent and record recheck hashes. Any newer run,
  rerun, change, expiry or mismatch means stop (`plans/work-p5-c13-ci-capture-runbook-s24.md:153–160`; acceptance `...capture-acceptance-fix-s24.md:337`).
- [ ] Have an independent verifier reopen JSON, sidecar, raw responses, all archives, extracted
  files and logs; derive statuses/counts from bytes, independently recompute hashes, and run a
  secret scan. Do not trust stored pass booleans (`...capture-acceptance-fix-s24.md:336–338`).
- [ ] Only if every gate passes: recheck targets are still absent, atomically publish the complete
  staged directory and the two root evidence files without clobbering; no partial/final-looking
  outputs on failure. Record the workflow's actual 7-day retention and keep the 90-day policy gap
  explicitly open (`plans/work-p5-c13-capture-recipe-s24.md:126–139`; acceptance
  `...capture-acceptance-fix-s24.md:335–362`).
- [ ] Final accounting: confirm all four grouped records exist and are internally linked; then
  update any inventory only under its own authorization. A successful acquisition does not itself
  authorize workflow changes or resolve the retention-policy gap.

## Stop conditions (summary)

Stop with **no publication** if U1/U2 is absent; no current newest green run at the approved SHA;
attempt is not 1; job response is not exactly one accepted 16-job page; workflow or artifact
contract differs; a required artifact/log is missing, expired, malformed, unsafe or mismatched;
safe probe or budget fails; hashes do not recompute; secret scan or independent verification fails;
or any final path already exists. Do not report partial acquisition as C13 PASS. The runbook's
ordered gates and the requirement that all pass before the four evidence outputs exist are at
`plans/work-p5-c13-ci-capture-runbook-s24.md:186–208`.
