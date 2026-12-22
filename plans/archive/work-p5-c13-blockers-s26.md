# P5-C13-BLOCKERS-S26 — C13 evidence presence & unmet capture prerequisites (session 26)

**Task:** audit the presence of the required C13 evidence files and list the capture
prerequisites that remain unmet at HEAD.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no `git add`,
`commit`, `push`, `tag`, `checkout`, `restore` or fetch; no credential was read or used; no
benchmark. Five **unauthenticated** GitHub GETs were made (§3); they consumed 3 of the
per-hour anonymous core bucket (43 → 40, reset 13:55:53Z) and are the only side effect.
**Capture:** 2026-12-17 ~13:12–13:16Z · branch `phase5-parity` · HEAD `e1b9066` (= local
`origin/phase5-parity` ref; no fetch performed) · Debian GNU/Linux 12, x86_64 · `gh` not
installed.

## 1. Required C13 evidence — presence audit

The requirement set is `plans/phase5-ci-evidence-plan.md` (row 13, lines 36, 66, 85–87) as
operationalised by the approved capture chain
(`work-p5-c13-capture-acceptance-s24 → fix → fix2 → fix3` + `work-p5-c13-capture-recipe-s24`
+ `work-p5-c13-ci-capture-runbook-s24` + `work-p5-c13-artifact-checklist-s24`).

| Required C13 artifact | Defined by | Present at capture? |
|---|---|---|
| `phase5-results/c13-parity-ci-run.json` (`gh run view <id> --json jobs,conclusion`) | evidence plan :36, :66 | **MISSING** |
| `phase5-results/c13-parity-ci-run.txt` (human-readable companion) | runbook :59, :207; recipe §7.1 `:128` | **MISSING** |
| `phase5-results/ci/<RUN_ID>/` capture directory (job dump proving all 16 matrix cells — "the job list, not a green checkmark" — artifact listing, per-cell `junit.xml` + `pytest-logs/`, red-leg JUnit for the ubuntu-py3.11-rust0 cell, probe records) | evidence plan :36 (`ci/<run-id>/matrix-jobs.json`), :85–87; runbook :207 | **MISSING** — `phase5-results/ci/` does not exist |
| 16 × `junit-<os>-py<ver>-rust<n>` archives (2 OS × 4 Python × 2 rust), hashed before extraction | runbook / checklist §3 | **MISSING** |
| failure-only `parity-failure-*` archives, inventoried if any exist | checklist §1 | N/A (run never concluded; none can exist yet) |
| Evidence headers: exact command line, tool versions, host OS, UTC timestamp | evidence plan :35, :65, :73–75 | N/A — no file to head-check |

Search basis: `find phase5-results -maxdepth 1 -iname '*c13*'` → **0 hits**; `ls phase5-results/ci`
→ no such directory. The only `*c13*` paths under `phase5-results/` are plan-document copies
inside `source-snapshot-final-s24/tree/` — snapshots of `plans/`, not evidence. The runbook itself
states the same baseline (line 24: "**C13 is not captured yet.**").
`phase5-results/INDEX.md` row 13 points at `work-p5-c13-access-s23.md` for the capture, confirming
no C13 evidence row of record exists.

## 2. Capture prerequisites (acceptance gates) still unmet at HEAD

Gates per the governing acceptance chain; statuses observed in this audit (§3) or on disk.

