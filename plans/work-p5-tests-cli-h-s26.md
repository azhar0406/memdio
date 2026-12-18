# P5-TESTS-CLI-H-S26 — test function count + file size of tests/test_cli.py

**Task:** Count the test functions in `tests/test_cli.py` live and record the file size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_cli.py` |
| Lines (`wc -l`) | **117** |
| Bytes (`wc -c`) | **3,862** |
| SHA-256 | `fc17011f611c07a4f43c…` (prefix) |
| Git | tracked, clean |

## 2. Test-function count (two independent methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **12** |
| `pytest --collect-only -q` | **12 tests collected** (exit 0) |

**Count = 12.** No `@pytest.mark.parametrize` markers (grep count 0), so each function collects to
exactly one test (12 functions → 12 collected).

## 3. The 12 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
| 1 | 29 | `test_encode_command` |
| 2 | 35 | `test_encode_decode_roundtrip` |
| 3 | 42 | `test_search_command_finds_content` |
| 4 | 50 | `test_recall_command_returns_stored_content` |
| 5 | 58 | `test_remember_no_extract_stores_retrievable_memory` |
| 6 | 67 | `test_list_command_shows_stored_memory` |
| 7 | 75 | `test_info_command` |
| 8 | 82 | `test_stats_command` |
| 9 | 89 | `test_delete_command` |
| 10 | 100 | `test_delete_not_found` |
| 11 | 106 | `test_decode_not_found` |
| 12 | 111 | `test_create_key_command` |

The suite covers the CLI command surface: encode/decode round-trip, search, recall, remember,
list, info, stats, delete (+ not-found), decode-not-found, and create-key (auth). Three functions
use fixtures (`mock_storage` ×3, `monkeypatch`/`tmp_path` ×1).

## 4. Conclusion

`tests/test_cli.py` is **117 lines / 3,862 bytes** (tracked, clean, sha `fc17011f…`) and contains
**12 test functions**, confirmed by `grep -c` (12) and a read-only `pytest --collect-only`
(12 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*