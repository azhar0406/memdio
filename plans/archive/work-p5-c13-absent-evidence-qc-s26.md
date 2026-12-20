# P5 C13 — absent evidence records, live QC (qc, s26)

**Task:** verify live that the four required C13 evidence records are still absent, and write
`plans/work-p5-c13-absent-evidence-qc-s26.md` (an earlier copy of this path existed from 03:19Z; it is
replaced in place with this fresh capture, as the task names this file).
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited, created, moved or deleted; no Git mutation; no build, test or
benchmark; no network call (`gh` is not installed and was not attempted).
**Capture:** 2026-12-18T05:41–05:44Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all written by concurrent agents, none mine,
none touched. `git status --porcelain -- phase5-results` is empty except untracked plan reports.

**Citations.** `idx :N` = `phase5-results/INDEX.md`; `cplan :N` = `plans/phase5-ci-evidence-plan.md`;
`blk :N` = `plans/work-p5-c13-blockers-s26.md`; `wf :N` = `.github/workflows/parity.yml`.

---

## 0. Verdict

**All four required C13 evidence records are still ABSENT — 0 of 4 — and nothing in the repo stands in for
them.** Checked in the worktree, the Git index, all 163 reachable commits, the object database (2,550
objects, reflogs included), both snapshot trees and both snapshot manifests: zero hits, zero commits for
the exact paths, zero `junit-*` files, and no `phase5-results/ci` directory. The requirement basis still
reads as recorded (`idx :23` CI-ONLY, `blk :22–:25` MISSING, `blk :75` "0 of the 4"), and the workflow
still defines the 16-cell matrix whose junit archives are the R4 records. The only artefacts with "c13" in
their name are plan/report Markdown copies (164 of them) plus four cargo `target/` filenames that match by
hash substring; none is evidence.

| # | Required record | Worktree | Index | History / objects | Snapshot trees | Verdict |
|---|---|---|---|---|---|---|
| R1 | `phase5-results/c13-parity-ci-run.json` | absent | absent | 0 commits, 0 objects | absent (both) | **ABSENT** |
| R2 | `phase5-results/c13-parity-ci-run.txt` | absent | absent | 0 commits, 0 objects | absent (both) | **ABSENT** |
| R3 | `phase5-results/ci/<RUN_ID>/` incl. `matrix-jobs.json` | absent | absent | 0 commits, 0 objects | absent (both) | **ABSENT** |
| R4 | 16 × `junit-<os>-py<ver>-rust<n>` archives | absent (0 of 16) | absent | 0 commits, 0 objects | absent (both) | **ABSENT** |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 R1 absent in the worktree | **VERIFIED** | `find . -name c13-parity-ci-run.json` → 0 hits; `ls -l` → exit 2 "No such file or directory" |
| K2 R2 absent in the worktree | **VERIFIED** | `find . -name c13-parity-ci-run.txt` → 0 hits; `ls -l` → exit 2 |
| K3 R3 absent | **VERIFIED** | `ls -d phase5-results/ci*` → exit 2; repo-wide `find -type d -name ci` → 0; `find -name matrix-jobs.json` → 0 |
| K4 R4 absent, 0 of 16 | **VERIFIED** | `find . -name 'junit-*'` → 0 hits repo-wide; `grep -rl 'junit-' phase5-results` (snapshot dirs excluded) → 0 files |
| K5 Absent from the Git index | **VERIFIED** | `git ls-files` matches 0 for all four patterns. The 66 tracked "c13" paths are plan Markdown: 42 under `plans/` plus 24 nested snapshot copies (all `.md`) |
| K6 Absent from reachable history | **VERIFIED** | `git log --all -- phase5-results/c13-parity-ci-run.json phase5-results/c13-parity-ci-run.txt` → empty; `git log --all -- phase5-results/ci` → empty; `git rev-list --all --count` = 163 |
| K7 Absent from the object database, reflogs included | **VERIFIED** | `git rev-list --objects --all` → 0 of 2,550 objects match `c13-parity`, `matrix-jobs` or `junit-`; `git fsck --unreachable --dangling` → 0 lines; 98 reflog entries, 27 refs, none referencing the paths |
| K8 Absent from both snapshot trees and manifests | **VERIFIED** | Both trees: R1/R2 absent, no `ci` dir, 0 `junit-*`. s24 manifest 691 entries → 0 evidence hits, 7 "c13" names (all `.md`); final manifest 1,542 entries → 0 evidence hits, 17 "c13" names (all `.md`) |
| K9 Requirement basis is as recorded | **VERIFIED** | `idx :23` = row 13 **CI-ONLY**, `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`, "needs `gh run view <id> --json jobs`"; `idx :54` = "CI-ONLY: c13 (needs `gh` on a machine that can run parity.yml)"; `blk :22–:25` mark all four **MISSING**; `blk :75` = "0 of the 4 concrete required C13 evidence records exists; C13 remains NOT MET" |
| K10 The 16-cell matrix is live | **VERIFIED** | `wf :13` comment and `wf :35–:37` matrix: `os: [ubuntu-latest, macos-latest]`, `python-version: ["3.11","3.12","3.13","3.14"]`, `rust: ["0","1"]` → 2 × 4 × 2 = **16** cells, hence 16 R4 names |
| K11 The R4 artifact name is live | **VERIFIED** | `wf :213` = `name: junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`; `wf :214–:216` upload `junit.xml` and `pytest-logs/`; `:217` retention 7 days |
| K12 No stored run dump exists under any other name | **VERIFIED** | Only two JSON files in `phase5-results/`: `c14-phase4-schema-fixture.json` and the snapshot provenance amendment. `matrix-jobs` is mentioned in 85 non-snapshot files, all plan/report Markdown; no job list, log bundle or artifact manifest exists |
| K13 No evidence at the evidence-directory level | **VERIFIED** | `find phase5-results -maxdepth 1 -iname '*c13*'` → **0 hits**, so nothing C13-shaped sits beside the other criterion files |
| K14 No credential for a CI read | **VERIFIED** | `command -v gh` → empty (not installed). The absence proof is therefore local only: no API call was made and none is possible from this host |
| K15 The C13 rows of the index are still right | **VERIFIED for C13** | `idx :23` CI-ONLY and `idx :54` CI-ONLY are both accurate today; `idx :50` still lists c13 among "entirely missing", which remains true for c13 (its c5/c6/c7 neighbours do not), see D5 |

