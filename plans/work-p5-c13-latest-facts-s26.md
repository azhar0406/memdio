# P5-C13-LATEST-FACTS-S26 — C13 latest-state claims verified live

**Task:** verify, live and read-only, the state claims of the C13 consolidation
(`plans/work-p5-c13-latest-state-s26.md`, 14:09:01Z) and the corrections later recorded by
`plans/work-p5-c13-gate-list-s26.md` (14:14:16Z) and `plans/work-p5-c13-approval-status-s26.md`
(14:17:31Z).
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, workflow, evidence,
INDEX, review or fixture file was edited; no Git-mutating command; no benchmark, build or test; **no
network call** (CI claims were checked against the preserved API bodies the cited reports left in
`/tmp/opencode/` and `/home/node/tmp/opencode/`, which are scratch, not evidence of record).
**Capture:** 2026-12-17 (UTC, session 26; checks ran ~14:20–14:24Z) · root `/home/node/work/memdio` ·
branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: the substantive C13 state holds — NOT MET, BLOCKED, no green Parity run ever, 0 of 4
evidence records on disk, workflow structurally correct, no criterion-level approval.** Every claim
that matters for the exit decision reproduced (37 checked rows below; 0 contradicted in substance).
Four claims are **stale-at-read**, not fabricated: the consolidation's review counts (16 reviews /
5 APPROVED / 11 CHANGES_REQUESTED) are now **17 / 5 / 12** because a CHANGES_REQUESTED review landed
at 14:10:25Z, one minute after that report was written; its A7 rationale ("a queued run lists no
artifacts") is falsified by the 14:13Z artifact body (8 unexpired Ubuntu `junit-*` artifacts); and
its document/untracked counters have drifted (50 → 53 C13 work docs, 436 → 518 untracked files). The
A7 gate **status** (UNMET) is unchanged. All CI facts are time-scoped to the last preserved capture
(14:13Z) and were not re-queried.

---

## 1. Repository identity claims

| Claim (latest-state) | Live at ~14:20Z | Verdict |
|---|---|---|
| HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), branch `phase5-parity` | identical | ✅ |
| Tracked tree differs from HEAD only by ` M status.md` | `git status --porcelain` shows exactly ` M status.md` and no other tracked change | ✅ |
| 436 untracked plan/review files at 14:03–14:06Z | **518** untracked now (517 under `plans/`); append-only concurrent session output | ⚠ drifted, time-scoped |
| `status.md` is a live ledger that grows | 339,742 B / 1,449 lines at 14:20:34Z (was 335,423 B / 1,436 lines at 14:18Z) | ✅ grows |

## 2. Requirement, matrix and evidence-absence claims

