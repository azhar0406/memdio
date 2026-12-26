# AQ (s75) — relation-scan scaling measurement note

Note-only task (no product code changes). All measurements on this box, run alone
(loadavg1 0.20–0.78 at measurement time, no other workers; §2 qualifies per set).
Repo HEAD at start: bdd51a2. Date: 2026-12-25 (UTC), results in
`/home/node/tmp/aq-s75/results.json`, harness `/home/node/tmp/aq-s75/bench.py`
(throwaway, outside repo).

## 1. What is scanned today (code + schema)

`memdio/core/storage.py`:

- `store()` → `_detect_relations_and_contradictions()` (single scan for both
  contradiction and extends bands, s67 change) → `_vector_scan(embedding, fetch=8)`.
- `_vector_scan` runs exactly one statement:
  `SELECT m.id, m.content, m.created_at, v.distance FROM (SELECT rowid, distance FROM
  vector_full_scan('memories', 'embedding', ?, ?)) v JOIN memories m ON m.rowid = v.rowid
  WHERE m.is_current = 1 ORDER BY v.distance` with `fetch = limit + 5 = 8`.
- `_find_similar` = `_band_matches` threshold filter over that list. Thresholds:
  contradiction ≥ 0.85, extends ≥ 0.50 similarity (lines 48–50).
- So the relation-scan path is a **full, brute-force scan of every embedding** per
  `store()`, i.e. O(n) per encode, O(n²) for a bulk ingest of n memories.

Schema used for the stores is the current **scan-relevant** one: `memories(id
TEXT PRIMARY KEY, content TEXT NOT NULL, tags TEXT, encoder_version INTEGER
DEFAULT 2, flac_blob BLOB,
created_at TIMESTAMP, superseded_by TEXT, is_current INTEGER DEFAULT 1,
document_date TEXT, event_date TEXT, embedding BLOB)`, 4 memories indexes,
FTS5 `content=memories`, `memory_relations` + 2 indexes, WAL mode,
`vector_init('memories','embedding','dimension=384,type=FLOAT32,distance=COSINE')`.
The harness `memory_relations` omits the two `FOREIGN KEY` clauses present at
`memdio/core/storage.py:477-478` — FK clauses only act on inserts into that
table (which the harness never performs) and cannot affect the scan path, so
the scan-relevant table/index schema is identical.
Extension: **sqliteai-vector 1.2.0** (`import sqlite_vector`, pyproject
`sqliteai-vector>=0.9.0`).

Synthetic data: unit-normalised 384-d float32 vectors (inserted via
`vector_as_f32(json)` exactly like production), ~90-byte placeholder content,
619-byte placeholder FLAC blob per row, tags `bench,s75`. All rows `is_current=1`
(the filter matches everything, the scan worst case). 5 query vectors cycled
(RNG seed 20261225) across the 9 samples.

## 2. Measurement method

- Throwaway stores under `/home/node/tmp/aq-s75` at 3k, 10k, 30k and 100k rows.
- Warm: one connection, 3 uncounted scans, then 9 timed scans. Cold: before **each**
  of 9 samples `sync; echo 3 > /proc/sys/vm/drop_caches`, fresh connection, one timed
  scan. Timed window = production statement `execute`+`fetchall` only; extension load
  and `vector_init` run per connection outside the window (as production does at
  startup). n=9 per cell (≥ 7 required); median + min/max/spread reported.
- Machine state (uptime, loadavg, pgrep count, df) recorded before every set; the
  **timed warm and cold scan sets** ran with loadavg1 0.20–0.67 (0.20 at 3k/10k,
  0.54 at 30k, 0.67 at 100k); the two auxiliary 100k sets (`machine_pre_numpy`,
  `machine_pre_quant`) record 0.78. 8 CPUs, 62 GB RAM, ~1.8 GB free disk (df fell
  to 1.22 GB during the 100k set; no swap, no load spikes — numbers are clean).

## 3. Results — production `vector_full_scan` (ms, median [min..max, spread])

| rows | db size | build | warm | cold |
|---|---|---|---|---|
| 3k | 12.9 MB | 0.6 s | **2.73** [2.53..3.07, spr 0.54] | **3.97** [3.91..4.59, spr 0.69] |
| 10k | 42.8 MB | 2.0 s | **9.19** [8.88..9.50, spr 0.62] | **12.49** [11.74..13.99, spr 2.25] |
| 30k | 128.5 MB | 6.3 s | **24.53** [24.17..25.25, spr 1.08] | **38.73** [36.28..59.59, spr 23.31] |
| 100k | 429.3 MB | 20.5 s | **76.42** [75.46..105.28, spr 29.81] | **121.31** [119.78..128.64, spr 8.85] |

