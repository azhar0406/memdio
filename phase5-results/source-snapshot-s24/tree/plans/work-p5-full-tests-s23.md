# P5-FULL-TESTS — Local Phase 5 Validation (Session 23)

- Run date: 2026-12-16 (UTC)
- Scope: independent validation only; no source, test, or golden files were edited for this run.
- Working tree caveat: when inspected after the run, `memdio-rs/src/dsp.rs`, `memdio-rs/src/lib.rs`, and `memdio-rs/tests/byte_parity.rs` contained the warning-producing code reported in `plans/work-c12-audit.md` (for example the unused `MC3M_CHANNELS` import and generated test names without the documented allows). This is a description of the current checkout, not a change made by this validation task.

## Results

| Check | Exact command(s) | Version | UTC interval | Exit | Result |
|---|---|---|---|---:|---|
| Ruff | `uvx ruff --version`; `uvx ruff check .` | Ruff 0.17.7 | 2026-12-16 18:50:46Z–18:50:46Z | 1 | FAIL: 3 F401 errors (`hashlib` in `tests/test_codec_determinism.py`; `string` and `numpy` in `tests/test_native_python_byte_parity.py`). |
| Golden generator check #1 | `uv run python --version`; `uv run python memdio-rs/tests/gen_parity_goldens.py --check` | Python 3.11.2 | 2026-12-16 18:50:46Z–18:50:47Z | 1 | FAIL: drift reported for `tests/parity_vectors/codec_vectors.json`; generator says regenerate, but no regeneration was performed. |
| Golden generator check #2 | `uv run python --version`; `uv run python memdio-rs/tests/gen_parity_goldens.py --check` | Python 3.11.2 | 2026-12-16 18:52:29Z–18:52:30Z | 1 | FAIL: same drift for `tests/parity_vectors/codec_vectors.json`. |
| Python test suite | `.venv/bin/python --version`; `.venv/bin/python -m pytest --version`; `.venv/bin/python -m pytest -q tests/` | Python 3.11.2; pytest 9.2.0 | 2026-12-16 18:50:46Z–18:52:22Z | 1 | FAIL: 2 failed, 436 passed, 3 skipped (441 collected); one warning. Failures: `tests/test_api.py::test_recall_returns_stored_content` expected HTTP 200 but got 500; `tests/test_rust_extension.py::TestRustSourceCompiles::test_cargo_build` build exit 101 because the linker could not find `-lpython3.14`. |
| Rust crate tests | `cd memdio-rs && rustc --version`; `cd memdio-rs && cargo --version`; `cd memdio-rs && cargo test --locked` | rustc 1.79.0 (129f3b996 2024-06-10); cargo 1.79.0 (ffa9cf99a 2024-06-03) | 2026-12-16 18:50:46Z–18:51:08Z | 0 | PASS: 115 passed, 0 failed across test binaries (29 + 72 + 5 + 8 + 1). Compiler warnings were emitted: 3 library warnings and 53 `byte_parity` test warnings in the current checkout. |

## Overall

Validation is **not fully passing**. Cargo tests pass, but Ruff, both golden checks, and pytest fail as detailed above. No fixes were attempted because this task was validation-only. The pytest output's first failure involved a recall API response of 500; the second was the Rust extension build's unresolved Python 3.14 linker library.
