# P5 C13 — latest state: CI status, missing evidence, gates (s26 consolidation)

**Task:** consolidate the latest C13 state from the C13 reports and reviews, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, decision,
evidence, review or fixture file was edited, created, moved or deleted; no Git mutation; no push,
dispatch, re-run, cancel or other remote write; no credential was read or used; no test, build or
benchmark. The only network use was **three unauthenticated, read-only GETs** (2026-12-17T14:04:19Z,
`/actions/runs/50034004995`, its `/jobs`, and `workflow runs?status=success`), listed in §8.
**Capture:** 2026-12-17T14:03–14:06Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md` (a live ledger that grows continuously); 436 untracked plan/review files at capture.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`;
`plan :N` = `plans/phase5-ci-evidence-plan.md`; `ev :N` = `plans/work-p5-c13-ci-evidence-s26.md`;
`st :N` = `plans/work-p5-c13-ci-status-s26.md`; `blk :N` = `plans/work-p5-c13-blockers-s26.md`;
`blkf :N` = `plans/work-p5-c13-blocker-facts-s26.md`; `gate :N` = `plans/work-p5-c13-gates-s26.md`;
`abs :N` = `plans/work-p5-c13-evidence-absent-s26.md`; `names :N` =
`plans/work-p5-c13-expected-names-s26.md`; `opts :N` = `plans/work-p5-c13-unblock-options-s26.md`;
`acq :N` = `plans/work-p5-c13-evidence-acquisition-s26.md`; `runs :N` =
`plans/work-p5-c13-ci-runs-s26.md`; `rchk :N` = `plans/work-p5-c13-run-check-s26.md`;
`rvf :N` = `plans/work-p5-c13-run-verify-s26.md`; `svf :N` =
`plans/work-p5-c13-status-verify-s26.md`; `fix :N` = `plans/work-p5-c13-capture-acceptance-fix-s24.md`;
`recipe :N` = `plans/work-p5-c13-capture-recipe-s24.md`; `runbook` =
`plans/work-p5-c13-ci-capture-runbook-s24.md`; `dec :N` = `decisions.md`.

**No verdict is re-derived and no gate is re-adjudicated here.** This file states what the C13
corpus records as of the cited captures, separates approved from unreviewed material, and marks
time-scoped facts.

---

## 0. Bottom line

**C13 is NOT MET and BLOCKED — and cannot be closed by any local edit.**

| Half | Latest state | Source |
|---|---|---|
| Green Parity run | **None, ever**: 31 Parity runs total, **0** with `conclusion=success`, **2** completed and **both failed**. The newest run at HEAD, #31 `50034004995` (`e1b9066`, attempt 1, `push`, created 10:41:32Z), is still **queued** at 14:04:19Z (~3 h 23 m, `updated_at == created_at`): **8/8 `ubuntu-latest` jobs success, 8/8 `macos-latest` jobs queued with no runner assigned**. | `ev :18–34,51–87`; `st :54–127`; `runs :20–35,77–84`; fresh GET §8 |
| C13 evidence records | **0 of 4**: `c13-parity-ci-run.json`, `c13-parity-ci-run.txt`, `phase5-results/ci/<run-id>/`, 16 `junit-*` archives — absent in worktree, index, all refs and both snapshots. | `abs :9–14,96–115,134–142`; `blk :13–33` |
| Acceptance gates | A1 UNMET, A2 UNMET, A3 UNMET, A4 PENDING, A7 UNMET, A8 UNMET, A11 UNMET; A5/A6/A9/A10 **not stated**; A12–A14 **not addressed**. | `blk :36–48`; `blkf :11–16,18–30`; `gate :9–24,25–30`; `fix :325–343` |
| Capture contract | **Not terminally approved**: fix2 review CHANGES_REQUESTED (2 defects), fix3 itself unreviewed; only a *verify-prep* is APPROVED and it explicitly calls for further review of the hard stops. | `review-work-p5-c13-capture-acceptance-fix2-s24.md:3–11`; `review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md:3–13`; `work-p5-c13-capture-acceptance-fix3-s24.md:1–20` |
| Authority | Publication (push/tag/release) **NOT AUTHORIZED**; no approved `Actions: read` credential; no C13 SHA approval. | `dec :62`; `acq :14–37`; `blk :42–48` |

