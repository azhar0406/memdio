# P5-C13-APPROVAL-STATUS-S26 — Criterion 13 approval status and latest review verdicts

**Task:** Record criterion 13 approval status and latest review verdicts with citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, workflow, evidence,
review, plan, index, decision or fixture file was edited; no Git mutation; no test, build,
benchmark or network call. Reads used `cat`, `nl`, `sed`, `grep`, `head`, `ls`, `stat`,
`wc`, `sha256sum`, `git status`.
**Capture:** 2026-12-17T14:16–14:19Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked
working-tree change is the pre-existing ` M status.md`. Untracked `plans/*-s26*.md` files are
concurrent session output. All CI facts below are quoted from the latest preserved captures cited
per row; no new API call was made by this report.

---

## 0. Bottom line

**Criterion 13 is NOT APPROVED and BLOCKED (CI-only).** There is no C13 evidence on disk to
approve (`phase5-results/c13-parity-ci-run.json`, `phase5-results/ci/<run-id>/matrix-jobs.json`
and the whole `phase5-results/ci/` directory are absent), no green Parity run has ever existed,
and no review approves criterion 13. Only **narrow contract/workflow reviews** are APPROVED; the
**newest C13 review** (`review-work-p5-c13-artifact-names-fix-s25.md`, 14:10:25Z) is
**CHANGES_REQUESTED**, and all s26 C13 reports are unreviewed.

| Question | Answer | Citation |
|---|---|---|
| Criterion 13 text | "**CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**" | `plans/phase5-exit-criteria.md:17` |
| Approval status | **NOT APPROVED** — "Only capture-contract/workflow reviews are approved; the criterion needs a green run." No evidence approval is possible (nothing captured) | `plans/work-p5-exit-table-s26.md:79,102`; `plans/work-p5-report-draft-s26.md:59,76`; `plans/work-p5-evidence-map-s26.md:54` |
| Evidence on disk | **0 of 4 records**; required files absent; no `phase5-results/ci/` directory | `plans/work-p5-c13-gate-list-s26.md:49-50`; `plans/work-p5-c13-latest-state-s26.md:117-137`; `plans/work-p5-evidence-map-s26.md:54` |
| Green Parity run | **None ever** — 31 runs, 0 success; newest `50034004995` @ `e1b9066` still `queued` (16 jobs: 8 Ubuntu success / 8 macOS queued) at 14:13Z | `plans/work-p5-c13-gate-list-s26.md:21-26,61-66`; `plans/work-p5-c13-latest-state-s26.md:74-97` |
| Latest review verdict | **CHANGES_REQUESTED** — `review-work-p5-c13-artifact-names-fix-s25.md` (14:10:25Z), two required changes | `plans/review-work-p5-c13-artifact-names-fix-s25.md:3,18-33` |
| Latest APPROVED C13 review | `review-work-p5-c13-workflow-audit-fix-s25.md` (13:37:39Z) — narrow structural verification of the 16-cell matrix/artifact names/retention/triggers | `plans/review-work-p5-c13-workflow-audit-fix-s25.md:3,10-35` |
| Can local work close it? | **No** — needs a completed green 16/16 run at an approved 40-hex SHA plus capture, credential and budget authorizations | `plans/work-p5-c13-latest-state-s26.md:34-46,204-219`; `plans/work-p5-exit-table-s26.md:129-131` |
| Hard exit blocker? | **Yes** — C13 and C16 are the open hard blockers at `e1b9066` (with C12 lacking sign-off) | `plans/work-p5-exit-table-s26.md:55-59,116-131`; `plans/work-p5-report-draft-s26.md:19-34,86-97` |

---

## 1. Requirement, expected evidence and current on-disk state

- **Criterion 13** is the only CI-produced criterion in Phase 5
  (`plans/phase5-exit-criteria.md:17`; `phase5-results/INDEX.md:23`).
