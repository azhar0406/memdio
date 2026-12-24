# Task AH — `memdio encode` phase profile (issue s67)

Date: 2026-12-24. Note-only; **no code changes**. Profiled the repo working tree
(HEAD 6f7ccb9). Python 3.11.2, Linux, run as root. Follow-up to Task AG
(short `memdio encode` ≈ 740 ms wall, codec-only ≈ 70 ms). This note locates the
other ~670 ms. Harness: `/home/node/tmp/opencode/s67/` (outside repo).

## Method

- **Store copy, source never written.** Production `/root/memdio/index.db`
  (384 MB, WAL mode, 3,256 memories / 3,257 at profile time, 4,295 relations)
  opened ONLY as `sqlite3.connect("file:/root/memdio/index.db?mode=ro", uri=True)`
  and copied with the online backup API (`src.backup(dst)`) into temp HOME
  `$TH/memdio/index.db` (`backup.py`). Verified after every run: source
  `index.db` mtime `1798092200264358959` ns unchanged, size 401,829,888
  unchanged. The read-only open created inert sidecars `index.db-wal` (0 bytes,
  i.e. no committed pages) and `index.db-shm`; the DB file itself was never
  written. All timed runs used `HOME=$TH`, so writes went to the copy.
- **What runs.** (a) 7 warm fresh-process runs of a monkey-patched harness
  (`phases.py`) that calls the exact functions `StorageManager.store()` calls,
  in store order, timing each; (b) 7 warm runs of the real CLI
  `memdio encode "<short text>" -t s67prof`; (c) 3 runs with ≥50-char text so
  the contradiction scan also fires; (d) `MEMDIO_USE_RUST=1` ×3; (e) cold set:
  3 CLI + 3 harness runs each preceded by `sync; echo 3 > /proc/sys/vm/drop_caches`;
  (f) baselines (`python3 -c pass`, `import memdio.cli.main`) ×7;
  (g) `python3 -X importtime` once; (h) `python3 -m cProfile` once
  (attribution only, absolute times inflated). No benchmark suites; only these
  short CLI/profile runs.
- Text (short, matches AG scenario): `"Kickoff moved to Thursday standup room 3B"`
  (41 chars, <50 ⇒ `_detect_contradictions` early-return is skipped, one
  relation scan). Long text (75 chars) additionally triggers the contradiction
  scan (a second full scan).
- Env quirk: the editable-install `.pth` points at a stale path
  (`/home/node/tmp/review-62d05a3`), so `import memdio` only resolves with
  `PYTHONPATH=/home/node/work/memdio` or repo cwd; harnesses pinned
  `PYTHONPATH` to the repo working tree (same code AG profiled).
- The FastEmbed ONNX cache lives in `/tmp/fastembed_cache` (HOME-independent,
  65 MB, already warm ⇒ no downloads during profiling, no spend, no network).

## Cache handling

- Process caches: every timed run is a fresh process ⇒ interpreter, imports,
  ONNX session, Python module state always cold in-process.
- Page/OS cache: warm runs follow 4 unrecorded warm-up runs ⇒ model file, DB
  pages, `.pyc` resident. Cold runs: `sync; echo 3 > /proc/sys/vm/drop_caches`
  (root) immediately before each cold run ⇒ disk re-read of the 384 MB DB, the
  ONNX model and the interpreter files. FastEmbed model cache itself is not
  re-downloaded (cache dir on disk), only re-read from disk after the drop.
- Not measured: filesystem with cold dentries/inodes beyond the drop_caches
  effect; any real disk contention (single-tenant box); production store under
  concurrent API-server load.

## Phase table — warm, short text, fresh process

Median over n=7 unless noted; spread = max−min. Derived rows marked (d).

| phase | n | median ms | min–max | spread | notes |
|---|---|---:|---|---:|---|
| interpreter start (`python3 -c pass`) | 7 | **8** | 7–8 | 1 | |
| interpreter + `import memdio.cli.main` (typer chain = 31 ms of it, via importtime) | 7 | **45** | 44–48 | 4 | CLI path only |
| `StorageManager()` init: open 384 MB DB, WAL/busy/cache pragmas, sqlite-vector ext load, schema probes | 7 | **50** | 40–50 | 10 | |
| MC3M `MultiChannelEncoder.encode()` (pure Python codec) | 7 | **81** | 79–98 | 19 | matches AG's ~70 ms codec phase |
| FLAC write (`soundfile` in-memory) | 7 | **7** | 6.9–8.5 | 2 | |
| **Embedding model load (FastEmbed `TextEmbedding("BAAI/bge-small-en-v1.5")`, incl. `fastembed`+`onnxruntime` import)** | 7 | **380** | 352–456 | 104 | cProfile: ~290–405 ms of it is module-import machinery, rest ONNX session init |
| embedding forward pass (`model.embed([text])`, warm) | 7 (d) | **6** | 4.6–18.0 | 13 | embed_ms − model_ms |
| SQLite write: uuid4 + `json.dumps(384-float)` + INSERT (`vector_as_f32`) + FTS insert + commit | 7 | **0.7** | 0.5–0.8 | 0.1 | |
| `_detect_relations` → `_find_similar` `vector_full_scan` (3,257×384, COSINE) | 7 | **77** | 73–106 | 33 | 1 scan (text <50 chars) |
| `_detect_contradictions` (second full scan, ≥50-char text only) | 3 (d) | **66** | 62–73 | 11 | long-text runs only |
| whole `store()` call | 7 | **553** | 521–676 | 156 | |
| real CLI `memdio encode` wall clock | 7 | **759** | 703–815 | 112 | = AG's ~740 ms baseline |
| interpreter teardown / exit + GC of numpy/onnxruntime (d: wall − startup − imports − init − store) | 7 (d) | **~96** | — | — | residual, see caveats |
| long-text ≥50 chars: store / CLI wall | 3 | 596 / **857** | 552–598 / 812–857 | 47 / 45 | two scans |