The single external dependency is a **completed green 16/16 Parity run at an approved 40-hex SHA**.
Everything downstream (artifacts, JUnit, raw logs, the four records) is reachable only after that,
and only with a user-approved credential and budget — see §6.

---

## 1. Requirement basis (what "C13" means)

- **Criterion:** "CI parity matrix is green for every claimed target." Proof: `parity.yml` has
  Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list
  --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no
  target silently dropped. **CI runners; no benchmark host.** (`exit :17`)
- **Live matrix:** 2 OS × 4 Python × 2 rust = **16 cells**, `fail-fast: false`, per-cell
  `junit-<os>-py<ver>-rust<n>` artifact, `retention-days: 7` (`.github/workflows/parity.yml:29,
  33–36,213,217`); `workflow_dispatch` exists (`:6`). Workflow bytes unchanged since `dfdef82`
  (sha256 `1f46e543…dfdffbb`); `dfdef82..HEAD` has no `.github/workflows` diff
  (`plans/review-work-p5-c123-recheck-s26.md:13–14`).
- **Evidence of record:** `c13-parity-ci-run.json` = `gh run view <id> --json jobs,conclusion`, plus
  `ci/<run-id>/matrix-jobs.json`; "the job list, not a green checkmark" is the proof
  (`plan :36,66,70,85–87`; `INDEX :23`). The run JSON, `.txt` sidecar, run directory and 16 JUnit
  archives are the four grouped records (`abs :39–95`; `names :24–49`).
- **Status in the index:** C13 is the one **CI-ONLY** criterion; listed "entirely missing"
  (`INDEX :23,50,54`). `scripts/phase5_verify.sh:13,60` consumes `$EVID/c13-parity-ci-run.json` as
  a named artifact.
- **Policy gap:** the evidence plan's inventory line promises a 90-day convention
  (`plan :70`), while the live workflow retains artifacts **7 days**; A11 requires this gap to be
  recorded as **open**, not claimed satisfied (`fix :335`).

---

## 2. Latest live CI status

### 2.1 Fresh confirmation (this report, 14:04:19Z)

| Probe | Value | HTTP/rate |
|---|---|---|
| Run `50034004995` | `status=queued`, `conclusion=null`, `run_attempt=1`, `event=push`, `head_sha=e1b9066…`, `head_branch=phase5-parity`, `created_at == updated_at == 2026-12-17T10:41:32Z` | 200; core remaining 47 after the call (48 before) |
| Its jobs | `total_count=16`; 8 `completed/success` (all `ubuntu-latest`, every Python × rust=0/1 cell) + 8 `queued`/`conclusion=null` with **no runner** (all `macos-latest`) | 200; remaining 46 |
| Repo-wide success | `total_count=0`, `workflow_runs: []` | 200; remaining 45 |

This is unchanged from the 13:41Z (`ev :51–87`), 13:56Z (`runs :20–35`) and 13:57Z (`opts :29–36`)
captures: no scheduling movement for the macOS half, and still no green Parity run anywhere.

### 2.2 Consolidated status table (s26 corpus)

| Workflow | Newest run at HEAD | # | Latest status | Conclusion | Jobs | Created → updated |
|---|---|---:|---|---|---|---|
| **Parity** | `50034004995` | 31 | **queued** | — | 8 success / 8 queued (macOS) | 10:41:32Z → 10:41:32Z |
| Rust | `50034005302` | 64 | queued | — | 8 success / 4 queued (macOS wheels) | 10:41:32Z → 10:41:32Z |
| CI | `50034005090` | 109 | completed | **failure** | 3/3 failed (`test 3.11/3.12/3.13`) | 10:41:32Z → 10:42:18Z |