- **Live matrix is structurally correct:** `.github/workflows/parity.yml` = `ubuntu-latest` /
  `macos-latest` × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1` = **16 cells**, `fail-fast: false`,
  per-cell `junit-<os>-py<ver>-rust<n>` artifact, `retention-days: 7`, `workflow_dispatch` present
  (`plans/work-p5-c13-workflow-audit-fix-s25.md:29-31`; `plans/work-p5-c13-latest-state-s26.md:50-65`;
  `plans/work-p5-exit-table-s26.md:120-123`). Workflow bytes unchanged since `dfdef82`
  (`plans/work-p5-c13-latest-state-s26.md:58-60`).
- **Expected evidence names** (validated from the plan chain):
  `phase5-results/c13-parity-ci-run.json` and `c13-parity-ci-run.txt`; one
  `phase5-results/ci/<run-id>/` directory with `matrix-jobs.json`, `matrix-jobs.page-meta.json`,
  `response-sha256.json`, `requests.jsonl`, 16 `<job>.log`, `artifact-inventory.json`, and
  `pytest-logs/` + `job-logs/`; plus 16 required `junit-…` and 16 supplemental `parity-failure-…`
  artifacts (`plans/work-p5-c13-expected-names-s26.md:24-49,112-118`).
- **Presence:** all absent — `c13-parity-ci-run.json`, `c13-parity-ci-run.txt`, `phase5-results/ci/`
  and the 16 JUnit archives are absent in worktree, index, all refs and both snapshots
  (`plans/work-p5-c13-latest-state-s26.md:39,117-137`; `plans/work-p5-c13-gate-list-s26.md:49-50`;
  live `ls phase5-results/ci` → `No such file or directory`).
- **INDEX:** row 13 = **CI-ONLY**, requires `gh run view <id> --json jobs` and GitHub REST access;
  listed among "Entirely missing" and CI-ONLY (`phase5-results/INDEX.md:23,50,54,81`). The index
  says "no secrets/tokens needed" (`:23`), whereas the latest gate audit records A8/A11 as UNMET
  because anonymous budget is structurally insufficient and an approved read-only credential is
  needed (`plans/work-p5-c13-gate-list-s26.md:28-29,61-66`; `plans/work-p5-c13-latest-state-s26.md:155-158`).
- **Evidence map overstatement noted:** `plans/work-p5-evidence-map-s26.md:112-114` says "Contract
  documents are approved", but the latest consolidation records that as an overstatement against
  the review record — only narrow pieces are approved and the capture chain is not terminally
  approved (`plans/work-p5-c13-latest-state-s26.md:163-172,263-264`). The criterion-BLOCKED part of
  that row holds (`plans/work-p5-evidence-map-s26.md:54,112-114`).

---

## 2. Latest live CI and gate state (time-bound to the cited captures)

| Fact | Latest observed state | Capture / citation |
|---|---|---|
| Newest Parity run | #31 `50034004995` at `e1b9066`, attempt 1, `push`, created 10:41:32Z — **`queued` / conclusion null** | 14:13Z GET `plans/work-p5-c13-gate-list-s26.md:21-26`; 13:56Z `plans/work-p5-c13-ci-runs-s26.md:22-40`; 14:04Z `plans/work-p5-c13-latest-state-s26.md:74-97` |
| Its 16 jobs | **8 `ubuntu-latest` completed/success; 8 `macos-latest` queued** (attempt 1; 16 total) | `plans/work-p5-c13-gate-list-s26.md:25`; `plans/work-p5-c13-ci-status-s26.md:79-101` |
| Parity history | **31 runs total, 0 with `conclusion=success`**: 29 × null + 2 × failure (only completed branch run `49016910869` on 2026-12-12, failure, all 16 jobs) | `plans/work-p5-c13-gate-list-s26.md:24`; `plans/work-p5-c13-latest-state-s26.md:38,98-116`; `plans/work-p5-exit-table-s26.md:124-128` |
| Repo-wide success query | `total_count: 0` | `plans/work-p5-c13-latest-state-s26.md:175`; `plans/work-p5-c13-status-verify-s26.md:27` |
| Other HEAD workflows | CI run `50034005090` completed/failure; Rust run `50034005302` queued (8 success / 4 macOS wheels queued) | `plans/work-p5-c13-ci-runs-s26.md:33-40`; `plans/work-p5-c13-status-verify-s26.md:19-21` |
| Gate statuses at 14:13Z | **A1 UNMET, A2 UNMET, A3 UNMET, A4 PENDING, A7 UNMET, A8 UNMET, A11 UNMET** (7 defined gates in the s26 blockers set) | `plans/work-p5-c13-gate-list-s26.md:19-29,63-65`; `plans/work-p5-c13-latest-state-s26.md:146-161` |
| New A7 correction (14:13Z) | Run is still queued yet **8 unexpired `junit-ubuntu-*` artifacts exist** (created 10:42:53–10:43:36Z, expire 2026-12-24). A7 status stays UNMET (needs exactly one unexpired `junit-*` per 16 cells; no macOS artifacts); the earlier "queued run lists no artifacts" rationale is stale | `plans/work-p5-c13-gate-list-s26.md:31-45,63-66` |
| A11 budget | Structurally unmet: anonymous 60/h shared budget cannot meet `remaining ≥ 25 + N` (N ≥ 34); bucket was 40 remaining at 14:13Z (not exhausted) | `plans/work-p5-c13-gate-list-s26.md:29,57-59,64-66`; `plans/work-p5-c13-latest-state-s26.md:158` |
| Other gates | A5/A6/A9/A10 **not stated** in the audit; A12–A14 **not addressed** — omission, not compliance | `plans/work-p5-c13-latest-state-s26.md:140-161` |

**Capture-chain approval caveat:** the acceptance spec and fix1/fix2 are CHANGES_REQUESTED
(fix2 has two material defects: chained cardinality predicate and cross-origin credential
forwarding); fix3 addresses both but is **unreviewed**; the only APPROVED related review is a
*verify-prep* textual spot-check that explicitly calls for further review of hard stops
(`plans/work-p5-c13-latest-state-s26.md:163-172`;
`plans/review-work-p5-c13-capture-acceptance-fix2-s24.md:3-11`;
`plans/review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md:3-9`).
Treat the capture chain as usable draft material, not an approved execution procedure.

---

## 3. Latest review verdicts (C13-scoped reviews on disk: 17 files)

Live count: **17** C13-scoped review files; **5 APPROVED (all narrow)** and **12
CHANGES_REQUESTED**. Latest by mtime first:

| Review file | Time (UTC) | Subject | Verdict | Scope / key finding |
|---|---|---|---|---|
| `plans/review-work-p5-c13-artifact-names-fix-s25.md` | 14:10:25 | `work-p5-c13-artifact-names-fix-s25.md` | **CHANGES_REQUESTED** | All six prior changes applied, matrix/artifact/retention correct; 2 required: use exact `${{ matrix.* }}` double-brace expressions or label shorthand (`:14-17,32-33`), and correct matrix/environment causality + red-leg description (`:78`) (`:3-33`) |
| `plans/review-work-p5-c13-workflow-audit-fix-s25.md` | 13:37:39 | `work-p5-c13-workflow-audit-fix-s25.md` | **APPROVED** | 5 prior changes resolved: native positive control, negative control/guards, primary red leg/cell condition, locator precondition, conclusion scope; 16-cell matrix, artifact names, action versions, retention, triggers match; structural only, no CI run | `:3,10-35` |
| `plans/review-work-p5-c13-artifact-names-s25.md` | 13:02:16 | `work-p5-c13-artifact-names-s25.md` | **CHANGES_REQUESTED** | Cell arithmetic "8" must be 16 and related name/list corrections (`plans/work-p5-c13-latest-state-s26.md:238-239`; `plans/work-p5-c13-artifact-names-fix-s25.md:11-16`) |
| `plans/review-work-p5-c13-workflow-audit-s25.md` | 12:56:52 | `work-p5-c13-workflow-audit-s25.md` | **CHANGES_REQUESTED** | 5 required changes incl. red-leg controls/conditions and scope (resolved in the 13:37 fix review) |
| `plans/review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md` | 11:40:55 | `work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md` | **APPROVED** | Limited textual spot-check of prep only; explicitly calls for further review of hard stops; not approval of acceptance/fix3 (`:3-9`) |
| `plans/review-work-p5-c13-ci-capture-runbook-verify-s24.md` | 10:39:59 | `work-p5-c13-ci-capture-runbook-verify-s24.md` | **CHANGES_REQUESTED** | Material runbook discrepancies in matrix/retention/attempt-specific rule/N formula (`review:1-3` summary in `plans/work-p5-c13-latest-state-s26.md:239-240`) |
| `plans/review-work-p5-c13-capture-acceptance-fix2-s24.md` | 10:30:13 | `work-p5-c13-capture-acceptance-fix2-s24.md` | **CHANGES_REQUESTED** | Two material fail-closed/security defects: chained `total_count != len(jobs) != 16` cardinality predicate; cross-origin credential forwarding (`:3-11`) |
| `plans/review-work-p5-c13-jobid-raw-facts-s24.md` | 10:21:35 | `work-p5-c13-jobid-raw-facts-s24.md` | **APPROVED** | Job/artifact-ID extraction from plan docs; no network (`plans/work-p5-c13-latest-state-s26.md:231`) |
| `plans/review-p5-c13-latest-run-track-s24.md` | 09:43:18 | `work-p5-c13-latest-run-track-s24.md` | **CHANGES_REQUESTED** | Core identifiers consistent, but command/output table issues (`review:1-3`) |
| `plans/review-c13-capture-acceptance-fix-s24.md` | 09:42:35 | `work-p5-c13-capture-acceptance-fix-s24.md` | **CHANGES_REQUESTED** | Specification leaves fail-closed gaps (`review:3`) |
| `plans/review-p5-c13-capture-acceptance-s24.md` | 09:21:44 | `work-p5-c13-capture-acceptance-s24.md` | **CHANGES_REQUESTED** | Not yet an exact, feasible fail-closed acceptance contract (`review:3`) |
| `plans/review-p5-c13-post-push-summary-s24.md` | 09:09:11 | `work-p5-c13-post-push-summary-s24.md` | **CHANGES_REQUESTED** | Calls an old observation current; C13 remains unproven (`review:3`) |
| `plans/review-p5-c13-evidence-presence-audit-s24.md` | 08:45:14 | `work-p5-c13-evidence-presence-audit-s24.md` | **APPROVED** | Central claim — both required c13 evidence files absent — approved; minor observations noted (`:3`; `plans/work-p5-c13-latest-state-s26.md:232`) |
| `plans/review-p5-c13-status-fix-s24.md` | 07:52:39 | `work-p5-c13-status-fix-s24.md` | **CHANGES_REQUESTED** | Blocked disposition/facts correct, but capture recipe not fail-closed (`review:3`) |
| `plans/review-p5-c13-status-s24.md` | 07:45:16 | `work-p5-c13-status-s24.md` | **CHANGES_REQUESTED** | Run/job facts accurate, but assigned criterion-13 disposition/status not supported (`review:3`) |
| `plans/review-p5-c13-script-draft-fix-s23.md` | 04:08:17 | `work-p5-c13-script-draft-fix-s23.md` | **APPROVED** | An s23 draft script; narrow (`plans/work-p5-c13-latest-state-s26.md:233`) |
| `plans/review-p5-c13-script-draft-s23.md` | 03:48:57 | `work-p5-c13-script-draft-s23.md` | **CHANGES_REQUESTED** | Draft script issues (`review:1-3`) |

**Review-count note:** the 14:09Z consolidation counted 50 work docs / 16 reviews (5 APPROVED, 11
CHANGES_REQUESTED) before the 14:10Z artifact-names-fix review and the 14:14Z gate-list report
(`plans/work-p5-c13-latest-state-s26.md:225-245`). Live at 14:16Z: **52 `work-p5-c13-*` docs and
17 C13 reviews (5 APPROVED, 12 CHANGES_REQUESTED)**. No review names the 14:14Z
`work-p5-c13-gate-list-s26.md`, nor any s26 C13 report
(`plans/work-p5-c13-latest-state-s26.md:240-245,266-270`).

**No criterion-13 approval exists.** The five APPROVED verdicts cover: a workflow-audit fix
(structural), job/artifact-ID extraction, a presence audit, an s23 draft script, and a verify-prep
spot-check. None approves C13 as satisfied; `plans/work-p5-exit-table-s26.md:102` records
`13 | NOT APPROVED | Only capture-contract/workflow reviews are approved; the criterion needs a
green run.`

---

## 4. Status of C13 reports — trust boundary

- **Unreviewed, self-declared read-only evidence-gathering (s26):** `work-p5-c13-ci-evidence`,
  `ci-status`, `ci-runs`, `run-check`, `run-verify`, `status-verify`, `blockers`, `blocker-facts`,
  `gates`, `evidence-absent`, `expected-names`, `unblock-options`, `evidence-acquisition`,
  `latest-state`, `gate-list` — internally consistent and partly re-verified, **not reviewer
  approved** (`plans/work-p5-c13-latest-state-s26.md:240-245,266-270`; live file list).
  `run-verify` and `status-verify` are verifier-role re-checks with "no defects", not reviewer
  approvals (`plans/work-p5-c13-latest-state-s26.md:243-245`).
- **Latest consolidation:** `plans/work-p5-c13-latest-state-s26.md` (14:09Z) — NOT MET/BLOCKED;
  its own §7 warns that some earlier claims are stale; e.g. its A7 row still repeats "a queued run
  lists no artifacts" (`:154`), now superseded by the 14:13Z gate-list finding of 8 unexpired
  Ubuntu JUnit artifacts (`plans/work-p5-c13-gate-list-s26.md:31-45`).
- **Other related verdicts:** `review-work-p5-c123-recheck-s26.md` APPROVED (13:32) covers the
  C1/C2/C3 recheck, not C13; it notes a C1–C3 hand-off summary mentions C13 CI status and should
  not be used as a C13 source (`plans/work-p5-c13-latest-state-s26.md:256-258`).
- **Recheck reports** that merely mention C13 are not C13 reviews and do not change the count
  above.

---

## 5. What C13 needs to become approvable (non-user and user gates)

**Closing conditions (all required):**
1. The newest `Parity` run at the approved SHA (`e1b9066412d4…` today) is completed /
   `conclusion=success` / `event=push` / `head_branch=phase5-parity` — no older-run fallback.
2. All **16** matrix jobs `success`, none silently dropped.
3. The four record groups (R1–R4) exist with the recipe's contents/hashes on fresh paths,
   satisfying A9/A10/A12/A13 and an independent A14 verifier.
4. A review approves the capture.

(`plans/work-p5-c13-latest-state-s26.md:204-219`; `plans/work-p5-exit-table-s26.md:129-131`;
`plans/work-p5-report-draft-s26.md:96-97`.)

**User-only dependencies remain (no user decision recorded for C13):** exact 40-hex
`EXPECTED_HEAD_SHA` approval (A1), read-only `Actions: read` credential approval (A8), per-act
push/dispatch/rerun/cancel/runner or recorded C13 exception, and the Stage-B budget resolution
(`plans/work-p5-c13-evidence-acquisition-s26.md:17-31`; `plans/work-p5-c13-unblock-options-s26.md:45-55`;
`plans/work-p5-gate-decision-needs-s26.md` §1). None is approved; `decisions.md:62` states
push/tag/release are NOT AUTHORIZED.

---

## 6. Read-only statement

Only `plans/work-p5-c13-approval-status-s26.md` was written. No source, test, workflow, evidence,
review, plan, index, decision or fixture file was modified; no Git-mutating command, test, build,
benchmark, credential use or network call was performed. The only tracked working-tree change
observed remains the pre-existing ` M status.md`. All states are point-in-time observations at
2026-12-17T14:16–14:19Z UTC. This report records status; it approves nothing.
