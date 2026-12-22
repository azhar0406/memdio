# Phase 5 Full Validation Rerun — Session 23

**Date:** 2026-12-17 UTC  
**Host:** Debian GNU/Linux 12, Linux x86_64.  
**Scope:** Independent local validation after reapplied source/test fixes. Source files and evidence artifacts were not edited by this validation; only this report was created. No git-mutating commands were run.

## Commands and results

| Check | Exact command(s) | Versions | UTC interval | Exit | Result |
|---|---|---|---|---:|---|
| Ruff | `uvx ruff --version`; `uvx ruff check .` | Ruff 0.17.7 | 2026-12-17T03:45:16Z–03:45:17Z | 0 | PASS — `All checks passed!` |
| Golden check #1 | `uv --version`; `uv run python --version`; `uv run python memdio-rs/tests/gen_parity_goldens.py --check` | uv 0.13.5; Python 3.11.2 | 2026-12-17T03:45:16Z–03:45:17Z | 0 | PASS — `--check OK: no drift`. |
| Golden check #2 | `uv --version`; `uv run python --version`; `uv run python memdio-rs/tests/gen_parity_goldens.py --check` | uv 0.13.5; Python 3.11.2 | 2026-12-17T03:45:16Z–03:45:17Z | 0 | PASS — `--check OK: no drift`. |
| Relevant pytest suites | `.venv/bin/python --version`; `.venv/bin/python -m pytest --version`; `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` | Python 3.11.2; pytest 9.2.0 | 2026-12-17T03:45:16Z–03:46:19Z | 0 | PASS — **81 passed, 0 failed** in 62.55s. One `pytest-asyncio` deprecation warning about unset `asyncio_default_fixture_loop_scope`; no test failure. |
| Rust format and tests | From `memdio-rs/`: `rustc --version`; `cargo --version`; `cargo fmt --check && cargo test --locked` | rustc 1.79.0 (129f3b996 2024-06-10); cargo 1.79.0 (ffa9cf99a 2024-06-03) | 2026-12-17T03:45:16Z–03:45:32Z | 0 | PASS — format check passed; **115 passed, 0 failed** across test targets (29 + 72 + 5 + 8 + 1). No compiler warnings in output. |

## Summary

All requested checks passed. The generator's two check-only runs reported no drift; no golden files were regenerated. The Python parity test run reported the noted non-failing pytest-asyncio configuration deprecation warning.
