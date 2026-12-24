# Task AJ — one shared relation scan + overlapped model load (s67 #4 + #2)

Date: 2026-12-24. Working tree at HEAD 22f317a; implements s67 proposals **#4**
(one shared `vector_full_scan` for contradiction + extends detection) and
**#2** (embedding-model load on a background thread, joined before `_embed`),
in `memdio/core/storage.py` only. One local commit; nothing pushed. Harnesses
live outside the repo in `/home/node/tmp/opencode/s69/` (`backup.py`,
`phases_aj.py`, `run_pair.sh`, `pair_agg.py`, `eq30.py`, `ort_threads.py`).

## What changed
- `_vector_scan(embedding, fetch, exclude_id)`: the old `_find_similar` SQL,
  unchanged, as its own method; `_find_similar` is now `_band_matches`
  (threshold + limit, scan order) over it — same behavior, same dicts.
- `_detect_relations_and_contradictions(new_id, embedding, content)`: ONE scan
  with the same window each original call used (`limit 3 + 5` rows), then the
  two bands are filtered client-side. Contradictions: first 3 rows with
  sim ≥ 0.85 (content-differs → supersede + `updates`), only when
  `len(content.strip()) >= 50`; extends: first 3 rows with sim ≥ 0.50, written
  only when sim < 0.85. Both orders, caps and write rules are those of the two
  removed `_find_similar` calls; short text (<50) skips only the contradiction
  band, as before. `store()` calls this single method.
- Model load overlap: `_build_embedder()` (fastembed import + first-run notice
  + `TextEmbedding(...)`) split out of `_get_embedder()`. `store()` starts
  `_start_embed_model_load()` at entry — a daemon thread calling
  `_get_embedder()`; `_get_embedder()` joins that ticket before embedding.
  Fallbacks (old synchronous order, never a lost store): thread-start failure
  → no ticket → sync load; background load error → ticket dropped → sync load
  retried on the main path; both fail → same `RuntimeError`→`embedding=None`
  behavior as before. `_has_vector` is latched off only when the MAIN path
  fails, so a background blip + sync success loses nothing. The loader thread
  never touches the DB connection or the instance lock.

## Equivalence proof
- **Production-copy replay (real store, real model).** Source
  `/root/memdio/index.db` (402,006,016 B) opened only as
  `file:…?mode=ro` and copied via the online-backup API into throwaway HOMEs
  (`/home/node/tmp/opencode/s69/th_eq*`); after every backup the source
  mtime_ns and size were byte-identical (inert `-wal/-shm` sidecars only).
  30 varied texts (short, ≥50 chars, exact + near duplicates of pool rows,
  CJK/Cyrillic/umlaut/emoji, 49/50-char boundaries, whitespace-only rejected
  identically) stored with deterministic ids on a fresh copy under the OLD
  code and again under the NEW code. Fingerprints
  (29 returned ids, full `memory_relations` table, all `is_current`/
  `superseded_by` flags, row counts: 29 ids / 1 rejected / 4371 relations /
  2018 flagged) are **byte-identical** (`diff` clean: `eq_old.json` vs
  `eq_new.json`). Zero diffs.
- **Unit tests** (`tests/test_shared_scan_and_overlap_s69.py`, 17 tests):
  exactly one `_vector_scan` per `store()` for short and long text; the scan
  window equals the old `limit+5 = 8`; merged detector == an inline verbatim
  reference of the old two-scan logic over 8 candidate-table fixtures (caps,
  boundary similarities 0.85/0.50, content-identical rows, short text, empty);
  `_find_similar` ≡ manual band over `_vector_scan`; background load runs on
  the `memdio-embed-model-load` thread; background constructor exception
  falls back to sync (2 attempts, embedding stored, features NOT latched off);
  thread-`start()` failure falls back to the old order; fully dead model still
  stores without embedding. All pass; existing suites pass unchanged (full
  fresh-clone run: see below).
- **onnxruntime/FastEmbed thread-safety check** (`ort_threads.py`, real
  bge-small ONNX): 8 concurrent `TextEmbedding(...)` constructions + embeds on
  threads + 6 repeated sequential loads → **SAFE**, 8/8 ok, 0 errors, all 6
  repeats bit-identical to the main-thread baseline (`max_abs_diff = 0`).
  Session creation on a thread is safe here (fastembed 0.10.0 / onnxruntime,
  warm 65 MB cache, x86-64 Linux); no adaptation needed. Concurrent loads do
  NOT deduplicate (each thread builds its own session) — fine for a one-shot
  CLI; a StorageManager instance only ever starts one loader via the ticket.

## Timings — paired interleaved A/B (same process pair, same store copy)
Method as in s67: fresh process per run on a backup copy of the production
store (3,257+ memories, growing +2/run equally for both arms); 2 unrecorded
warm-up pairs, 7 warm pairs, 3 cold pairs per text (`sync; echo 3 >
drop_caches` before every cold run); short = 41 chars, long = 84 chars; old
arm = clean clone of 22f317a, new arm = working tree. Medians (ms), warm n=9,
cold n=3:

| phase (median ms) | warm short old→new | warm long old→new | cold short old→new | cold long old→new |
|---|---|---|---|---|
| `store()` total | 472.5 → 522.2 (+49.7) | 574.0 → **548.9 (−25.1)** | 765.5 → 804.3 (+38.8) | 879.4 → **862.8 (−16.6)** |
| detect stage = `scan_ms` | 71.5 → 82.1 (noise, 1→1 scans) | 126.5 → **81.4 (−45.1)**, scans 2→1 | 262.3 → 292.0 (1 scan each, cold noise) | 326.8 → **309.6**, scans 2→1 |
| model build (bg thread incl.) | 311.6 → 432.2 (join wait 339.6) | 334.2 → 458.4 (join wait 337.3) | 382.1 → 474.5 | 395.3 → 550.1 |
| whole script wall | 556.0 → 626.0 | 674.7 → **637.8 (−36.9)** | 932.5 → 965.4 | 1040.1 → 1110.6 |

CLI wall (`memdio encode`, paired-interleaved, clean clones isolating THIS
commit: old = c654f8e without it, new = f2c9d86 with it; shared fresh backup;
warm n=7, cold n=3 with drop_caches before each): warm short **812 → 772 ms**
[749–867 → 712–875], cold short 1261 → 1147 ms, warm long **877 → 799 ms**
[783–980 → 707–811], cold long 1481 → 1485 ms (spread 1169–2045 — cold is
noisy, direction unreliable). Both arms carry the other worker's s70 fast-exit
change, so this pair isolates my change.

Findings (measured):
- Proposal #4 lands as predicted: ≥50-char encode drops from two full scans to
  one; the detect stage halves (warm 126.5 → 81.4 ms at 3,257 rows) and whole
  `store()` improves −25 ms warm / −17 ms cold with **identical** relations.
- Proposal #2 is **not a win on wall clock in these measurements for the
  short-text single encode** (+50 ms store warm): the ONNX import/session init
  is largely GIL-bound Python, so running it beside the codec slows BOTH
  (model 311→432 ms measured on-thread vs sync) more than the ~90 ms of
  codec+FLAC it hides. It is kept (task requirement; zero functional risk,
  verified safe + fallback-tested) — it pays off exactly when main-thread work
  overlaps (long-text encode: net −25 ms store / −37 ms wall, because the
  single-scan saving outweighs the overlap penalty), and would pay off fully
  in any process that starts the load before CPU-heavy import/codec phases.
- Cold numbers carry the s67 caveat: page-cache eviction timing adds ±30–100
  ms noise; direction matches warm.

Measured: everything above incl. source-store immutability, one-scan counts,
ORT thread-safety. NOT measured: production store under concurrent API load;
cold on multi-tenant disk; Windows/macOS ORT threading; the Rust codec path.

## Scaling of the relation scan
Measured (s67): the scan is ~77 ms warm for one full `vector_full_scan` over
3,257 memories (384-d float32, COSINE, 402 MB store); after this change every
`store()` performs exactly ONE scan, i.e. ~77 ms at 3,257 rows (long-text
encodes that previously paid ~143 ms now pay the same ~77 ms). The scan is
brute-force O(n) per encode: every memory's embedding is read and scored,
there is no index (`vector_full_scan` — the sqlite-vector extension's ANN
index is not initialized for this table). Linear extrapolation
(**ESTIMATE — extrapolated, not measured; same machine class, warm pages**):

| rows | est. warm scan/encode | est. cold scan/encode (+~200–330 ms page re-read at this size, growing with DB) |
|---|---|---|
| 3,257 (measured) | 77 ms | ~260–340 ms (measured) |
| 10,000 | ~235 ms | ~500–700 ms |
| 20,000 | ~470 ms | ~1–1.4 s |
| 30,000 | ~710 ms | ~1.6–2.2 s |
| 100,000 | ~2.4 s | ~5–8 s |

The DB itself grows linearly too (≈124 kB/memory incl. FLAC + embedding →
~1.2 GB at 10k, ~12 GB at 100k), so cold-cache penalties grow with the scan.
The plan's **"revisit near 20,000 rows" is the point to design the index**
(enable sqlite-vector's KNN/IVF index for `memories.embedding` or an ANN side
structure) — before then, the single-scan halving is sufficient; at 30k+ the
O(n) scan will dominate the whole encode (est. ~710 ms warm vs ~550 ms for
everything else combined). No code for scaling in this task.

## Test + commit status
Fresh-clone full suite, run AFTER the last edit: clone of the branch tip into
`/home/node/tmp/opencode/s69/suiteclone`, `python3 -m venv`, `pip install -e
'.[search,dev]'`, then
`HOME=/home/node/tmp/opencode/s69/home_suite <venv>/bin/python -m pytest -q -m "not slow"`
→ **3464 passed / 133 skipped / 0 failed** (identical in two consecutive
runs, 64 s). Baseline before this task was 3443 passed / 133 skipped / 0
failed; +17 tests are this task's `tests/test_shared_scan_and_overlap_s69.py`
and +4 come from another worker's interim commit c654f8e
(`tests/test_cli_fast_exit_ak_s70.py`, s70) — the only interim commit between
baseline and this tip. Two transient failures on the first run were harness
artifacts (pytest invoked through a *relative* venv path tripped
`test_native_present_opt_in_selects_rust_and_frames_match`'s
`sys.executable`-equality probe; a cargo-build test failed under the then-full
disk): both pass/skip cleanly when invoked with an absolute venv path on the
same clone, and they do not involve `memdio/core/storage.py`. `ruff check`
(venv, repo config) clean on both changed Python files.
