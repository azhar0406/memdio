# P5-COLLECT-S26 Parity Test Collection (s26)

**Task:** Run `pytest --collect-only` on the four parity test files and record the collected test count and exit code.
**Mode:** READ-ONLY. No source, plan, decision or evidence files were edited. No git mutations.

## Collection Target
The following four parity-related test files in `tests/` were targeted (identified as the intended files despite the prompt calling them `.md`):
- `tests/test_codec_parity_matrix.py`
- `tests/test_loader_pipeline_parity.py`
- `tests/test_native_python_byte_parity.py`
- `tests/test_parity_native_locator.py`

## Results
- **Command:** `uv run pytest --collect-only tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_native_python_byte_parity.py tests/test_parity_native_locator.py`
- **Exit Code:** 0
- **Collected Tests:** 53 items

## Verification
The `pytest --collect-only` output confirmed a total of 53 tests collected across the four specified files.
