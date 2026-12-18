# P5-C13-EXPECTED-NAMES-S26 — Expected C13 evidence filenames (from the plan)

**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. No path was created, moved, or checked for presence — this report lists only the
filenames the plan *expects* once C13 is captured. The only write is this file.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Task

List the expected C13 evidence filenames as defined by the governing C13 plan chain. No presence
or absence check is performed here.

## Plan chain that defines the C13 evidence names

| Doc | Role in naming |
|---|---|
| `plans/phase5-ci-evidence-plan.md` (row 13; §3 naming summary) | names the criterion-13 evidence files |
| `plans/work-p5-c13-capture-recipe-s24.md` (§5, §7.1) | final published paths, staging layout, request/response manifests |
| `plans/work-p5-c13-ci-capture-runbook-s24.md` (acceptance table A4–A6, §3.2, end state) | capture paths, per-cell JUnit/log content, raw job logs |
| `plans/work-p5-c13-artifact-checklist-s24.md` | the 16 required `junit-*` cell names and supplemental `parity-failure-*` |
| `plans/work-p5-c13-capture-acceptance-fix3-s24.md` (and fix / fix2) | gate → file bindings |

## 1. Top-level primary evidence (the two criterion-13 files)

| Filename | Source | Purpose |
|---|---|---|
| `phase5-results/c13-parity-ci-run.json` | evidence plan :66; recipe :12; runbook end state | JSON dump of `gh run view <id> --json jobs,conclusion` — the run/job evidence of record |
| `phase5-results/c13-parity-ci-run.txt` | runbook :24–25; recipe :15; evidence plan | Human-readable metadata/sidecar: exact commands, tools, host, UTC, selected run SHA/attempt, request manifest + response/file hashes |

## 2. The per-run capture directory — `phase5-results/ci/<run-id>/`

Captured under a fresh staging dir `phase5-results/ci/.staging-<run-id>/`, then atomically renamed
to the final `phase5-results/ci/<run-id>/` (recipe :126–135). Expected contents:

| Filename | Source | Notes |
|---|---|---|
| `phase5-results/ci/<run-id>/matrix-jobs.json` | runbook A4 | complete attempt-specific 16-job API response (exact raw bytes) + headers/meta |
| `phase5-results/ci/<run-id>/matrix-jobs.page-meta.json` | runbook A4 | pagination metadata for the jobs page |
| `phase5-results/ci/<run-id>/response-sha256.json` | recipe :94 | SHA-256 of every HTTP response, paths relative to the run dir |
| `phase5-results/ci/<run-id>/requests.jsonl` | recipe :70–71, :166 | one line per request (method, URL, status, headers path, body path, SHA) |
| `phase5-results/ci/<run-id>/<job>.log` | recipe :87, :128; runbook :17 | raw CI log per matrix job (from `GET /actions/jobs/<id>/logs`), 16 of them — never a concatenated `pytest-logs/` |
| `phase5-results/ci/<run-id>/pytest-logs/` | runbook :107 | per-cell `junit.xml`, `golden-check.log`, `rust-byte-parity.log`, `parity-pytest.log` |
| `phase5-results/ci/<run-id>/job-logs/` | runbook :105 | derived `pytest-logs/` concatenations only as a convenience; the raw logs above are authoritative |
| `phase5-results/ci/<run-id>/artifact-inventory.json` | checklist :81 | path/size/SHA-256 for every archive, log, and extracted file (archive hashes taken before extraction) |

Supplemental (optional, never a substitute for the above):
- `phase5-results/ci/<run-id>/…/run-jobs-<RUN_ID>.json` — run-level jobs (`GET /actions/runs/<id>/jobs`), supplemental only (runbook A4b).

## 3. CI workflow artifacts from `parity.yml` (16 cells)

The parity matrix is `os: [ubuntu-latest, macos-latest]` ×
`python-version: ["3.11","3.12","3.13","3.14"]` × `rust: ["0","1"]` = **16 cells** (review of
`work-p5-c13-artifact-names-s25.md` corrected the "8" typo to 16).

