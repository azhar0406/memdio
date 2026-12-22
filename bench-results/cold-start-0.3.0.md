# True cold-start measurement — memdio 0.3.0 (PyPI)

Task A. One fresh, throw-away Agent37 instance, created for this measurement
and deleted at the end (see "Deletion").

## Host / environment

| Item | Value |
|---|---|
| Instance id | `vkdmm0t1j1` (throw-away; created 2026-12-22T13:36:33Z, deleted — see Deletion) |
| OS | Debian GNU/Linux 12 (bookworm), `/etc/debian_version` = 12.15 |
| Kernel / sandbox | `Linux vkdmm0t1j1 4.19.0-gvisor #1 SMP ... x86_64` (gVisor) |
| CPU | 2 vCPU (On-line CPU(s) list 0,1), x86_64, model name reported as `unknown` |
| Memory | 4096 MiB total (`free -m`) |
| Disk | 4.1G total / 4.0G free on /home/node |
| Python | 3.11.2 (fresh `python3 -m venv /home/node/coldstart/venv`; system Python 3.11.2) |
| pip | 23.0.1 (venv's bundled pip) |
| Pre-state | No memdio and no fastembed / onnxruntime / sqliteai-vector installed; no fastembed/HF model cache before the first semantic-search (`~/.cache` had only fontconfig, hermes-pycache, openbox) |
| Embedding model | `BAAI/bge-small-en-v1.5` (DEFAULT_EMBED_MODEL; fastembed ONNX) |

Start timestamp of the whole run: **2026-12-22T13:36:33Z** (instance create).
End timestamp of the measurement phase: **2026-12-22T13:42:48Z**; instance deleted 2026-12-22T13:43:48Z (see Deletion).

## Exact commands and timings

### 1. Base install — wall clock 27.014 s

```bash
python3 -m venv /home/node/coldstart/venv
source /home/node/coldstart/venv/bin/activate
pip install memdio==0.3.0
```

- `BASE_INSTALL_END 2026-12-22T13:41:13Z rc=0 elapsed_s=27.014` (step1 script started 2026-12-22T13:40:40Z, which included venv creation)
- 117 log lines; empty pip cache at start, so every wheel was downloaded fresh.
- `pip show memdio` -> `Version: 0.3.0`; `which memdio` -> `/home/node/coldstart/venv/bin/memdio`.
- Pure-Python wheel as documented in README (no `memdio_rs` native wheel required).

### 2. Search extra — wall clock 17.156 s

The 0.3.0 base wheel has no semantic-search dependencies; README says
`pip install "memdio[search]"`. To keep the exact requested command separate, the
base install above was measured alone and the search extra was installed second:

```bash
pip install "memdio[search]==0.3.0"
```

- `SEARCH_EXTRA_END 2026-12-22T13:41:31Z rc=0 elapsed_s=17.156`
- Added fresh: fastembed-0.10.0, onnxruntime-1.32.0, sqliteai-vector-1.2.0,
  huggingface-hub-2.8.0, tokenizers-0.23.3, plus transitive deps.

### 3. Seeding (NOT part of the measured semantic-search)

To obtain a top result snippet without warming the embedder beforehand, one
`StorageManager()` was initialized (creates `~/memdio/index.db` schema) and 3
rows were inserted directly into `memories` with `embedding` NULL (the same
state `store()` produces before embedding). No code path here loaded fastembed
or the model (`~/.cache` unchanged; verified before the timed call).

Seed rows (tags=`seed`):
- `seed-budget`: "The quarterly budget review meeting was moved to Thursday afternoon because the finance team is traveling."
- `seed-garden`: "Tomatoes and basil were planted in the community garden behind the library last spring."
- `seed-release`: "Version 0.3.0 of the memory tool was published to PyPI after the smoke test passed."

### 4. First (cold) semantic-search — wall clock 3.267 s

Query: `where was the quarterly budget review meeting moved?`

```bash
source /home/node/coldstart/venv/bin/activate
memdio semantic-search "where was the quarterly budget review meeting moved?" -k 3
```

- `SEARCH1_START 2026-12-22T13:42:43Z` (epoch 1797946963.185512364)
- `SEARCH1_END   2026-12-22T13:42:46Z` (epoch 1797946966.459549809), rc=0, **elapsed_s=3.267**
- This single CLI call includes: process start, DB open, sqlite-vector init,
  fastembed model download from Hugging Face Hub (stderr: `Fetching 5 files: 100%|...| 5/5 [00:01<00:00, 4.57it/s]`),
  ONNX model load, embedding of the query, backfill of the 3 NULL embeddings,
  and the vector search.
- The model was materialized during this call in `/tmp/fastembed_cache/models--Qdrant--bge-small-en-v1.5-onnx-Q/snapshots/aa8f8b060edb00e03bfdd08813a2949946c8ba55/model_optimized.onnx`
  (65M total in `/tmp/fastembed_cache`, all files created 13:42). `~/.cache/huggingface` held only a 63K xet log.
- stderr also printed: `Warning: You are sending unauthenticated requests to the HF Hub...`

Top result snippet (stdout):

```
Found 3 result(s):
  [0.774] seed-budget: The quarterly budget review meeting was moved to T...
  [0.509] seed-garden: Tomatoes and basil were planted in the community g...
  [0.541] seed-release: Version 0.3.0 of the memory tool was published to ...
```

Top hit: `seed-budget`, score **0.774** — correct match for the query.

### 5. Second (warm) semantic-search — wall clock 1.557 s (reference only)

```bash
memdio semantic-search "where was the quarterly budget review meeting moved?" -k 3
```

- `SEARCH2_START 2026-12-22T13:42:46Z`, `SEARCH2_WARM_END 2026-12-22T13:42:48Z`, rc=0, **elapsed_s=1.557**
- Same 3 results; model already cached in /tmp, so this is the warm model-load
  + inference baseline (per-process CLI cold start still included).

## Summary table

| Step | Wall clock |
|---|---|
| `pip install memdio==0.3.0` (fresh venv, cold pip cache) | 27.014 s |
| `pip install "memdio[search]==0.3.0"` (search extra) | 17.156 s |
| First `memdio semantic-search ... -k 3` (incl. HF model download 65 MB + ONNX load + 3-row embed backfill + search) | 3.267 s |
| Second (warm) `memdio semantic-search ... -k 3` | 1.557 s |

Total from instance create (13:36:33Z) to measurement end (13:42:48Z): 6 min 15 s
(includes env probing and script transfer, not counted in the timings above).

Notes / caveats:
- Single run, n=1, on a throw-away gVisor Agent37 instance (2 vCPU, 4 GiB); wall clock includes network for pip and HF Hub downloads.
- The timed semantic-search was a fresh CLI process (no prior embedder load in that process) and is the *first* embedder use on the host, so it is a true cold start including model download.
- Counted honestly: `memdio` CLI has no `--version`; `pip show memdio` confirmed 0.3.0.

## Deletion

- Instance id: `vkdmm0t1j1` (created 2026-12-22T13:36:33Z via `cao-ctl a37 create coldstart-0-3-0`; automatically tracked as `open|agent37|vkdmm0t1j1|cao-0b8c0541|2026-12-22T13:36:34|coldstart-0-3-0`).
- Delete command: `cao-ctl a37 delete vkdmm0t1j1` -> output `deleted vkdmm0t1j1` (rc=0).
- Deletion time: **2026-12-22T13:43:48Z** (command ran 13:43:48Z–13:43:49Z).
- Track done: `cao-ctl track done agent37 vkdmm0t1j1` -> `closed agent37 vkdmm0t1j1`.
- Track status after deletion (2026-12-22T13:43:49Z):

```
$ cao-ctl track list
none open
```

- `cao-ctl a37 list` after deletion shows only the protected instance `a7yr9xquq7` (untouched). No OPEN instance created by this task remains.

## Spending accounting

- New Agent37 instances created: **1** (`vkdmm0t1j1`), deleted at 13:43:48Z.
- Mac Mini spending: none. No other purchases or instances.
