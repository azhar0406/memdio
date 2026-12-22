# P5-C13-ABSENT-EVIDENCE-TD-S26 — live re-check that the C13 evidence records remain absent

**Capture:** 2026-12-18T06:21:53Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · single worktree.
**Mode:** READ-ONLY. Only this report file was written; no source/plan/review/evidence/decision file
edited; no Git mutation; no build/test/benchmark; no network call (the CI side was **not** re-queried;
`which gh` is empty on this host).
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 0. Verdict

**All four required C13 evidence records are still ABSENT — 0 of 4 present — in the worktree, the Git
index, reachable history/objects (reflogs included), both snapshot trees, and the phase5-results
status. C13 remains unmet and CI-only.**

| # | Required record | Worktree | Git index | Refs / objects | Snapshot trees | Verdict |
|---|---|---|---|---|---|---|
| R1 | `phase5-results/c13-parity-ci-run.json` | absent | absent | none | absent | **ABSENT** |
| R2 | `phase5-results/c13-parity-ci-run.txt` | absent | absent | none | absent | **ABSENT** |
| R3 | `phase5-results/ci/<RUN_ID>/` (job dump, artifact listing, per-cell `junit.xml` + `pytest-logs/`) | absent (no such dir) | absent | none | absent | **ABSENT** |
| R4 | 16 × `junit-<os>-py<ver>-rust<n>` archives | absent (0/16) | absent | none | absent | **ABSENT** |

This reproduces the standing record `plans/work-p5-c13-blockers-s26.md` L75 ("0 of the 4 concrete
required C13 evidence records exists; C13 remains NOT MET") and the CI-ONLY marker in
`phase5-results/INDEX.md` L23.

## 1. Requirement basis (rechecked live)

- `phase5-results/INDEX.md` L23: criterion 13 requires `c13-parity-ci-run.json` +
  `ci/<run-id>/matrix-jobs.json`, marker **CI-ONLY** (needs `gh run view <id> --json jobs`); L50
  "Entirely missing (5): c5, c6, c7, c13, c16"; L54 "**CI-ONLY:** c13 (needs `gh` on a machine that
  can run parity.yml)".
- `plans/work-p5-c13-blockers-s26.md` L24–L25: the four concrete records include the
  `phase5-results/ci/<RUN_ID>/` capture directory (all 16 matrix cells job dump, artifact listing,
  per-cell `junit.xml` + `pytest-logs/`) and the 16 hashed `junit-<os>-py<ver>-rust<n>` archives
  (2 OS × 4 Python × 2 rust); L75 presence = 0 of 4.
- `.github/workflows/parity.yml` L33–L37 matrix = 2 OS (`ubuntu-latest`, `macos-latest`) × 4 Python
  (`3.11`–`3.14`) × 2 Rust (`0`, `1`) = 16 cells; L211–L217 uploads artifact
  `junit-${matrix.os}-py${matrix.python-version}-rust${matrix.rust}` (`junit.xml` + `pytest-logs/`,
  retention 7 days).

## 2. Live checks (all read-only; commands abridged)

| Check | Command | Result at 06:21:53Z |
|---|---|---|
| R1/R2 named files | `ls -ld phase5-results/c13-parity-ci-run.json phase5-results/c13-parity-ci-run.txt` | both exit 2, "No such file or directory" |
| R3 capture dir | `ls -ld phase5-results/ci` | exit 2, "No such file or directory" |
| Phase-5 top level | `find phase5-results -maxdepth 1 \( -iname '*c13*' -o -name 'ci' \) -print` | **0** hits |
| Any `ci` dir under phase5-results | `find phase5-results -type d -name ci -print` | **0** hits |
| Repo-wide evidence names (excluding `.git`, `.venv`, `target`) | `find . … -name 'c13-parity-ci-run*' -o -name 'matrix-jobs.json' -o -name 'junit-*' -o -name 'junit.xml' -o -name 'pytest-logs'` | **0** hits |
| Repo-wide `matrix-jobs.json` | `find . -path ./.git -prune -o -name 'matrix-jobs.json' -print` | **0** hits |
| Repo-wide `junit*` (Git pruned only) | `find . -path ./.git -prune -o -name 'junit*' -print` | only **2** hits, both `.venv/lib/…` (pytest internals) — not CI archives |
| Git index — C13 paths | `git ls-files -- 'phase5-results/c13*' 'phase5-results/ci/*' | wc -l` | **0** |
| Git index — substrings | `git ls-files | grep -cE 'phase5-results/c13-parity-ci-run|phase5-results/ci/|junit'` | **0** |
| History | `git log --all --oneline -- <R1> <R2> phase5-results/ci` | **0** commits |
| All objects incl. reflogs | `git rev-list --all --reflog --objects | grep -cE 'c13-parity-ci-run|matrix-jobs\\.json|junit-(ubuntu|macos)'` | **0** |
| Unreachable objects | `git fsck --unreachable --no-reflogs` | **0** lines |
| Working-tree state | `git status --porcelain -- phase5-results` | empty |
| Snapshot evidence names | `find phase5-results/source-snapshot-s24 phase5-results/source-snapshot-final-s24 \( -iname '*c13-parity*' -o -name 'matrix-jobs.json' -o -name 'junit*' \) -print` | **0** hits |
| Snapshot `c13` names overall | `find … -iname '*c13*'` | **24** hits, all `*.md` plan/review copies (**0** non-`.md`) — no evidence records |
| `gh` on host | `which gh` | empty (exit 1) |

The 16 R4 names would be `{ubuntu-latest, macos-latest} × {3.11,3.12,3.13,3.14} × {0,1}`; none exists
(0/16) in any checked location.

## 3. Interpretation and limits

Absence across worktree, index, refs, object database and both snapshot trees is the strongest local
form of "not captured". The GitHub-side status (no green run, pending `Actions: read` credential,
anonymous rate budget) is **recorded in the blockers document, not re-verified here** — this pass made
no network call and did not query GitHub. C13 cannot be manufactured locally; closing it requires an
actual green Parity workflow run and its captured artifacts.

## Verdict

**ABSENT — 0 of 4, confirmed live at 2026-12-18T06:21:53Z.** No `c13-parity-ci-run.json`,
`c13-parity-ci-run.txt`, `phase5-results/ci/` directory, `matrix-jobs.json`, or
`junit-<os>-py<ver>-rust<n>` archives exist in the worktree, the Git index, reachable
history/objects, or either snapshot tree; C13 remains NOT MET and CI-only.
