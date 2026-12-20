# P5-TESTS-API-R-S26 — test function count + file size of tests/test_api.py

**Task:** Count the test functions in `tests/test_api.py` live and record the file size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_api.py` |
| Lines (`wc -l`) | **130** |
| Bytes (`wc -c`) | **4,426** |
| SHA-256 | `f8994f79667419124dce…` (prefix) |
| Git | tracked, clean |
| `@pytest.mark.parametrize` markers | **0** |

## 2. Test-function count (two independent methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **9** |
| `pytest --collect-only -q` | **9 tests collected** (exit 0) |

**Count = 9.** No parametrization, so each function collects to exactly one test (9 → 9).

## 3. The 9 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
| 1 | 16 | `test_semantic_route_not_shadowed` |
| 2 | 42 | `test_missing_auth_header_rejected` |
| 3 | 49 | `test_non_bearer_header_401` |
| 4 | 56 | `test_invalid_key_401` |
| 5 | 63 | `test_valid_key_store_and_list` |
| 6 | 75 | `test_per_user_isolation` |
| 7 | 89 | `test_recall_returns_stored_content` |
| 8 | 104 | `test_recall_requires_auth` |
| 9 | 120 | `test_user_id_comes_from_key_not_request` |

## 4. Grouping (by concern)

- **Route integrity** (#1): the semantic recall route is not shadowed by another route.
- **Auth header / key validation** (#2–#4): missing header rejected, non-Bearer → 401, invalid
  key → 401.
- **Store & isolation** (#5–#6): a valid key stores + lists, per-user isolation of stored records.
- **Recall semantics** (#7–#9): recall returns stored content, recall requires auth, and the
  `user_id` comes from the key (not the request body).

All nine take the `api` fixture.

## 5. Conclusion

`tests/test_api.py` is **130 lines / 4,426 bytes** (tracked, clean, sha `f8994f79…`) and contains
**9 test functions** (no parametrization), confirmed by `grep -c` (9) and a read-only
`pytest --collect-only` (9 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*