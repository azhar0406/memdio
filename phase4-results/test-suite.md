# Phase 4 Bench Tooling — Test/Lint Health Report

**Date**: 2026-12-12 (refreshed run)
**Revision**: `7aa7bee` (`fix(bench): close the four Phase 4 review items and gate the A37 runner`)
**Interpreter**: Python 3.14.6 (`/Users/azhar/Documents/E-Drive/Projects/memdio/.venv/bin/python`)
**pytest**: 9.1.1
**ruff**: 0.15.20

## 1. Commands run (exact)

```
.venv/bin/python -m pytest memdio-rs/bench -q
.venv/bin/python -m pytest tests -q
.venv/bin/python -m ruff check memdio-rs/bench
.venv/bin/python -m ruff check memdio tests
```

## 2. Verbatim results

| Command | Summary line | Exit code |
|---|---|---|
| `pytest memdio-rs/bench -q` | **2957 passed in 17.02s** | 0 |
| `pytest tests -q` | **398 passed, 1 skipped, 1 warning in 10.44s** | 0 |
| `ruff check memdio-rs/bench` | **All checks passed!** | 0 |
| `ruff check memdio tests` | **All checks passed!** | 0 |

All commands run from the repo root with the project venv
(Python 3.14.6, pytest 9.1.1, ruff 0.15.20).

The single warning in the repo suite is an external
`StarletteDeprecationWarning` from `fastapi.testclient` (site-packages,
not our code).

## 3. History note

An earlier run (same date, before fixes) recorded `3 failed, 2927 passed`
in `memdio-rs/bench` plus 4 ruff errors, with findings on
`codec-speedup` emission gating and the `WITHDRAWN_SCOPE_B` semantic path
in `memdio-rs/bench/results_to_claims.py`. Those issues were subsequently fixed in the
bench code and test suite; the current run shows 2957 passed / 0 failed
and a clean ruff pass in both scopes.
