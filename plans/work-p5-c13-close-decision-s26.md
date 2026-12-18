# P5 C13 — closure decision: options, evidence and authority (s26)

**Task:** summarize the C13 closure decision, the options, the evidence and the decision
authority, with exact citations.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no benchmark. The only network calls are two unauthenticated GitHub API GETs (status
polling, no mutation, no secrets read or printed).
**Cutoff:** 2026-12-17 **14:46:33–14:47:40Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Snapshot trees excluded; point-in-time
census.

## 1. The criterion and its evidence contract

`plans/phase5-exit-criteria.md:17` — criterion **13**: "**CI parity matrix is green for every
claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 ×
`MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful
run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark
host.**" `phase5-results/INDEX.md:23` (row 13): the only **CI-ONLY** criterion; expects
`c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` via `gh run view <id> --json jobs`.
**No green Parity run has ever existed** — 31 runs, 0 successes (`status.md:1494`, 14:41Z,
independently reproduced); all four C13 evidence records are missing (`plans/work-p5-c13-blockers-s26.md`).

## 2. Live CI state at this cutoff (the decision's factual basis)

| Probe | Result |
|---|---|
| `GET /repos/azhar0406/memdio/actions/runs/50034004995` @14:47:27Z | **`queued`, conclusion `null`**, head `e1b9066`, created `2026-12-17T10:41:32Z` → **~4 h 06 m queued** at the pushed tip; still the newest queued Parity run (its successor dispatches did not overtake it) |
| queued runs repo-wide | **47** total queued, **27 Parity** queued — hosted macOS backlog unchanged as the binding constraint |
| unauthenticated API budget | `core` **31/60** remaining, resets `1797519382` (hourly). At 14:07:47Z this session had observed 0/60; partial recovery by 14:47Z. A8's approved `Actions: read` credential (5 000 req/h) remains the structural fix (`work-p5-c13-blockers-s26.md` gate **A11**: Stage B needs ≥ 25+N, N ≥ 34 — impossible unauthenticated) |

Review census re-checked at 14:47:40Z: **17 C13 reviews — 5 APPROVED / 12 CHANGES_REQUESTED;
latest verdict still `review-work-p5-c13-artifact-names-fix-s25.md` CHANGES_REQUESTED
(14:10:25Z)**; nothing newer. The matrix-contract audit itself is approved
(`review-work-p5-c13-workflow-audit-fix-s25.md` APPROVED 13:37:39Z), so the *capture plan* is
sound — what is missing is a green run and the approved credential to capture it.

## 3. Closure gates (from `plans/work-p5-c13-blockers-s26.md:42–79`)

**A1** approved 40-hex `EXPECTED_HEAD_SHA` — UNMET (the 10:41 pair sits on `e1b9066` but no
SHA approval is recorded); **A2/A3/A7** completed-success run, 16 unique success jobs, one
unexpired `junit-*` per cell — UNMET (run queued, unconcluded; macOS jobs unscheduled);
**A4** workflow-at-SHA contract re-check — PENDING; **A8** separately approved read-only
`Actions: read` credential + safe probes — UNMET (`gh` absent on host; unauthenticated budget
insufficient); **A11** rate budget ≥ 25+N before Stage B — UNMET (structurally). After A2–A4/A7/A8
pass, evidence capture + review is fully specified by the approved acceptance chain
(`work-p5-c13-capture-acceptance-fix3-s24.md`, verified by
`review-work-p5-c13-capture-acceptance-fix3-verify-prep-s24.md` APPROVED 11:40:55Z).

## 4. Options and decision authority (exact, from `plans/work-p5-c13-unblock-options-s26.md:42–64`)

| # | Option | Authority |
|---|---|---|
| **O1** | Wait for macOS backlog drain; poll `GET /actions/runs/50034004995` ≤ 1/h; on completion re-check A2–A4 then A7–A8 | **worker-executable** (read-only GET); final execution still needs O3 |
| **O2** | Cancel stale queued Parity runs (10:36–10:41 pairs, older) to clear the queue head (`POST …/runs/<id>/cancel`) | **USER-ONLY** — mutating remote call; even with a credential, cancel = write + authorization |
| **O3** | Grant the read-only Actions credential (fine-grained PAT / App install scoped `Actions: read` on `azhar0406/memdio`, delivered via env-server) → satisfies A8, makes A11 satisfiable | **USER-ONLY** (secret handling; "separately approved" per the brief); execution after grant: worker |
| **O4** | `workflow_dispatch` a fresh Parity run at the approved SHA after O2 (`parity.yml:6` trigger exists); re-approve A1 against any newer tip | **USER-ONLY** (write scope + A1 SHA-approval decision) |
| **O5** | Self-hosted macOS runner on the Mac Mini; edit `parity.yml:30/35` labels — changes what the "macOS" claimed target *means*, needs a recorded ruling | **USER-ONLY approval**; worker performs the edit afterwards |
| **O6** | Recorded **exception** instead of green CI (decisions.md entry + evidence note "accepted known gap") if backlog doesn't drain before release planning | **USER-ONLY** — criterion 13 and the C4 gate reserve exceptions to the user; precedent `v1797482345` + standing conditional `decisions.md:156` ("the implementer must report back before any exception is recorded") |

**Recommended sequence** (`work-p5-c13-unblock-options-s26.md:59–64`): O3 now → O2 cancellations →
O1/O4 at the approved SHA → O5/O6 only as user fallbacks.

## 5. Authority framework (where the ruling must be recorded)

`decisions.md:3–4`: rulings recorded with vote tallies where a technical vote was held; **user
rulings marked USER**. Precedents that bound this decision: D-001 "Awaiting USER ruling …
**Supervisor does not infer this**" (`:14–18`); destructive remote resources need USER approval
(`:33`); D-005 shows OPEN items explicitly tagged "user approval needed" (`:41`). C13
concrete-actions (cancel/dispatch/credential/runner/exception) are **all mutating or secret- or
meaning-changing** — hence **the closure decision is the user's**; the supervisor's admissible
scope is recording the ruling (or the O6 exception), and the review chain's scope is approving
captured evidence once a green run exists. **No C13 entry exists in `decisions.md` at this
cutoff** (grep: 0 hits) — nothing to overturn; the decision is simply un-made.

## 6. Bottom line

**C13: NOT APPROVED / BLOCKED on live infrastructure (macOS hosted-runner backlog), closure
decision = USER, and no ruling is recorded yet.** Evidence of record today: zero (contract rows
in `INDEX.md:23`; 31 runs / 0 success; run 50034004995 queued ~4 h at the tip; 27 Parity runs
queued ahead/in flight; unauthenticated budget 31/60 structurally insufficient). The capture and
review machinery is fully approved and waiting (chain verified 11:40:55Z; matrix contract
approved 13:37:39Z; only the 14:10:25Z artifact-names CR is outstanding, a documentation fix).
Minimal path to closure: user grants O3 (credential), exercises O2/O4 (cancel + dispatch at
`e1b9066` or newer approved SHA), the chain captures 4 evidence records, reviewers approve, the
supervisor records criterion-13 approval; the fallback if the backlog never drains is O6, an
explicit USER exception entry. Nothing was inferred as a verdict; none was created here.

## 7. Read-only compliance

Commands: `date`, `git rev-parse`, `sed`, `grep`, `stat`, `ls`, `curl` (2 GETs), `python3`
(JSON field extraction, no writes). Only this file written; no Git mutation, no benchmark, no
secrets touched.
