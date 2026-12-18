# P5 C6 loader-pipeline parity — s25

**Task:** rerun the Phase 5 criterion 6 loader-pipeline parity tests and record output and exit.
**Mode:** read-only apart from this file. No source edit, no git mutation, no benchmark.

## What "C6" means here

Phase 5 exit criterion 6 (`plans/phase5-exit-criteria.md:10`): "Loader contract passes. Proof:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. Local-only."
The same file is Step 4's loader leg in `plans/phase5-verify-script-map.md:22`.

## Command

```
MEMDIO_PARITY_REQUIRE=1 uv run python -m pytest -q tests/test_loader_pipeline_parity.py
```

Notes on invocation:
- `python3 -m pytest` fails with "No module named pytest" (system Python has no pytest);
  the project `.venv` (via `uv run`) is the working interpreter, pytest 9.2.0.
- No cargo build/test job was running at the time (only long-lived MCP servers / kache daemon).

## Result

- **Exit code: 0**
- **Summary line:** `12 passed in 13.47s`
- One non-blocking `PytestDeprecationWarning` from `pytest_asyncio` (unset
  `asyncio_default_fixture_loop_scope`); it does not affect the result.

Criterion 6's stated proof (exit 0) is met at HEAD `e1b9066`, branch `phase5-parity`.