Per-row warm cost: 0.91 / 0.92 / 0.82 / 0.76 µs → **linear (O(n)) confirmed**; the
slight fall in per-row cost at 30k/100k is unattributed (SIMD/loop amortisation is
a plausible but untested hypothesis — no kernel-level measurement was taken; only
the linear scaling itself is a measurement). The 100k warm max (105 ms) is one outlier sample; median is on-trend.
Cold/warm ratio ≈ 1.4–1.6, consistent with streaming ~1.5 KB embedding BLOBs per row
from disk.

**Projections (linear from 0.76–0.92 µs/row warm, ×1.4–1.6 cold):** 10k ≈ 8–9 ms warm,
30k ≈ 23–28 ms warm, 100k ≈ 76–92 ms warm — matches measurement; 300k ≈ 230–280 ms
warm / ~350–450 ms cold; 1M ≈ 0.8–0.9 s warm, ~1.2 s cold per `store()`.
DB size scales ≈ 4.3 KB/row with the 619-byte placeholder FLAC; real (larger) FLAC
blobs live mostly in overflow pages that the embedding scan does not read, so scan
cost tracks the embedding column, not the audio column.

## 4. Alternatives measured

### a) sqliteai-vector quantized scan (`vector_quantize` + `vector_quantize_scan`)

