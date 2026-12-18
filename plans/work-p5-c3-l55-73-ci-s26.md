# P5-C3-L55-73-CI-S26 — L55-73 of `c3-native-python-byte-parity-final-s24.txt`

**Task:** quote lines 55-73 verbatim of `phase5-results/c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size / lines | 5,516 B / 73 lines |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |

## L55-73 (verbatim)

```
RUN 1
command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
cwd: /home/node/work/memdio
env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:13Z
UTC end: 2026-12-17T07:52:14Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
...........                                                              [100%]
11 passed in 1.29s

================================================================================
VERIFY SUMMARY:
  run 1: exit code 0; output_bytes=793
  C3-VERDICT=PASS
```

L65 and L69 are empty. All lines end with a single LF.

## Result

L55-73 quoted above (the file's tail): the RUN 1 header (command, cwd, `MEMDIO_PARITY_REQUIRE=1`, UTC window, exit 0), the merged output (pytest-asyncio warning, 11 dots, `11 passed in 1.29s`), and the VERIFY SUMMARY (`run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS`). Whole file: 5,516 B, 73 lines, SHA-256 `7dbc44e7…6ce75`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l55-73-ci-s26.md` | created (this report) |
