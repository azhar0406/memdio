# P5-C4-L15-24-BY-S26 — L15-24 of both C4 evidence files

**Task:** quote lines 15-24 verbatim of both C4 evidence files.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Path | Size / lines | SHA-256 |
|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B / 34 lines | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B / 34 lines | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

## `USE_RUST0.txt` L15-24 (verbatim)

```
--- BEGIN FULL OUTPUT ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 14.66s
--- END FULL OUTPUT ---
Exit code: 0

```

## `USE_RUST1.txt` L15-24 (verbatim)

```
--- BEGIN FULL OUTPUT ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 9.34s
--- END FULL OUTPUT ---
Exit code: 0

```

L18 and L24 are empty in both files; L17 is the long 429-character warning line. The two ranges are identical except L21: `12 passed in 14.66s` (USE_RUST0) vs `12 passed in 9.34s` (USE_RUST1). Both files end at L34 with a trailing LF.

## Result

Both L15-24 ranges quoted above: the FULL OUTPUT begin banner, the pytest-asyncio warning, 12 dots, the pass line, the end banner, `Exit code: 0` and an empty line. Only the elapsed time differs (14.66s vs 9.34s). Both files: 34 lines; 2,818 B / 2,817 B; SHA-256 `8787971e…748b` / `8d94c63b…f246`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l15-24-by-s26.md` | created (this report) |
