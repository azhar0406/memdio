# WORK — P5 C13 capture acceptance spec (session 24)

**Task:** specify exact acceptance checks for the required C13 evidence files `phase5-results/c13-parity-ci-run.json` and `phase5-results/ci/<run-id>/matrix-jobs.json` (fields, 16 cells, conclusions, run SHA).
**Inputs:** `plans/work-p5-c13-capture-recipe-s24.md` (present, 17,623 B), `.github/workflows/parity.yml`, `plans/phase5-ci-evidence-plan.md:36` (criterion 13), `plans/review-p5-c13-status-fix-s24.md` (CHANGES_REQUESTED).
**Mode:** READ-ONLY. No GitHub query was made, no credential used, no cargo, no document edited, no Git mutation.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` · **Host:** Debian GNU/Linux 12, x86_64.

## 0. Status

- Criterion 13 is the one CI-produced criterion (`phase5-ci-evidence-plan.md:36,48`). Required evidence: `c13-parity-ci-run.json` (run + complete job list) and `ci/<run-id>/matrix-jobs.json` (raw jobs API response).
- Both evidence locations are currently **absent** (confirmed by the earlier presence audit `plans/work-p5-c13-final-presence-audit-s24.md`).
- Latest observed parity run `49016910869` on remote `8a16bade…` was **FAILED** (16/16 jobs at Golden vector check). No green run exists to capture; this document only specifies the checks a future capture must pass.

## 1. What each file must be

| File | Origin | Not acceptable |
|---|---|---|
| `phase5-results/c13-parity-ci-run.json` | Derived evidence: run metadata plus the complete jobs list for the selected run (recipe §1; evidence plan says `gh run view <id> --json jobs,conclusion` saved) | A green checkmark, a summary count, hand-written booleans, or a payload from an older run |
| `phase5-results/ci/<run-id>/matrix-jobs.json` | Raw byte-for-byte body of `GET /repos/azhar0406/memdio/actions/runs/<RUN_ID>/jobs?per_page=100` | Parsed/re-serialized JSON, a truncated page, or a body whose SHA differs from the recorded response hash |

`matrix-jobs.json` must be the exact saved response bytes; its SHA-256 must equal the entry in the response-hash manifest (`response-sha256.json` or the `response_sha256` section of the request manifest). `c13-parity-ci-run.json` must be derived from those same bytes, not a separate fetch.

## 2. Acceptance checks — identity and binding (A1-A3)

| # | Check | Accept only if |
|---|---|---|
| A1 | Approved revision | A 40-hex `EXPECTED_HEAD_SHA` exists in an approved record (not a short SHA, not the local worktree). |
| A2 | Run binding | Run `head_sha` == `EXPECTED_HEAD_SHA`; `head_branch == "phase5-parity"`; `path == ".github/workflows/parity.yml"`; `event == "push"`; run ID and `run_attempt` are recorded and identical in both files, the sidecar and raw responses. |
| A3 | Latest-run selection | The page is complete (`total_count == len(workflow_runs)`); the selected run is the newest matching run by `(created_at, id)` descending; it is `status=completed`, `conclusion=success`. No fallback to an older green run; a queued/in-progress/failed newest run is a stop. |

## 3. Acceptance checks — 16 cells (A4-A6)

Expected matrix: OS `{ubuntu-latest, macos-latest}` × Python `{3.11, 3.12, 3.13, 3.14}` × Rust `{0, 1}` = **16** cells, job id `parity`, display name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`.

Local observation (2026-12-17, parity.yml in the worktree): lines 35-37 declare exactly these axes; line 29 is the display name; step names at lines 42, 47, 52, 61, 78, 85, 91, 98, 105, 120, 199, 209; the red leg is conditional at line 121; uploads are `parity-failure-…` (`if: failure()`, retention 7) and `junit-…` (`if: always()`, retention 7). This is the local copy only: the capture must verify the workflow fetched at the selected run's SHA, not this tree.

| # | Check | Accept only if |
|---|---|---|
| A4 | Completeness | `total_count == len(jobs) == 16`; no pagination; 16 unique job ids; the set of names equals exactly the 16 canonical names (no missing, no extra, no duplicate). |
| A5 | Job identity consistency | Every job has the same `run_id`, `run_attempt` and `head_sha` as the selected run; every job `status=completed`, `conclusion=success`. |
| A6 | Artifact mapping | Exactly one `junit-<os>-py<version>-rust<mode>` artifact per cell, with no duplicate or missing cell mapping; `workflow_run` and `expires_at` metadata consistent with the selected run. Failure-only `parity-failure-*` artifacts, if any, are inventoried separately. |

## 4. Acceptance checks — conclusions and steps (A7-A8)

| # | Check | Accept only if |
|---|---|---|
| A7 | Overall conclusions | All 16 jobs `success`. Any `failure`, `cancelled`, `skipped` or `neutral` job conclusion fails. |
| A8 | Step contract | Each of these steps succeeded in every cell where it applies: `Set up Python`, `Set up Rust`, `Install dependencies`, `Verify Python interpreter matches matrix`, `Build wheel`, `Install wheel`, `Golden vector check`, `Rust byte parity (cargo test --locked --test byte_parity)`, `Parity pytest`, `Upload test results and logs` (`if: always()`). The native-required red leg (`Native-required gate (red leg)`) succeeded **only** in `ubuntu-latest py3.11 rust=0` and was skipped in the other 15. `Upload artifacts on failure` (`if: failure()`) was skipped on successful cells. |

## 5. Acceptance checks — content and integrity (A9-A12)

| # | Check | Accept only if |
|---|---|---|
| A9 | JUnit/raw logs | Each of the 16 `junit.xml` parses (`testsuite`/`testsuites` root), `tests > 0`, `failures == 0`, `errors == 0`; each cell has at least one readable non-empty `pytest-logs/` file; exactly 16 actual non-empty raw `<job>.log` files matching job ids (derived transcripts do not count). |
| A10 | Hash recomputation | `matrix-jobs.json` SHA-256 equals its manifest entry and re-verifies from disk; every response entry's byte count and SHA recompute; every archive, raw log, workflow-at-SHA and extracted file digest matches the inventory. Non-2xx responses are retained and fail the check. |
| A11 | Budget and expiry | Before downloads API `remaining >= 25 + N` and `>= 20`; all downloads finish before the earliest artifact `expires_at`; no partial set is published. |
| A12 | Metadata, secrets, verifier | JSON and `.txt` sidecar carry commands, exact URLs and output paths, tool versions, host, UTC, approved/run SHA, run id/attempt, retention (actual 7 days) and manifest/hash references; secret scan clean; an independent verifier reopens the files and rederives values; atomic no-clobber publication. |

## 6. Fail-closed rules

- A missing field, unverified response, mismatch, incomplete page, unavailable log or uncertain binding is a **failure**, not a warning (recipe §6).
- If the jobs payload lacks a required field, record it as a failure; do not infer it.
- Do not publish `c13-parity-ci-run.json`/`.txt` unless every applicable check passes. Do not call a Stage A metadata capture complete C13 evidence.
- Do not overwrite an existing run directory or evidence file; a re-attempt uses a new run id.

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-capture-acceptance-s24.md` | This spec (new) |
| `plans/work-p5-c13-capture-recipe-s24.md`, `.github/workflows/parity.yml`, `plans/phase5-ci-evidence-plan.md`, `plans/review-p5-c13-status-fix-s24.md` | Read only |

Read-only. No GitHub query, no credential, no edit, no Git mutation.