Sources: `st :54–127`; `runs :20–35`; `rchk :20–27`. The CI failure is context, not a C13
substitute (`rchk :30–52`).

### 2.3 Parity history (the whole workflow)

| Fact | Value | Source |
|---|---|---|
| Runs, all branches/time | **31** (branch-filter reports 30 — a GitHub filter artifact: the unfiltered page has 31 rows, all `head_branch=phase5-parity`) | `ev :58–66` |
| Runs with `conclusion=success` | **0** | `ev :62`; `st :174–178`; fresh GET |
| Runs ever completed | **2**, both `failure` | `ev :63`; `st :128–178` |
| Completed run #2 | `50010370782` @ `dfdef82edec0`, created 08:28:19Z, completed **12:36:36Z**, failure; **12 success / 4 macOS `cancelled`** (py3.11-rust0, py3.12-rust0, py3.14-rust0, py3.14-rust1; ~2 h 23 m–4 h 8 m in queue) | `st :141–174`; `rchk :33–40` |
| Completed run #1 | `49016910869` @ `8a16badee49a`, 2026-12-12T19:34:12Z→19:37:47Z, failure; **16/16 jobs failed**, each at `Golden vector check` | `ev :64–65`; `blkf :41–48` |
| Repo-wide queue | **50** queued runs at 13:57Z, incl. three consecutive pushes (`e1b9066` 10:41:32, `e97064c` 10:39:50, `f206b1b` 10:36:51; two runs per push: parity + rust) | `opts :29–36` |
| Anonymous rate budget | 60/h **shared per IP**; exhausted (0/60) at 13:48:45Z, reset 13:55:53Z → 49 remaining at 13:57Z; 48 → 45 across this report's three GETs | `opts :29`; §8 |

**Interpretation status.** The macOS-starvation cause is explicitly a **hypothesis** (runner
availability/backlog; no runner diagnostics were queried — `st :198–216`). The run-check's "the queue
is slow rather than stalled" (`rchk :47–49`) is an inference from two eventually-completed runs, not a
measured queue state. Do not upgrade either to fact.

---

## 3. Missing evidence (0 of 4)

| # | Record | Expected path | Present | Verified by |
|---|---|---|---:|---|
| R1 | Primary run/job JSON | `phase5-results/c13-parity-ci-run.json` | **absent** | `abs :45–52`; `blk :13–33` |
| R2 | Human-readable sidecar | `phase5-results/c13-parity-ci-run.txt` | **absent** | `abs :53–60` |
| R3 | Run capture directory (raw `matrix-jobs.json`, headers/page-meta, `selection.json`, `requests.jsonl`, `response-sha256.json`, `artifact-inventory.json`, 16 `<job>.log`, `workflow-at-<sha>.yml`, extracted `artifacts/`) | `phase5-results/ci/<run-id>/` | **absent** (`phase5-results/ci/` does not exist) | `abs :61–75`; `blk :13–33` |
| R4 | 16 per-cell JUnit archives `junit-<os>-py<ver>-rust<n>` | downloaded/hashed into R3 | **absent (0/16)** | `abs :76–95`; `names :56–70` |

Absence is established in the **worktree, Git index, every ref's history, and both preserved
snapshots**, by `ls`/`find`/`git ls-files`/`git log --all`/`git rev-list --all --objects`
(`abs :96–115`; `ev :88–119`). `phase5-results/` has 45 entries and none matches `c13` or `ci`
(`ev :104–105`). The earlier s24 check recorded the same absence at 09:35:03Z (`fix :375`).

