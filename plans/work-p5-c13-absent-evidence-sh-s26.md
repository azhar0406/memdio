# P5-C13-ABSENT-EVIDENCE-SH-S26 — live re-check that the C13 evidence records remain absent

**Capture:** 2026-12-18T05:29:31–05:36Z (UTC, s26) · repo `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · single worktree.
**Mode:** READ-ONLY. Only this report file was written; no source, plan, review, evidence, decision or
fixture file was edited; no Git mutation; no build, test or benchmark; **no network call** (the GitHub side
was not re-queried, and `gh` is not installed on this host).
**Baseline tracked changes** (untouched before and after): ` M decisions.md`, ` M memdio-issues.md`,
` M status.md`.

## 0. Verdict

**All four concrete C13 evidence records are still ABSENT — 0 of 4 — in the worktree, the Git index,
reachable history and the object database (reflogs included), both snapshot trees, and the
`phase5-results/` status. C13 remains NOT MET and CI-only.** Nothing has appeared since the previous pass
(sg, 05:21:29Z); the refresh is a re-run of the same checks against the same HEAD, and every result is
identical.

| # | Required record | Worktree | Git index | Refs / objects | Snapshot trees | Verdict |
|---|---|---|---|---|---|---|
| R1 | `phase5-results/c13-parity-ci-run.json` | absent | absent | none | absent | **ABSENT** |
| R2 | `phase5-results/c13-parity-ci-run.txt` | absent | absent | none | absent | **ABSENT** |
| R3 | `phase5-results/ci/<RUN_ID>/` (job dump for all 16 cells, artifact listing, per-cell `junit.xml` + `pytest-logs/`) | absent (no such dir) | absent | none | absent | **ABSENT** |
| R4 | 16 × `junit-<os>-py<ver>-rust<n>` archives | absent (0/16) | absent | none | absent | **ABSENT** |

This reproduces the standing record `plans/work-p5-c13-blockers-s26.md` L75 ("0 of the 4 concrete required
C13 evidence records exists; C13 remains NOT MET") and the CI-ONLY marker in `phase5-results/INDEX.md`
L23 (row 13) and L54.

## 1. Requirement basis (re-checked live)

- `phase5-results/INDEX.md:23` — row 13, "CI parity matrix green", expected files
  `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`, presence **CI-ONLY**, note "Only CI-produced
  criterion; needs `gh run view <id> --json jobs`"; `:54` repeats "**CI-ONLY:** c13 (needs `gh` on a
  machine that can run parity.yml)".
- `plans/work-p5-c13-blockers-s26.md:21–25` — the four concrete records: the JSON job dump
  (`:22`), the human-readable companion (`:23`), the `phase5-results/ci/<RUN_ID>/` capture directory
  (`:24`), and the 16 `junit-<os>-py<ver>-rust<n>` archives (`:25`); all four rows read **MISSING**.
- `.github/workflows/parity.yml` — `:13` documents the matrix "os [ubuntu-latest, macos-latest] ×
  Python [3.11, 3.12, 3.13, 3.14] × MEMDIO_USE_RUST [0, 1]", `:35–:37` implement it, and `:211–:217` upload
  the artifact `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` containing
  `junit.xml` and `pytest-logs/`, `retention-days: 7`. So the 16 expected archive names are exactly
  `junit-{ubuntu-latest,macos-latest}-py{3.11,3.12,3.13,3.14}-rust{0,1}`.

## 2. Live checks (read-only; results at 05:29–05:36Z)

| Check | Command (abridged) | Result |
|---|---|---|
| R1 file | `test -e phase5-results/c13-parity-ci-run.json` | **ABSENT** |
| R2 file | `test -e phase5-results/c13-parity-ci-run.txt` | **ABSENT** |
| R3 dir | `test -e phase5-results/ci` | **ABSENT** (exit 2 on `ls -ld`: No such file or directory) |
| Phase-5 top level | `find phase5-results -maxdepth 1 -iname '*c13*' -o -name ci` | **0** hits |
| Any `ci` dir under phase5-results | `find phase5-results -type d -name ci` | **0** hits |
| Repo-wide evidence names (`.git`, `.venv`, `memdio-rs/target` pruned) | `find . … -name 'c13-parity-ci-run*' -o -name 'matrix-jobs.json' -o -name 'junit-*' -o -name 'junit.xml' -o -name 'pytest-logs'` | **0** hits |
| The 16 R4 names | enumerated `{ubuntu-latest,macos-latest} × {3.11,3.12,3.13,3.14} × {0,1}` and probed in `phase5-results/` and the root | **0/16 present** |
| Git index — C13 paths | `git ls-files -- 'phase5-results/c13*' 'phase5-results/ci/*'` | **0** paths |
| Git index — substrings | `git ls-files` filtered for `c13-parity-ci-run`, `phase5-results/ci/`, `junit` | **0** matches |
| History | `git log --all --oneline --` R1, R2, `phase5-results/ci` | **0** commits |
| All objects incl. reflogs | `git rev-list --all --reflog --objects` filtered for the three name families | **0** matches |
| Unreachable objects | `git fsck --unreachable --no-reflogs` | **0** lines |
| Snapshot trees — evidence names | `find phase5-results/source-snapshot-s24 phase5-results/source-snapshot-final-s24` for c13-parity, matrix-jobs.json, junit | **0** hits |
| Snapshot trees — any `c13` name | same roots, `-iname '*c13*'` | **24** hits, **all `.md`** plan/review copies (0 non-`.md`) |
| Snapshot manifests | scan both `manifest.json` file lists for `c13-parity-ci-run`, `matrix-jobs.json`, `/ci/`, `junit-` prefixes | **0** entries in s24 (691 files) and final (1,542 files) |
| `phase5-results` worktree state | `git status --porcelain -- phase5-results` | empty |
| `gh` on host | `which gh`, `shutil.which("gh")` | empty / `None` (exit 1) |
| Phase-5 corpus sanity | `ls phase5-results` | 33 artefacts present for other criteria (c1–c12, c14, c15, c16); **no** `c13-*` entry at all |

## 3. Claims

| Claim | Verdict | Live fact |
|---|---|---|
| K1 R1 JSON dump absent everywhere | **VERIFIED** | Not in the worktree, index, history, object DB or either snapshot |
| K2 R2 text companion absent everywhere | **VERIFIED** | Same four-way absence |
| K3 R3 capture directory absent | **VERIFIED** | No `ci` directory anywhere under `phase5-results`, none repo-wide, none in either manifest |
| K4 R4 archives 0/16 | **VERIFIED** | All 16 expected `junit-…` names enumerated and none exists; repo-wide `junit*` outside `.venv` is zero |
| K5 Criteria source is CI-only | **VERIFIED** | `INDEX.md:23` row 13 = **CI-ONLY**; `:54` says c13 needs `gh` on a machine that can run `parity.yml` |
| K6 The blockers document's presence count still holds | **VERIFIED** | `plans/work-p5-c13-blockers-s26.md:75` says "0 of the 4 … exists; C13 remains NOT MET", and the four `:22–:25` rows are all **MISSING** — still true live |
| K7 The workflow still defines the 16-cell matrix and the archive name | **VERIFIED** | `parity.yml:35–:37` 2 × 4 × 2 = 16; `:211–:217` artifact `junit-<os>-py<py>-rust<rust>` with `junit.xml` + `pytest-logs/`, retention 7 days |
| K8 No CI runner tool is available locally | **VERIFIED** | `which gh` empty and `shutil.which("gh")` is `None`; no committed run dump exists to substitute |
| K9 `phase5-results/` is unchanged | **VERIFIED** | `git status --porcelain -- phase5-results` is empty; c13 is the only criterion with **zero** artefacts in that directory |
| K10 The absence is not an artefact of the snapshot boundary | **VERIFIED** | `phase5-results/INDEX.md` is present in both snapshot trees while no c13 evidence is, so the trees did capture this directory and simply had nothing c13 to capture |
| K11 Nothing changed since the previous pass | **VERIFIED** | Same HEAD `e1b9066`, same 0-of-4 result at 05:21:29Z (sg) and 05:29–05:36Z (this pass) |

**Count:** 11 of 11 claims verified, 0 wrong. Four notes (D1–D4), all informational or scope-limiting; none
affects the absence verdict.

## 4. Notes and limits

| # | Severity | Note |
|---|---|---|
| D1 | Informational (scope of the proof) | This is a **local absence** proof. It covers the checkout, the index, all refs and reflogs, the object database and both snapshot trees. It cannot exclude a dump kept outside the repo (another machine, the CI runner's own artifact store, or a CAO host), and this pass deliberately made **no network call** — so "no green run exists" is inherited from `work-p5-c13-blockers-s26.md`, not re-measured here |
| D2 | Informational (stale point-in-time figures) | The blockers document was written 2026-12-17 13:14 and carries live GitHub figures (anonymous core budget "43 → **40**", reset 13:55:53Z; 8 of 16 jobs queued; A8 credential UNMET). Those numbers are a day old and were not re-read; nothing in this report depends on them |
| D3 | Informational (the only c13 files are prose) | Both snapshot trees hold **24** paths matching `*c13*`, and all 24 are `.md` plans or reviews (`work-p5-c13-*`, `review-p5-c13-*`). A name-only search could easily mistake those for evidence; the non-`.md` count is 0, which is why the check is split that way |
| D4 | Positive, not a defect | `INDEX.md` row 13 is one of the few accurate rows in that file: it says **CI-ONLY** rather than claiming presence, and both the expected file names and the `gh run view --json jobs` method match the blockers document and the workflow. No correction is needed for c13 |

C13 cannot be manufactured locally: the artefact must come from an actual green Parity workflow run
(`parity.yml`, 16 cells) plus its captured job dump and per-cell archives. Until such a run exists and is
dumped into `phase5-results/`, the absence above is the correct and only defensible record.

## 5. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, no test run and no
benchmark. Facts came from `date`, `git rev-parse`, `git status`, `git ls-files`, `git log`, `git rev-list`,
`git fsck`, `test -e`, `find`, `ls`, `grep`, `sed`, `which`, `stat`, and `python3` / `.venv/bin/python` for
the 16-name enumeration and the manifest scans. Caveats: (a) the worktree is shared and volatile, so HEAD,
status and the untracked count (4,537 at capture) are point-in-time; (b) the three pre-existing tracked
modifications were unchanged before and after, and `.pytest_cache` was not touched (mtime
2026-12-16 18:17:44); (c) `git fsck --unreachable --no-reflogs` returning zero lines means no unreachable
objects are present, not that history was rewritten.
