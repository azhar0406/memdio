# P5-C13-WORKFLOW-JOBS-P-S26 — job names + runners in .github/workflows/parity.yml

**Task:** Read `.github/workflows/parity.yml` live and list the job names and their runners with
line numbers.
**Mode:** READ-ONLY. Only this report is written. No source, plan, index, decision or fixture file
was edited; no Git mutation; no network; no benchmark. The file was read statically; no workflow
was triggered or run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `.github/workflows/parity.yml` |
| Lines (`wc -l`) | **217** |
| Bytes (`wc -c`) | **8,744** |
| SHA-256 | `1f46e54350659e919f4e…` (prefix) |
| Git | tracked, clean |

## 2. Workflow top-level structure

There is exactly **one job** in the file.

| Top-level key | Line | Meaning |
|---|---:|---|
| `name:` | 1 | `Parity` (workflow name) |
| `on:` | 3 | triggers (block continues through L11) |
| `jobs:` | 27 | the single job map begins here |

The triggers under `on:` (L3–L11) are `push`, `pull_request`, `workflow_dispatch` (L4, L5, L6).
The lines at that indentation are **workflow-trigger keys, not jobs.**

## 3. The job (name + runner + line numbers)

| Aspect | Line | Value |
|---|---:|---|
| Job key | **L28** | `parity:` |
| Display name | L29 | `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}` |
| **Runner** | **L30** | `runs-on: ${{ matrix.os }}` |

Job name = **`parity`** (L28); display name (L29) renders per cell as e.g. `ubuntu-latest py3.11
rust=0`. The runner is the matrix OS (`runs-on: ${{ matrix.os }}`, L30), i.e. whichever OS cell is
active.

## 4. Matrix (L34–L37) — what the runner expands over

| Axis | Line | Values |
|---|---:|---|
| `os` | L35 | `ubuntu-latest`, `macos-latest` (2) |
| `python-version` | L36 | `3.11`, `3.12`, `3.13`, `3.14` (4) |
| `rust` (USE_RUST) | L37 | `0`, `1` (2) |

Matrix expansion: **2 × 4 × 2 = 16 cells** (16 matrice cells), `fail-fast: false` (L33) so one
red cell does not cancel the rest.

## 5. Conclusion

`.github/workflows/parity.yml` (217 L / 8,744 B, tracked, clean, sha `1f46e543…`) contains a single
job:

- **`parity`** — L28; runner `runs-on: ${{ matrix.os }}` (L30); display name at L29; matrix at
  L34–L37 = **16 cells** (Ubuntu + macOS × Python 3.11–3.14 × Rust 0/1).

There are no other jobs and no other `runs-on` entries in the file. No workflow execution was
triggered.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark; the workflow was not triggered or run.*