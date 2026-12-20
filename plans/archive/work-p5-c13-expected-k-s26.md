# P5-C13-EXPECTED-K-S26 — Expected C13 evidence filenames (from exit-criteria.md + plan)

**Task:** List the expected C13 evidence filenames from
`plans/phase5-exit-criteria.md` and the evidence plan, with citations.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `grep`, `nl`, and `read` only over two plan files.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**Criterion 13 is the only criterion the plan marks as genuinely CI-produced**, and the plan names
**three** expected C13 evidence artifacts under `phase5-results/`:

| # | Expected C13 evidence filename (under `phase5-results/`) | Source + line | Role |
|---:|---|---|---|
| 1 | `c13-parity-ci-run.json` | `plans/phase5-ci-evidence-plan.md:36` (table) and `:66` (naming summary) | Primary evidence — the `gh run view <id> --json jobs,conclusion` dump |
| 2 | `ci/<run-id>/matrix-jobs.json` | `plans/phase5-ci-evidence-plan.md:36` (artifact) | CI artifact — the job list proving no target silently dropped |
| 3 | `ci/<run-id>/*.log` | `plans/phase5-ci-evidence-plan.md:70` (naming summary) and `:18` (base convention) | Raw CI logs, artifact-only, 90-day retention |

`phase5-results/c13-parity-ci-run.json` is the single **named C13 evidence file** in the plan's
naming summary (line 66). The two `ci/<run-id>/` entries are the CI-retention artifacts the plan
requires for criterion 13.

## 1. The criterion — `plans/phase5-exit-criteria.md:17`

> **13.** **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml`
> has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list
> --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no
> target silently dropped. **CI runners; no benchmark host.**

**Citation (live):** `grep -nE '13\.' plans/phase5-exit-criteria.md` → line 17 (the full text is quoted
above).

**What the criterion names:** the workflow `.github/workflows/parity.yml` and the command
`gh run list --workflow=parity.yml --limit 1`. It states the *condition* (all matrix jobs green, no
target dropped) but **does not itself name any evidence filename** — the artifact naming comes from the
evidence plan.

## 2. The evidence plan — `plans/phase5-ci-evidence-plan.md`

**Row 13 (line 36)** — the per-criterion table entry for C13:

- **CI producer:** "parity.yml — `gh run list --workflow=parity.yml --limit 1` success with all 16 jobs
  green; job list dump proves no silent target drop."
- **Evidence file:** "`c13-parity-ci-run.json` — output of `gh run view <id> --json jobs,conclusion`
  saved; artifact `ci/<run-id>/matrix-jobs.json`."

**Naming summary (lines 52–71)**, the "single source" list (line 66):

```
c13-parity-ci-run.json
...
ci/<run-id>/*.log                      # raw CI logs, artifact-only, 90-day retention
```

**Base conventions (lines 6–18):** evidence root is `phase5-results/`; name pattern
`phase5-results/<criterion-id>-<short-name>.{txt,json}` plus `phase5-results/ci/<run-id>/<job>.log`
for CI artifacts; CI retention via `actions/upload-artifact@v4`, `retention-days: 90`.

**Gap note (lines 85–86):** "Criterion 13's 'no target silently dropped' proof needs the **job list**
(`gh run view --json jobs`), not just the run conclusion — the JSON dump in `c13-parity-ci-run.json` is
the evidence, not a green checkmark." This ties the two JSON artifacts together: `matrix-jobs.json`
(jobs) complements the saved `c13-parity-ci-run.json`.

## 3. Cross-check / scope note

- The plan states **only criterion 13** is "genuinely CI-produced" (`:48`); every other criterion is
  marked **Local-only**, so `c13-parity-ci-run.json` is the plan's sole CI evidence filename.
- The plan's base convention (line 18) also implies the generic CI-artifact shape
  `phase5-results/ci/<run-id>/<job>.log`; the C13-specific artifact is named
  `ci/<run-id>/matrix-jobs.json` (line 36).
- **Authorship caveat (not a finding to correct):** the plan's row 12 notes the workflow as
  `parity.yml`/"rust.yml", and the criterion names `parity.yml` — but the plan's own header
  (`:3–4`) records that *today* only `ci.yml` exists and `parity.yml` is created later (H6). This is a
  plan-vs-reality note, unrelated to the C13 filename list.

## 4. Read-only confirmation

No file was read-modified, created, moved, deleted, or otherwise mutated. Reads were limited to
`grep`/`nl`/`read` over the two cited plan files. No Git command that changes the tree was run, and no
test or benchmark was executed. The only new artifact is this report.

## Conclusion

From `plans/phase5-exit-criteria.md:17` (criterion 13: matrix green on every claimed target, no target
silently dropped) and `plans/phase5-ci-evidence-plan.md`, the expected C13 evidence filenames are:
**`phase5-results/c13-parity-ci-run.json`** (primary evidence; `gh run view --json jobs,conclusion`
dump, `:36`/`:66`), **`phase5-results/ci/<run-id>/matrix-jobs.json`** (job-list artifact, `:36`), and
**`phase5-results/ci/<run-id>/*.log`** (raw CI logs, 90-day retention, `:18`/`:70`). Criterion 13 is the
plan's only CI-produced criterion, so these are its only C13 evidence artifacts.
