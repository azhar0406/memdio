# P5 C13 — no green Parity run and no C13 evidence record at HEAD `e1b9066` (s26)

**Task:** confirm, by read-only inspection, that no green `Parity` run and no C13 evidence record
exists for HEAD `e1b9066`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence or fixture
edit; no file inside the repo created or moved; no Git mutation; no CI dispatch; no benchmark. The
only network use was **nine unauthenticated, read-only GETs** to the public GitHub REST API (no token,
no credential, no write method); they are listed in §6. Local commands: `ls`, `find`, `stat`, `grep`,
`git rev-parse/status/ls-tree/log/rev-list` (all read-only).
**Capture:** 2026-12-17T13:41:17–13:42:07Z. **Repo:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only ` M status.md`
among tracked files.

---

## 0. Verdict

**CONFIRMED — both halves.**

- **No green Parity run exists.** The `Parity` workflow (`451454227`, `.github/workflows/parity.yml`)
  has **0 successful runs in its entire history** (`status=success` → `total_count: 0`). Exactly **two**
  runs have ever completed, and **both failed** (`50010370782` #2 at `dfdef82edec0`, 2026-12-17;
  `49016910869` #1 at `8a16badee49a`, 2026-12-12). The run at HEAD, **#31 `50034004995`**
  (`head_sha e1b9066412d4`, attempt 1, created/updated 10:41:32Z), is still **queued with no
  conclusion**: 8 of 16 jobs succeeded (all `ubuntu-latest`), 8 (`macos-latest`) are queued and never
  started.
- **No C13 evidence record exists at HEAD.** All four required records are absent — primary run JSON,
  its `.txt` sidecar, the `phase5-results/ci/<run-id>/` capture directory and the 16 `junit-*`
  archives — in the worktree, the Git tree at HEAD, every ref's history, every object reachable from
  any ref, and both preserved snapshots.

C13 therefore remains **NOT MET** and cannot be closed by any local edit.

---

## 1. What C13 requires (requirement basis)

| Source | Requirement |
|---|---|
| `plans/phase5-exit-criteria.md:17` | Criterion 13: "**CI parity matrix is green for every claimed target.**" Proof: `parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.** |
| `phase5-results/INDEX.md:23` | Row 13 evidence = `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`, marker **CI-ONLY**; `:50` lists c13 under "Entirely missing"; `:54` "CI-ONLY: c13 (needs `gh` on a machine that can run parity.yml)". |
| `plans/phase5-ci-evidence-plan.md:36` | `c13-parity-ci-run.json` = output of `gh run view <id> --json jobs,conclusion`, plus artifact `ci/<run-id>/matrix-jobs.json`. |
| `plans/phase5-ci-evidence-plan.md:66,70` | Evidence inventory lists `c13-parity-ci-run.json` and `ci/<run-id>/*.log` (raw CI logs). |
| `plans/phase5-ci-evidence-plan.md:85–87` | The **job list**, not a green checkmark, is the evidence: "the JSON dump … is the evidence". |
| `plans/work-p5-c13-capture-recipe-s24.md:12–16` | Deliverables: run JSON; `ci/<run-id>/matrix-jobs.json`; `ci/<run-id>/<job>.log`; `c13-parity-ci-run.txt` sidecar (commands, host, UTC, selected SHA/attempt, request manifest, hashes); plus raw response bodies/headers, workflow-at-SHA, archives, `artifact-inventory.json`, `requests.jsonl`. |
| `.github/workflows/parity.yml:13,35–37` | Matrix is `os: [ubuntu-latest, macos-latest]` × `python-version: ["3.11","3.12","3.13","3.14"]` × `rust: ["0","1"]` = **16 cells**; `fail-fast: false`. |
| `.github/workflows/parity.yml:213` | Per-cell artifact name `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` — the 16 archive names of R4. |

---

## 2. Half one — no green Parity run (live)

Repository `azhar0406/memdio`, workflow `Parity` = id **451454227**, path
`.github/workflows/parity.yml`, state **active**. The repository has exactly three workflows
(`CI` 307448051, `Parity` 451454227, `Rust` 448439663); there is **no second parity-named workflow**
that could hold a green run.

| Fact | Live value at 13:41Z | Endpoint |
|---|---|---|
| Parity runs, all branches, all time | **31** | `…/workflows/451454227/runs?per_page=1` → `total_count: 31` |
| Parity runs on `phase5-parity` | 31 (all rows list `head_branch=phase5-parity`) | `…/runs?per_page=100` → 31 rows; the `branch=phase5-parity` variant reports `total_count: 30` — a GitHub-side filter artifact, since the unfiltered page contains no other branch |
| Runs with `conclusion=success` | **0** | `…/runs?status=success&per_page=1` → `total_count: 0`, `workflow_runs: []` |
| Runs ever completed | **2** | `…/runs?status=completed&per_page=20` → `total_count: 2` |
| Completed run #2 | `50010370782`, `dfdef82edec0`, **failure**, 08:28:19Z → 12:36:36Z | same |
| Completed run #1 | `49016910869`, `8a16badee49a`, **failure**, 2026-12-12T19:34:12Z → 19:37:47Z | same |
| Tip run (at HEAD) | **#31 `50034004995`**, `head_sha e1b9066412d4`, attempt 1, **status `queued`, conclusion `null`**, created/updated 10:41:32Z | `…/actions/runs/50034004995` |
| Tip run jobs | 16 total: **8 `completed/success`** (all `ubuntu-latest`) + **8 `queued`, conclusion `null`** (all `macos-latest`) | `…/runs/50034004995/jobs?per_page=100` |

Consequences for the criterion's proof clause:

1. No run anywhere has `conclusion=success`, so no run can satisfy "identifies a successful run with
   all matrix jobs successful".
2. The tip run at `e1b9066` has **no conclusion**: the macOS half of the 16-cell matrix has not
   started. A queued run is not a green run, and the recipe forbids falling back to an older run
   (`plans/work-p5-c13-capture-recipe-s24.md:26`: "If it is queued … stop. Never fall back to an
   older green run.").
3. Neither completed run is at `e1b9066` (`dfdef82…`, `8a16bad…`), so even the failures are not
   evidence for this HEAD.

This is consistent with the earlier local captures: `plans/work-p5-c13-run-check-s26.md:23,51`
(13:16Z: #31 queued; no success for `e1b9066412d4`), `plans/work-p5-c13-ci-status-s26.md:58–61,100–104`
(12:56Z: 8/8 ubuntu success, 8/8 macOS queued, no conclusion) and
`plans/work-p5-c13-run-verify-s26.md` (§2 rows 2, 7, 11 — queued run and `parity_success.json`
`total_count 0` re-verified live at 13:16Z). My 13:41Z reads show **no change** since those captures.

---

## 3. Half two — no C13 evidence record at HEAD

Expected paths (runtime values `<run-id>`, `<os>`, `<py>`, `<rust>`):

| # | Record | Expected path(s) |
|---|---|---|
| R1 | Primary run/job JSON | `phase5-results/c13-parity-ci-run.json` |
| R2 | Human-readable sidecar | `phase5-results/c13-parity-ci-run.txt` |
| R3 | Full run capture directory | `phase5-results/ci/<run-id>/` containing `matrix-jobs.json`, `matrix-jobs.headers`, `matrix-jobs.page-meta.json`, `selection.json`, `requests.jsonl`, `response-sha256.json`, `artifact-inventory.json`, `workflow-at-<sha>.yml`, 16 `<job>.log`, `artifacts/<name>/` |
| R4 | Per-cell JUnit archives (16) | `junit-<os>-py<ver>-rust<n>` for `os ∈ {ubuntu, macos}`, `py ∈ {3.11,3.12,3.13,3.14}`, `rust ∈ {0,1}` |

Absence checks, all negative:

| Check | Command (read-only) | Result |
|---|---|---|
| Worktree — primary files and any matrix/junit record | `find . -path ./.git -prune -o \( -iname 'c13-parity-ci-run*' -o -name 'matrix-jobs.json' -o -iname 'junit-*' -o -name 'junit.xml' \) -print` | **0 hits** |
| Worktree — any capture directory named `ci` | `find . -path ./.git -prune -o -type d -name ci -print` | **0 hits** |
| Git tree at HEAD | `git ls-tree -r --name-only HEAD \| grep -iE 'c13-parity-ci-run\|matrix-jobs\.json\|/ci/[^/]+/\|junit'` | **0 lines** |
| Any ref's history (path filter) | `git log --all --oneline -- 'phase5-results/c13-parity-ci-run*' 'phase5-results/ci/*' '*matrix-jobs.json'` | **0 commits** |
| Every object reachable from any ref | `git rev-list --all --objects \| grep -iE 'c13-parity-ci-run\|matrix-jobs\.json\|junit-'` | **0 objects** |
| `phase5-results/` contents | `ls phase5-results \| wc -l` → 45; no entry matches `c13` or `ci` | **absent** |
| `phase5-results/` cleanliness | `git status --porcelain -- phase5-results` | **empty** (no untracked local capture either) |
| Preserved snapshots | same `find` covers `phase5-results/source-snapshot-s24/` and `source-snapshot-final-s24/` | **0 hits**; the only `*c13*` paths under the snapshots are copies of plan documents (`plans/work-p5-c13-*.md`, `plans/review-p5-c13-*.md`), not evidence records |

Earlier records agree: `plans/work-p5-c13-capture-acceptance-fix-s24.md:375` recorded
`phase5-results/c13-parity-ci-run.json`, `…txt` and `phase5-results/ci/` **absent at
2026-12-17T09:35:03Z**; `plans/work-p5-c13-blockers-s26.md:75` counts "0 of the 4 concrete required
C13 evidence records"; `plans/work-p5-c13-evidence-absent-s26.md` (13:34Z) reaches the same four-way
absence by worktree, index, all-ref history and snapshot checks.

---

## 4. Why this cannot be closed locally

- The criterion is **CI-ONLY** (`phase5-results/INDEX.md:23,54`); the evidence is a job list produced
  by GitHub Actions on runners this host does not control, and the recipe's Stage B additionally
  requires an approved read-only Actions credential for real job logs
  (`plans/work-p5-c13-capture-recipe-s24.md:18`).
- `gh` is not installed on this host (`plans/work-p5-c13-blockers-s26.md`: "`gh` on host — absent
  (`which gh` empty)"), so the evidence command in the criterion cannot be run in its `gh` form here;
  the recipe supplies `curl` equivalents.
- Push/tag/release are **NOT AUTHORIZED** (`decisions.md:62`), so no agent may push to produce a run;
  the existing tip run was created by an earlier push event (`event=push` at 10:41:32Z) and cannot be
  re-triggered from here.
- A second prerequisite is external to this host: the macOS matrix legs must actually be scheduled.
  At capture all 8 macOS jobs of run #31 were still queued after ~3h00m (10:41:32Z → 13:41Z).

---

## 5. Exact closing condition (quoted from the records)

C13 turns MET only when **all** of the following hold:

1. The newest `Parity` run at the approved SHA (here `e1b9066412d4…`) is `completed` with
   `conclusion=success`, `event=push`, `head_branch=phase5-parity`
   (`plans/work-p5-c13-capture-recipe-s24.md:26`).
2. All **16** matrix jobs are `success`, with no target silently dropped
   (`plans/phase5-exit-criteria.md:17`; `.github/workflows/parity.yml:35–37`).
3. The four records R1–R4 above exist with the recipe's required contents and hashes
   (`plans/work-p5-c13-capture-recipe-s24.md:12–16,107`), on fresh paths — the recipe stops if any
   final path pre-exists (`:128`).
4. A review approves the capture; contract-only approvals do not close C13
   (`phase5-results/INDEX.md:23`; `plans/work-p5-evidence-map-s26.md`).

None of these can be produced without a green run, and no green run exists.

---

## 6. Network methods used (read-only, unauthenticated) and scratch artifacts

Nine GETs, `Accept: application/vnd.github+json`, no `Authorization` header, no request body, no
`POST/PATCH/PUT/DELETE`. Base: `https://api.github.com/repos/azhar0406/memdio`.

```text
/actions/workflows?per_page=100
/actions/workflows/451454227/runs?per_page=1
/actions/workflows/451454227/runs?per_page=100
/actions/workflows/451454227/runs?status=success&per_page=1
/actions/workflows/451454227/runs?status=completed&per_page=20
/actions/workflows/451454227/runs?branch=phase5-parity&per_page=5
/actions/workflows/451454227/runs?branch=phase5-parity&status=completed&per_page=5
/actions/runs/50034004995
/actions/runs/50034004995/jobs?per_page=100
```

All returned HTTP 200.
Response bodies were written outside the repo:

| File | Size | UTC | sha256 (16 hex) |
|---|---:|---|---|
| `/home/node/tmp/opencode/p5c13-ev/workflows.json` | 1,628 B | 13:41:33 | `b094b06d90a6ce3b` |
| `…/runs5.json` (branch, 5 runs) | 73,332 B | 13:41:17 | `874fb0c63b79a324` |
| `…/all1.json` (workflow, 1 run) | 14,694 B | 13:41:58 | `376883b2529936ea` |
| `…/succ.json` (status=success) | 50 B | 13:41:23 | `52d589da93373d1e` |
| `…/completed-all.json` / `completed5.json` | 29,401 B | 13:41:24 / 13:41:59 | `59a11836e0b71ecc` |
| `…/run31.json` | 13,740 B | 13:41:34 | `fc3ba6dbf509212b` |
| `…/run31-jobs.json` | 51,720 B | 13:41:34 | `cdfc263c51f16262` |
| `…/all100.json` (workflow, 100-per-page) | 454,799 B | 13:43:09 | `39b57fae5bda3081` |

These are **scratch API bodies, not evidence of record**: they live outside `phase5-results/`, carry
no evidence header, are not reviewed, and cannot be cited as the C13 capture.

---

## 7. Time-scoping and residual risk

- **Run state is time-scoped.** Run #31 was queued at 13:41Z; it may conclude later. A later
  `success` conclusion would change half one of this verdict and make capture possible — but it would
  not create the evidence records, which require an authorized capture commit. A later `failure`
  conclusion changes nothing here. The live readings above supersede the 12:56Z and 13:16Z captures
  and agree with them.
- **The evidence-record absence is a repository fact** bound to `e1b9066`; it can only change by a
  later commit that adds R1–R4, which does not exist in any ref today.
- Counts: 31 Parity runs total, **all 31** with `head_branch=phase5-parity`; 2 completed, 0 successful.
  The `branch=` filter's `total_count: 30` disagrees with its own unfiltered page (31 rows, none on
  another branch); that is a filter artifact, not a missing or foreign-branch run.

---

## 8. Read-only statement

Only `plans/work-p5-c13-ci-evidence-s26.md` was written inside the repo. Nothing else in the repo was
created, modified or moved; no Git mutation; no CI dispatch, push, workflow edit, credential use or
benchmark. Scratch JSON lives only under `/home/node/tmp/opencode/p5c13-ev/`. Every figure is a
point-in-time reading on a worktree that other sessions are writing to continuously.