Cold (page cache dropped, n=3): CLI wall **1,175** (1,170–1,636; first
eviction-worst 1,636); harness wall 1,137 (1,097–1,159). Deltas vs warm:
model load 433 (+53), StorageManager init 108 (+59), detect scan **281**
(+205, cold DB pages), FLAC 12, MC3M unchanged (81, pure CPU).

`MEMDIO_USE_RUST=1` (n=3): encode phase 82.1 ms — unchanged vs 81.4 Python —
because the loader printed `MEMDIO_USE_RUST=1 but the Rust extension is not
installed; using pure Python`. The native extension is absent for this
interpreter, so **the Rust codec path was NOT measured here**; AG's 1.2 ms
figure refers to that path when installed.

## Bottleneck conclusion

Of the ~759 ms warm CLI wall: the **one-shot embedding model load
(fastembed/onnxruntime import + ONNX session init) is ~380 ms — 50 % of the
total**; process machinery (interpreter start + typer/numpy/storage imports +
teardown) is ~190–230 ms more; the `vector_full_scan` relation-detection scan
is ~77 ms (one scan; ~143 ms when the contradiction scan also fires for
≥50-char text); `StorageManager` init ~50 ms. The actual encode is small:
codec 81 ms, FLAC 7 ms, forward pass 6 ms, **SQLite write 0.7 ms** — the DB
write itself is free. Cold cache adds ~400 ms, dominated by re-reading the
384 MB store for the scan (+205 ms) plus model/init re-reads.

## Ranked proposals (proposals only, not implemented)

1. **Keep the process resident** (daemon / `memdio mcp` / `serve` client mode,
   reuse one warm `StorageManager`+embedder). Saving: everything except
   codec+FLAC+forward-pass+write+detect ≈ **570–610 ms** warm (encode would
   drop to ~150–190 ms; ~250 ms with detect). Effort: medium — an MCP entry
   (`memdio/mcp/__main__.py`) and API server already exist; needs a thin
   client path for the CLI.
2. **Overlap model load with codec/FLAC/DB init** (start `TextEmbedding` load
   on a background thread at `store()` entry; join before `_embed`). Saving up
   to **~85–90 ms** (codec+FLAC+init). Effort: low-medium; thread-safety of
   onnxruntime session init to verify.
3. **Skip or defer relation detection** — opt-out flag for short/bulk encodes,
   or enqueue relation detection for a background indexer. Saving **77 ms**
   per short encode, **~143 ms** for ≥50-char text; biggest cold-cache win
   too (scan was 281 ms cold). Effort: low.
4. **One shared `vector_full_scan`** used for both contradiction and extends
   thresholds (single scan, filter client-side by similarity band). Saving
   **~60–70 ms** on every ≥50-char encode (two scans → one). Effort: low
   (merge `_detect_contradictions`/`_detect_relations` scans).
5. **Defer sqlite-vector extension/schema probing in `__init__`** where the
   command doesn't need semantics (decode/`retrieve` is PK+FLAC only). Saving
   **~30–50 ms** on non-semantic commands; ~0 for encode (it needs the
   vector path anyway). Effort: medium.
6. **Drop teardown**: `conn.close()` + flush + `os._exit(0)` at CLI end.
   Saving **~90–100 ms** (teardown/GC of numpy/onnxruntime). Effort: low but
   needs care with buffered output ordering.
7. **argparse/argparse-lite instead of typer/click** at CLI import. Saving
   **~30 ms** (typer chain import). Effort: low; changes CLI surface.
8. **Re-evaluate `MEMDIO_USE_RUST` with the extension actually installed** —
   no measurable effect in this environment (fallback notice); codec could
   drop 81 → few ms if AG's 1.2 ms figure reproduces, saving ~75 ms. Effort:
   packaging, not code.

Realistic combo: (1) alone kills all heavy phases; without a daemon, (2)+(3)+(4)+(6)
≈ 250–300 ms off, landing a short warm encode near ~460–500 ms.

## Measured vs not measured

- Measured: all rows above, warm and after `drop_caches`; source-store
  immutability; import attribution (importtime + cProfile once).
- NOT measured: Rust codec path (extension not installed); network model
  download (cache pre-warm, none occurred); production store under concurrent
  API load; multi-tenant disk contention; `remember`/`recall` paths; memory
  (RSS) figures; the 3443-test baseline suite (not needed — note-only, no code
  change, so no repo test run was made).
- Derivation caveat: teardown residual and pure-forward-pass are computed
  differences; single 18 ms outlier in forward-pass derived values is the first
  post-import call.

## Raw command references

- Harness (kept, outside repo): `/home/node/tmp/opencode/s67/` — `backup.py`,
  `phases.py`, `run_all.sh`, `agg.py`, `runs.jsonl` (all timed lines),
  `it3.txt` (importtime), `cprofile.txt`. Temporary 385 MB store copy
  (`$TH`) deleted after runs; production store untouched.
- Backup: `sqlite3.connect("file:/root/memdio/index.db?mode=ro", uri=True).backup(dst)`
- Harness runs: `HOME=$TH PYTHONPATH=/home/node/work/memdio python3 phases.py "<text>"`
- CLI: `HOME=$TH PYTHONPATH=/home/node/work/memdio memdio encode "<text>" -t s67prof`
- Cold: `sync && echo 3 | sudo tee /proc/sys/vm/drop_caches` before each cold run
- Imports: `python3 -X importtime -c "import memdio.cli.main"`;
  attribution: `python3 -m cProfile -s cumtime phases.py "<text>"`
