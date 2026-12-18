# P5-C8-GREEN-COMMAND-LINES-AV-S26 — verbatim L1–L11 of c8-native-green-run.txt

**Task:** Quote lines 1–11 of `phase5-results/c8-native-green-run.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C8 command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c8-native-green-run.txt` |
| **Lines (`wc -l`)** | **11** |
| **Bytes (`wc -c`)** | **1,212 B** |
| **SHA-256** | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| Git | tracked, clean |
| mtime | 2026-12-17 03:35:21Z |
| Final byte | `\n` (newline-terminated; 11 `\n` bytes = 11 physical lines) |

The file is exactly 11 lines, so L1–L11 is the **entire** file.

## 2. Lines 1–11 verbatim (byte-exact, `cat -A`)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `#UTC 2026-12-17T03:34:42Z` |
| **L2** | `# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` |
| **L3** | `# --- successful native run (memdio_rs wheel installed) ---` |
| **L4** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L5** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| **L6** | *(empty line)* |
| **L7** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L8** | `........................................................................ [ 88%]` |
| **L9** | `.........                                                                [100%]` |
| **L10** | `81 passed in 38.12s` |
| **L11** | `# exit: 0` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output); L11 is the
file's final line.

### Reading of the lines

- **L1** — the `#UTC` timestamp header: `2026-12-17T03:34:42Z`.
- **L2** — the **exact command** (`# CMD:`), verbatim: the `MEMDIO_PARITY_REQUIRE=1` parity gate with
  the project venv interpreter running **five** test modules together:
  `test_native_python_byte_parity.py`, `test_codec_determinism.py`, `test_codec_parity_matrix.py`,
  `test_loader_pipeline_parity.py`, and `test_rust_dsp_cross_language.py`.
- **L3** — the section banner: `# --- successful native run (memdio_rs wheel installed) ---` —
  i.e. this is the **green** (passing) native run, recorded after the `memdio_rs` wheel was installed.
- **L4–L7** — the `pytest-asyncio` deprecation warning about the unset
  `asyncio_default_fixture_loop_scope` option (path → message → `warnings.warn(...)` tail). This is
  an **informational** warning, not a failure.
- **L8–L9** — the progress bars: 72 dots `[ 88%]` then 9 dots `[100%]` (72 + 9 = **81** dots, matching
  the test count below).
- **L10** — the **pytest summary**: **`81 passed in 38.12s`** — 81/81 pass, wall-time 38.12 s, no
  `failed`/`skipped`/`error` tokens.
- **L11** — the footer **`# exit: 0`** — the process exit code, the "passes / exits 0" verdict line.

## 3. Cross-check

- The 81-test total is consistent with the five-module pytest invocation on L2 (a combined
  native-parity + codec + determinism + matrix + loader + cross-language DSP run), recorded as
  **all-passing** (81 passed) with **exit code 0** (L11) — i.e. the **green** (passing) native leg of
  criterion 8.
- Identity (11 L / 1,212 B / sha `49e12730…`) is fresh to this task; the earlier C8 red-run task
  (`c8-native-red-run…`) recorded a *different* file (35,134 B / 634 L), so this **green** file is a
  distinct artifact. Live identity corroborates the "successful native run" banner on L3 and the
  `81 passed` / `exit: 0` outcome.

## 4. Conclusion

`phase5-results/c8-native-green-run.txt` is **11 lines / 1,212 B**, SHA-256
**`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`**, tracked, clean,
newline-terminated. **Lines 1–11** (the whole file) are quoted byte-exact above: a `#UTC
2026-12-17T03:34:42Z` header, the exact `# CMD:` of the 5-module parity pytest run, the
`# --- successful native run (memdio_rs wheel installed) ---` banner, the pytest-asyncio deprecation
warning (L4–L7), the 88%/100% progress bars (L8–L9), **`81 passed in 38.12s`** (L10), and the
**`# exit: 0`** verdict (L11). **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C8 command was not re-executed.*