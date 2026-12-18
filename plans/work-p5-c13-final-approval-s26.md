# P5 C13 — status summary and approval bindings (s26)

**Task:** summarize criterion 13's status and any approval bindings, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, workflow,
evidence, plan, decision or review file was edited, created, moved or deleted; no Git mutation; no
workflow run, test, build or benchmark; **no network call** (the CI figures below are quoted from
repo-local captures, not re-queried).
**Capture:** 2026-12-17T14:44–14:50Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`,
branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree
differs from HEAD only by ` M status.md`.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `idx :N` =
`phase5-results/INDEX.md`; `ls26` = `plans/work-p5-c13-latest-state-s26.md`; `gl` =
`plans/work-p5-c13-gate-list-s26.md`; `blk` = `plans/work-p5-c13-blockers-s26.md`; `opt` =
`plans/work-p5-c13-unblock-options-s26.md`; `wf` = `.github/workflows/parity.yml`.

---

## 0. Bottom line

**Criterion 13 is NOT MET, NOT APPROVED and BLOCKED on CI — it cannot be closed by any local edit
and has no evidence to bind.** No green Parity run has ever existed (31 runs, 0 with
`conclusion=success`), all four required evidence records are absent from disk, and the only
APPROVED C13 reviews approve workflow/capture-contract *documents*, not the criterion. The newest
C13 verdict is CHANGES_REQUESTED (14:10:25Z) on an artifact-name fix, and every s26 C13 report is
unreviewed.

| Question | Answer | Citation |
|---|---|---|
| Criterion text | "CI parity matrix is green for every claimed target. Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**" | `exit :17` |
| Matrix definition in the workflow | **PRESENT and correct**: `os: [ubuntu-latest, macos-latest]`, `python-version: ["3.11","3.12","3.13","3.14"]`, rust axis 0/1 → 16 cells | live `wf :34–36,108` |
| Green Parity run | **None, ever**: 31 Parity runs, **0** `conclusion=success`; newest `50034004995` @ `e1b9066` still `queued` (8 Ubuntu success / 8 macOS queued) | `ls26 :38`; `gl :21–26` |
| C13 evidence on disk | **0 of 4 records**: `c13-parity-ci-run.json`, `c13-parity-ci-run.txt`, `phase5-results/ci/<run-id>/`, 16 `junit-*` archives — all absent | `ls26 :39,117`; live `ls` |
| Approval status | **NOT APPROVED** — only workflow/capture-contract reviews are APPROVED; no review certifies the criterion | `blk :36–48`; §3 |
| Review census | **17 C13 reviews: 5 APPROVED, 12 CHANGES_REQUESTED, 0 BLOCKED** | §4 |
| Latest verdict | **CHANGES_REQUESTED** `review-work-p5-c13-artifact-names-fix-s25.md:3` (14:10:25Z, 2,405 B), 2 required changes | §4 |
| Latest APPROVED | `review-work-p5-c13-workflow-audit-fix-s25.md:3` (13:37:39Z, 2,126 B) — structural only, no CI run | §3.5 |
| Gates | A1, A2, A3, A7, A8, A11 **UNMET**; A4 **PENDING** | `gl :21–30`; `blk :42–48` |
| Unblock path | Six user-authority options O1–O6; O3 (credential) is the sequencing prerequisite | `opt :42–57` |

---

## 1. What C13 requires

`exit :17` demands two things: (a) a workflow that really defines the Ubuntu+macOS × Python
3.11–3.14 × `MEMDIO_USE_RUST=0,1` matrix, and (b) `gh run list --workflow=parity.yml --limit 1`
identifying a **successful** run with **all matrix jobs successful**. Half (a) is a static,
in-repo property; half (b) requires a completed run on GitHub. `idx :23` lists the expected
evidence (`c13-parity-ci-run.json`, `phase5-results/ci/<run-id>/` logs) and marks row 13 CI-only;
`idx :50` lists C13 among the "entirely missing" evidence.

## 2. Live state at capture

**Static half — satisfied.** `wf :34–36` defines `os: [ubuntu-latest, macos-latest]` and
`python-version: ["3.11","3.12","3.13","3.14"]`; `wf :108` maps the rust axis into
`MEMDIO_USE_RUST`, so the 16-cell product exists as written. The red-leg native-required step is
selected by its own one-cell `if` (`wf :120–122`), separate from the main matrix.

**Runtime half — absent.** The most recent repo-local capture records 31 Parity runs, 0 successes,
2 completed failures, and the newest run `50034004995` at `e1b9066` still `queued` with 8 Ubuntu
jobs successful and 8 macOS jobs queued (`ls26 :38`; `gl :21–26`). The repository holds no C13
evidence at all: `ls phase5-results/ci` → *No such file or directory*; `ls phase5-results/c13-*` →
no matches; `find phase5-results -name 'junit-*'` → nothing. The four required records (`ls26 :39`,
`:117`) are therefore 0 of 4.

**Gate state** (`gl :21–30`): A1 UNMET (no approved 40-hex `EXPECTED_HEAD_SHA`), A2 UNMET (no
successful newest run), A3 UNMET (8/8 split), A4 PENDING (no completed run to select), A7 UNMET
(though 8 unexpired `junit-ubuntu-*` artifacts exist on the queued run — a recorded correction that
does not satisfy macOS artifacts), A8 UNMET (no approved `Actions: read` credential; `gh` absent,
anonymous curl only), A11 UNMET (anonymous rate budget `remaining ≥ 25 + N`, N ≥ 34, structurally
impossible). `blk :42–48` defines the same seven-gate universe (A1–A4, A7, A8, A11; there are no
A5/A6/A9/A10 entries).

## 3. Approval bindings — none bind the criterion

There is nothing evidence-grade to bind: no `c13-parity-ci-run.json`, no `phase5-results/ci/`
tree, no JUnit archives. Every APPROVED C13 review predates or sidesteps that absence and approves
a document:

| # | mtime (UTC) | Review | Size | What it actually binds |
|---|---|---|---|---|
| 1 | 04:08:17 | `plans/review-p5-c13-script-draft-fix-s23.md:3` | 2,486 B | the s23 capture **script draft fix** — script mechanics, not a run |
| 2 | 08:45:14 | `plans/review-p5-c13-evidence-presence-audit-s24.md:3` | 3,224 B | the **presence audit** that records the evidence as absent |
| 3 | 10:21:35 | `plans/review-work-p5-c13-jobid-raw-facts-s24.md:3` | 2,475 B | **job-id/raw facts** extracted from `gh` output captured earlier |
| 4 | 11:40:55 | `plans/review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md:3` | 1,350 B | a **verify-prep** only; the review itself calls for further review of the hard stops, and the underlying fix3 is unreviewed |
| 5 | 13:37:39 | `plans/review-work-p5-c13-workflow-audit-fix-s25.md:3` | 2,126 B | **structural** workflow audit — matrix/artifact names/retention/triggers against `wf`; explicitly no CI run |

**Binding conclusion:** no APPROVED review names criterion-13 evidence (there is none), and no
review — APPROVED or otherwise — certifies the criterion. The five approvals are contract and
workflow approvals; they are useful as evidence that the *static* half of the criterion is
well-formed, and nothing more. The `blk :36–48` gate file and `ls26 :34` both state the same
conclusion: C13 is not met and cannot be closed locally.

## 4. Latest review verdicts (criterion-13 census)

Scope: `plans/review-*c13*.md` — 17 files.

| # | mtime (UTC) | Verdict | Review | Size |
|---|---|---|---|---|
| 1 | 03:48:57 | CHANGES_REQUESTED | `review-p5-c13-script-draft-s23.md` | 4,522 B |
| 2 | 04:08:17 | **APPROVED** | `review-p5-c13-script-draft-fix-s23.md` | 2,486 B |
| 3 | 07:45:16 | CHANGES_REQUESTED | `review-p5-c13-status-s24.md` | 2,391 B |
| 4 | 07:52:39 | CHANGES_REQUESTED | `review-p5-c13-status-fix-s24.md` | 2,204 B |
| 5 | 08:45:14 | **APPROVED** | `review-p5-c13-evidence-presence-audit-s24.md` | 3,224 B |
| 6 | 09:09:11 | CHANGES_REQUESTED | `review-p5-c13-post-push-summary-s24.md` | 2,834 B |
| 7 | 09:21:44 | CHANGES_REQUESTED | `review-p5-c13-capture-acceptance-s24.md` | 2,848 B |
| 8 | 09:42:35 | CHANGES_REQUESTED | `review-c13-capture-acceptance-fix-s24.md` | 3,007 B |
| 9 | 09:43:18 | CHANGES_REQUESTED | `review-p5-c13-latest-run-track-s24.md` | 2,949 B |
| 10 | 10:21:35 | **APPROVED** | `review-work-p5-c13-jobid-raw-facts-s24.md` | 2,475 B |
| 11 | 10:30:13 | CHANGES_REQUESTED | `review-work-p5-c13-capture-acceptance-fix2-s24.md` | 2,086 B |
| 12 | 10:39:59 | CHANGES_REQUESTED | `review-work-p5-c13-ci-capture-runbook-verify-s24.md` | 2,852 B |
| 13 | 11:40:55 | **APPROVED** | `review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md` | 1,350 B |
| 14 | 12:56:52 | CHANGES_REQUESTED | `review-work-p5-c13-workflow-audit-s25.md` | 4,297 B |
| 15 | 13:02:16 | CHANGES_REQUESTED | `review-work-p5-c13-artifact-names-s25.md` | 3,859 B |
| 16 | 13:37:39 | **APPROVED** | `review-work-p5-c13-workflow-audit-fix-s25.md` | 2,126 B |
| 17 | 14:10:25 | CHANGES_REQUESTED | `review-work-p5-c13-artifact-names-fix-s25.md` | 2,405 B |

**Counts: 5 APPROVED, 12 CHANGES_REQUESTED, 0 BLOCKED.** Newest = #17 (CR); newest APPROVED = #16.

The newest CR (2,405 B) targets `plans/work-p5-c13-artifact-names-fix-s25.md` (4,398 B,
13:14:56Z) with two required changes: (1) replace the shorthand `${matrix.*}` artifact templates
with the exact double-brace expressions used at `wf :203,213`, and (2) correct the matrix/environment
causality and red-leg description — the matrix cell drives `MEMDIO_USE_RUST` (`wf :108`), and the
red leg is selected by its one-cell `if` (`wf :120–122`), not by the environment value. Both are
documentary, neither touches the criterion's status.

**No s26 C13 report has a review** (`ls plans/review-*c13*s26*` → no matches), so the entire s26
C13 corpus — including `ls26`, `gl`, `blk`, `opt`, and the earlier approval-status and check
documents — is unreviewed.

## 5. What would unblock it (user authority)

`opt :42–57` lists six concrete options; none is worker-executable to completion:

| Option | What | Authority |
|---|---|---|
| O1 | Wait for the macOS backlog to drain, then run the acceptance chain against run `50034004995` (or a successor at a re-approved SHA) | poll only, ≤ once/h |
| O2 | Cancel stale queued runs so the newest run reaches the head of the queue | **USER-ONLY** (mutating remote call) |
| O3 | Grant an `Actions: read` credential so artifacts and raw logs can be probed | **USER-ONLY** (credential creation/delivery) |
| O4 | `workflow_dispatch` a fresh Parity run at the approved SHA after O2 | **USER-ONLY** (write scope) |
| O5 | Register the Mac Mini as a self-hosted macOS runner and edit `wf :30/35` | **USER-ONLY** (infra + source change with its own review/push) |
| O6 | Record a user-approved exception instead of green CI | **USER-ONLY** (`decisions.md` ruling) |

`opt`'s sequencing recommendation puts O3 first (without a credential, even passing cells produce
no evidence-grade artifacts), then O2, then O1/O4, with O5/O6 only as user choices. A1's rule
still applies: the SHA is approved explicitly and freshly at execution time.

## 6. Read-only statement

No file other than this report was written; no Git mutation, no network call, no workflow, test,
build or benchmark. Facts came from `stat`, `wc`, `sed`, `nl`, `grep`, `ls`, `find` and a
`git status`/`git rev-parse` read. Caveats: (a) the CI figures are quoted from the repo-local
captures `ls26 :38`, `gl :21–30`, `blk :36–48` and are time-bound (a queued run can complete or
fail at any moment); (b) this report makes no API call, so it cannot observe a state change after
14:13Z; (c) the verdict census is capture-bound at 14:44–14:50Z.
