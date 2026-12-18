# P5-C13-EVIDENCE-ABSENCE-REPRO-AQ-S26 — the four C13 records, re-tested with `test -e` and `find`

**Capture cutoff: 2026-12-17 17:34:22Z–17:40:39Z.** Read-only: only this file written; no source/plan/evidence edit,
no Git mutation, no benchmark, no CI dispatch. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. What the four required records are (per `plans/work-p5-c13-ci-evidence-fix-s26.md` §3)

| Rec | Required record | Expected path |
|---|---|---|
| R1 | run-selection capture (JSON) | `phase5-results/c13-parity-ci-run.json` |
| R2 | its human-readable sidecar | `phase5-results/c13-parity-ci-run.txt` |
| R3 | per-run capture dir (`matrix-jobs.json` + headers/page-meta/selection/requests) | `phase5-results/ci/<run-id>/` |
| R4 | 16 per-cell JUnit archives | `junit-<os>-py<ver>-rust<n>` per `.github/workflows/parity.yml:213`, `os ∈ {ubuntu-latest, macos-latest}` (`:35`), `python-version ∈ {3.11, 3.12, 3.13, 3.14}` (`:36`), `rust ∈ {0, 1}` (`:37`) → 2×4×2 = **16** names |

## 2. `test -e` / `test -d` — per path, exit status recorded

| Path | Result |
|---|---|
| `phase5-results/c13-parity-ci-run.json` | **ABSENT** (`test -e` exit 1) |
| `phase5-results/c13-parity-ci-run.txt` | **ABSENT** (`test -e` exit 1) |
| `phase5-results/ci` | **ABSENT** (`test -e` exit 1 — the directory itself does not exist) |
| `phase5-results/ci/49016910869` | **ABSENT** (`test -e` exit 1; the only *completed-then-failed* HEAD-era run id probed as a sample child) |
| `phase5-results/ci/49016910869/matrix-jobs.json` | **ABSENT** (`test -e` exit 1) |
| `phase5-results` (control) | present, is a directory → the probes are not failing because the parent is missing |

## 3. `find` — the document's own patterns, plus a per-cell probe

| Check (command as run) | Result |
|---|---|
| `find . -path ./.git -prune -o \( -iname 'c13-parity-ci-run*' -o -name 'matrix-jobs.json' -o -iname 'junit-*' -o -name 'junit.xml' \) -print` | **0 lines** |
| `find . -path ./.git -prune -o -type d -name ci -print` | **0 lines** (no directory named `ci` anywhere in the worktree) |
| Same name set, `.git` **and** `.venv` pruned, with `-iname 'junit*'` | **0 lines** |
| All 16 derived artifact names `junit-<os>-py<ver>-rust<n>`, each tested with `test -e` at `phase5-results/`, `phase5-results/ci/` and the repo root, with and without `.xml` | **16 names × 6 paths probed, 0 hits** |
| `ls phase5-results \| wc -l` / `grep -icE 'c13^\|ci$'` | **45** entries; **0** matching `c13` or `ci` |
| `git ls-files 'phase5-results/c13*'`, `git ls-files 'phase5-results/ci*'` | **0**, **0** |
| `git status --porcelain -- phase5-results` | empty → no local, untracked capture either |

Corroboration already established at 17:18:37Z–17:22:45Z (`plans/work-p5-c13-ci-run-json-repro-ao-s26.md`, reported
17:27:55Z): `git ls-tree -r HEAD` → 0 matching lines, `git log --all` on the pathspecs → 0 commits, and
`git rev-list --all --objects` → 0 matching objects, i.e. the records were **never committed**, not deleted after the
fact. `phase5-results/INDEX.md:23` still lists criterion 13 as **CI-ONLY** expecting exactly `c13-parity-ci-run.json` +
`ci/<run-id>/matrix-jobs.json`, and `:50` still reads "**Entirely missing (5):** c5, c6, c7, c13, c16" — both quotes
reproduce verbatim. There is also **0 successful `parity.yml` run** on this branch (re-read 17:24:29Z: 30 rows, 23
queued + 7 completed failures, 0 successful), so R1–R4 could not have been produced by a green matrix yet.

## 4. Verdict and bounds

**All four C13 records are confirmed absent by both mechanisms the task names — `test -e` (5/5 paths exit 1) and
`find` (0 hits on every pattern, 0 `ci` directories, 0/16 per-cell JUnit names) — with a clean, 45-entry
`phase5-results/` and 0 matching index/HEAD/history/object entries. Criterion 13 therefore remains NOT MET and its
evidence cannot be captured until a `parity.yml` run goes green.**

Bounds, in the doc's own "correction 4" spirit:
1. These are **name-bound** searches. A differently named C13 record would not be caught; the fix document says so at
   `:125–130`. A deliberately looser `find … -iname 'junit*'` returns
   `.venv/lib/python3.11/site-packages/_pytest/junitxml.py` (+ `.pyc`) — an installed pytest module, not evidence —
   which is why `.venv` is pruned above.
2. `test -e` proves absence only in the **mutable worktree** at this cutoff; the HEAD-tree / all-refs / all-objects
   checks in §3 of the AO report are what make the claim time-independent.
3. Live CI numbers (30 rows, 7 failures) move under a busy branch and must be re-read at any later cutoff; only
   "0 successful" is durable so far.
4. `plans/work-p5-c13-ci-evidence-fix-s26.md` (20,565 B, 278 L, 15:21:33Z) remains the tip and is still **UNREVIEWED**
   — `plans/` contains `review-work-p5-c13-ci-evidence-s26.md` (CHANGES_REQUESTED, 15:13:01Z) for the *base* report but
   no review of the fix; its four CR items are answered in text (§5 mapping in the AO report).