**Scratch API bodies are not evidence.** Four scratch families hold raw responses outside the repo
(`/home/node/tmp/opencode/p5c13*`: 14 files/1,311 KB; 19/1,171 KB; 9/673 KB; this report's 3/73 KB).
They carry no evidence header, are unreviewed and are not on the required paths (`ev :156–191`;
`abs :116–124`). They are investigation artifacts only.

---

## 4. Gates

The full acceptance set is **A1–A14** (`fix :325–343`, superseding A1–A12). The s26 blockers audit
reports status only for **seven**: A1, A2, A3, A4, A7, A8, A11 (`blk :36–48`; `blkf :11–16,18–30`).
`gate` records A5, A6, A9 and A10 as **"not stated"**, not PASS (`gate :9–24,25–30`); A12–A14 are
not addressed anywhere in the s26 gate audit. That omission is a gap in the audit, not evidence of
compliance.

| Gate | Requirement (short) | Status at latest capture | Source |
|---|---|---|---|
| A1 | Approved full 40-hex `EXPECTED_HEAD_SHA` (not the worktree/short SHA) | **UNMET** — `e1b9066` is the pushed tip, but `EXPECTED_HEAD_SHA` is never assigned a value in an approved record | `blk :42`; `blkf :20–30`; `acq :16–21` |
| A2 | Newest `parity.yml` run on `phase5-parity` is completed/success/push at that SHA; no older fallback | **UNMET** — newest is queued; 0 successful runs ever | `blk :43`; `ev :51–87` |
| A3 | Attempt jobs: 16 unique, all completed/success, ids/attempt/SHA consistent | **UNMET** — 16 total, 8 queued | `blk :44`; fresh GET |
| A4 | Workflow-at-run-SHA contract (16 cells, steps, artifact names, 7-day retention) | **PENDING** — awaits a selectable run; live file matches the expected contract, but that is not a run-bound check | `blk :45`; `gate :9–24` |
| A5 | 16-cell completeness (unique names/ids) | **not stated** | `gate :9–30` |
| A6 | Step contract/conclusions (red leg only in ubuntu-py3.11-rust0; uploads) | **not stated** | `gate :9–30` |
| A7 | Exactly one unexpired `junit-*` per cell, linkage fields, `ATTEMPT == 1` | **UNMET** — a queued run lists no artifacts; 7-day window opens and expires with a green run | `blk :46`; `fix :331` |
| A8 | Separately approved read-only `Actions: read` credential + safe probe of one archive and one raw log | **UNMET** — `gh` absent; only anonymous curl; no approved token | `blk :47`; `blkf :28`; `acq :21–27` |
| A9 | JUnit/per-cell log content rules (parses, tests>0, red-leg files, 16 raw logs) | **not stated** | `gate :9–30`; `fix :333` |
| A10 | Integrity/extraction (hashes, raw bytes, safe unzip) | **not stated** | `gate :9–30`; `fix :334` |
| A11 | Budget `remaining ≥ 25 + N` (N = 34 + S + R) and `≥ 20`, expiry, retention | **UNMET (structurally)** — anonymous 60/h shared per IP cannot cover ≥59 pre-spend requests; needs an authenticated credential | `blk :48`; `blkf :30–38`; `opts :29–36` |
| A12 | Provenance/metadata/secret scan | **not addressed** | `fix :336` |
| A13 | Pre-publication recheck (still newest, same attempt/SHA, paths still absent) | **not addressed** | `fix :337` |
| A14 | Independent verifier + atomic no-clobber publication | **not addressed** | `fix :338` |

**Contract-approval caveat.** `blk :13–14` and `opts :12–23` call the capture chain "approved". The
review record does not support that as a terminal state: the acceptance spec and its fix1 are
CHANGES_REQUESTED (`review-p5-c13-capture-acceptance-s24.md:3`;
`review-c13-capture-acceptance-fix-s24.md:3`), fix2 is CHANGES_REQUESTED with two material defects
(`review-work-p5-c13-capture-acceptance-fix2-s24.md:3–11`: chained cardinality predicate; cross-origin
credential forwarding), fix3 addresses both but has **no review**, and the APPROVED verify-prep
review states it is a limited textual spot-check that "call[s] for further review of hard stops"
(`review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md:3–13`). Treat the chain as *usable
draft material*, not as an approved execution procedure; A8/A11 additionally need the user-only
items in §5.

---

## 5. User-only gates and unblock options

**User-only gates (do not self-authorize; `acq :14–37`):**

- **U1** — approve the exact C13 `EXPECTED_HEAD_SHA` (full 40-hex, in an approved record).
- **U2** — approve a read-only `Actions: read` credential and its scope/owner; deliver only via an
  approved protected mechanism (never in a report/evidence file).
- **U3** — if the newest eligible run is not green, an authorized CI owner must arrange the run;
  this checklist does not authorize dispatch, push, rerun or older-run fallback.
- **U4** — resolve (or obtain a reviewed procedure for) the runbook's open request-budget ambiguity
  before Stage B; do not pick a favorable interpretation.

**Options to obtain a green run / evidence (`opts :42–57`):**

| # | Option | Authority | Consequence |
|---|---|---|---|
| O1 | Wait for the macOS backlog to drain, then execute the acceptance chain against run #31 (or a successor at a re-approved SHA); poll ≤ once/h | worker-executable polling (read-only GET); execution needs O3 | no remote write; may take days; metric: does the 8-macOS half ever start |
| O2 | Cancel superseded queued runs so the newest parity run reaches the head of the queue | **USER-ONLY** (remote mutation) | reduces the 50-run queue; needs write authorization; older runs must not be captured |
| O3 | Grant the read-only `Actions: read` credential (A8) and probe one archive + one raw log | **USER-ONLY** (secret creation/delivery) | unblocks Stage B and A11; without it only observation is possible |
| O4 | `workflow_dispatch` a fresh Parity run at the approved SHA after O2 | **USER-ONLY** (write scope + A1 decision) | new run does not itself guarantee macOS scheduling |
| O5 | Register a self-hosted macOS runner (Mac Mini) and change `runs-on` labels | **USER-ONLY approval** + source edit/review/push | changes what the claimed "macOS" target means; needs a recorded ruling |
| O6 | Record a user-approved C13 exception (accepted known gap) instead of green CI | **USER-ONLY** | an exception must be recorded in `decisions.md` with a report back (`dec :156`); it does not make C13 green |

The recorded sequencing recommendation is O3 → O2 → O1/O4, with O5/O6 only if 1–3 fail
(`opts :59–68`). This report does not choose among them.

---

## 6. Exact closing conditions for C13

Quoted and consolidated from `ev :137–155` (itself citing `recipe :26,12–16,107,128` and
`exit :17`): C13 turns MET only when **all** hold:

1. The newest `Parity` run at the approved SHA (`e1b9066412d4…` today) is **completed /
   `conclusion=success` / `event=push` / `head_branch=phase5-parity`** — no older-run fallback
   (`recipe :26`).
2. All **16** matrix jobs are `success`, none silently dropped (`exit :17`;
   `.github/workflows/parity.yml:33–36`).
3. The four records R1–R4 exist with the recipe's contents/hashes on **fresh paths** (nothing
   pre-existing; `recipe :12–16,107,128`), satisfying A9/A10/A12/A13 and an independent A14 verifier.
