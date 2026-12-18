# P5-AUTH-TESTS-G-S26 — test function count in tests/test_auth.py

**Task:** Count the test functions in `tests/test_auth.py` live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_auth.py` |
| Lines | **62** |
| Bytes | **1,970** |
| SHA-256 | `672a3dfdaf18739aedf0…` (prefix) |
| Git | tracked, clean |

## 2. Test-function count (two independent methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **6** |
| `pytest --collect-only -q` | **6 tests collected** (exit 0) |

**Count = 6.** No `@pytest.mark.parametrize` markers are present, so each function collects to
exactly one test (6 functions → 6 collected).

## 3. The 6 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
| 1 | 18 | `test_api_keys_file_created_with_owner_only_permissions` |
| 2 | 27 | `test_key_format_and_entropy` |
| 3 | 34 | `test_only_sha256_hash_is_stored` |
| 4 | 40 | `test_verify_valid_and_invalid_keys` |
| 5 | 47 | `test_revoke_key` |
| 6 | 57 | `test_multiple_users_isolated_in_store` |

Three functions use the `isolated_keys_file` fixture (#1, #3, #6); the other three (#2, #4, #5)
take no fixtures.

## 4. Conclusion

`tests/test_auth.py` (62 L / 1,970 B, tracked) contains **6 test functions**, confirmed by
`grep -c` (6) and by a read-only `pytest --collect-only` (6 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*