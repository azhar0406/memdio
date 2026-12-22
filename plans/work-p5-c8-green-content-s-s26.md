# P5-C8-GREEN-CONTENT-S-S26 — all 11 lines of c8-native-green-run.txt, verbatim

**Task:** Quote all 11 lines of `phase5-results/c8-native-green-run.txt` verbatim.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the C8 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c8-native-green-run.txt` |
| Lines (`wc -l`) | **11** |
| Bytes (`wc -c`) | **1,212** |
| SHA-256 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |

## 2. All 11 lines (byte-exact)

| Line | Content |
|---:|---|
| 1 | `#UTC 2026-12-17T03:34:42Z` |
| 2 | `# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` |
| 3 | `# --- successful native run (memdio_rs wheel installed) ---` |
| 4 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 5 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 6 | (blank) |
| 7 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 8 | `........................................................................ [ 88%]` |
| 9 | `.........                                                                [100%]` |
| 10 | `81 passed in 38.12s` |
| 11 | `# exit: 0` |

## 3. Cross-check

- **L10 `81 passed in 38.12s`** — the green-leg pass count is **81** (the full 5-file native
  parity/determinism/cross-language suite) — substantially larger than the red-leg's 11-test file
  scope. The [88%]/[100%] progress split (L8/L9) is the two-row progress bar (72 + 9 = 81 dots).
- **L11 `# exit: 0`** — the run's exit marker is present (exit 0, all green).
- **L3** anchors the result as a *successful native run* (memdio_rs wheel installed).

## 4. Conclusion

`phase5-results/c8-native-green-run.txt` is **1,212 bytes / 11 lines**, SHA-256
`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`, tracked. All 11 lines are quoted
byte-exact above (UTC at L1, the 5-file run command at L2, the wheel banner at L3, the
pytest-asyncio warning at L4–L7, the [88%]/[100%] progress bar at L8–L9, **`81 passed in 38.12s`**
at L10, and **`# exit: 0`** at L11). **0 defects; no re-run performed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C8 command was not re-executed.*