### 3a. Required test-result artifact — `junit-…` (`if: always()`, `retention-days: 7`)
Pattern: `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`
Paths: `junit.xml` + `pytest-logs/`.

| # | name | # | name |
|---|---|---|---|
| 1 | `junit-ubuntu-latest-py3.11-rust0` | 9 | `junit-macos-latest-py3.11-rust0` |
| 2 | `junit-ubuntu-latest-py3.11-rust1` | 10 | `junit-macos-latest-py3.11-rust1` |
| 3 | `junit-ubuntu-latest-py3.12-rust0` | 11 | `junit-macos-latest-py3.12-rust0` |
| 4 | `junit-ubuntu-latest-py3.12-rust1` | 12 | `junit-macos-latest-py3.12-rust1` |
| 5 | `junit-ubuntu-latest-py3.13-rust0` | 13 | `junit-macos-latest-py3.13-rust0` |
| 6 | `junit-ubuntu-latest-py3.13-rust1` | 14 | `junit-macos-latest-py3.13-rust1` |
| 7 | `junit-ubuntu-latest-py3.14-rust0` | 15 | `junit-macos-latest-py3.14-rust0` |
| 8 | `junit-ubuntu-latest-py3.14-rust1` | 16 | `junit-macos-latest-py3.14-rust1` |

### 3b. Failure-only artifact — `parity-failure-…` (`if: failure()`, `retention-days: 7`)
Pattern: `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`
Paths: `tests/parity_vectors/` + `pytest-logs/`. One per cell (same 16 name combinations as above
with the `parity-failure-` prefix). **Supplemental only** — never required for acceptance.

### 3c. Per-cell log content inside the `junit-*` / `pytest-logs/` capture (checklist :64–71)

| Log file | Present in |
|---|---|
| `pytest-logs/junit.xml` | all 16 cells |
| `pytest-logs/golden-check.log` | all 16 cells (`--check OK: no drift`) |
| `pytest-logs/rust-byte-parity.log` | all 16 cells (`test result: ok.`) |
| `pytest-logs/parity-pytest.log` | all 16 cells |
| `pytest-logs/red-leg.log` | cell 1 only (Ubuntu/3.11/rust0) |
| `pytest-logs/red-leg-junit.xml` | cell 1 only |
| `pytest-logs/red-leg-locator.log` | cell 1 only |
| `pytest-logs/red-leg-negative-control.log` | cell 1 only |
| `pytest-logs/red-leg-positive-control.log` | cell 1 only |

## 4. C13 in the single-source naming summary (evidence plan §3)

Within the full criterion set, C13 appears as:

```
phase5-results/
  c13-parity-ci-run.json
  ci/<run-id>/*.log        # raw CI logs, artifact-only, 90-day retention
```

with the human-readable `c13-parity-ci-run.txt` and the per-run `ci/<run-id>/` job/artifact/JUnit
layout spelled out by the capture chain (sections 1–3 above).

## 5. Status note (context only — not a presence check)

Per `work-p5-c13-ci-capture-runbook-s24.md:24–25` and the recipe, **all** of the above are absent
until a green latest run on `phase5-parity` at the approved SHA is captured and every acceptance
gate (A1–A14) passes; publication is atomic and fail-closed. This report does not assert which of
the names currently exist on disk.

## 6. Verdict

The plan chain defines exactly the expected C13 evidence filenames listed in sections 1–4:
- **2 top-level files:** `c13-parity-ci-run.json`, `c13-parity-ci-run.txt`;
- **one `ci/<run-id>/` directory** containing `matrix-jobs.json`, `matrix-jobs.page-meta.json`,
  `response-sha256.json`, `requests.jsonl`, `<job>.log` (×16), `artifact-inventory.json`, and the
  `pytest-logs/` + `job-logs/` subdirectories;
- **16 required `junit-…` artifacts** and **16 supplemental `parity-failure-…` artifacts**, one per
  matrix cell.

No filename was verified for existence; no file was created or moved.
