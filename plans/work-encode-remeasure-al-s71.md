# Task AL — idle-machine A/B re-measure of the s67 #2 background embedding-model load

Date: 2026-12-24. Run ALONE (single worker). Question: is the AJ background
embedding-model load (s67 proposal #2, landed in 6671dfd) a net win? Answer
(measured): **no — not on short nor long text.** Per the decision rule the
background-thread part was REMOVED from `memdio/core/storage.py` (single shared
relation scan of s67 #4 kept fully intact). One local commit; nothing pushed.
All harnesses, clones, venvs and temp HOMEs live outside the repo under
`/home/node/tmp/opencode/al_s71/` (`ab.sh`, `driver.sh`, `agg.py`,
`backup_snap.py`, `eq_al.py`, `sets.log`, run files).

## A/B setup

* Clones (clean, `git clone` from the work repo, detached checkouts):
  * `clone_before` = **22f317a** (before 6671dfd: two scans, no bg load, no fast-exit CLI)
  * `clone_after`  = **9b23bd9** (branch tip: shared scan + bg load + fast-exit CLI)
  * `clone_removed` = 9b23bd9 with ONLY the background load disabled. During the
    A/B it was a one-line shadow (`_start_embed_model_load` returns immediately,
    everything else identical). The final removal went further (methods + ticket
    deleted, `_get_embedder` restored to the byte-identical 22f317a version) —
    behaviorally the same sync order, so the isolation arm measured exactly
    what the removal changes.
* Venvs: separate `venv_before` / `venv_after` (`pip install -e '.[search,dev]'`
  into each clone; Python 3.11.2, fastembed 0.10.0; imports verified in both,
  `memdio.__file__` pointed at each clone; note: `python -c` from inside a clone
  resolves to the CWD copy — verified from a neutral CWD). The `removed` arm ran
  `venv_after/bin/memdio` with `PYTHONPATH=clone_removed` (verified shadow).
* Model cache frozen at `al_s71/fastembed_cache` (copy of the existing
  onnxruntime/FastEmbed cache) via `FASTEMBED_CACHE_PATH`; no downloads, no
  PyPI at run time, nothing written outside `/home/node/tmp`.
* Store: **read-only SQLite online backup** of production
  `/root/memdio/index.db` opened only as `file:…?mode=ro` + `conn.backup()`
  (method identical to s67/s69, `backup_snap.py`) → snapshot
  `al_s71/snapshot.db` (402,292,736 B). Production was never opened otherwise;
  its size + mtime are byte-identical before and after everything
  (402,292,736 B, mtime_ns 1798106236996225094 → same).
* Run design: **every timed sample gets a fresh reset** — `rm -rf $TH;
  cp snapshot.db $TH/memdio/index.db` (untimed) — so all arms see the identical
  initial store and store growth across runs cannot bias any scan or arm.
  Re-copying the 402 MB snapshot is cheap and strictly fairer than letting one
  shared copy grow.
* Timed quantity: end-to-end wall time of the `memdio encode "<text>" -t s71ab`
  CLI process — `date +%s%N` immediately before/after the invocation in the
  same shell (s69's `run_pair.sh` CLI method): includes interpreter start,
  imports, codec/FLAC, model load, relation scan, INSERT, commit, teardown,
  exit. Same tag for all arms; stdout/stderr discarded; `HOME=$TH`. All 150
  timed runs rc=0.
* Texts (exact):
  * 41 chars: `s71 ab warm run alpha short text one ok!!`
  * 84 chars: `s71 ab warm run bravo long text two with supersede band over fifty chars padding now`
  * (lengths asserted in `ab.sh`; only chars vary)
* Interleaving: strict rotation `before → after → removed` per sample, so every
  arm sees the same contention; 2 untimed warmups per arm per text before the
  warm set.
* Warm set: no cache dropping, n=20/arm/text. Cold set: `sync; echo 3 |
  sudo tee /proc/sys/vm/drop_caches` before EVERY run, n=5/arm/text;
  **drop_caches rc=0 on all 30 cold runs** (sudo is available here; not
  faked). `sets.log` records `uptime` + `pgrep` before each set; no other
  worker's pytest/bench/encode ran (only the CAO orchestrator daemons).
  Load average at set start: warm-41 `0.39 0.79 1.74`, warm-84 `3.54 1.91
  2.07`, cold-41 `4.16 2.52 2.27`, cold-84 `4.68 2.82 2.38` (8 cores) — the
  rise is this harness's own copies/syncs; the fixed interleave keeps arms
  comparable.

## Results (ms, whole `memdio encode` wall)

Warm (n=20/arm) and cold (n=5/arm):

| text | mode | before med [min–max] | after med [min–max] | removed med [min–max] |
|---|---|---|---|---|
| 41 | warm | 1385.0 [1186–1524] | 1309.5 [1135–1404] | 1307.5 [1095–1425] |
| 84 | warm | 1310.0 [1230–1719] | 1180.0 [1112–1713] | 1187.0 [1129–1500] |
| 41 | cold | 1579.0 [1396–2443] | 1408.0 [1305–1616] | 1594.0 [1307–1885] |
| 84 | cold | 1729.0 [1704–2129] | 1915.0 [1590–2236] | 1827.0 [1763–2046] |

Isolating proposal #2 (`after` vs `removed` — same tree, only the background
load differs; bootstrap 95% CI on the median difference, 20k resamples):

| text | mode | after − removed | 95% CI | min–max overlap | meaningful? |
|---|---|---|---|---|---|
| 41 | warm | **+2.0 ms** | [−35, +136] | yes (IQRs overlap) | no — noise |
| 84 | warm | **−7.0 ms** | [−50, +36] | yes (IQRs overlap) | no — noise |
| 41 | cold | −186.0 ms | [−477, +180] | yes | no — CI spans 0, n=5 |
| 84 | cold | +88.0 ms | [−280, +453] | yes | no — CI spans 0, n=5 |

Plain statement: the background load is indistinguishable from the synchronous
load on BOTH texts (warm ±2–7 ms inside noise; cold flips sign between texts
at n=5 with hundreds-of-ms spreads). It is **not a measurable win on either
text** → removal per the rule. The before→after package win (warm 41:
−75.5 ms [CI −123, +52], overlap; warm 84: −130 ms [CI −177, −89], no IQR
overlap, real) is carried by s67 #4 + the fast-exit CLI, because the
`removed` arm shows the same win (−77.5 / −123 ms): the win exists with the
background thread gone.

## What changed (removal)

* `memdio/core/storage.py` (−95 lines): deleted `_build_embedder`,
  `_start_embed_model_load`, `_join_embed_model_load`, the `_embed_load` ticket
  (init + all fallback machinery for the background thread) and the `store()`
  entry call. `_get_embedder()` is byte-identical to its 22f317a version
  (verified programmatically). The single shared relation scan (`_vector_scan`
  / `_band_matches` / merged detector) is untouched; behavior otherwise
  identical.
* `tests/test_shared_scan_and_overlap_s69.py`: removed the 4 tests specific to
  the deleted thread (`test_load_happens_on_worker_thread`,
  `test_background_failure_falls_back_to_sync_load`,
  `test_thread_start_failure_falls_back_to_old_order`,
  `test_no_thread_when_embedder_already_loaded`); added
  `TestModelLoad::test_model_loads_on_calling_thread` (asserts the sync order
  the removal restores); kept `test_model_unavailable_store_still_works` and
  every scan/equivalence test. File: 17 → 14 tests. Docstring updated.
* `CHANGELOG.md`: one line under "## Unreleased". No version bump.

## Equivalence proof after removal (required)

30-text replay (`eq_al.py`, s69 method) on TWO fresh online-backup copies of
the production store: OLD = 22f317a (`venv_before`), NEW = the removal tree.
Deterministic ids, tag `s71eq`. Both runs: **29 stored ids / 1 rejected
whitespace / 4374 relations / 2018 supersede flags / identical row counts**;
fingerprints diff **clean — zero diffs**. Single shared scan remains:
`TestSingleScan` (kept) asserts exactly one `_vector_scan` per `store()` for
short and long text, window = old `limit+5`; focused run below green.

## Verification

* Focused (throwaway venv_after, shadow to the edited tree):
  `test_shared_scan_and_overlap_s69.py`, `test_storage.py`,
  `test_first_run_model_notice.py`, `test_v032_query_fix.py` → **39 passed**,
  0 failed; `ruff check` clean on both changed Python files.
* Full suite AFTER the last edit from a FRESH CLONE of the final HEAD
  (throwaway dir under `al_s71/`, own venv, `HOME=$(mktemp -d)`,
  `pytest -q -m "not slow"`, run alone): **3466 passed, 133 skipped, 0
  failed** — the expected −3 delta from the 3469/133 baseline (−4
  background-thread tests, +1 sync-load test). See addendum below.

## Not measured (this task)

* Codec/phase-level in-process timings (kept CLI-level only; s69's phase
  breakdown already covers the mechanism), production store under concurrent
  API/mcp load, cold behavior on multi-tenant disk, Windows/macOS ORT
  threading, the Rust codec path (`MEMDIO_USE_RUST`), repeated cold sets at
  n>5, memory-residency effects of the thread (only wall clock judged).

## Reproduce

```
AL=/home/node/tmp/opencode/al_s71
python3 $AL/backup_snap.py $AL/th $AL/snapshot.db   # read-only prod backup
$AL/ab.sh warm 20 $AL/warm_41.txt 41                # +84 / cold variants (driver.sh = all four)
python3 $AL/agg.py $AL/warm_41.txt $AL/warm_84.txt $AL/cold_41.txt $AL/cold_84.txt
# equivalence: fresh copies of snapshot.db in eq_old/eq_new HOMEs, then
HOME=$AL/eq_old $AL/venv_before/bin/python $AL/eq_al.py $AL/eq_old.json $AL/eq_old/memdio/index.db
HOME=$AL/eq_new PYTHONPATH=<removal tree> $AL/venv_after/bin/python $AL/eq_al.py $AL/eq_new.json $AL/eq_new/memdio/index.db
diff $AL/eq_old.json $AL/eq_new.json                # must be empty
```

## Verification addendum (fresh-clone full suite)

Full suite run AFTER the last edit from a FRESH CLONE of the final HEAD
(`al_s71/suiteclone`, own venv, `HOME=$(mktemp -d)`,
`pytest -q -m "not slow"`, run alone; load average at start `1.26 1.37
1.61`, 8 cores, no other workers): **3466 passed, 133 skipped, 0 failed**
(84.27 s). Baseline was 3469/133/0: this change removes 4
background-thread-specific tests and adds 1 sync-load test → **−3 net**,
so 3466/133 is exactly the expected delta. (The first of the two final
runs additionally tripped `test_rust_extension.py::test_cargo_build`
with "No space left on device" while this task's own throwaway venvs
filled /home/node/tmp; after removing those venvs the single test
passed in 24 s and the rerun above is clean. The failure was
environmental disk pressure, not a behavior change.)
