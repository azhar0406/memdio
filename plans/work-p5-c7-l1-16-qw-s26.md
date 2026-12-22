# Work Plan — P5 C7 Opt-out/fallback leg preserves parity (s24)

**File:** `c7-optout-leg-s24.txt`
**Quoted lines:** L1–L16

## Verbatim lines

1. Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
2. Versions: Python 3.11.2, pytest 9.2.0
3. Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
4. UTC: Thu Dec 17 06:51:07 UTC 2026
5. HEAD: 64fae9b
6. Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
7. 
8. ---
9. /home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
10. The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default to keep the current behavior.
11. 
12.   warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
13. ................                                                         [100%]
14. 16 passed in 14.72s
15. ---
16. Exit Code: 0

## Notes

- Lines 1–16 above are quoted byte-exact from `c7-optout-leg-s24.txt`.
- This review file only records the verbatim content; no source edits were made.

*Read-only. No source, plan, decision, or evidence files were edited; no Git mutation; no network;
no benchmark.*
