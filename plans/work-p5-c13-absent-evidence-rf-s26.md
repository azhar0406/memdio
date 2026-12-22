# P5 C13 — absent evidence records, live re-check (rf, s26)

**Task:** verify live that the C13 evidence records are still absent; write
`plans/work-p5-c13-absent-evidence-rf-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and no network call
(no GitHub credential and no `gh` on this host, so the CI side was **not** re-queried).
**Capture:** 2026-12-18T03:47–03:52Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; single worktree only
(`git worktree list` → `/home/node/work/memdio`); other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

**Citations.** `idx :N` = `phase5-results/INDEX.md`; `cplan :N` = `plans/phase5-ci-evidence-plan.md`;
`blk :N` = `plans/work-p5-c13-blockers-s26.md`.

---

## 0. Verdict

**All four required C13 records are still absent — in the worktree, in the Git index, in every
reachable object (reflog included), and in both snapshot trees. C13 remains unmet and CI-only.**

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
| Repo-wide (excluding `.git`, `.venv`) | `find . … \( -iname '*c13*' -o -iname 'junit*' -o -name 'matrix-jobs.json' \)` | **152** hits, all non-evidence: **148** `*.md` plan/review documents (`review-p5-c13-*`, `work-p5-c13-*` and their snapshot copies) and **4** Rust build artifacts whose hash directory happens to contain `c13` (`memdio-rs/target/debug/build/futures-task/ec134dbe…`) |
| `junit*` outside the target tree | same find | only `.venv/lib/python3.11/site-packages/_pytest/junitxml.py` + its `.pyc` — pytest's own XML plugin, not a CI archive |
| `matrix-jobs.json` | same find, `-name 'matrix-jobs.json'` | **0** anywhere |
| Git index | `git ls-files -- 'phase5-results/c13*' 'phase5-results/ci/*'` | **0** |
| Tracked `junit` paths | `git ls-files \| grep -c junit` | **0** |
| Reachable history | `git log --all -- <R1> <R2> phase5-results/ci` | **0** commits |
| All objects incl. reflogs | `git rev-list --all --reflog --objects \| grep -cE 'c13-parity-ci-run\|matrix-jobs\.json\|junit-(ubuntu\|macos)'` | **0** |
| Dangling objects | `git fsck --unreachable --no-reflogs` | **0** |
| Earlier snapshot | `source-snapshot-s24/tree` | 7 hits, all `*c13*.md` plan/review copies |
| Final snapshot | `source-snapshot-final-s24/tree` | 17 hits, all `*c13*.md` plan/review copies |

## 1. What the absence means

C13 is the only CI-produced criterion: `idx :23` requires `c13-parity-ci-run.json` plus
`ci/<run-id>/matrix-jobs.json`, produced by `gh run view <id> --json jobs`; `cplan :36` and `:66`
define the same artifact and add `ci/<run-id>/*.log` raw logs; `blk :20–27` lists the four concrete
records used above, including the sixteen `junit-<os>-py<ver>-rust<n>` archives. None of it can be
manufactured locally — the run must exist and be selected first.

`blk :75` also records why the run cannot be selected from this host today (no green run, macOS jobs
unscheduled, `Actions: read` credential pending, anonymous rate budget structurally insufficient) and
`gh` is still absent (`command -v gh` → empty). Those GitHub-side facts are **recorded, not
re-verified here**: this pass queried nothing external.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Method caveat** | A local absence check proves **absence of evidence in the repository**, not that a qualifying CI run never happened. If evidence exists on GitHub it is not in this tree, and no local command can produce it; the criterion stays CI-ONLY |
| D2 | Method caveat | A naive `find -iname '*c13*'` returns 152 hits and would look like presence. Every one of them is a plan/review document (148 `*.md`, including the snapshot copies) or a Rust target hash directory (4); the evidence-shaped paths (`c13-parity-ci-run.*`, `phase5-results/ci/…`, `junit-<os>-py<ver>-rust<n>`) are what must be tested, and they are all empty |
| D3 | Minor | R2 (`c13-parity-ci-run.txt`) and R4 (the 16 JUnit archives) are required by the runbook/checklist (`blk :22–25`), not by the evidence plan itself; a checker that only looks for `c13-parity-ci-run.json` would still report "absent" correctly but for an incomplete set |

The four names tested here are exactly the four names the earlier absence audit and `blk :20–27`
list, and none of them resolves anywhere in the tree: `phase5-results/ci/` does not exist, and neither
the index nor any object reachable from any ref (reflogs included) carries the names.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, no credential used. Facts came from `ls`, `find`, `git ls-files`, `git log`, `git rev-list`,
`git fsck`, `git worktree list`, `git status`, `sed`, `grep`, `wc` and `command -v gh`. Caveats:
(a) the worktree is shared and volatile, so this is a point-in-time absence;
(b) the check covers the single local worktree and its object store, not GitHub, not other machines,
and not any archive outside the repository; (c) `blk`'s GitHub-side findings are cited as recorded and
were not re-queried.
