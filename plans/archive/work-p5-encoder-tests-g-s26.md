# P5-ENCODER-TESTS-G-S26 — count test functions in `tests/test_encoder.py`

**Task:** count test functions in `tests/test_encoder.py` live.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark or test run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `tests/test_encoder.py` |
| Size / lines | 2,531 B / 81 lines |
| SHA-256 | `60397ea7b11c82ab58fd4f22b82bd074a9ecaf23a363e01c3380dcc6f91312d9` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Count

**9 test functions**, all methods of two test classes; no `pytest.mark.parametrize`.

| # | Line | Class | Test |
|---:|---:|---|---|
| 1 | 18 | `TestSimpleEncoder` (L17) | `test_round_trip` |
| 2 | 25 | `TestSimpleEncoder` | `test_unknown_char_fallback` |
| 3 | 32 | `TestBinaryEncoder` (L31) | `test_ascii_round_trip` |
| 4 | 37 | `TestBinaryEncoder` | `test_unicode_round_trip` |
| 5 | 42 | `TestBinaryEncoder` | `test_empty_string_rejected` |
| 6 | 49 | `TestBinaryEncoder` | `test_large_text` |
| 7 | 54 | `TestBinaryEncoder` | `test_corruption_recovery` |
| 8 | 67 | `TestBinaryEncoder` | `test_truncated_data_raises` |
| 9 | 74 | `TestBinaryEncoder` | `test_corrupt_blob_raises_decode_error` |

## Result

9 test functions (2 in `TestSimpleEncoder`, 7 in `TestBinaryEncoder`).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-encoder-tests-g-s26.md` | created (this report) |