4. A review approves the capture; contract-only approvals do not close C13 (`INDEX :23`;
   `plans/work-p5-evidence-map-s26.md`).

None can be produced without a green run, and no green run exists.

---

## 7. Status of the C13 corpus (what to trust)

**Volume:** 50 `work-p5-c13-*` documents and 16 `review-*c13*` reviews. Review verdicts:
**5 APPROVED, 11 CHANGES_REQUESTED** (no review lacks a verdict).

| APPROVED (narrow scope) | What it actually closes |
|---|---|
| `review-work-p5-c13-workflow-audit-fix-s25.md:3` | the s25 workflow audit fix (16-cell matrix, artifact names, retention, triggers) |
| `review-work-p5-c13-jobid-raw-facts-s24.md:3` | job/artifact-ID extraction from plan docs; no network |
| `review-p5-c13-evidence-presence-audit-s24.md:3` | the s24 nine-check presence audit (the reviewed text reproduces the A–I checks of `work-p5-c13-final-presence-audit-s24.md`; the review cites no path); two minor defects noted (`:43–53`) |
| `review-p5-c13-script-draft-fix-s23.md:3` | an s23 draft script |
| `review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md:3` | a limited spot-check prep only; explicitly calls for further review |

Not approved, and therefore not authority: the acceptance spec/fix1/fix2 (CHANGES_REQUESTED), fix3
(unreviewed), the s24 status/post-push/latest-run-track documents and fixes (CHANGES_REQUESTED or
unreviewed), the artifact-names s25 doc (CHANGES_REQUESTED on the 8→16 cell arithmetic —
`review-work-p5-c13-artifact-names-s25.md:7–12`; its fix is unreviewed), the runbook verification
(CHANGES_REQUESTED; its fix is unreviewed), and **all thirteen s26 C13 reports** (`ci-evidence`,
`ci-status`, `ci-runs`, `run-check`, `run-verify`, `status-verify`, `blockers`, `blocker-facts`,
`gates`, `evidence-absent`, `expected-names`, `unblock-options`, `evidence-acquisition`). The s26
set is self-declared read-only evidence-gathering; two of them (`run-verify`, `status-verify`) are
verifier-role re-checks with "no defects" verdicts (`rvf :34–38`; `svf :9–36`), not reviewer
approvals.

