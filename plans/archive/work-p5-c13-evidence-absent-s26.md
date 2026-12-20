# P5-C13-EVIDENCE-ABSENT-S26 — the four required C13 evidence records are absent

**Task:** confirm the 4 required C13 evidence records are absent and list their expected paths.
**Mode:** READ-ONLY. This file is the only write. No source, plan, decision or evidence file was
edited; no Git-mutating command; no network call; no benchmark.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), root `/home/node/work/memdio`.

**Verdict: ABSENT — 0 of 4 present.** `phase5-results/c13-parity-ci-run.json`,
`phase5-results/c13-parity-ci-run.txt`, the `phase5-results/ci/<run-id>/` capture directory and the
16 `junit-<os>-py<ver>-rust<n>` archives are all missing from the worktree, the Git index, every Git
ref's history and both preserved snapshots. C13 (CI-ONLY) therefore remains NOT MET.

---

## 1. Requirement basis

| Source | What it establishes |
|---|---|
| `plans/phase5-ci-evidence-plan.md:36` | Row 13 evidence: `c13-parity-ci-run.json` (output of `gh run view <id> --json jobs,conclusion`) plus artifact `ci/<run-id>/matrix-jobs.json` |
| `plans/phase5-ci-evidence-plan.md:66` | Artifact inventory lists `c13-parity-ci-run.json`; `:70` lists `ci/<run-id>/*.log` (raw CI logs) |
| `plans/phase5-ci-evidence-plan.md:85–87` | “The job list, not a green checkmark”: the JSON dump is the evidence |
| `phase5-results/INDEX.md:23` | Row 13: required evidence `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json`, marker **CI-ONLY**; `:50` “Entirely missing (5): … c13 …”, `:54` “CI-ONLY: c13” |
| `plans/work-p5-c13-capture-recipe-s24.md:12–16` | Evidence deliverables: the JSON, `ci/<run-id>/matrix-jobs.json`, `ci/<run-id>/<job>.log`, the `.txt` sidecar, plus raw responses/headers, workflow-at-SHA, archives, extracted artifacts, `artifact-inventory.json`, `requests.jsonl` |
| `plans/work-p5-c13-ci-capture-runbook-s24.md:24,58–60,207` | C13 not captured yet; final paths must all be absent; end state = JSON/`.txt` + `ci/<run-id>/` with jobs/artifacts/JUnit |
| `plans/work-p5-c13-capture-acceptance-fix-s24.md:375` | `phase5-results/c13-parity-ci-run.json`, `…txt`, `phase5-results/ci/` recorded absent at 2026-12-17T09:35:03Z |
| `plans/work-p5-c13-artifact-checklist-s24.md:32` | The 16 required `junit-*` artifacts, one per matrix cell |
| `.github/workflows/parity.yml:213,217` | Artifact name `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`, paths `junit.xml` + `pytest-logs/`, `retention-days: 7` |
| `plans/work-p5-c13-blockers-s26.md:13–33,75` | The s26 presence audit: 4 concrete required records, “0 of the 4 … exists” |

**Counting.** This report takes “the 4 required records” as the four MISSING items counted at
`work-p5-c13-blockers-s26.md:75` (§1 table): run JSON, sidecar `.txt`, run capture directory, and the
16 per-cell JUnit archives. The recipe's §1 four deliverable paths (JSON, `matrix-jobs.json`,
`<job>.log`, `.txt`) are the file-level contents of the same set — every one of those paths is listed
below under R1–R4.

---

## 2. The four required records and their expected paths

All paths are relative to the repo root; `<run-id>`, `<job>`, `<os>`, `<py>`, `<rust>` are runtime
values. None of these paths may pre-exist before capture (fresh-path preflight,
`work-p5-c13-capture-recipe-s24.md:128`).

### R1 — Primary run/job evidence (JSON)

| | |
|---|---|
| Expected path | `phase5-results/c13-parity-ci-run.json` |
| Content | Output of `gh run view <id> --json jobs,conclusion` (or the curl equivalent): run id, attempt, head SHA, conclusion and the 16-job list |
| Defined by | evidence plan `:36,66,85–87`; INDEX `:23`; recipe `:12` |

### R2 — Human-readable sidecar (TXT)

| | |
|---|---|
| Expected path | `phase5-results/c13-parity-ci-run.txt` |
| Content | Exact commands, tool versions, host OS, UTC capture time, selected run SHA/attempt, request manifest and response/file hashes |
| Defined by | recipe `:15`; runbook `:59,207`; capture-acceptance fix `:375` |

### R3 — Run capture directory `phase5-results/ci/<run-id>/`

| Expected path (inside the directory) | Content |
|---|---|
| `phase5-results/ci/<run-id>/matrix-jobs.json` | Exact raw jobs response for the selected attempt (16 jobs, single complete page) |
| `phase5-results/ci/<run-id>/matrix-jobs.headers`, `…/matrix-jobs.page-meta.json` | Redacted headers and page/request metadata binding the raw page |
| `phase5-results/ci/<run-id>/selection.json` | Run/attempt selection basis |
| `phase5-results/ci/<run-id>/requests.jsonl`, `…/response-sha256.json` | Per-request provenance (method, URL, UTC, status, headers/body paths, bytes, SHA-256) |
| `phase5-results/ci/<run-id>/artifact-inventory.json` | Artifact listing (16 unexpired `junit-*`, no duplicates) |
| `phase5-results/ci/<run-id>/<job>.log` (16) | Raw job logs from `GET /actions/jobs/<job_id>/logs`, one per matrix job |
| `phase5-results/ci/<run-id>/workflow-at-<sha>.yml` | Workflow bytes at the run SHA (matrix + artifact contract) |
| `phase5-results/ci/<run-id>/artifacts/<artifact-name>/` | Extracted per-cell `junit.xml` + `pytest-logs/` (incl. the red-leg files in the ubuntu-py3.11-rust0 cell) |

