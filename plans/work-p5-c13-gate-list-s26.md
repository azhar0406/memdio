# WORK — P5 C13 A1–A11 gate status verification (s26)

**Task:** verify the A-gate statuses in `plans/work-p5-c13-blocker-facts-s26.md` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. GitHub access was
unauthenticated `curl` GET only (no token, no credential read, no mutation, no workflow dispatch).
No source, plan, decision or evidence file was edited; no Git-mutating command; no benchmark.
Temporary API captures were written under `/tmp/opencode/` only.

**Capture:** 2026-12-17T14:13:03–14:13:54Z UTC (API `date` headers 14:13:16–14:13:18Z) ·
repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Gate universe:** both `work-p5-c13-blocker-facts-s26.md` and its source
`work-p5-c13-blockers-s26.md:42–48` define **seven** gates — **A1, A2, A3, A4, A7, A8, A11**. There
are no A5, A6, A9 or A10 entries in either file; "A1–A11" denotes this numbered set, not eleven
defined gates.

## 1. Gate-by-gate live verification

| Gate | Source status | Live result at 14:13Z | Status |
|---|---|---|---|
| **A1** | UNMET — `e1b9066` pushed tip, no approved 40-hex `EXPECTED_HEAD_SHA` | HEAD = `origin/phase5-parity` = `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (40 hex). `EXPECTED_HEAD_SHA` occurs only as requirement text in plans (e.g. `capture-acceptance-fix-s24.md:59,325`), never assigned a value. | **UNMET ✓** |
| **A2** | UNMET — newest `parity.yml` run not green; 31 runs / 0 success | Fresh GET: `total_count=31`, conclusions **29 × null + 2 × failure = 0 success**; newest `50034004995` @`e1b9066` still `queued`/null (created/updated 10:41:32Z). Approved audit `phase5-ci-workflow-audit.md:91` still records old run `49016910869` failing 16/16 at `Golden vector check`. | **UNMET ✓** |
| **A3** | UNMET — 16 jobs, 8 success / 8 queued | Fresh GET `/actions/runs/50034004995/jobs`: `total_count=16`, **8 × completed/success (Ubuntu), 8 × queued (macOS)**, attempt 1 — exact match. | **UNMET ✓** |
| **A4** | PENDING — no selectable run for workflow-at-SHA check | No green/completed run at `e1b9066`; nothing selectable. | **PENDING ✓** |
| **A7** | UNMET — "queued, unconcluded run lists no artifacts" | Fresh GET `/actions/runs/50034004995/artifacts`: **`total_count=8`** — eight unexpired `junit-*` artifacts (one per completed Ubuntu cell), `expired=false`, `expires_at=2026-12-24`. The gate remains **UNMET** (16 cells required, only 8 present), but the source's supporting statement "lists no artifacts" is **now stale/incorrect** — see §2. | **UNMET ✓ (reason stale)** |
| **A8** | UNMET — no approved read-only credential/probe | `which gh` empty; `GH_TOKEN`/`GITHUB_TOKEN` unset; only anonymous curl used; no approved Actions-read credential on file. | **UNMET ✓** |
| **A11** | UNMET (structurally) — `remaining ≥ 25 + N`, N ≥ 34, impossible unauthenticated | Rule confirmed (`artifact-checklist-s24.md:30`; `capture-acceptance-fix-s24.md:292,335`; `blockers-s26.md:48`): N = 34 + S + R, 60/h shared anonymous bucket, ≥59 needed before Stage B. At this capture the bucket had **45 → 40 remaining** (not exhausted), so the source's momentary "exhausted" observation is time-scoped; the structural UNMET conclusion stands with no authenticated credential. | **UNMET ✓ (observation time-scoped)** |

## 2. New finding — A7 artifacts have appeared since the source capture

The source report (`:26,43`) reasoned: "a queued, unconcluded run lists no artifacts; 7-day
retention means the capture window opens and expires the moment a green run lands." At 14:13Z the
run is still `queued`, yet **8 junit artifacts exist**, created 10:42:53–10:43:36Z, each
`expired=false`, `expires_at=2026-12-24T10:42:53Z…10:43:36Z`:

`junit-ubuntu-latest-py3.11-rust0` (6,825 B), `-py3.11-rust1` (3,514), `-py3.12-rust0` (3,516),
`-py3.12-rust1` (3,513), `-py3.13-rust0` (3,502), `-py3.13-rust1` (3,485), `-py3.14-rust0` (3,494),
`-py3.14-rust1` (3,510). No macOS artifacts exist (those 8 jobs are still queued).

Therefore A7's **status** (UNMET — not exactly one unexpired `junit-*` per 16 cells) is unchanged,
but its **rationale** is now wrong: artifacts can exist before run conclusion, and the 7-day window
opened at ~10:43Z on 2026-12-17 and closes ~2026-12-24. This report records the correction; the
source files were not edited.

## 3. Other source claims — all reproduce

- **Local evidence absence**: `c13-parity-ci-run.json`, `c13-parity-ci-run.txt`, and `phase5-results/ci/`
  are all absent; `find phase5-results -maxdepth 1 -iname '*c13*'` → 0 hits.
- `phase5-results/INDEX.md:23` marks c13 **CI-ONLY**, `:50` lists it among "Entirely missing (5)",
  `:54` repeats CI-ONLY.
- `plans/phase5-ci-evidence-plan.md:36,66,85–87` remains job-list proof, not a green checkmark;
  runbook `work-p5-c13-ci-capture-runbook-s24.md:24` says "C13 is not captured yet".
- `plans/phase5-ci-workflow-audit.md` is tracked and clean; `:91` and `:194` support the source's
  §4 "failed 16/16 at Golden vector check" vs "step succeeded 16/16" distinction.
- The source's §2 statement that A2/A3/A7 could not be independently re-measured due to an
  exhausted rate bucket held **at its capture time**; this task re-measured all three live
  (bucket 45→40 remaining) with the result above.

## 4. Verdict

All seven defined gate **statuses** still hold: A1/A2/A3/A7/A8/A11 **UNMET**, A4 **PENDING**, so C13
remains NOT MET. Two supporting statements are time-scoped and now stale: A7's "no artifacts"
(eight unexpired Ubuntu junit artifacts now exist) and A11's "bucket exhausted" (now 40 remaining).
No defect in gate status, no source change, no test run.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-gate-list-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.