**Stale or superseded claims (do not cite as current):**

- s25 "29 queued / 1 completed" (`plans/work-p5-c13-ci-status-s25.md:86–87`) — superseded: 28/2 at
  12:56Z (`st :128–140`), and 2 completed total through 14:04Z.
- Any pre-10:41Z run identifiers (`50014301802`, `50014301787`, `50011811262`, `e7c2381`, …) —
  historical only (`plans/work-p5-c13-ci-runs-current-s24.md:1–20`; `rchk :33–40`).
- "8 cells / 8 combinations" wording from the pre-fix artifact-names doc — the matrix is 16 cells
  (`review-work-p5-c13-artifact-names-s25.md:7–12`).
- The branch-filtered `total_count: 30` — a filter artifact against 31 real runs (`ev :58–66`).
- The C1/C2/C3 hand-off summary that mentions a C13 CI status — the independent review records it as
  mismatched with the delivered file (`plans/review-work-p5-c123-recheck-s26.md:5–8`); it is not a
  C13 source.
- Any "queued ⇒ pass" reading of the 8 green Ubuntu legs — explicitly rejected (`st :198–216`;
  `rchk :50–52`).
- `status.md` digests (e.g. `:1321`, `:1338`, `:1381`) — append-only summaries, drifting, not
  evidence.
- `plans/work-p5-evidence-map-s26.md:112–114` says "Contract documents are approved" — an
  overstatement against the review record (§4 caveat); the criterion-BLOCKED part of that row holds.

**Evidence integrity of the s26 facts.** The key s26 claims are corroborated by preserved raw API
bodies in scratch (`p5c13/` 14 files from s25; `p5c13-s26/` 19; `p5c13-ev/` 9) and by two
independent verifier re-checks (`rvf`, `svf`), plus this report's fresh 14:04Z GETs. No s26 C13
report has a formal review, so the correct status is *internally consistent and partly re-verified,
not reviewer-approved*.

---

## 8. Network use and read-only statement

Three unauthenticated GETs at 2026-12-17T14:04:19Z, `Accept: application/vnd.github+json`, no
`Authorization`, no body, no write method, base `https://api.github.com/repos/azhar0406/memdio`:

```text
/actions/runs/50034004995
/actions/runs/50034004995/jobs?per_page=100
/actions/workflows/451454227/runs?status=success&per_page=1
```

All HTTP 200. Responses and headers were written **outside the repo** to
`/home/node/tmp/opencode/p5c13-latest-s26/` (3 JSON + 3 header files, 73,414 B total); core rate
remaining went 48 → 47 → 46 → 45. They are scratch, not evidence of record.

No repo file other than this report was created or changed; no Git mutation; no CI dispatch, push,
re-run, cancel, credential read/use or benchmark. All statuses, counts and hashes are point-in-time
readings on a shared worktree that other sessions continue to write to.
