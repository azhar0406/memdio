# P5 INDEX C13 Row vs Live Evidence (s26)

**Task:** Compare the `INDEX.md` row for criterion 13 against the live C13 evidence status and report mismatches with citations, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark; **no network call** (CI figures quoted from repo-local s26 captures). Only this report written.
**Capture:** 2026-12-17T14:46:43Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. INDEX row (as written)

`phase5-results/INDEX.md:23`:

> `| 13 | CI parity matrix green | c13-parity-ci-run.json + ci/<run-id>/matrix-jobs.json | CI-ONLY | Only CI-produced criterion; needs gh run view <id> --json jobs. Requires GitHub REST access (no secrets/tokens needed). |`

Related: `:50` lists c13 among "Entirely missing (5)"; `:54` "CI-ONLY: c13 (needs `gh` …)"; `:74`, `:75`, `:81` the rerun-checklist/access pointers.

## 2. Live C13 evidence status

- **Named evidence files absent:** `phase5-results/c13-parity-ci-run.json` does not exist (`ls` fails; `git ls-files` empty); `phase5-results/ci/` does not exist. Also absent per `plans/work-p5-c13-final-approval-s26.md` §0: `c13-parity-ci-run.txt` and the 16 `junit-*` archives — 0 of 4 required records on disk.
- **No green run ever:** 31 Parity runs, 0 with `conclusion=success`; newest run `50034004995` at `e1b9066` still `queued` (8 Ubuntu success / 8 macOS queued) — quoted from the repo-local capture `plans/work-p5-c13-latest-state-s26.md:38` (no API call this session).
- **Matrix definition correct:** `.github/workflows/parity.yml:34–38` — `os: [ubuntu-latest, macos-latest]`, `python-version: ["3.11","3.12","3.13","3.14"]`, `rust: ["0","1"]` = 16 cells.
- **Criterion text:** `plans/phase5-exit-criteria.md:17` — CI runners, no benchmark host.
- **Approval status:** NOT APPROVED / BLOCKED (CI-only); 17 C13 reviews: 5 APPROVED (documents only) / 12 CHANGES_REQUESTED (`plans/work-p5-c13-approval-status-check-s26.md:16,18`).

## 3. Mismatches and matches

| # | INDEX says | Live | Verdict |
|---|---|---|---|
| 1 | Evidence = `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | neither exists on disk (nor the other two required records) | **match** (as a description of what is owed; nothing on disk contradicts it) |
| 2 | Status CI-ONLY / "entirely missing" | no C13 evidence file exists; criterion NOT MET, blocked on CI | **match** |
| 3 | "Requires GitHub REST access (no secrets/tokens needed)" | access plan exists (`work-p5-c13-access-s23.md`); capture contract reviewed; the blocker is a green run, not tooling alone | **match / understated**: the deeper blocker is that no green run has ever existed (0/31) and the newest run is queued |
| 4 | Notes column empty of status detail | newer s26 records (`latest-state`, `blockers`, `final-approval`) document gates A1/A2/A3/A7/A8/A11 UNMET, A4 PENDING, and the O1–O6 unblock options | **omission** — INDEX is thinner than the live knowledge but not wrong |

The row's CI-ONLY classification is correct per the criterion (`phase5-exit-criteria.md:17`: "CI runners; no benchmark host"), and no local evidence contradicts the row: there is genuinely no C13 evidence record.

## 4. Verdict

**No factual mismatch; one scope note.** The INDEX row for criterion 13 accurately describes the required evidence names and the CI-ONLY status, and the named records are indeed absent live. The only refinement the newer records add is precision on the blocker: not merely "needs gh/REST access" but "no green Parity run has ever existed (0 of 31; newest `50034004995` queued)" plus the gate list — informational, not a contradiction.
