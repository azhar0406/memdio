# P5 C13 — absent evidence records, live re-check (rk, s26)

**Task:** verify live that the C13 evidence records are still absent; write
`plans/work-p5-c13-absent-evidence-rk-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark; no network call (no
`gh` on this host and no GitHub credential, so the CI side was **not** re-queried).
**Capture:** 2026-12-18T04:04–04:07Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; single worktree
(`git worktree list` → `/home/node/work/memdio` only). Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `idx :N` = `phase5-results/INDEX.md`; `cplan :N` = `plans/phase5-ci-evidence-plan.md`;
`blk :N` = `plans/work-p5-c13-blockers-s26.md`.

---

## 0. Verdict

**All four required C13 records are still absent — in the worktree, in the Git index, in every
reachable object (reflogs included), and in both snapshot trees. C13 remains unmet and CI-only.**

| # | Required record | Worktree | Git index | Any ref / object | Snapshot trees | Verdict |
|---|---|---|---|---|---|---|
| R1 | `phase5-results/c13-parity-ci-run.json` | absent | absent | none | absent | **ABSENT** |
| R2 | `phase5-results/c13-parity-ci-run.txt` | absent | absent | none | absent | **ABSENT** |
| R3 | `phase5-results/ci/<RUN_ID>/` (job dump, artifact listing, per-cell `junit.xml`, `pytest-logs/`) | absent (no such directory) | absent | none | absent | **ABSENT** |
| R4 | 16 × `junit-<os>-py<ver>-rust<n>` archives | absent (0/16) | absent | none | absent | **ABSENT** |

**Presence count: 0 of 4.** This reproduces `blk :75` ("0 of the 4 concrete required C13 evidence
records exists; C13 remains NOT MET") and the CI-ONLY markers at `idx :23`, `:50`, `:54`.

| Check | Command (read-only) | Result |
|---|---|---|
| Named files | `ls -l phase5-results/c13-parity-ci-run.json phase5-results/c13-parity-ci-run.txt` | both `No such file or directory` |
| Capture directory | `ls -ld phase5-results/ci` | `No such file or directory` |
| Phase-5-level C13 paths | `find phase5-results -maxdepth 1 -iname '*c13*'` | **0** hits |
| Evidence-shaped names anywhere in the source tree | `find . -path ./.git -prune -o -path ./.venv -prune -o -path ./memdio-rs/target -prune -o \( -name 'c13-parity-ci-run.*' -o -name 'matrix-jobs.json' -o -name 'junit-*' \) -print` | **0** hits — the strictest of the four shapes (`junit-*`, `matrix-jobs.json`, both `c13-parity-ci-run` extensions) |
| Git index | `git ls-files -- 'phase5-results/c13*' 'phase5-results/ci/*'` | **0** |
| Tracked `junit` paths | `git ls-files \| grep -c junit` | **0** |
| Reachable history for the paths | `git log --all -- <R1> <R2> phase5-results/ci` | **0** commits |
| All objects incl. reflogs | `git rev-list --all --reflog --objects \| grep -cE 'c13-parity-ci-run\|matrix-jobs\.json\|junit-'` | **0** |
| Dangling objects | `git fsck --unreachable --no-reflogs` | **0** |
| Earlier snapshot | `source-snapshot-s24/tree` | **0** evidence-shaped names |
| Final snapshot | `source-snapshot-final-s24/tree` | **0** evidence-shaped names |
| `junit*` anywhere on disk | `find . -iname 'junit*'` | only `.venv/…/_pytest/junitxml.py` and its `.pyc` — pytest's own XML plugin |
| `gh` on host | `command -v gh` | empty (absent) |

## 1. What the absence means

C13 is the only CI-produced criterion: `idx :23` requires `c13-parity-ci-run.json` plus
`ci/<run-id>/matrix-jobs.json` from `gh run view <id> --json jobs`; `cplan :36`, `:66` define the same
artifact and add `ci/<run-id>/*.log`; `blk :20–27` lists the four concrete records used above,
including the sixteen `junit-<os>-py<ver>-rust<n>` archives. None of it can be manufactured locally:
a qualifying run must exist and be selected first, and `blk :75` records why that is not possible from
this host today (no green run, macOS jobs unscheduled, `Actions: read` credential pending, anonymous
rate budget structurally insufficient).

Those GitHub-side facts are **recorded, not re-verified here**. This pass queried nothing external.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Method caveat** | A local absence check proves **absence of evidence in the repository**, not that a qualifying CI run never happened. If such evidence exists on GitHub it is not in this tree, and no local command can produce it: the criterion stays CI-ONLY |
| D2 | Method caveat | A naive `find . -iname '*c13*'` returns **154** hits and would look like presence: 126 plan/review documents under `plans/`, 24 C13 plan-document copies inside the two snapshot trees, and 4 Rust build artefacts whose hash directory happens to contain `c13` (`memdio-rs/target/debug/build/futures-task/ec134dbe…`). Only the four evidence-shaped names matter, and all four are empty |
| D3 | Minor | R2 (`c13-parity-ci-run.txt`) and R4 (the 16 JUnit archives) are required by the runbook/checklist (`blk :22–25`), not by the evidence plan itself. A checker that looks only for `c13-parity-ci-run.json` still reports "absent" correctly, but for an incomplete set — this report therefore lists all four explicitly |

Nothing about the criterion has changed since the previous absence audit: `phase5-results/` holds 45
entries, none of them a CI capture directory or a JUnit archive, and neither the index nor any object
reachable from any ref (reflogs included) carries the names.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test,
benchmark or credential used. Facts came from `ls`, `find`, `git ls-files`, `git log`, `git rev-list`,
`git fsck`, `git worktree list`, `git status`, `sed`, `grep`, `wc` and `command -v gh`. Caveats:
(a) the worktree is shared and volatile, so this is a point-in-time absence; (b) the check covers the
single local worktree and its object store, not GitHub, not other machines, and not any archive outside
the repository; (c) `blk`'s GitHub-side findings are cited as recorded and were not re-queried.
