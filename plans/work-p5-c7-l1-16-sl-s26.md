# P5-C7-L1-16-SL-S26 — c7-optout-leg-s24.txt, L1–L16 Verbatim

**Task:** Quote L1-16 verbatim of `c7-optout-leg-s24.txt`; write `plans/work-p5-c7-l1-16-sl-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- Source: `phase5-results/c7-optout-leg-s24.txt` (tracked; `git ls-files --error-unmatch` succeeded)
- Report path: `plans/work-p5-c7-l1-16-sl-s26.md`
- File sha256: `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`
- 16 lines, 1256 bytes total, plain LF (0 CR)
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git log -1 --format='%H %s'` on the file: `dfdef82edec067880cca8b6592adbfaa01eddc3f wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`
- `git status --porcelain --untracked-files=no -- phase5-results/c7-optout-leg-s24.txt`: empty (clean)

## Exact Text — lines 1–16, verbatim
```
Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
Versions: Python 3.11.2, pytest 9.2.0
Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
UTC: Thu Dec 17 06:51:07 UTC 2026
HEAD: 64fae9b
Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91

---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
................                                                         [100%]
16 passed in 14.72s
---
Exit Code: 0
```

## Exact Match Check

- The fenced block above is byte-identical to `phase5-results/c7-optout-leg-s24.txt` (verified by extracting the fenced region and comparing 1256 bytes).
- No non-ASCII bytes exist in the file (pure ASCII).
- No CR; plain LF endings throughout. L7 and L11 are empty (0 content bytes, 1 LF byte each).
- `wc -l -c` reports 16 lines / 1256 bytes; `sha256sum` reports `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`.

## Status

- All 16 lines quoted verbatim; byte-exact against the live source.
- No source files were modified.
