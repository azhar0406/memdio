# P5-C8-EVIDENCE-HEADS-R-S26 — first 5 lines of both C8 evidence files, verbatim

**Task:** Quote the first 5 lines of both C8 evidence files verbatim.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The files were read
statically; the C8 commands were **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Green leg (`c8-native-green-run.txt`) | Red leg (`c8-red-leg-scratch-venv.txt`) |
|---|---|---|
| Path | `phase5-results/c8-native-green-run.txt` | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Lines (`wc -l`) | **11** | **634** |
| Bytes (`wc -c`) | **1,212** | **35,134** |
| SHA-256 (16-digit prefix) | `49e12730d1c8706a` | `c2c29cfbe7b89724` |

These identities match the C8 evidence verified in this session (green 1,212 B / 11 L; red 35,134
B / 634 L).

## 2. First 5 lines — green leg (`c8-native-green-run.txt`), byte-exact

| Line | Content |
|---:|---|
| 1 | `#UTC 2026-12-17T03:34:42Z` |
| 2 | `# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` |
| 3 | `# --- successful native run (memdio_rs wheel installed) ---` |
| 4 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 5 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |

## 3. First 5 lines — red leg (`c8-red-leg-scratch-venv.txt`), byte-exact

| Line | Content |
|---:|---|
| 1 | `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)` |
| 2 | `# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)` |
| 3 | `# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt` |
| 4 | `# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` |
| 5 | `# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |

## 4. Cross-check

- Both headers record UTC at **L1** and the run command at **L2** (green) / **L4–L5** (red, the
  identified-test and whole-file legs).
- Green leg: the successful native run (wheel installed) over the 5 parity/determinism/cross-language
  test files; the two first body lines (L4–L5) are the pytest-asyncio deprecation warning + its
  explanatory paragraph.
- Red leg: the criterion-8 red re-run in a scratch venv (`/tmp/opencode/p5-c8-rerun-venv`) — L4 the
  identified native-dependent test (`::test_zlib_stream_c0_c5`), L5 the whole-file command.
- The two files' recorded results (green `81 passed in 38.12s` / red `red_full_rc=1`,
  `red_single_rc=1`, `neg_rc=0`, `green_rc=0`) are the C8 paired leg evidence; only the first 5 lines
  are quoted here per the task.

## 5. Conclusion

The first 5 lines of both C8 evidence files are quoted byte-exact above. Green leg
(`c8-native-green-run.txt`, 1,212 B / 11 L) opens with UTC (L1) and the 5-file native run command
(L2), then the wheel-installed banner (L3) and the pytest-asyncio deprecation warning (L4–L5). Red
leg (`c8-red-leg-scratch-venv.txt`, 35,134 B / 634 L) opens with UTC (L1), the red-leg banner (L2),
the self path (L3), and the two red-leg commands — the identified test (L4) and the whole-file
criterion-8 command (L5). **0 defects; files unchanged from prior verification.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark; the C8 commands were not re-run.*