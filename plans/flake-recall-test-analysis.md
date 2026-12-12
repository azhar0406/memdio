# Flake analysis — `tests/test_api.py::test_recall_returns_stored_content`

**Status: READ-ONLY ANALYSIS. NO CODE EDITED, NO COMMIT.** Written 2026-12-12. One local
fault-injection experiment and repeated test runs were used as evidence (see §5); no benchmark, no
remote host, no Agent37 instance.

- **Failure:** CI run [`48961154354`](https://github.com/azhar0406/memdio/actions/runs/48961154354)
  attempt 1, job `test (3.11)` (Python 3.11.18, job `150590433942`) — 1 failed, 358 passed,
  49 skipped. 3.12 and 3.13 passed. Rerun (attempt 2) passed on all three.
- **Symptom:** `AssertionError: assert 'alice remembers the blue umbrella' in []` at
  `tests/test_api.py:101` — the `/recall` response was a **successful HTTP 200 with
  `{"results": []}`**.
- **Verdict:** the empty list is **not** an ordering, tokenization, extraction or ABI problem. It is
  the signature of `StorageManager.recall()` swallowing a retrieval failure (two bare
  `except Exception: pass` blocks) and returning an empty list with HTTP 200. **A transient error in
  the FTS5 generator — or a request that did not see the row — is invisible by construction.**

## 1. The failing assertion (tests/test_api.py:89–101)

```python
def test_recall_returns_stored_content(api):
    client, keys = api
    stored = client.post("/memories", json={"content": "alice remembers the blue umbrella"},
                         headers=_auth(keys["alice"]))
    assert stored.status_code == 200                      # line 96 — this PASSED
    resp = client.get("/recall", params={"query": "blue umbrella"}, headers=_auth(keys["alice"]))
    assert resp.status_code == 200                        # line 99 — this PASSED
    contents = [r["content"] for r in resp.json()["results"]]
    assert "alice remembers the blue umbrella" in contents  # line 101 — FAILED, contents == []
```

The fixture (`tests/test_api.py:24–37`) patches `auth.KEYS_FILE` and `server.DATA_ROOT` to a
per-test `tmp_path`, then calls `server._get_user_storage.cache_clear()` before and after. The user
id is the literal string `"alice"` (`memdio/api/auth.py:32–47`), so the storage cache key is the
same in every test.

## 2. The `/recall` path

`memdio/api/server.py:153–163`:

```python
@app.get("/recall")
async def recall_endpoint(query: str = Query(...), top_k: int = Query(10),
                          storage: StorageManager = Depends(get_storage)):
    try:
        return {"results": storage.recall(query, top_k=top_k)}
    except Exception:
        logger.exception("Error in recall")          # only reached if recall() itself raises
        raise HTTPException(status_code=500, detail="Internal server error")
```

`memdio/core/storage.py:754–798` — the decisive part:

```python
results, fts_ids, sem_ids = {}, [], []
try:
    for r in [x for x in self.search(query) if keep(x)][:fetch]:
        results[r["id"]] = r
        fts_ids.append(r["id"])
except Exception:            # line 779
    pass                     # line 780  <-- FTS failure disappears here
try:
    for r in self.semantic_search(query, top_k=fetch):
        ...
except Exception:            # line 787
    pass                     # line 788  <-- semantic failure disappears here
...
fused = [d for d, _ in reciprocal_rank_fusion([fts_ids, sem_ids])]
return [results[d] for d in fused if d in results][:final_k]
```

Consequences that follow *directly* from the code:

1. A failure in `search()` cannot produce a 5xx: the endpoint's `try` sees no exception, so the
   response is **200 + `[]`**.
2. `results`/`fts_ids` are appended together, so a non-empty FTS hit can never be dropped by the
   later RRF or by the semantic failure. `[]` therefore means **the FTS generator contributed
   nothing** for that request.
3. `fact_only` routing cannot explain it: `classify_query("blue umbrella")` is a regex
   classifier (`memdio/core/facts.py:82–93`) that returns `"detail"` for this query, so `keep()` is
   always true and the aggregation fallback (`storage.py:793–794`) is not taken. Even if it were,
   that fallback re-runs the same FTS search.
4. `MEMDIO_RETRIEVAL_V4` is only honoured when it equals `"1"` (`storage.py:765`); CI sets no such
   variable (`ci.yml` has no `env:` block). So `protected_search` is not involved.

## 3. Why the store side is not the problem

`store_memory` (`server.py:86–99`) returns 200 only after `storage.remember()` returns, and
`StorageManager.store()` (`storage.py:473–479`) writes the `memories` row **and** the matching
`memories_fts` row in the **same transaction**, committing before it returns. A 200 therefore
proves that both rows were committed before the `/recall` request started:

```python
rowid = self._conn.execute("SELECT rowid FROM memories WHERE id=?", (mem_id,)).fetchone()[0]
self._conn.execute("INSERT INTO memories_fts(rowid, id, content, tags) VALUES (?,?,?,?)", ...)
self._conn.commit()          # storage.py:479
```

The response body also echoes the request (`MemoryResponse(content=req.content)`), so 200 does not
*by itself* prove content, but the commit does.

The **fact-extraction path is inactive**: `store_llm()` returns `None` unless
`MEMDIO_EXTRACT_ON_STORE` is truthy (`memdio/core/llm.py:43–51`), and CI does not set it. So
`remember()` is a plain `store()` and no LLM/network call is involved.

## 4. Hypotheses ruled in / out

| Hypothesis | Verdict | Evidence |
|---|---|---|
| **FTS tokenization** (`"blue" OR "umbrella"` not matching) | **Ruled out** | Deterministic; identical on 3.11/3.12/3.13; reproduced locally 40/40 hits. A tokenizer problem would fail every run on every interpreter. |
| **Fact-extraction path / LLM flake** | **Ruled out** | `store_llm()` is gated off in CI (`llm.py:43–51`; no env in `ci.yml`). A failing extraction would raise in `store_memory` → 500, not an empty 200. |
| **Semantic fallback** | **Ruled out as the cause** | FTS hits are recorded *before* semantic runs (`storage.py:775–788`); a semantic failure cannot empty `results`. Locally the semantic call raises `RuntimeError: sqlite-vector extension not available` on every recall and the test still passes. |
| **Result ordering / top_k truncation** | **Ruled out** | `contents == []`; there is exactly one memory, `top_k=10`. |
| **Shared temp DB between tests** | **Ruled out for `tmp_path` itself** | Each test gets a unique `tmp_path`; the fixture clears the storage cache at setup and teardown. |
| **Stale/foreign storage instance (cache keyed only by user id)** | **Open (secondary)** | `_get_user_storage` is `@lru_cache(maxsize=128)` keyed by `user_id` only (`server.py:30–33`) while `DATA_ROOT` is mutated per test. Any path that populates the cache for `"alice"` outside the fixture (or an eviction/clear racing a request) makes `/recall` read a different, empty DB → `[]` with 200. |
| **Transient SQLite/FTS error swallowed in `recall()`** | **Open (primary)** | Matches "one run, one interpreter, passes on rerun". The swallow (§2) converts it into exactly the observed body. |

## 5. Reproduced symptom (fault injection, local)

With a normal store and a **simulated transient** FTS failure:

```
store: 200
recall with FTS fault -> 200 {'results': []}          # <- identical to the CI output
recall normal         -> [{'content': 'alice remembers the blue umbrella', ...}]
```

So the CI body is reachable *only* through the exception path (or an empty/foreign DB). Baseline
behaviour is deterministic locally: 40 consecutive runs of the single test and 1 full-suite run
(407 passed, 1 skipped) all passed; an instrumented run showed the FTS generator returning the row
for this test every time, with the only exception being the expected semantic
`RuntimeError: sqlite-vector extension not available`.

Why it can differ in CI: CI installs `.[search,dev]` (`ci.yml:24`), so `sqliteai-vector` is
importable and the semantic branch **does** run a real FastEmbed embedding (cold model download
included) instead of failing immediately as it does in a bare venv. That widens the window in which
the request runs inside `semantic_search`, after the FTS index has been read, and adds a long
first-use delay to the very job that starts first — while `recall()` still has no error surface at
all. This is a plausible *timing* difference, not a semantic one.

## 6. Secondary defect: the FTS index is rebuilt on every `StorageManager()` construction

`storage.py:298–303`:

```python
c.execute("""CREATE VIRTUAL TABLE IF NOT EXISTS memories_fts USING fts5(
        id UNINDEXED, content, tags, content=memories, content_rowid=rowid)""")
c.execute("INSERT OR IGNORE INTO memories_fts(memories_fts) VALUES('rebuild')")
```

`'rebuild'` runs **unconditionally for every manager**, including for an existing DB. It drops the
index content and re-reads the `memories` table. With one connection that is merely wasteful
(O(N) per construction); with a second connection/process on the same DB (the API cache can hold
several, and the CLI/MCP can open the same file) a rebuild can interleave with a writer, and the
manually-maintained index (`store()` writes it by hand) can diverge from the content table. This is
a real determinism hazard behind the same symptom class, independent of the flake itself.

## 7. Recommended determinism fix

Priority order; none of this is applied.

### 7.1 Production: never turn a retrieval error into a silent empty 200 (required)

In `StorageManager.recall()` (`storage.py:775–798`):

```python
fts_rows = []
try:
    fts_rows = self.search(query)
except Exception as exc:
    logger.warning("FTS search failed for query %r", query, exc_info=True)
    fts_rows = []          # explicit, logged; optional deterministic fallback below
if not fts_rows:
    # Deterministic fallback: exact substring scan, independent of FTS and of the vector extension
    words = [w.lower() for w in query.split() if w]
    fts_rows = [r for r in self.list_all()
                if all(w in (r.get("content") or "").lower() for w in words)][:top_k]
```

and the same logging (no bare `pass`) for the semantic branch. With this, a transient failure either
recovers the row or produces a 500 — never a 200 with `[]`.

### 7.2 Production: cache the storage per `(DATA_ROOT, user_id)`

`server.py:30–33` currently caches on `user_id` alone while `DATA_ROOT` is mutable:

```python
@lru_cache(maxsize=128)
def _get_user_storage(user_id: str) -> StorageManager:
    user_path = os.path.join(DATA_ROOT, "users", user_id)
```

Keying on `(DATA_ROOT, user_id)` (or moving the cache onto `app.state`) removes the possibility of
serving a request from another root's empty DB. This also makes the test fixture correct rather
than dependent on `cache_clear()` timing.

### 7.3 Storage: FTS triggers + conditional rebuild

- Replace the manual `INSERT INTO memories_fts(...)` in `store()` with `AFTER INSERT/UPDATE/DELETE`
  triggers on `memories` so the index cannot drift from the content table.
- Issue `'rebuild'` only when the FTS table is first created (`if not table_exists:`), not on every
  construction.

### 7.4 Test: separate "was it stored" from "did hybrid retrieval find it"

Keep the recall assertion (it is a legitimate smoke test of the product path) but make failure
diagnosis deterministic:

```python
mem_id = stored.json()["id"]
assert client.get(f"/memories/{mem_id}", headers=_auth(keys["alice"])).json()["content"] == \
    "alice remembers the blue umbrella"          # deterministic persistence proof
...
resp = client.get("/recall", ...)
assert resp.status_code == 200
contents = [r["content"] for r in resp.json()["results"]]
assert "alice remembers the blue umbrella" in contents
```

If a bounded retry is added at all, it must be **diagnostic only** (e.g. one retry that re-raises
with the server log attached) — a retry loop would hide the bug that 7.1 fixes.

### 7.5 Regression test for the error surface

Add a test that patches `StorageManager.search` to raise and asserts `/recall` either returns the
fallback hit or a 5xx — never `200 {"results": []}`. That test pins the behaviour §5 demonstrated.

## 8. How to confirm in CI (if this recurs)

1. Land 7.1 first: the next occurrence will log `FTS search failed ... exc_info=True` with the
   exception type, or disappear entirely because the fallback recovers the row.
2. In the same patch, add a CI-only `-o log_cli=true --log-cli-level=WARNING` for the pytest step
   so the warning is visible in the job log (today an app-level `logger.warning` would be captured
   and discarded).
3. If it recurs *after* 7.1/7.2 with a 5xx, the logged exception identifies the transient
   (`database is locked` → concurrency; `no such table: memories_fts` → init/rebuild; foreign DB →
   record `storage.db_path` in the error).

## 9. Limits of this analysis

- CI job logs do not include app logs (pytest captures them; no `log_cli`), and `--log-failed` shows
  only the assertion — so the **exact transient cannot be recovered post-hoc**. The analysis
  identifies the mechanism that turns *any* such transient into this failure, and ranks the
  plausible triggers.
- Python 3.11-only is not explained by any code path that branches on the interpreter; it is
  consistent with a timing-dependent transient in the job that starts first, and with the fact that
  CI installs the `search` extra (real embedding path) while a bare local venv fails fast.
- `11fbf171…` Linux wheel and the Phase 3 release matrix are unrelated to this flake; the matrix
  decision (6 native + 1 pure, cp314 CI-only) is recorded in supervisor memory and needs
  `plans/phase3-wheel-matrix.md` updated separately.

## 10. Non-actions

No code or CI change, no commit/push/tag, no test-order change, no benchmark, no remote host, no
Agent37 instance.
