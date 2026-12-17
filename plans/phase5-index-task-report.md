# Phase 5 evidence index task - detail

**Date:** 2026-12-16 · **Branch:** `phase5-parity` · **Task:** build `phase5-results/INDEX.md` from the naming table in `plans/phase5-ci-evidence-plan.md`.

## Files read

- `plans/phase5-ci-evidence-plan.md` (S1 per-criterion table, S3 naming summary)
- `plans/phase5-exit-criteria.md` (criteria 1-16 proof commands)
- `phase5-results/` directory listing, `git status --short phase5-results`, `git ls-files phase5-results`
- Headers of the present files: c9, c10, c12, c15

## Files written

- `phase5-results/INDEX.md` (new, untracked) - the only file created or modified.

## Presence summary

| State | Criteria |
|---|---|
| Missing | 1, 2, 3, 4, 5, 6, 7, 8, 11, 14, 16 |
| Missing CI-only evidence | 13 (`gh` is not installed on this host) |
| Present but needs redo/header | 9 (wrong command: not the inverted grep over the criterion-9 file set), 10 and 15 (no command/tool-version/host/UTC header) |
| Present but not green | 12 (fmt and test pass; clippy, machete, deny blocked - tools not installed) |

Only `local-evidence.md` is committed in `phase5-results/`; the c9/c10/c12/c15 files and the INDEX are untracked working-tree files.

## Producer mapping

- Local runs on this host: criteria 1-12, 14-16 (c8 needs a scratch venv without the wheel).
- `parity.yml` GitHub Actions: criterion 13 only.
- No benchmarks or benchmark hosts were used.