| Gate | Requirement | State at capture | Why |
|---|---|---|---|
| **A1** | approved 40-hex `EXPECTED_HEAD_SHA` | **UNMET** | `e1b9066` is the pushed tip (local remote ref; API confirms the newest Parity run targets `e1b9066`), but no capture-scope approval of the SHA for C13 exists in any plan file. |
| **A2** | newest `parity.yml` run on `phase5-parity` is **completed / success / push** at that SHA | **UNMET** | Run `50034004995` (attempt 1, created 10:41:32Z) is still **queued** ~2.5 h later: 8 jobs `completed/success` (all Ubuntu), 8 jobs `queued` (all macOS). Repo-wide: 31 Parity runs, **0** with `success`; the only completed run, `49016910869` on `8a16bad` (Dec 12), **failed** 16/16 at the Golden-vector check (`plans/phase5-ci-workflow-audit.md`, approved). |
| **A3** | `/actions/runs/<id>/attempts/<n>/jobs`: 16 unique, all completed/success, ids/attempt/SHA consistent | **UNMET** | Count is correct (16) but 8 are queued; not evaluable to green until A2 holds. `ATTEMPT > 1` hard stop not yet triggered (attempt 1). |
| **A4** | workflow-at-run-SHA contract matches the 16-cell matrix + always/failure artifact rules | **PENDING** | Re-check requires the selected run; nothing selectable. |
| **A7** | artifact listing: exactly one unexpired `junit-*` per cell, `expires_at` future, linkage fields | **UNMET** | A queued, unconcluded run lists no artifacts; 7-day `retention-days` means the capture window opens *and expires* the moment a green run lands. |
| **A8** | separately approved read-only `Actions: read` credential + successful safe probe of one archive + one raw job log | **UNMET** | `gh` not installed on this host; only anonymous curl used. No token on file is recorded as approved for Actions read. Runbook: **Stage B is blocked** until this passes. |
| **A11** | before Stage B: `remaining ≥ 25 + N` (N = 34 + S + R, probes included) **and** ≥ 20 | **UNMET (structurally)** | N ≥ 34 ⇒ ≥ 59 requests needed *before* spend; the anonymous class tops out at 60/h **shared per-IP** (40 left at 13:15Z). An authenticated credential is required; the probe-spend ambiguity recorded by `work-p5-c13-ci-capture-runbook-verify-fix-s24.md` (:21–23) remains unresolved and must not be "solved" by subtraction. |

Cross-cutting blockers, in dependency order:
1. **A green Parity run at HEAD does not exist.** All 8 macOS jobs of `50034004995` (and of the
   identical earlier run `50033704164` on `e97064c`) never started; hypothesis (unverified,
   per `work-p5-c13-ci-status-s25.md`): macOS runner backlog. Until one cell per matrix completes,
   every downstream gate is unreachable — C13 stays NOT MET through no fault of the capture plan.
2. **No approved credential + probe** (A8): with it, A11 becomes satisfiable and Stage B (the
   16-archive download) becomes possible; without it, the audit host can only observe.
3. **Unresolved recorded facts to reconcile at capture:** duplicate/unresolved job ID
   `154171446982` (`work-p5-c13-jobid-raw-facts-s24.md`), and the s24-era run attribution
   conflicts that the fix chain documented.
4. **Time pressure once green:** 7-day artifact retention (checklist §1) — the runbook §2–§3
   sequence must execute within the same week the green run lands.

## 3. Live CI snapshot taken in this audit (unauthenticated, 5 GETs)

| Observation | Value |
|---|---|
| Parity runs (`workflow=parity.yml`, `per_page=3`) | `total_count=31`; top 3 all **queued / conclusion null**: `50034004995` @`e1b9066` (10:41:32Z), `50033704164` @`e97064c`, `50033184282` @`f206b1b` |
| Run `50034004995` detail | `status=queued`, attempt 1, created=updated=`2026-12-17T10:41:32Z` |
| Its jobs | `total_count=16`; **8 × completed/success**, **8 × queued** (the queued set is the macOS half — matches the 10:41 s25 snapshot) |
| Anonymous rate budget | 43 → **40** core remaining during this audit, reset 13:55:53Z |
| `gh` on host | absent (`which gh` empty) — the `gh run view` form of the evidence command needs `curl` equivalents, which the recipe already supplies |

## 4. Bottom line

- **Presence:** 0 of the 4 concrete required C13 evidence records exists; C13 remains NOT MET.
- **Unmet prerequisites:** A1 (SHA approval), A2/A3/A7 (no green run — macOS jobs unscheduled),
  A4 (pending), A8 (credential + probes), A11 (rate budget — structurally impossible
  unauthenticated). The single external dependency is a completed green Parity run at HEAD,
  after which A7/A8/A11 execution is fully specified by the approved chain.

## 5. What this task did not do

No file edits anywhere (this report is the only write); no git mutation or fetch; no credential
read, no authenticated call; no benchmark or test run; no verdict re-derivation; no dispatch or
re-run trigger.
