# P5-C13-ABSENCE-SUMMARY-BE-S26 — live absence checks for the C13 CI evidence artifacts

**Task:** Summarize the live absence checks for `c13-parity-ci-run.json` / `c13-parity-ci-run.txt` and
the `phase5-results/ci/` junit archives.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark; no CI call. (No `gh` is available
and no network is permitted, so the CI side is **not** probed — this is a local file-existence audit
only.)
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Live filesystem absence checks

| # | Check | Command (read-only) | Result |
|---:|---|---|---|
| 1 | `c13-parity-ci-run.json` anywhere (excl. `.venv`) | `find . -path ./.venv -prune -o -name 'c13-parity-ci-run.json' -print` | **ABSENT** (0 matches) |
| 2 | `c13-parity-ci-run.txt` anywhere (excl. `.venv`) | `find . -path ./.venv -prune -o -name 'c13-parity-ci-run.txt' -print` | **ABSENT** (0 matches) |
| 3 | Any file matching `c13-parity-ci-run*` | `find . -name 'c13-parity-ci-run*' \| wc -l` | **ABSENT** (0 matches) |
| 4 | Any file whose name starts with `c13*` | `find . -path ./.venv -prune -o -name 'c13*' -print \| wc -l` | **ABSENT** (0 matches) |
| 5 | Any `junit*` file anywhere (excl. `.venv`) | `find . -path ./.venv -prune -o -iname 'junit*' -print \| wc -l` | **ABSENT** (0 matches) |
| 6 | Any archive (`.zip`/`.tar.gz`/`.tgz`/`.tar`/`.xml`) under `phase5-results/` | `find phase5-results -type f \( -name '*.zip' -o -name '*.tar.gz' -o -name '*.tgz' -o -name '*.tar' -o -name '*.xml' \) \| wc -l` | **ABSENT** (0 matches) |
| 7 | The directory `phase5-results/ci/` | `test -d phase5-results/ci` | **ABSENT** (`ls` exit 1, directory does not exist) |

**Live filesystem: all 7 checks negative — no C13 CI evidence artifact exists on disk.**

## 2. Git-tracked absence checks

| # | Check | Result |
|---:|---|---|
| 1 | `git ls-files 'phase5-results/*' \| grep -i 'c13'` → 24 | All 24 are **planning documents** `plans/work-p5-c13-*.md` / `plans/review-p5-c13-*.md` embedded in the two snapshot trees (`source-snapshot-s24/tree/…` and `source-snapshot-final-s24/tree/…`). **0** are `phase5-results/c13*` evidence artifacts. |
| 2 | `git ls-files 'phase5-results/*' \| grep -icE 'junit\|\.xml$\|\.zip$\|/ci/'` | **0** — no junit archive, no `.xml`, no `.zip`, and no `phase5-results/ci/` path is git-tracked. |

**Git: no C13 CI evidence artifact is tracked; the only `c13`-named tracked files are C13 *task
reports* (planning docs), which is expected.**

## 3. Snapshot-manifest absence checks (parsed as JSON, `files` list)

| Manifest | `files` entries | Entries with `c13` in a path | `phase5-results/c13*` evidence entries | `phase5-results/ci/` / junit entries | `.xml`/`.zip`/`.tar.gz`/`.tgz`/`.tar` entries |
|---|---:|---:|---:|---:|---:|
| `source-snapshot-s24/manifest.json` (id `p5-stable-s24-…043400Z`, 2026-12-17T04:34:00Z) | 691 | 7 (all `plans/*.md` C13 task reports) | **0** | **0** | **0** |
| `source-snapshot-final-s24/manifest.json` (id `p5-final-s24-…075112Z`, 2026-12-17T07:51:12Z) | 1542 | 17 (all `plans/*.md` C13 task reports: the 7 nested s24-tree re-embeddings + the 10 `plans/work|review-p5-c13-status*-s24.md`/script-draft reports) | **0** | **0** | **0** |

**Both manifests: 0 C13 CI evidence entries; 0 `phase5-results/ci/` or junit entries; 0 archive/`.xml`
entries.** (The earlier raw `grep -c c13` counts were inflated by sha256-substring collisions such as
`c135a42…` / `c134fa4…`; the JSON-level parse above is the authoritative count.)

## 4. What the "c13" artifacts that *do* exist are

The only `c13`-named artifacts anywhere are **C13 task/planning documents** (not evidence):
- **Live:** `plans/work-p5-c13-expected-k-s26.md`, `plans/work-p5-c13-latest-state-s26.md`,
  `plans/work-p5-c13-manifest-entries-u-s26.md`, `plans/work-p5-c13-capture-acceptance-fix-s24.md`,
  etc. (and the many `work-*`/`review-*` reports that cite the expected `c13-parity-ci-run.*` names
  — 165 files reference the expected filename, 65 reference the expected `phase5-results/ci/` dir).
- **In both snapshot trees:** the s23/s24 C13 work & review reports (script drafts, prep, access,
  status).

These *reference* the expected C13 evidence artifacts; they do not *contain* them.

## 5. Why the absence is the expected/consistent state

- **Criterion 13 is CI-only.** `plans/phase5-exit-criteria.md:17` (criterion 13) states the proof is
  that `.github/workflows/parity.yml` covers the full matrix (Ubuntu + macOS × Python 3.11–3.14 ×
  `MEMDIO_USE_RUST=0,1`) and that `gh run list --workflow=parity.yml --limit 1` identifies a
  successful run with all matrix jobs green — explicitly **"CI runners; no benchmark host."**
- The expected local artifacts (`c13-parity-ci-run.json`/`.txt` and the `phase5-results/ci/` junit
  archives) are the **CI-generated** junit/run evidence that would be *captured from* a green CI run.
  They are therefore **not expected to exist locally** on this host (which is not a CI runner and has
  no network/`gh` here).
- This matches the earlier **P5-C13 local evidence-absence** task this session (which already
  confirmed there is no `phase5-results/c13*` file) and is consistent with the live
  `phase5-results/INDEX.md` marking criterion 13 as **CI-ONLY** (the CI matrix evidence is not captured
  locally) — the CI matrix is a separate, still-pending evidence surface.

## 6. Conclusion

**All C13 CI evidence artifacts are absent** — verified live (7 filesystem checks: `c13-parity-ci-run.json`,
`c13-parity-ci-run.txt`, any `c13-parity-ci-run*`, any `c13*` name, any `junit*`, any `.zip/.tar.gz/
.tgz/.tar/.xml` under `phase5-results/`, and the `phase5-results/ci/` directory), in Git (0 tracked
`phase5-results/c13*` or `ci/`/junit/`.xml`/`.zip` paths), and in **both** snapshot manifests (0
`phase5-results/c13*`, `ci/`/junit, or archive/`.xml` entries). The only `c13`-named artifacts are
**C13 planning/task documents** (work/review reports) that *reference* the expected evidence, which is
expected. The absence is **consistent with criterion 13 being a CI-only criterion** (CI runners, no
benchmark host): the `c13-parity-ci-run.*` files and `phase5-results/ci/` junit archives are
CI-generated and are not expected to exist on this non-CI host. **0 C13 CI evidence artifacts found
locally; 0 discrepancies with the recorded "CI-only / not-yet-captured" state.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; no CI call (no `gh`, no network permitted). Only this report was written.*