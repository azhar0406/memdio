# P5 C13 capture acceptance — review-prep for fix2 (s24)

**Task:** read `plans/work-p5-c13-capture-acceptance-fix-s24.md` (the fix) and
`plans/review-c13-capture-acceptance-fix-s24.md` (CHANGES_REQUESTED), and list the exact ambiguities
that a fix2 must resolve, so the fix2 review can re-verify them read-only.
**Mode:** READ-ONLY. This file is the only write. No plan/evidence/source edit, no GitHub call, no
credential, no CI dispatch, no Git mutation, no benchmark. No fix2 exists on disk at capture.
**Capture:** 2026-12-17T09:44–09:46Z, branch `phase5-parity`, HEAD `0bd1886` (the worktree is shared;
HEAD moved `a10cb34` → `0bd1886` during the work). `phase5-results/c13-parity-ci-run.json`,
`…/c13-parity-ci-run.txt` and `phase5-results/ci/` were absent at the last check (09:44Z).

**How to use:** each row is a question the fix2 must answer explicitly. If the answer is missing,
contradictory, or only implied, the review item fails. Line numbers refer to the fix (`work-…-fix`),
the prior spec (`work-p5-c13-capture-acceptance-s24.md`), the recipe
(`work-p5-c13-capture-recipe-s24.md`), or the review (`review-c13-capture-acceptance-fix-s24.md`).

---

## 0. Source-of-truth conflict map (why fix2 must reconcile, not just add text)

| Document | Relevant statement |
|---|---|
| Prior spec | `matrix-jobs.json` = raw byte-for-byte body of `GET …/actions/runs/<RUN_ID>/jobs?per_page=100` (spec:19); primary JSON "derived from those same bytes, not a separate fetch" (spec:21); A10 re-hashes `matrix-jobs.json` against its manifest (spec:55). |
| Fix | Fetches `GET …/actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100` (fix:101–104); A3 binds jobs from that endpoint (fix:327); A10 still says "`matrix-jobs.json` is the exact raw jobs response bytes" (fix:334) without naming the endpoint. |
| Recipe | Step 4 saves "the complete jobs page … as both the retained raw response and required `matrix-jobs.json`" (recipe:66); hash check at recipe:98. |
| Review | RC1 asks fix2 to explicitly supersede the old source definition **or** preserve both raw responses and name the single `matrix-jobs.json` source; RC2/RC3 add the workflow/redirect and budget/JUnit items. |

The fix's opening supersession sentence (fix:17–19) lists only "run/attempt binding rows (A2/A3/A6),
content and workflow gate rows (A8–A12), and the time-scoped status paragraph". It does **not**
supersede the prior spec's §1 file-origin definition. That gap is ambiguity **R1-1** below.

---

## 1. RC1 — raw jobs response identity and attempt binding

