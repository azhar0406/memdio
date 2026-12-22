# P5-C7-L1-16-QU-S26 — Verbatim quote of L1–L16 of phase5-results/c7-optout-leg-s24.txt

**Task:** Quote L1–16 verbatim of `phase5-results/c7-optout-leg-s24.txt`.
**Mode:** read-only evidence verification / quote-verbatim (no source edits, no git mutations, no benchmarks)
**Capture:** 2026-12-18 03:32 UTC — root `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
**Tracked changes at capture:** none for this source file (`git status --porcelain -- phase5-results/c7-optout-leg-s24.txt` → empty; the file is tracked and clean)
**Live source:** `phase5-results/c7-optout-leg-s24.txt` (relative path from repo root)
- 1,256 bytes, 16 LF-terminated text lines (`wc -l` → 16; file is fully newline-terminated — final byte is `0x0A`, verified by `tail -c 1`)
- sha256: `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`
- No non-ASCII bytes: `grep -nP '[^\x00-\x7F]'` on the file returned nothing (all lines are pure ASCII)
- Git history: last commit touching the file is `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`

## Verbatim L1–L16 (byte-exact, as stored)

The block below is the exact byte content of lines 1–16 — no line-number prefixes, no stripping or added trailing spaces. It diffs byte-for-byte against the live file (see the footer).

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

## Line map (traceability, not a quote)

| Line | Bytes (incl. LF) | Exact content |
|------|------------------|---------------|
| 1  | 147 | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 2  | 38  | `Versions: Python 3.11.2, pytest 9.2.0` |
| 3  | 116 | `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 4  | 34  | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| 5  | 14  | `HEAD: 64fae9b` |
| 6  | 91  | `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 7  | 1   | (empty line) |
| 8  | 4   | `---` |
| 9  | 186 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 10 | 430 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 11 | 1   | (empty line) |
| 12 | 77  | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 13 | 80  | `................                                                         [100%]` |
| 14 | 20  | `16 passed in 14.72s` |
| 15 | 4   | `---` |
| 16 | 13  | `Exit Code: 0` |

## Verification footer

- Byte-exact check: the fenced block above was extracted from the live file with `sed -n '1,16p'` and diffed against `phase5-results/c7-optout-leg-s24.txt`; the diff was empty and `sha256sum` of the extracted block matches the file sha256 above.
- Sum of per-line byte counts = 1,256 = `wc -c` of the file.
- `wc -l` = 16 (number of LF bytes = number of text lines; the file is newline-terminated).
- No non-ASCII bytes anywhere in the file (greps for non-ASCII returned nothing).
- Read-only: no source files were edited, no git mutations were made, no tests or benchmarks were run; this report is the only new artifact (also covered by `git status --porcelain`, which lists it as an untracked new file only after this step).
