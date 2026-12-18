# P5-C8-GREEN-L1-11-BG-S26 — all 11 lines of `c8-native-green-run.txt`

**Task:** quote all 11 lines of `phase5-results/c8-native-green-run.txt` verbatim with its SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c8-native-green-run.txt` |
| Size / lines | 1,212 B / 11 lines |
| SHA-256 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |

## All 11 lines (verbatim)

```
#UTC 2026-12-17T03:34:42Z
# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py
# --- successful native run (memdio_rs wheel installed) ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are:

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
........................................................................ [ 88%]
.........                                                                [100%]
81 passed in 38.12s
# exit: 0
```

L6 is empty; L7 begins with 2 spaces; L9 is 9 dots followed by spaces and `[100%]`. All lines end with a single LF.

## Result

All 11 lines quoted above; 1,212 B, 11 lines, SHA-256 `49e12730…d057f`. It records the successful native run (memdio_rs wheel installed) under `MEMDIO_PARITY_REQUIRE=1`: 81 passed in 38.12s, `# exit: 0`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-green-l1-11-bg-s26.md` | created (this report) |