| ID | Exact ambiguity | Where it lives | What fix2 must state | Read-only verification |
|---|---|---|---|---|
| **R1-1** | Which endpoint's body is `matrix-jobs.json`: `/jobs` (prior spec) or `/attempts/<ATTEMPT>/jobs` (fix)? | spec:19, spec:21; fix:101–104, fix:334; recipe:66 | One explicit sentence: the prior spec §1 origin row is superseded (or retained as a second, named artifact), and the exact endpoint + `RUN_ID` + `ATTEMPT` that produces `matrix-jobs.json`. | Grep fix2 for `matrix-jobs.json`; require the endpoint named on the same line/section and a supersession reference to the prior spec’s §1. |
| **R1-2** | If both responses are kept, what are they called, and which one is acceptance evidence vs supplementary? | fix:101–126; spec:19 | Distinct file names (e.g. `matrix-jobs.json` vs `jobs-attempt.json`) and a one-line role statement; only one may be called `matrix-jobs.json`. | Enumerate every file name fix2 assigns; require no two names for the same role and no unnamed "jobs response". |
| **R1-3** | Is `c13-parity-ci-run.json` derived from the same bytes as `matrix-jobs.json`, and are parsed values (statuses/conclusions/job ids) taken only from those bytes? | spec:21; fix:334 (A10) | State the derivation source explicitly; forbid a second fetch of the jobs list for the primary JSON; define what happens if the raw bytes and the derived JSON disagree (fail, not reconcile). | Check fix2 for "derived from" language and a disagreement rule. |
| **R1-4** | How does the captured raw jobs response prove **attempt 1** when the artifact API lacks `run_attempt`? | fix:123–136; prior spec A2 (:28) | The fields that bind the raw response to attempt 1: jobs `run_id`/`run_attempt`/`head_sha` for all 16, plus the artifact `workflow_run.id/head_sha/head_branch`, plus the rule that `ATTEMPT > 1` stops. Name where this basis is recorded (`selection.json` / primary JSON). | Verify the same basis appears in the A-row that accepts the primary JSON; check no row still requires `workflow_run.run_attempt`. |
| **R1-5** | Is a paginated jobs response allowed at all, and if so how is it represented "without reserialization"? | fix:68–77 (pagination rule), fix:103 (16 jobs after pagination); spec A4 (":39" row: "no pagination") | Fail closed unless the 16-job response is a **single complete raw page**; if multi-page is ever allowed, name one file per page and the exact concatenation/order rule, and forbid reserialized/reduced JSON. | Check the A-row and §2.3 both say single page or specify page files; grep for "single complete raw page". |
| **R1-6** | Which response-hash manifest entry covers `matrix-jobs.json`, and over exactly which bytes? | spec:21, spec:55; fix:334 | The manifest path (`response-sha256.json` or `response_sha256` section) and the rule that the hash is over the saved raw bytes (not parsed JSON). | Grep fix2 for the manifest name and "raw bytes" next to `matrix-jobs.json`. |

---

## 2. RC2 — workflow contract, steps and safe downloads

| ID | Exact ambiguity | Where it lives | What fix2 must state | Read-only verification |
|---|---|---|---|---|
| **R2-1** | Missing `Link` header: is a complete single-page response acceptable when `total_count == validated unique rows`? | fix:68–77 (step 3 says missing/invalid `Link` stops) | Explicit allowance: no `Link` is OK **iff** `total_count` equals the validated unique row count and no page is truncated; `Link` required only when pagination is indicated. | Read §2.1 step 3; require both clauses (no-Link single page OK; invalid next link stops). |
| **R2-2** | Full expected **checkout** definition and its success requirement. | fix:181–183 (lists `actions/checkout@v4`), fix:229–232 (step-conclusion list omits checkout) | Checkout definition verified at the fetched SHA (action ref, `ref`/`repository` defaults or an approved equivalent) and checkout success required in **every** cell. | Check §3.1 definition list and the step-conclusion bullet; grep for `checkout` in both. |
| **R2-3** | Are unexpected steps/conditions rejected, or only "required steps present"? | fix:181–237 ("all required step names present with expected order") | Either reject any unexpected step/condition at the fetched SHA, or require explicit validation of its effect. The former is simpler and preferred; fix2 must pick one. | Read §3.1 last paragraph; require "no unexpected step" or an equivalent effect-validation rule. |
| **R2-4** | Authenticated redirect policy: which destinations are trusted, and how is the Actions credential prevented from crossing origins? | fix:277–286 (probe "following redirects only as needed"); fix:302–310 (provenance/redaction) | Only trusted HTTPS GitHub destinations; the Authorization header must not be forwarded to a different origin; signed redirect URLs redacted in every saved header/URL. | Grep fix2 for "redirect" and "origin"; require the no-cross-origin rule and redaction together. |
| **R2-5** | Raw job-log responses: how are redirects/HTML/login bodies distinguished from real logs, and may the same credential rule apply? | fix:261–263, fix:277–286 | Reuse the same redirect/origin/no-secret rules for `GET /actions/jobs/<JOB_ID>/logs`; non-text/HTML/login body fails. | Check the raw-log bullet references the probe/redirect rules, not only the archive probe. |
| **R2-6** | Workflow reference lines vs fetched-SHA bytes: the fix says local lines 29–217 are "reference only" — does fix2 still rely on any local line number or local-only fact? | fix:169–225 | The authoritative object is the workflow parsed at `EXPECTED_HEAD_SHA`; any local line numbers are labeled non-authoritative; the expected step/condition set is derived from that fetch. | Grep fix2 for local line citations (`parity.yml:…`) and check each is marked reference-only. |