| Claim | Live evidence | Verdict |
|---|---|---|
| Criterion 13 text = "CI parity matrix is green for every claimed target … no target silently dropped" | `plans/phase5-exit-criteria.md:17` matches verbatim, including "CI runners; no benchmark host" | ✅ |
| `parity.yml` = Ubuntu/macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1` = 16 cells, `fail-fast: false` | lines 33–36: `fail-fast: false`; `os: [ubuntu-latest, macos-latest]`; `python-version: ["3.11","3.12","3.13","3.14"]`; rust axis lines 108/121/140 → 2×4×2 = 16 | ✅ |
| Per-cell artifact `junit-<os>-py<ver>-rust<n>`, `retention-days: 7`, `workflow_dispatch` exists | `:213` `name: junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`; `:217` `retention-days: 7`; `:6` `workflow_dispatch:` | ✅ |
| Workflow bytes unchanged since `dfdef82`; sha256 `1f46e543…dfdffbb` | file is 217 lines / 8,744 B, sha256 `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb`; `git diff dfdef82..HEAD -- .github/workflows` is empty | ✅ |
| `phase5-results/c13-parity-ci-run.json` absent | absent (`test -e` fails); 0 tracked; 0 objects in `git rev-list --all --objects`; 0 commits in `git log --all -- <path>` | ✅ |
| `phase5-results/c13-parity-ci-run.txt` absent | absent by the same four checks | ✅ |
| `phase5-results/ci/` (whole directory, `matrix-jobs.json`, 16 logs, artifacts) absent | `phase5-results/ci` does not exist; 0 tracked; 0 ref/object hits | ✅ |
| 16 `junit-*` archives absent | whole-worktree `find -name 'junit-*'` → **0** (snapshot trees contain 0 C13/ci hits) | ✅ |
| `phase5-results/` has 45 entries, none `c13`/`ci` | 45 entries; no match for `c13` or `^ci$` | ✅ |
| Both preserved snapshots lack the evidence | `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree`: 0 hits for `c13-parity-ci-run.*` or `phase5-results/ci*` | ✅ |
| INDEX: row 13 CI-ONLY, in "Entirely missing (5)", CI-ONLY restated, capture instruction | `phase5-results/INDEX.md:23` CI-ONLY + `gh run view`; `:50` "Entirely missing (5): c5, c6, c7, c13, c16"; `:54` CI-ONLY; `:81` access note | ✅ |

## 3. CI-state claims — checked against the preserved 14:13Z bodies, not a fresh GET

| Claim | Preserved-body evidence | Verdict |
|---|---|---|
| 31 Parity runs total, **0** successful | `p5c13-gate-list-s26-parity-runs.json`: `total_count: 31`, conclusions `29 × null + 2 × failure` | ✅ |
| Newest `50034004995` at `e1b9066`, attempt 1, `push`, created 10:41:32Z, still **queued**, `updated_at == created_at` | run object: `status=queued`, `conclusion=null`, `run_attempt=1`, `event=push`, `head_sha=e1b9066…`, created = updated `2026-12-17T10:41:32Z`; `/tmp/opencode/p5c13-latest-s26/run31.json` agrees | ✅ |
| Its 16 jobs: 8 `ubuntu-latest` completed/success, 8 `macos-latest` queued | `…-run-jobs.json`: `total_count: 16`; counter `(completed, success, ubuntu-latest) × 8` and `(queued, null, macos-latest) × 8` | ✅ |
| Repo-wide `status=success` → `total_count: 0` | `/tmp/opencode/p5c13-latest-s26/succ.json` → `total_count: 0`, empty list | ✅ |
| 2 runs ever completed, both failure; run #2 `50010370782` @ `dfdef82`, completed 12:36:36Z, **12 success / 4 macOS cancelled** | same runs body: `50010370782 … completed failure updated_at 12:36:36Z`; jobs body: `total_count 16`, `12 success + 4 cancelled` = exactly `macos py3.11-rust0, py3.12-rust0, py3.14-rust0, py3.14-rust1` | ✅ |
| Completed run #1 `49016910869` @ `8a16bad`, 2026-12-12 19:34:12→19:37:47Z, failure, **16/16 jobs failed at `Golden vector check`** | `plans/phase5-ci-workflow-audit.md:91–94`: 16 jobs, all `conclusion=failure`, each only at `Golden vector check` | ✅ |
| Other HEAD workflows: CI `50034005090` completed/failure; Rust `50034005302` queued (8 success / 4 macOS wheels) | preserved `p5c13-ci-runs-s26-ci.json` → `completed failure 10:42:18Z`; `…-rust.json` → `queued 10:41:32Z`; jobs bodies cited in the source reports | ✅ |
| A7 correction: 8 **unexpired** `junit-ubuntu-*` artifacts exist while the run is queued | `…-run-artifacts.json`: `total_count: 8`, all names `junit-ubuntu-latest-py3.1x-rust0/1`, `expired=false`, `expires_at 2026-12-24T10:42:53Z…10:43:36Z`, sizes 3,485–6,825 B; **no** macOS artifact | ✅ (this is the correction the report missed) |

The bodies are unauthenticated GET responses written outside the repo; they carry no evidence
header and are **not** evidence of record. No new request was made by this report, so every CI row is
"as of 14:13Z", not "as of now".

## 4. Gates and approval-status claims

| Claim | Live | Verdict |
|---|---|---|
| A1 UNMET — no approved 40-hex `EXPECTED_HEAD_SHA` assigned | `EXPECTED_HEAD_SHA` occurs only as requirement/placeholder text (`capture-acceptance-fix-s24.md:59,90,107,117,149,169,325`; `capture-recipe-fix2-s24.md:129,156,276,307`; s26 reports); no file assigns it a value | ✅ |
| A8 UNMET — `gh` absent, only anonymous curl, no approved read-only credential | `command -v gh` → absent; `GH_TOKEN`/`GITHUB_TOKEN` unset/empty; no Actions-read credential on file | ✅ |
| A2/A3 UNMET as stated | run queued with 16 jobs, 8 success / 8 queued (row 3 above) | ✅ |
| A4 PENDING — no selectable completed run | no completed run at `e1b9066`; newest is queued | ✅ |
| A7 UNMET, but "a queued run lists no artifacts" | status UNMET holds (8 artifacts ≠ one per 16 cells); **rationale false** — 8 unexpired Ubuntu artifacts exist (`latest-state:154`) | ⚠ stale rationale |
| A11 UNMET (structural) | not re-measured here (network); the structural argument (anonymous 60/h shared < 25 + N, N ≥ 34) is internally consistent and is **not** a local fact | ⏸ time-scoped |
| A5/A6/A9/A10 "not stated", A12–A14 not addressed | `work-p5-c13-gates-s26.md` and `blocker-facts` define only A1/A2/A3/A4/A7/A8/A11 — verified by reading both files | ✅ |
| C13 NOT APPROVED; "Only capture-contract/workflow reviews are approved; the criterion needs a green run." | `work-p5-exit-table-s26.md:102` matches verbatim | ✅ |
| C13 an open hard exit blocker; Phase 5 NOT READY | `work-p5-exit-table-s26.md:55` "**NOT READY** — C13 and C16 are open; C12 has no sign-off"; `:57–59` and `:129–131` agree | ✅ |
| No evidence approval possible (nothing captured) | `work-p5-report-draft-s26.md:59,76` and evidence-map `:54` agree | ✅ |
| Publication not authorized | `decisions.md:62` "**Push / tag / release — NOT AUTHORIZED.**" | ✅ |
| Evidence-map overstatement "Contract documents are approved" | `work-p5-evidence-map-s26.md:114` says it; the review record contradicts it (next row) | ✅ (flagged) |
| Capture chain not terminally approved: fix2 CHANGES_REQUESTED (2 material defects), fix3 unreviewed | `review-work-p5-c13-capture-acceptance-fix2-s24.md:3` "CHANGES_REQUESTED", defects = chained `total_count != len(jobs) != 16` predicate and cross-origin `Authorization` forwarding (`:7–8`); no `review-…-fix3-s24.md` exists, only the APPROVED `…-fix3-verify-prep-s24.md` spot-check (`:3–13`) | ✅ |

## 5. Review-corpus counts — the one substantive count error

| Claim | Live (~14:21Z) | Verdict |
|---|---|---|
| C13-scoped reviews: **16**, verdicts **5 APPROVED / 11 CHANGES_REQUESTED** (latest-state §7) | **17** files matching `plans/review*c13*`; verdict scan **5 APPROVED / 12 CHANGES_REQUESTED** | ❌ **stale by one** |
| Latest C13 review is `review-work-p5-c13-artifact-names-fix-s25.md` (14:10:25Z) **CHANGES_REQUESTED** | file mtime **14:10:25.78Z**, body "**Verdict: CHANGES_REQUESTED**"; it post-dates the consolidation's mtime 14:09:01Z by 84 s | ✅ (approval-status correct) |
| Latest APPROVED C13 review is `review-work-p5-c13-workflow-audit-fix-s25.md` (13:37:39Z) | mtime 13:37:39Z, APPROVED (narrow structural) | ✅ |
| All s26 C13 reports are unreviewed | **16** `work-p5-c13-*s26*` files exist now and **none** has a matching `review-…s26` file | ✅ |
| "50 `work-p5-c13-*` documents" | **53** now (the latest-state `50` is at most an exclude-self count; two later s26 reports and this one added) | ⚠ drifted |
| "all thirteen s26 C13 reports" enumerated | the list matches the 13 that existed when it was written; the set is now 16 (`+latest-state`, `+gate-list`, `+approval-status`) | ⚠ framing stale |

The APPROVED set is exactly the five narrow ones named in the consolidation (workflow-audit fix,
job/artifact-ID facts, evidence-presence audit, s23 script draft fix, fix3 verify-prep). No review
approves C13 itself. `work-p5-exit-table-s26.md:50,102` independently confirms: 12 criteria have an
unambiguous criterion-level approval; 13 does not.

**Why D1 matters:** the 14:17Z approval-status report already records 17 / 5 / 12 and the 14:10:25Z
review. Anyone quoting the 14:09Z consolidation's corpus numbers as "latest" would understate the
CHANGES_REQUESTED count by one and miscount the review set.

## 6. Claims that could not be verified locally

All GitHub runtime facts (run counts, queue state, jobs, artifacts, rate budget) are preserved-body
readings, not live queries: no token, and this task made no network call. Specifically unverified
live: the 14:13Z run/queue status, the 8 artifact list, the rate bucket, and "50 queued runs /
three consecutive pushes". The consolidation itself labels these time-scoped and warns that the
macOS-starvation cause is a hypothesis (`st :198–216`), which this report does not upgrade.

## 7. Result

| Question | Answer |
|---|---|
| C13 state | **NOT MET / BLOCKED** — reproduces on every locally checkable claim |
| Evidence on disk | 0 of 4 record groups; absent in worktree, index, all refs and both snapshots |
| Workflow | structurally correct 16-cell matrix; sha256 and no-diff-since-`dfdef82` reproduce |
| Green run | none ever — 31 runs / 0 success / 2 completed-and-failed in the preserved 14:13Z body |
| Newest run | `50034004995` @ `e1b9066`, queued; 8 Ubuntu success + 8 macOS queued (time-scoped) |
| A7 | status UNMET holds; the consolidation's "no artifacts" rationale is false (8 unexpired Ubuntu JUnit artifacts) |
| Reviews | **17 C13-scoped, 5 APPROVED / 12 CHANGES_REQUESTED**; latest is CHANGES_REQUESTED (14:10:25Z) — the consolidation's 16 / 5 / 11 is stale |
| Defects found | D1 review-count staleness (medium, already corrected at 14:17Z); D2 A7 stale rationale (medium, gate status unchanged); D3 drifted doc/untracked counters (low); D4 "thirteen s26 reports" enumeration now incomplete (low); exit-table `:79` cites the older 11:32Z s25 capture for a fact now better evidenced at 14:13Z (low, fact unchanged) |
| Contradicted in substance | **none** |

Read-only respected: only this report was written; no file edited, no Git mutation, no network call,
no test or benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree;
CI rows are as of the preserved 14:13Z body and `status.md` is append-only.*