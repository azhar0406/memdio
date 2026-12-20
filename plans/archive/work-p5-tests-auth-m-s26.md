# P5 Tests Auth M (s26)

**Task:** Count test functions in `tests/test_auth.py` live and record the file size, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T15:28:21Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_auth.py` — **1,970 bytes**, SHA-256 `672a3dfdaf18739aedf0b2a3e644eac88fca9a4eca6ad9ce8883cd22b6879743`, tracked and unmodified.

## Test function count

**6** `def test_` functions (`grep -c '^def test_'`), confirmed by a read-only collection: `6 tests collected` (exit 0). No test classes, no async tests.

| # | Line | Test |
|---:|---:|---|
| 1 | 18 | `test_api_keys_file_created_with_owner_only_permissions` |
| 2 | 27 | `test_key_format_and_entropy` |
| 3 | 34 | `test_only_sha256_hash_is_stored` |
| 4 | 40 | `test_verify_valid_and_invalid_keys` |
| 5 | 47 | `test_revoke_key` |
| 6 | 57 | `test_multiple_users_isolated_in_store` |

## Verdict

Confirmed: 6 test functions in a 1,970-byte file.