Supported by the installed extension (options verified against the vendor api.md:
`qtype` ∈ {`UINT8`,`INT8`,`8BIT`,`1BIT`,`TURBO..`}; bare `8BIT` accepted positional).
Measured warm/cold medians (ms): 3k 0.51/1.27, 10k 0.51/2.22, 30k 1.16/4.95,
100k **3.86/17.19** — ~20× faster than the full float32 scan at 100k (still O(n),
just 4× smaller vectors + integer kernels). One-time cost: `vector_quantize(…,'8BIT')`
0.02/0.07/0.16/**0.54 s** for 3k..100k; persistent quantized copy lands in the DB
(`_sqliteai_vector` + `vector0_memories_embedding` tables, +38.5 MB ≈ +9% at 100k);
`vector_quantize_preload` 0.011 s at 100k; in-process quantized RAM 392 B/row
(39.2 MB at 100k). **Accuracy** (reproducible: `accuracy_check.py` + raw output
`accuracy_check_raw.txt`, seed 20261225 = the harness's own 5 queries): shared
top-8 rowids **38/40** (2 misses), max |distance diff| on shared rows **0.0026**.
**0 band flips** (0.85/0.50 relation thresholds) — but flips were counted **only
among the 38 shared rows**: any row present in only one of the two top-8 lists
(both the 2 exact candidates the quantized scan missed, and quantized candidates
absent from the exact top-8) was never compared, so this does not establish
equivalent relation candidates or writes. Over-fetch coverage was measured in
the same script: the
exact top-8 is fully contained in the quantized top-16 (and top-32) for all 5
queries (40/40) on this synthetic dataset. Needs re-quantize after writes
touching vectors; quantized distances cannot back exact similarity reporting.

### b) In-process numpy float32 matrix-vector

Load embeddings once (`SELECT embedding … ORDER BY rowid`, ~4.3 KB→1.5 KB/row
matrix): load 0.007/0.023/0.09/**0.238 s**; matrix 4.6/15.4/46.1/**153.6 MB**
(1.54 KB/row). Per-query `M @ q` + `argpartition` + argsort medians (ms):
3k 0.03, 10k 0.16, 30k **1.31**, 100k **11.89** [5.26..14.95] — 6.4× faster than
the full scan at 100k, cold-free after load, but the matrix must be maintained on
every write (append row, tombstone on supersede/expire) and rebuilt on startup
(0.24 s per 100k). Best fit for the long-lived API-server process.

### c) Approximate index already in the project

**None.** `FAISS` appears only in retired planning docs
(`docs/history/legacy-plans/*`); `profiling/README.md` explicitly profiles the scan
as "numpy proxy for sqlite-vector `vector_full_scan`". No HNSW/IVF/vec0 index ships.
The extension's own ANN surface is the quantized scan (a); the upstream
`vector0_memories_embedding` shadow table is that quantization store, not a graph
index.

## 5. Recommendation — revisit threshold

- Today's real stores are ≤ a few thousand memories → 2.7 ms warm per `store()`;
  the scan is noise next to the FastEmbed forward pass (tens of ms). **No action now.**
- The relation scan stops being negligible when it approaches the embed cost,
  ~**30k rows** (24 ms warm, 39 ms cold — already comparable to embedding inference;
  bulk-ingest detect=True is O(n²) and is the realistic way to hit this).
- **Revisit threshold: 50k rows, or any bulk ingest expected to pass 50k.** At/above
  that, adopt the **quantized scan** (`vector_quantize` once + `vector_quantize_preload`
  at startup, re-quantize after bulk writes): flat ~0.5–4 ms up to 100k, +9% db,
  0.54 s one-time per 100k. Re-ranking the quantized top-8 with float32 makes
  similarity values exact **for the surviving candidates only** — it cannot recover
  exact candidates the quantized scan missed, so it does NOT preserve today's
  candidate set by itself. To preserve current relation behaviour, over-fetch the
  quantized scan (e.g. k=16) and exact-recompute similarity over those 16 before
  banding; §4a measured the exact top-8 fully contained in the quantized top-16
  (40/40, one synthetic 5-query sample — re-verify on real embeddings before
  switching). Otherwise explicitly accept the approximate candidate-set tradeoff.
  Alternative if we want to avoid the extension entirely in the API server: numpy
  matrix (b), same asymptotics, plus write-tracking bookkeeping.
- **1M rows (≈ 0.8–0.9 s warm, ~1.2 s cold per store; 4.3 GB db)** needs a real
  approximate nearest neighbour index (an actual HNSW/IVF implementation; neither
  sqliteai-vector 1.2.0 nor sqlite-vec's `vec0` KNN tables supply HNSW today);
  neither quantized scan nor numpy closes that gap. 10k/30k/100k today need no
  change.

## 6. Artifacts

- Harness + raw samples: `/home/node/tmp/aq-s75/bench.py`, `results.json`, `run.log`
  (throwaway; safe to delete).
- Quantized-accuracy check: `/home/node/tmp/aq-s75/accuracy_check.py` (seed
  20261225 harness queries, re-quantizes `'8BIT'` inside the script) with raw
  output `/home/node/tmp/aq-s75/accuracy_check_raw.txt` (per-query top-8 lists,
  shared counts, q@16/q@32 coverage, totals line).
- Smoke store at 1k plus the 3k/10k/30k/100k stores live under the same dir.
- No product-code changes; AC1 tokens present: 3k, 10k, 30k, 100k, median.

---

## Correction after verification (AS)

Verification task, measurements only (no product code, no repo schema change). HEAD at start
9492a57. Date 2026-12-25 (UTC). Harness + raw JSON: `/home/node/tmp/as-s75/bench.py`,
`results.json` (throwaway; safe to delete). Protocol as §2 (warm: one connection, 3 uncounted
+ 9 timed; cold: 9 samples, each `sync; drop_caches` + fresh connection; timed window =
production statement execute+fetchall, fetch=8; 5 query vectors — real stored embeddings on the
copy, unit-normal random on synthetics). Timed sets ran alone at loadavg1 0.23–0.66.
Source `/root/memdio/index.db` (386 MiB, 3,282 rows) opened `mode=ro` only, never written;
size+mtime+sha256 identical before/after (`19ddb2c8…f27929`); all scans ran on a 1.32 s
sqlite3-backup COPY under `/home/node/tmp/as-s75` (throwaway HOME).

**What is really there (DDL dumped from the copy, not from code):** `vector_full_scan` reads
`memories.embedding`, the SAME table as `flac_blob`. Real DDL: `memories(id TEXT PRIMARY KEY,
content TEXT NOT NULL, tags TEXT, encoder_version INTEGER DEFAULT 2, flac_blob BLOB,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, superseded_by TEXT, is_current INTEGER DEFAULT 1,
document_date TEXT, event_date TEXT, embedding BLOB)` — `embedding` is last (ALTER path,
storage.py:487–493); 4 `memories` indexes; FTS5 `memories_fts` (`content=memories`);
`memory_relations` + 2 indexes; `_sqliteai_vector` metadata (no `vector0_*` quantized table in
prod); page_size 4096; WAL. Distribution: 3,282 rows, avg flac_blob 118,899 B (min 13,249,
max 585,774), only **1,263 rows is_current=1** — superseded rows still cost full scan bytes.

**Measured (median [min..max], n=9):**

| store | rows | DB | warm ms | cold ms | warm µs/row |
|---|---|---|---|---|---|
| prod-shaped copy | 3,282 | 386 MiB | **65.68** [60.75..94.64] | **467.73** [429.78..529.77] | 20.0 |
| synth, 119,000-B blobs | 3,000 | 346 MiB | **61.76** [55.44..81.36] | **168.02** [151.17..198.06] | 20.6 |
| synth, 119,000-B blobs | 6,000 | 692 MiB | **144.87** [133.28..155.00] | **339.82** [315.54..385.40] | 24.1 |
| synth, 619-B blobs (§3) | 3,000 | 12.9 MiB | 2.73 | 3.97 | 0.91 |

The hypothesis is confirmed: the 28× gap vs §3 comes from row SIZE. The real law is per-BYTE,
not per-row: warm cost = **0.17–0.21 ms per MiB of table** across all five datasets (this task's
three + AQ's 3k/100k tiny-blob); cold = 0.3–0.5 ms/MiB on synthetics, 1.2 ms/MiB on the prod copy
(scattered overflow-page reads, one set). Cold/warm on the prod copy is **7.1×**, not §3's 1.4–1.6.
Join cost ≈ 0 (inner-scan-only warm 82.3 ms on the copy, same order).

**Side-table prototype (throwaway copy only):** `vec_side(rowid INTEGER PRIMARY KEY, embedding BLOB)`
built in 0.13 s (+6 MiB = +1.4% DB), same statement with `vector_full_scan('vec_side', …)` joined
to `memories` on rowid: warm **1.84** [1.73..1.99], cold **6.04** [5.07..14.87] ms → **36×/77×
faster** than the fat-table scan of the same store, and **exactly** the production result on all
5 real queries (identical rowids and order, max distance diff 0.0; the fetch-8 window yields only
2–3 rows after `is_current=1`). No repo schema changed; copy deleted after.

**Trustworthy / not:** Trustworthy — §1 mechanics (one brute-force scan per store(), O(n²) bulk
ingest), linearity within a fixed row shape, §4a/§4b numbers *as tiny-blob measurements*, §4c
(no ANN index ships). WRONG — §3's "real (larger) FLAC blobs … the embedding scan does not read …
scan cost tracks the embedding column, not the audio column": the scan reads whole rows including
overflow pages and the audio column dominates production cost. WRONG — §5's "no action now" and
"revisit at 50k rows": the real store already pays 66 ms warm / 468 ms cold per `store()` at 3,282
rows, comparable to or worse than the embed pass, and cost grows per-byte. §3's 76 ms @100k
understates production-shaped cost ~20× at equal row count.

**Corrected recommendation:** the threshold is table BYTES, not rows — keep the scanned table
under ~50–100 MiB; at ~119 KB/row that is ~450–850 rows, and production (386 MiB) is already 4–8×
past it. Measured fix: the narrow (rowid, embedding) vector table — 36×/77× faster, bit-identical
results, 0.13 s rebuild, +1.4% DB; needs write-path sync on store/update/supersede and would also
stop reading superseded vectors (61% of prod rows are non-current). Quantized scan (§4a) remains
unverified on fat rows — its separate quantized table may dodge the audio column, but that was not
measured here; re-run this harness before adopting. numpy matrix (§4b) numbers are tiny-blob only
too. Any fix also removes the byte-driven share of the O(n²) bulk-ingest growth.

**User decisions:** (1) adopt the side vector table now — and if so, sync in `store()` or batch
rebuild? (2) or first measure quantized scan on production-shaped data (needs ~1.4 GB free disk)?
(3) or accept fat-scan cost to ~1 GiB store (~10k rows ⇒ projected 190–240 ms warm, ≥600 ms cold
per `store()`)?

**NOT measured:** 10k/30k realistic-blob stores — disk cap: /home/node 98% full, 1,184 MiB free
at start; the 10k build hit SQLITE_FULL writing 1.18 GB, 30k needs ~3.4 GB; 6k is the largest
realistic-blob point on disk here. Also unmeasured: quantized scan and numpy matrix on fat rows;
recall at larger top-k and on real query traffic (5 queries, 2–3-row lists); side-table write-path
overhead; concurrent-writer contention on the live store; WAL/`-shm` effects; FK clauses kept in
my synth DDL (AQ's omitted them; irrelevant to the scan path).
