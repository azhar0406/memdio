# D-3 Phase 2 Failure Inventory

Date: 2026-12-12
Environment: macOS, repo @ /Users/azhar/Documents/E-Drive/Projects/memdio, `.venv` (Python 3.14), pytest run via `uv run pytest`.
Mode: read-only audit. No code edits, no commits.

## Commands run

- `uv run pytest --collect-only -q` (also with `.` and over `benchmarks/`)
- `uv run pytest -q` (full suite) and `uv run pytest -q -rs` (skip reasons)

## Headline result

| Metric | Value |
|---|---|
| Collected tests | **408** |
| Passed | **407** |
| Failed | **0** |
| Skipped | **1** |
| Collection errors | **0** |
| Warnings | 1 (StarletteDeprecationWarning from fastapi/testclient, `httpx2` deprecation) |

The one skip:

- `tests/test_storage.py:33` — *"sqlite-vector extension not available in this environment"* (semantic-search test; the `sqliteai-vector` package is not installed in this venv).

## The expected ~8 collection errors did NOT reproduce

The task brief anticipated about 8 collection errors. In this environment:

- Full collection (`tests/` and project root) completes cleanly: `408 tests collected in 1.65s`, no `ERROR` blocks.
- `benchmarks/` collection: `no tests collected` (no test files there, no errors).
- Only one test file has a **module-level** hard import of an optional dependency:
  - `tests/test_bridge.py:3` → `import httpx` — provided by the **`bridge`** extra (`httpx>=0.27.0`). In an environment without the `bridge` extra this file would produce a collection error. It passes here because `httpx` is installed (also pulled in transitively by fastapi/starlette testclient usage).
- All other optional dependencies are imported lazily or guarded:
  - `fastembed` / `sqliteai-vector` (**`search`** extra: `fastembed>=0.7.0`, `sqliteai-vector>=0.9.0`) — **not installed** in this venv, yet no collection error: tests degrade/skip (see the skip above).
  - `openai` — installed; provided by the **`llm`** extra (`openai>=1.0.0`) and duplicated in the **`benchmark`** extra. `tests/test_llm.py` relies on the SDK being present ("openai SDK present in the dev/test env").
  - `anthropic` (**`anthropic`** extra: `anthropic>=0.40.0`) — not installed; no test imports it at module level, so no collection error.
  - `python-dotenv` (**`benchmark`** extra) — installed; not imported by any test at module level.
  - `dev` extra provides pytest, pytest-asyncio, pytest-cov, ruff, mypy (test runner itself, not a collection-error source).

## Conclusion / implication for Phase 2 CI

The ~8 collection errors expected by the task brief are **not present in the current dev venv**. If they exist, they would appear only in a *bare* CI environment with zero optional extras installed, where the only structural offender is `tests/test_bridge.py`'s hard `import httpx` (one error). Recommendation for the Phase 2 Python CI job: either install `.[bridge]` (+ as needed `.[llm]`, `.[benchmark]`) in CI, or make `test_bridge.py` guard the httpx import with a module-level `pytest.importorskip("httpx")`. Confirm the brief's expectation of ~8 errors against the intended CI environment — it may be stale.

## Extras → module → consumer map

| Package | pyproject extra | Consumers in tests | Module-level import? |
|---|---|---|---|
| httpx | `bridge` | tests/test_bridge.py | **Yes (only offender)** |
| fastembed | `search` | tests/test_storage.py (guarded) | No |
| sqliteai-vector | `search` | tests/test_storage.py (skips) | No |
| openai | `llm`, `benchmark` | tests/test_llm.py (runtime assert) | No |
| anthropic | `anthropic` | (none at module level) | No |
| python-dotenv | `benchmark` | (none in tests) | No |
