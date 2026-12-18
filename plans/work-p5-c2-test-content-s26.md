# P5-C2 Test Content (s26)

**Task:** Verify the C2 parity test file's byte size and case count live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (only pytest `--collect-only`, no execution). Only this report written.
**Capture:** 2026-12-17T14:0xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. File facts

| Fact | Live value |
|---|---|
| Path | `tests/test_codec_parity_matrix.py` |
| Size | **22,337 B** (526 lines) |
| SHA-256 | `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383` |
| Git | tracked, unmodified (`git status --porcelain` empty); last commit touching it `aa45cb3` (2026-12-13) |
| Pinned in final-s24 snapshot manifest? | YES — size and SHA-256 identical to the manifest entry |

## 2. Case count

`MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q --collect-only tests/test_codec_parity_matrix.py` → **12 tests collected**. This equals the 12 `def test_…` functions in the file (no `parametrize` decorators), listed at lines 287–493: 9 parity cases (`test_p_c01…` through `test_p_c08`), `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned` and `test_no_numeric_tolerance_predicates`.

The C4 evidence files report "12 passed / 0 skipped" for the same command, consistent with 12 collected cases.

## 3. Verdict

Confirmed: the file is 22,337 B with SHA-256 `32f66104…`, tracked and clean, pinned in the final snapshot, and collects exactly 12 test cases.