---

## 3. RC3 — request budget, `N`, and JUnit aggregation

| ID | Exact ambiguity | Where it lives | What fix2 must state | Read-only verification |
|---|---|---|---|---|
| **R3-1** | What is `N`? Archive count or total Stage B downloads? | fix:141 ("Compute `N` (archive downloads)"), fix:292 ("N is the number of planned Stage B downloads"), fix:335 (A11) | One definition. If total, enumerate the components: 16 archive downloads + 16 raw job logs + archive probe + raw-log probe + pre-publication rechecks (and say whether listing/pagination calls count). | Grep every `N`; require one definition and no contradictory parenthetical. |
| **R3-2** | Exact required request count and **when** the budget is checked. | fix:287–294, fix:335 | A formula for the required remaining budget before Stage B and again before publication, including recheck calls; state whether the second check reuses `N` or a new count. | Check both checkpoints cite the same formula and include rechecks. |
| **R3-3** | JUnit aggregation for pytest's `testsuites` wrapper: avoid double-counting nested `testsuite` totals. | fix:246 | A single algorithm: if root is `testsuites`, sum only direct child `testsuite` attributes (or count `<testcase>` outcomes) exactly once; never add root totals and child totals together. | Read the JUnit row; require the wrapper rule and a no-double-count statement. |
| **R3-4** | Numeric JUnit counts vs actual `<testcase>` outcomes. | fix:246, fix:249 | Verify `tests/failures/errors/skipped` against counted child testcases (fail on mismatch); executed = `tests - skipped - failures - errors > 0`; all-skipped fails. | Check the row requires cross-checking attributes against testcase children. |
| **R3-5** | Four-module coverage when `<testcase>` lacks a `file` attribute: how is `classname` mapped to the module? | fix:246 | An explicit rule: use `file` when present; otherwise map `classname`/`name` to the four selected modules; fail if a module cannot be attributed. | Read the module-coverage sentence; require the fallback rule. |
| **R3-6** | Skipped-count consistency between JUnit and `parity-pytest.log`. | fix:249 | Define the comparison (log skipped count must equal JUnit `skipped`, or fail), and whether a missing "skipped" token means zero. | Check the parity-pytest row names both sides of the comparison. |

---

## 4. Additional ambiguities that are not in the three RCs but must be re-verified