**Count:** 15 of 15 claims verified, 0 wrong. Five notes (D1–D5): three operational, two informational;
none changes the 0-of-4 conclusion.

## 1. How the four records were searched

| Layer | Command (abridged) | Result |
|---|---|---|
| Worktree files | `find . -path ./.git -prune -o -name '<pattern>' -print` | 0 hits for all four patterns |
| Evidence directory | `ls -d phase5-results/ci*`, `find phase5-results -maxdepth 1 -iname '*c13*'` | exit 2; 0 hits |
| Git index | `git ls-files` filtered by the four patterns | 0 matches |
| Reachable history | `git log --all --name-only` filtered; `git log --all -- <paths>` | 0 path matches in 163 commits |
| Object database | `git rev-list --objects --all` filtered; `git fsck --unreachable --dangling` | 0 of 2,550 objects; 0 dangling lines |
| Reflogs and refs | `git reflog --all`, `git for-each-ref` | 98 entries, 27 refs, none referencing the paths |
| Snapshot trees | per-file `[ -f ]` test for R1/R2, `[ -d ]` for the `ci` dir, `find` for `junit-*` | all absent in both trees |
| Snapshot manifests | JSON parse of `manifest.json`, filtered on `c13-parity-ci-run`, `matrix-jobs`, `/ci/`, `junit-` | 0 evidence entries in both |

The R4 name set is the matrix product, spelled out: `junit-ubuntu-latest-py3.11-rust0` … `rust1`,
`py3.12`, `py3.13`, `py3.14`, then `junit-macos-latest-py3.11-rust0` … `rust1` — 16 names, 0 present.

## 2. Notes and limits

| # | Severity | Note |
|---|---|---|
| D1 | Informational (this path already existed) | An earlier copy of `plans/work-p5-c13-absent-evidence-qc-s26.md` was written at 03:19:56Z (6,856 B) and recorded 2 tracked modifications (`status.md`, `memdio-issues.md`). The worktree now shows 3 (`decisions.md` was added by a concurrent agent), so that header was already stale. This capture replaces it in place, as instructed, and records the current 3 |
| D2 | Operational (a bare `-S` search misleads) | `git log --all -S"c13-parity-ci-run"` returns five real commits (f206b1b, 3c78fc2, 46c4375, fe6fb6f, df57c10), but every hit is task prose inside `plans/*.md` — task text that quotes the required filename. Only the path-scoped form `git log --all -- <path>` is conclusive, and it is empty. A reviewer using `-S` alone could wrongly conclude the file once existed |
| D3 | Operational (the name glob has false positives) | The worktree now holds **168** paths containing "c13": 140 under `plans/`, 21 nested snapshot copies, and **4 cargo build filenames** under `memdio-rs/target/debug/build/futures-task/ec134dbe96ca8b5d/` whose hex build id contains the substring `c13`. The 164 plan copies are audit reports (this family grew as the QC rounds were written). Only an anchored pattern (`c13-parity-ci-run.*`, `matrix-jobs.json`, `junit-*`) is meaningful; with it the count is zero |
| D4 | Informational (CI artifacts expire) | `wf :207` and `wf :217` both set `retention-days: 7`. Even after a green run, the 16 junit archives disappear a week later unless downloaded; that is precisely why R1–R4 must be captured as durable files and why "CI-ONLY" cannot be closed by re-reading the Actions UI later |
| D5 | Informational (neighbouring index rows are stale; the c13 rows are not) | `idx :50` still lists c5, c6, c7 and c16 as "entirely missing" and `idx :55` still marks c5/c6/c7 "PENDING rerun", although `phase5-results/c5-codec-determinism-s24.txt`, `c6-loader-pipeline-parity-s24.txt` and `c7-optout-leg-s24.txt` all exist. For c13 the same summary happens to remain correct (nothing exists), so the C13 conclusion is unaffected; a reader should not take the row list as current for the other criteria |

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build, no test
run and no benchmark. Facts came from `find`, `ls`, `git ls-files`, `git log`, `git rev-list`,
`git fsck`, `git reflog`, `git for-each-ref`, `git rev-parse`, `git status`, `grep`, `sed`, `wc`,
`stat`, `command -v`, and `.venv/bin/python` for the two manifest parses, the 16-name product and the
name census. Caveats: (a) the worktree is shared and volatile, so HEAD, status and the untracked count
(4,589 at 05:41Z, 4,592 at 05:42Z) are point-in-time; (b) `phase5-results/INDEX.md` is itself stale for
several rows (D5); (c) the proof is local only — with no `gh` and no GitHub credential, "no green Parity
run" is inherited from `blk :75–:79` and not re-measured here.