Defined by: evidence plan `:36,67,85–87`; recipe `:13–16`; runbook `:79,166–167,207`; checklist §3–§5.

### R4 — 16 per-cell JUnit archives

Expected artifact names (2 OS × 4 Python × 2 Rust modes = 16), from `parity.yml:213`:

```
junit-ubuntu-latest-py3.11-rust0   junit-ubuntu-latest-py3.11-rust1
junit-ubuntu-latest-py3.12-rust0   junit-ubuntu-latest-py3.12-rust1
junit-ubuntu-latest-py3.13-rust0   junit-ubuntu-latest-py3.13-rust1
junit-ubuntu-latest-py3.14-rust0   junit-ubuntu-latest-py3.14-rust1
junit-macos-latest-py3.11-rust0    junit-macos-latest-py3.11-rust1
junit-macos-latest-py3.12-rust0    junit-macos-latest-py3.12-rust1
junit-macos-latest-py3.13-rust0    junit-macos-latest-py3.13-rust1
junit-macos-latest-py3.14-rust0    junit-macos-latest-py3.14-rust1
```

Downloaded per `archive_download_url`, hashed before extraction, extracted into fresh
`artifacts/<artifact-name>/` directories inside `phase5-results/ci/<run-id>/` (checklist §3–§4).

---

## 3. Absence evidence (fresh checks at capture)

| # | Command (from repo root) | Exit | Result |
|---|---|---:|---|
| A | `ls -ld phase5-results/c13-parity-ci-run.json phase5-results/c13-parity-ci-run.txt phase5-results/ci` | 2 | all three: “No such file or directory” |
| B | `find . -path ./.git -prune -o \( -name 'c13-parity-ci-run.*' -o -name 'matrix-jobs.json' -o -name 'page-meta.json' \) -print` | 0 | **no output** — no such file anywhere, including both snapshot trees |
| C | `find . -path ./.git -prune -o -type d -iname 'ci' -print` | 0 | **no output** — no `ci/` directory anywhere |
| D | `find . -path ./.git -prune -o -iname 'junit-*' -print` (and `-iname 'junit*.xml'`) | 0 | **no output** — no JUnit archive or JUnit XML anywhere |
| E | `ls phase5-results/` (45 entries) | 0 | no `c13*` entry and no `ci/`; newest evidence families are c1–c12, c14–c16 |
| F | `git ls-files \| grep -E 'c13-parity-ci-run\|phase5-results/ci/\|junit-(ubuntu\|macos)'` | 1 | no tracked path — never committed |
| G | `git log --all --oneline --name-only -- phase5-results/c13-parity-ci-run.json phase5-results/c13-parity-ci-run.txt phase5-results/ci` | 0 | **no commits** touch these paths on any ref |
| H | `ls phase5-results/source-snapshot-final-s24/tree/phase5-results/ \| grep -i '^ci$\|c13'` | 1 | no match in the final snapshot (B/C already cover the stable snapshot) |
| I | `find phase5-results -iname '*c13*' -print` | 0 | only snapshot copies of `plans/**/*c13*.md` documents under `source-snapshot-final-s24/tree/plans/` — plan files, not evidence |

**Result:** the records are absent in the working tree (A, B, C, D, E), the Git index (F), all refs'
history (G) and both content snapshots (B, C, H). The only `*c13*` paths under `phase5-results/`
are archived copies of planning documents (I), never evidence.

---

## 4. Related but not counted as the four records

| Item | Status | Note |
|---|---|---|
| `parity-failure-<os>-py<ver>-rust<n>` archives (`if: failure()`) | N/A | Supplemental only; no completed run could have produced them |
| Evidence headers (exact command, versions, host, UTC) | N/A | No evidence file exists to head-check (header rule: evidence plan `:73–75`) |
| Scratch API bodies (`/tmp/opencode/p5c13fix*`, `/home/node/tmp/opencode/p5c13-s26`) | present outside the repo | Investigation scratch (`*_runs.json`, `*_jobs.json`, `capture.sh`); not evidence of record and not in any tracked/committed path |

---

## 5. Consequences (no re-derivation here)

C13 is the one CI-only criterion (`INDEX.md:23,54`). With all four records absent, C13 stays
NOT MET; a green `parity.yml` run on the approved head plus the authorized capture chain is still
required, and the s26 blockers audit records the unmet gates (A1 SHA approval, A2/A3/A7 no green
16/16 run, A8 credential, A11 rate budget). Per `work-p5-c13-blockers-s26.md:75`, this report
confirms the same presence state at a later capture.

## 6. Result

| Record | Expected path | Present |
|---|---|---:|
| R1 run JSON | `phase5-results/c13-parity-ci-run.json` | **absent** |
| R2 sidecar TXT | `phase5-results/c13-parity-ci-run.txt` | **absent** |
| R3 capture directory | `phase5-results/ci/<run-id>/` (incl. `matrix-jobs.json`, job logs, manifests) | **absent** |
| R4 16 JUnit archives | `junit-<os>-py<ver>-rust<n>` (16 names) | **absent** (0/16) |

**0 of 4 present — ABSENT confirmed.** No evidence, source, plan or decision file was modified; no
Git-mutating command was run; no network call or benchmark was executed; only this report was
written.

---

*Read-only audit. All results are capture-time facts on the shared worktree.*