| ID | Exact ambiguity | Where it lives | What fix2 must state / do | Read-only verification |
|---|---|---|---|---|
| **R4-1** | Status freshness: the fix's newest observation is 09:35:03Z; the review saw a newer run at 09:40:19Z (`50022835593` at `a10cb34…`, queued). | fix:38–47; review:13 | Fix2 must timestamp its own observations and assert only what that snapshot saw; no "no green run exists" claim and no fixed "newest run" carried forward as current. | Compare fix2's status table timestamps with its mtime and with any newer review observation; require a "fresh query at capture" instruction. |
| **R4-2** | `EXPECTED_HEAD_SHA` provenance: "approved record/decision" — which record, and does one exist? | fix:59–60, fix:325 | Name the record class/decision entry or state that no approved SHA exists yet and capture is blocked at A1. | Grep `EXPECTED_HEAD_SHA` provenance; require a concrete source or an explicit block. |
| **R4-3** | 90-day retention citation: fix cites `phase5-ci-evidence-plan.md:70,83-84`; verify those lines actually impose 90 days and that 7-day workflow retention is correctly described as not satisfying it. | fix:311–315; evidence plan:70,83–84 | Keep the 7-day vs 90-day distinction and the "gap remains open" statement. | Read evidence plan L70 and L83–84; confirm wording matches fix2's claim. |
| **R4-4** | Artifact `digest` "when present": what if the API omits it? | fix:287–289 | Define the fallback: downloaded byte length must equal `size_in_bytes` and the locally computed SHA-256 is recorded; absence of API `digest` is not itself a failure, but a mismatch is. | Check the download bullet states the absent-digest behavior explicitly. |
| **R4-5** | Prior-spec rows not listed in the fix's supersession sentence (A1/A4/A5/A7/A9, §1 origin) — are they retained, replaced, or silently dropped? | fix:17–19; prior spec §2–§5 | A complete supersession map: every prior A-row and §1 sentence is either retained verbatim, replaced by a named new row, or explicitly withdrawn. | Diff the prior A1–A12 list against fix A1–A14; require a mapping table or sentence per row. |
| **R4-6** | Evidence-absence claim: fix says `c13-parity-ci-run.json|.txt` and `ci/` are absent at 09:35:03Z; the review repeats absence at 09:40:19Z. | fix:44–45, fix:375 | Fix2 must re-check absence at its own capture and not reuse an older absence statement as current. | Run `ls phase5-results/c13-parity-ci-run.* phase5-results/ci` read-only at review time; require fix2's timestamp to match its claim. |
| **R4-7** | Number of raw job logs vs number of cells: "exactly 16 actual non-empty raw CI job logs" — confirm 16 jobs = 16 matrix cells and that red-leg files are inside the cell artifact, not separate jobs. | fix:261–263, fix:241–257 | State the 1 job ↔ 1 cell mapping and that the five red-leg files are artifact contents, not job logs. | Cross-check the workflow matrix (16 cells, one job id `parity`) and the artifact contents list. |

---

## 5. Ordered review checklist for fix2

1. Confirm fix2 exists, is timestamped, and states which prior rows/§1 sentences it supersedes (R4-5).
2. Resolve R1-1…R1-6 before reading A-rows: the raw jobs source must be named exactly once.
3. Check R2-1…R2-6 in §2.1, §3.1 and §3.3; checkout success and no-cross-origin redirects are the
   two most likely omissions.
4. Check R3-1…R3-6: one `N`, one budget formula, one JUnit algorithm.
5. Re-verify the live facts read-only (R4-1, R4-6): fresh UTC timestamp, current HEAD, newest
   `parity.yml` run on `phase5-parity`, and absence of the C13 evidence paths.
6. Verify no row still requires `workflow_run.run_attempt`; verify `ATTEMPT > 1` remains a hard stop.
7. Verify every fail-closed rule from the fix §5 is preserved (no exception or "warning" downgrade).
8. Confirm read-only: no credential use, no CI dispatch, no workflow/source/evidence/Git change.

---

## 6. Live facts at capture (recheck, do not copy forward)

- HEAD `0bd1886` at 09:44–09:46Z; branch `phase5-parity`; shared worktree.
- Newest parity observations in the reviewed documents: fix 09:35:03Z → run `50021707989` at
  `247412e…` queued; review 09:40:19Z → run `50022835593` at `a10cb349d3444e9e6f0ec408d0634701372550c6`
  queued. These are snapshots, not current state.
- `phase5-results/c13-parity-ci-run.json`, `phase5-results/c13-parity-ci-run.txt` and
  `phase5-results/ci/` absent at 09:44Z.
- No fix2 file (`*c13-capture-acceptance*fix2*`) on disk at 09:46Z.

**Read-only confirmation:** only this prep file was written; `git status --short phase5-results`
showed no change to any evidence path.