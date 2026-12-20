# P5-C13-MATRIX-JOBS-ABSENT-AA-S26 — Does `phase5-results/matrix-jobs.json` or a `ci/` dir exist live?

**Task:** Check whether `phase5-results/matrix-jobs.json` and a `ci/` directory exist live, and record the
`find` exit codes.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `test -e/-d`, `ls`, `grep`, `wc`, and `git status --porcelain`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Neither target exists. **`phase5-results/matrix-jobs.json` is absent** and **there is no `ci/` directory**
anywhere in the repository. Both are confirmed by `find` (exit 0 with empty output) and by direct
`test -f` / `test -d` checks (`ABSENT`). For reference, the primary C13 evidence file
`c13-parity-ci-run.json` is likewise **absent** repo-wide (this is a CI/hold artifact, not required live
for this absence check).

## `find` exit-code semantics (recorded)

`find` returns **0** on clean completion **regardless of match count** — empty output with exit 0 means
*nothing matched*, not that a match was suppressed. A **non-zero** `find` exit would indicate an error
(e.g., an unreadable or non-existent starting path). This was verified on the current tree:

| `find` invocation | Matches | Exit code | Reading |
|---|---:|---:|---|
| `find . -type f -name 'matrix-jobs.json'` | 0 | 0 | clean; `matrix-jobs.json` absent repo-wide |
| `find . -type d -name 'ci'` | 0 | 0 | clean; no `ci/` dir repo-wide |
| `find . -type f -name 'c13-parity-ci-run.json'` | 0 | 0 | clean; primary C13 evidence absent repo-wide |
| `find . -type f -name 'does-not-exist-xyz.json'` (control) | 0 | 0 | clean no-match semantics confirmed |

The control run shows exit 0 with zero matches on the existing tree, so the two real searches' exit 0
values are read as **confirmed absence**, not success-with-hit.

## Live checks

| Check | Command | Result |
|---|---|---|
| `matrix-jobs.json` repo-wide | `find . -type f -name 'matrix-jobs.json'` | **ABSENT** (0 matches, exit 0) |
| `ci/` dir repo-wide | `find . -type d -name 'ci'` | **ABSENT** (0 matches, exit 0) |
| Exact path `phase5-results/matrix-jobs.json` | `test -e phase5-results/matrix-jobs.json` | **ABSENT** |
| Exact dir `phase5-results/ci/` | `test -e phase5-results/ci` | **ABSENT** |
| Among `phase5-results/` entries | `ls phase5-results/ \| grep -Ei '^matrix-jobs|ci$'` | no such entry |
| Primary `c13-parity-ci-run.json` (context) | `find . -type f -name 'c13-parity-ci-run.json'` | **ABSENT** (0, exit 0) |

## Context (why these targets)

The C13 acceptance/expected-c13 naming plan (`phase5-ci-evidence-plan.md`) records `ci/<run-id>/` as a
CI-retention location, e.g. `ci/<run-id>/matrix-jobs.json`, and names `c13-parity-ci-run.json` as the
primary CI evidence. None of those CI artifacts are present in the live checkout — consistent with C13's
CI evidence being a remote `gh run` dump (not committed to the repo). This absence does not contradict the
plan; it simply means the CI-retention artifacts are not materialized locally.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file under `phase5-results` was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only
new artifact is this report.

## Conclusion

`phase5-results/matrix-jobs.json` and any `ci/` directory are **both absent** in the live checkout.
Repo-wide `find` for `matrix-jobs.json` and for a `ci` directory each return exit **0** with **0 matches**
(clean completion = confirmed absence, not a hit), and direct `test -e` checks report `phase5-results/`
neither the file nor the directory. The primary C13 evidence `c13-parity-ci-run.json` is likewise absent
(0 matches, exit 0), consistent with C13 CI evidence being a remote, uncommitted dump.
