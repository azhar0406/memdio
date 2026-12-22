# WORK — P5 criterion 13 evidence-presence audit (session 24)

**Task:** check the local tree and git history for the two required criterion-13 evidence paths (`c13-parity-ci-run.json`, `ci/<run-id>/matrix-jobs.json`), record exact commands/exits/paths, and the latest documented parity-run facts.
**Inputs:** `plans/work-p5-c13-status-fix-s24.md`, `phase5-results/INDEX.md`, `plans/phase5-ci-evidence-plan.md`, `scripts/phase5_verify.sh`.
**Mode:** READ-ONLY. No network calls, no source edits, no Git mutations. **Date:** 2026-12-17T08:11Z · **Branch:** `phase5-parity` @ `64fae9b`.

## 1. Verdict

**Both required evidence files are ABSENT** from the worktree, the index, every git ref's history, and both preserved snapshots. Criterion 13 has no captured evidence; its latest documented parity run is a **failure** (16/16 matrix jobs red at "Golden vector check"). Criterion 13 remains **BLOCKED / NOT GREEN**.

## 2. Exact presence checks

All commands run from `/home/node/work/memdio` at 2026-12-17T08:11:27Z.

| # | Command | Exit | Result |
|---|---|---:|---|
| A | `ls -l phase5-results/c13-parity-ci-run.json phase5-results/ci/` | 2 | `ls: cannot access 'phase5-results/c13-parity-ci-run.json': No such file or directory` · same for `phase5-results/ci/` |
| B | `find . -path ./.git -prune -o \( -name 'c13-parity-ci-run.json' -o -name 'matrix-jobs.json' \) -print` | 0 | no output — no file of either name anywhere in the worktree |
| C | `find . -path ./.git -prune -o -type d -name ci -print` | 0 | no output — no `ci/` directory anywhere |
| D | `git ls-files \| grep -E 'c13-parity-ci-run\.json\|/ci/.*matrix-jobs\.json\|^phase5-results/ci/'` | 1 | no tracked path (never committed) |
| E | `git log --all --oneline --name-only -- phase5-results/c13-parity-ci-run.json phase5-results/ci` | 0 | no commits touch these paths on any ref |
| F | `git grep -l "c13-parity-ci-run.json\|matrix-jobs.json"` | 0 | only *references*: `plans/phase5-ci-evidence-plan.md`, `plans/phase6-release-checklist.md`, `scripts/phase5_verify.sh` |
| G | `find phase5-results/source-snapshot-final-s24/tree/phase5-results -maxdepth 2 \( -name 'c13*' -o -name ci \)` | 0 | no output — not in the final snapshot either |
| H | `ls phase5-results/source-snapshot-s24/tree/phase5-results \| grep '^ci$\|c13'` (and same for `-final-s24`) | 1 | no match in either snapshot |
| I | `ls phase5-results \| grep -i c13` | 1 | no `c13*` file in `phase5-results/` |

So the paths are absent in: working tree (A, B, I), index/tracked set (D), full history across all refs (E), and both content snapshots (G, H). No ignored-file copy was found by the name search in B either.

## 3. The paths are required, and referenced only as future outputs

- `phase5-results/INDEX.md` row 13: required evidence `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`, marker **CI-ONLY**, and the summary lists c13 among the "entirely missing".
- `plans/phase5-ci-evidence-plan.md:36,66,87` defines them as the evidence to capture from a successful `parity.yml` run (`gh run view <id> --json jobs`), explicitly "the evidence, not a green checkmark".
- `scripts/phase5_verify.sh:13,60` consumes `$EVID/c13-parity-ci-run.json`; `plans/phase6-release-checklist.md:77` lists it as a release input.
- No file contains actual run data for c13.

## 4. Latest documented parity-run facts (from `plans/work-p5-c13-status-fix-s24.md`, captured 2026-12-17T07:49Z; not re-fetched here)

| Workflow | Run id | head_sha | conclusion | created_at | updated_at |
|---|---|---|---|---|---|
| Parity `parity.yml` | `49016910869` | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | **failure** | 2026-12-12T19:34:12Z | 2026-12-12T19:37:47Z |
| CI `ci.yml` | `49016910833` | `8a16bade…` | **failure** | 2026-12-12T19:34:12Z | 2026-12-12T19:34:54Z |
| Rust `rust.yml` | `49016911088` | `8a16bade…` | success | 2026-12-12T19:34:12Z | 2026-12-12T19:42:58Z |

- Parity: `total_count=16`, 16 jobs failed, all at step "Golden vector check". CI: 3/3 jobs failed at "Ruff". Rust: 12 jobs, 0 failed.
- These runs are for remote tip `8a16bade…`; the local HEAD is `64fae9b` (unpushed, no remote branch contains it: `git branch -r --contains HEAD` is empty). No CI result exists for the local tree.
- The prior status report's 04:38Z snapshot had identical identifiers and conclusions, consistent with no new runs since 2026-12-12.

## 5. Consequences

1. No green c13 evidence may be minted from run `49016910869` (it failed).
2. Producing the evidence requires an authorized push (D-011 gate), a green 16/16 parity run on that head, and a fail-closed capture of both JSON files.
3. Until then, c13 stays missing in `phase5-results/INDEX.md`.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-final-presence-audit-s24.md` | This report (new) |
| `plans/work-p5-c13-status-fix-s24.md`, `phase5-results/INDEX.md`, `plans/phase5-ci-evidence-plan.md`, `scripts/phase5_verify.sh` | Read only |

Read-only audit. No network call, no source edit, no Git-mutating command.
