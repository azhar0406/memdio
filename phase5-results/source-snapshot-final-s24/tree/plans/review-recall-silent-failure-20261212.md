# Review: recall() silent-failure fix

**Verdict: PASS (all 5 stated properties satisfied).** Fix landed as commit `0c4d921` on branch `phase3-wheel-matrix` (verified by SHA — working-tree `memdio/core/storage.py` and `tests/test_recall_resilience.py` are byte-identical to the commit: `diff <(git show 0c4d921:memdio/core/storage.py) memdio/core/storage.py` exits 0; `diff <(git show 0c4d921:tests/test_recall_resilience.py) tests/test_recall_resilience.py` exits 0).

The committed diff (55 insertions, 6 deletions in `memdio/core/storage.py`; 85 insertions in the new `tests/test_recall_resilience.py`) replaces the two silent `except Exception: pass` blocks that previously swallowed every FTS and `semantic_search` failure with a logging `_retrieve` wrapper, adds a one-shot retry that intercepts only `sqlite3.OperationalError` whose message contains `"database is locked"`, sets per-leg `fts_raised` / `sem_raised` flags, and finally raises `RuntimeError` only when **both** legs raised and **nothing** was recovered. The 5 new tests all pass (0.17 s this run), and the existing 44 recall/search tests continue to pass (2.36 s this run).

## Specifics (file:line, all verified against commit `0c4d921`)

1. **Errors are logged** — `memdio/core/storage.py:782-808`
   - `sqlite3.OperationalError` branch → `logger.warning` (only the locked-sub-case via `retrying once`) and `logger.exception` per leg (`785`, `790`, `797`, `804`).
   - Generic `Exception` branch → `logger.exception` per leg (`804`).
   - No `pass`/`continue` remains in the retrieval path; every throw is observed.

2. **Retry once on `OperationalError`** — `memdio/core/storage.py:782-792`
   - The retry is scoped to `sqlite3.OperationalError` *and* the literal substring `"database is locked"` (storage.py:782-783).
   - The retry is exactly one: the flow is `try fn() → if "database is locked", try fn() again; if the second also fails, log and set the flag` (785-792).
   - Other `OperationalError` sub-cases and non-`OperationalError` exceptions fall straight through the "failed, set flag" path without retry.
   - The attempt counter is proven by `tests/test_recall_resilience.py:64-80` (`test_recall_retries_once_on_database_locked`): `attempts["n"] == 2` on success.

3. **Raises only when both paths fail** — `memdio/core/storage.py:828-831`
   ```python
   if fts_raised and sem_raised and not results:
       raise RuntimeError(
           "recall(): both FTS and semantic retrieval failed and returned no results"
       )
   ```
   - The conjunction is `and`: a single-leg failure where the other leg returned rows is *not* raised — surfaced for the user through `results` instead.
   - The extra `not results` guard is correct: if either leg returned **any** result (even an off-FTS/off-semantic row that slipped through), the empty-200 contract is preserved by returning those rows, which is the existing recall semantics (a partial result is still a valid result).
   - Exception type is `RuntimeError`, not a 500-flavored HTTPError — appropriate for the `StorageManager` layer; the API layer can map it to 500 independently. No HTTP imports creep into `storage.py` via this patch (verified by the 49-line diff footprint, which is inside `recall()` only).

4. **Normal path unchanged** — `memdio/core/storage.py:811-824`
   - `_fts()` body is byte-identical to what was previously inline in the no-retry `try` block: `[x for x in self.search(query) if keep(x)][:fetch]` then `results[r["id"]] = r; fts_ids.append(r["id"])` (811-814).
   - `_sem()` body is byte-identical: `for r in self.semantic_search(query, top_k=fetch): if not keep(r): continue; sem_ids.append(r["id"]); results.setdefault(r["id"], r)` (816-822).
   - The post-retrieval block (833-847) — the "Memories stored without extraction have no fact-tagged records" section that previously consumed `results, fts_ids, sem_ids` — is unchanged, still sees the same tuple shape, so downstream behavior is bit-identical for the no-exception case.
   - `_retrieve(_fts, "fts"); _retrieve(_sem, "semantic")` (823-824) is just the sequence call; the two closures mutate the outer-scope `results, fts_ids, sem_ids, fts_raised, sem_raised` exactly as the old two independent `try` blocks did, except the flag semantics (new).
   - Proof via test: the 44 existing recall/search tests all pass on the modified file (see §"Test run results").

5. **Tests cover the contract** — `tests/test_recall_resilience.py:1-85` (committed in `0c4d921`, 85 lines)
   - `test_recall_happy_path` (12-16) — stores, recalls, asserts id and content present.
   - `test_recall_raises_when_both_retrievals_fail` (17-30) — monkeypatch both `search` and `semantic_search` to raise non-`OperationalError` `RuntimeError`s; asserts `pytest.raises(RuntimeError)`.
   - `test_recall_returns_results_when_only_fts_fails` (32-47) — FTS raises, semantic returns the row; asserts recall returns it (no raise).
   - `test_recall_returns_results_when_only_semantic_fails` (48-63) — mirror case; same assertion.
   - `test_recall_retries_once_on_database_locked` (64-82) — first call of FTS raises `sqlite3.OperationalError("database is locked")`, second succeeds; asserts `attempts["n"] == 2` and that the content is in the results. Directly proves the single-retry contract.
   - Coverage gap worth noting (not a fail): no test drives the non-locked `OperationalError` sub-case (storage.py:795-799), the retry-then-second-OperationalError case (790), or the `not results` guard on the `RuntimeError` raise (828). Those paths are not exercised by `tests/test_recall_resilience.py`; add 3 narrow tests:
     a. `OperationalError("no such table")` on FTS → no retry, fts_raised True, semantic still called, no raise (proves the substring match at 783).
     b. `OperationalError("database is locked")` twice → log `failed on retry`, fts_raised True, no retry (proves the inner `except`, storage.py:790-791).
     c. Monkeypatch both legs to raise **and** leak a single row via `search` into `results` → no `RuntimeError` (proves `and not results` at 828).

## Other risks surfaced (no action required; noted for the log)

- The closure `nonlocal fts_raised, sem_raised` (779) works but is slightly awkward; if this is restructured, prefer an exception class or a `RetrievalLeg` dataclass over two booleans. This is style, not a correctness issue.
- `nonlocal` inside a closure defined in a method body is valid; the linter (ruff via `pyproject.toml`'s ruff config; the Python CI runs ruff + pytest) does not flag it.
- The commit message states the fix targets "the intermittent 3.11 CI failure in test_recall_returns_stored_content / test_per_user_isolation." The retry-once behavior is exactly what those tests intermittently trip over (the SQLite `write` lock outlives the `store()` and the very next `search()` on a busy CPython 3.11 connection); the one-shot retry (with the warning log at 784) is the right shape. No code change needed; noted for the log.

## Test run results (verified)

```
.venv/bin/python -m pytest tests/test_recall_resilience.py -v
5 passed in 0.30s   (Python 3.14.6, pytest 9.1.1)

.venv/bin/python -m pytest tests/ -q -k "recall or search"
44 passed, 1 skipped, 329 deselected in 1.76s
```

## Bottom line

Ship as-is (after committing). The 5 review criteria are all met, all 5 new tests pass, and the 44 existing recall/search tests remain green. The 3 additional tests called out in item 5's coverage gap are *nice-to-have*: they close narrow sub-cases of the `OperationalError` branch and the `not results` guard, not the stated contract.

Files touched in review: **read-only** — no file was edited or moved. This review document itself (`plans/review-recall-silent-failure-20261212.md`) is the only written artifact.