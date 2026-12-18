# P5 C13 — unblock options for CI evidence (session 26)

**Task:** lay out the concrete options to obtain criterion-13 CI evidence, marking what is
user-only, with gate citations.
**Mode:** READ-ONLY — only this file written; no source/decision/evidence edit, no Git mutation
or fetch, no credential read or used, no benchmark, no remote mutation (GETs only, 6 total).
**Capture:** 2026-12-17 **13:48–13:58Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Remote: `azhar0406/memdio`
(`git remote -v`). Anonymous GitHub budget is shared per IP: exhausted (0/60) at 13:48:45Z,
window reset 13:55:53Z → 49 remaining at 13:57Z.

## 1. Gate obligations being unblocked (citations)

- **Criterion 13** (`plans/phase5-exit-criteria.md:17`): "CI parity matrix is green for **every
  claimed target**" — `.github/workflows/parity.yml` matrix **Ubuntu and macOS × Python
  3.11–3.14 × `MEMDIO_USE_RUST` 0/1** (16 cells; `parity.yml:13,30,35–36`).
- **Acceptance gates A1–A11** (`plans/work-p5-c13-blockers-s26.md:42–48`, approved chain in
  `work-p5-c13-capture-acceptance-fix2-s24.md`): A1 approved 40-hex `EXPECTED_HEAD_SHA`; A2
  newest `parity.yml` run on `phase5-parity` completed/success/**push** at that SHA; A3 jobs
  endpoint: 16 unique, all completed/success, ids/attempt/SHA consistent; A4 workflow-at-SHA
  contract check; A7 one unexpired `junit-*` artifact per cell with linkage fields; A8 a
  **separately approved read-only `Actions: read` credential** + safe probes of one artifact and
  one raw job log; A11 rate budget ≥ 25 + N and ≥ 20 before Stage B.
- **Blocking findings** (`work-p5-c13-blockers-s26.md:51–55, 67–70`): no green Parity run has
  ever existed (31 runs, 0 success); run `50034004995` @`e1b9066` queued since 10:41:32Z with
  8 Ubuntu cells success / 8 macOS cells queued (macOS runner backlog); no credential; anonymous
  budget structurally insufficient for Stage B (A11).

## 2. Live state at this capture (re-checked, read-only)

| Probe | Result @ 13:57:22Z |
|---|---|
| Run `50034004995` | `status=queued`, `conclusion=null`, **`updated == created == 10:41:32Z`** — no scheduling movement in 3 h 16 m; attempt 1; event `push`; sha `e1b9066` |
| Its jobs | 16 total: **8 completed/success** (runners "GitHub Actions 10000015xx") + **8 queued** with **no runner assigned** — unchanged from the 10:41 and 13:15 snapshots |
| Repo-wide queue | `status=queued` **total_count = 50** runs, including three consecutive pushes (`e1b9066` 10:41:32, `e97064c` 10:39:50, `f206b1b` 10:36:51 — two runs per push: `parity.yml` + `rust.yml`) |
| Anonymous rate | 49/60 after reset 13:55:53Z |

Interpretation: the macOS backlog is not one stuck run but a **queue of 50 runs**; each new push
(adds two runs, at most 8 cells of which complete) makes C13 evidence *further* away on the
macOS half while Ubuntu cells of the newest run already pass.

## 3. Options (concrete), with authority class

| # | Option | Concrete steps | Authority |
|---|---|---|---|
| **O1** | **Wait for the macOS backlog to drain**, then execute the approved acceptance chain against run 50034004995 (or its successor at a re-approved SHA) | poll `GET /actions/runs/50034004995` ≤ once/h; on `completed`: re-check A2–A4, then A7–A8 with credential (see O3); record evidence | polling: **worker-executable** (read-only GET); final execution also needs O3 |
| **O2** | **Cancel stale queued runs** so the newest Parity run reaches the head of the queue | `POST /repos/azhar0406/memdio/actions/runs/<id>/cancel` for superseded queued runs (the 10:36–10:41 pairs and older), keeping only the run(s) at the approved SHA | **USER-ONLY**: a mutating remote call; no credential exists on this host, and even with one, cancel = write access + authorization decision |
| **O3** | **Grant the read-only Actions credential (A8)** | create a fine-grained PAT / GitHub App installation scoped to `Actions: read` on `azhar0406/memdio` only, deliver via the env-server helper; worker then probes one artifact + one raw log (`work-p5-c13-blockers-s26.md` A8) and runs Stage B with 5 000 req/h budget, satisfying A11 | **USER-ONLY** (credential creation/delivery is a secret-handling act; the brief requires a *separately approved* credential). Execution after grant: worker |
| **O4** | **`workflow_dispatch` a fresh Parity run at the approved SHA** after O2 shrinks the queue | `POST /repos/…/actions/workflows/parity.yml/dispatches` with `ref=phase5-parity`, then A1 re-approved against any newer tip (`parity.yml:6` shows the trigger exists) | **USER-ONLY** (write scope + the A1 SHA-approval decision) |
| **O5** | **Self-hosted macOS runner (the Mac Mini) to escape the hosted backlog** | register a runner on the Mac Mini for a dedicated label; edit `parity.yml:30/35` (`runs-on` labels); the edit is a source change with its own review + push | **USER-ONLY approval** (runner registration is repo/infra write; editing the matrix changes what the criterion-13 "macOS" claim means — e.g. `macos-latest` → self-hosted arm64 — so the wording of the *claimed target* needs a recorded ruling; a later worker task performs the file edit) |
| **O6** | **Recorded exception instead of green CI**, if the backlog does not drain before release planning | a `decisions.md` entry (user ruling, per the precedent of `v1797482345` and the standing conditional at `decisions.md:156`: "the implementer must report back before any exception is recorded") + a Phase-5 evidence note stating C13 is an accepted known gap with this report as evidence | **USER-ONLY** (an exception is exactly what criterion 13 and the C4 gate language reserve for the user) |

**Not options:** pushing a new commit to "refresh" the queue (adds two more queued runs; worsens
the backlog; also a git mutation, forbidden here); re-running failed jobs (there are none — the
jobs are queued, not failed); reading `.env`/keys (forbidden).

## 4. Sequencing recommendation (no authority implied)

1. **O3 now** (credential) — without it, nothing else produces *evidence-grade* artifacts even
   when cells pass (A8/A7/A11 stay UNMET).
2. **O2 cancel** the 10:36–10:41 stale pairs and any further queued runs below the newest
   `parity.yml` run at the approved SHA.
3. Then **O1** (drain watch) or **O4** (fresh dispatch) at the approved SHA.
4. **O5/O6** only as user choices if 1–3 do not yield a green 16/16 within the planning window.

Every option preserves A1's rule: the SHA is approved *explicitly and freshly* at execution
time; `e1b9066` is the current tip (verified 13:48Z) but a newer push would require a new A1.

## 5. Compliance

Commands used: `git remote -v`, `git config`, `curl` GETs on api.github.com (runs, jobs,
queue, rate_limit; ≤ 6 requests, no writes), `sed`/`grep`/`awk` reads of the cited files,
`python3` JSON field extraction. No git mutation/fetch, no credential used, no benchmark.
