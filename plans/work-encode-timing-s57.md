# Encode timing: memdio 0.3.0 (PyPI) vs 0.3.2 (HEAD c649d4d)

Date: 2026-12-23. Task N (rotated from d80ba8d5). Evidence:
`/home/node/tmp/opencode/task-n-evidence/` (JSONs, EXPLAIN/py-spy excerpts,
`README-summary.md`) and `/home/node/tmp/opencode/task-n-work/` (`runner.py`,
`analyze.py`, venvA, venvB). No source changes; note commit only.

## Environment
- Repo `/home/node/work/memdio` at HEAD `c649d4d` (0.3.2); dirty unrelated
  `memdio-issues.md` and `status.md` not touched.
- `venvA`: PyPI `memdio==0.3.0`; `venvB`: repo `memdio==0.3.2`; Python 3.11.
- Store: read-only copy of `/root/memdio/index.db` (3222 memories, 1224 current)
  made per trial with sqlite3 `.backup()` into a fresh temp HOME (`memdio/index.db`,
  ~398 MB). `fastembed_cache` pre-seeded in each HOME.
- Command per process: `memdio encode "timing probe" --tags probe`; wall time of
  the subprocess. Method: `task-n-work/runner.py`.

## Wall time (3 fresh-copy runs per version, seconds)
| Version | Run1 | Run2 | Run3 | Median |
|---|---|---|---|---|
| 0.3.0 (venvA) | 87.520 | 88.168 | 73.725 | 87.520 |
| 0.3.2 (venvB) | 1.479 | 0.915 | 1.006 | 1.006 |

0.3.2 is ~87x faster at the median on the same store snapshot. All runs rc=0.
0.3.2 stderr only shows the first-run model notice; embed took ~0.35 s so the
model was loaded locally (notice is cosmetic in this setup).

## Concurrency (two encodes at once, one shared fresh store copy per trial)
| Trial | Version | p1 / p2 wall (s) | elapsed (s) | rc | errors |
|---|---|---|---|---|---|
| A-conc1 | 0.3.0 | 84.466 / 84.611 | 84.612 | 0,0 | none |
| A-conc2 | 0.3.0 | 92.002 / 93.174 | 93.175 | 0,0 | none |
| B-conc1 | 0.3.2 | 1.056 / 1.095 | 1.095 | 0,0 | none |
| B-conc2 | 0.3.2 | 1.092 / 0.886 | 1.092 | 0,0 | none |

Both processes were launched ~0.3-0.6 ms apart against the same copied store and
both stored distinct memory IDs. No "database is locked" or any other stderr in
any trial. A-conc2 was added by s57 (`A-conc2.json`) to corroborate A-conc1;
B-conc1/B-conc2 already used one copy per trial.

## Is the slow JOIN the cause of 0.3.0 encode time? Yes.
- The SQL is `StorageManager._find_similar` (0.3.0 lines 431-439), called from
  `store` line 562 -> `_detect_relations`. `_detect_contradictions` is skipped
  for "timing probe" (<50 chars), so encode makes one call.
- EXPLAIN QUERY PLAN + standalone timing of the exact statement (`analyze.py`,
  same copied store, 8-limit arg):
  - 0.3.0: `SEARCH m USING INDEX idx_memories_current (is_current=?)` then
    `SCAN v VIRTUAL TABLE INDEX 1:`; `find_similar_query`: **69.65 s**
  - 0.3.2 (subquery + `ORDER BY v.distance`): `SCAN vector_full_scan VIRTUAL TABLE INDEX 1:`
    then `SEARCH m USING INTEGER PRIMARY KEY (rowid=?)`; **0.071 s** (~980x)
  - Identical top-3 rows/distances both versions.
- Plan reading: 0.3.0 joins from `memories` (1224 current rows) and runs the
  virtual-table vector scan inside the loop per row (limit not pushed down);
  0.3.2 scans once and does rowid lookups. `init` (~0.05/0.042 s) and `embed`
  (~0.384/0.35 s) are equal across versions.
- py-spy (20 Hz, temp venvs, attached to `memdio encode`): 0.3.0 has 1448/1458
  samples (99.3%) inside `_find_similar` (1291 execute, 157 fetchall), all under
  `store` -> `_detect_relations`; 0.3.2 has 3/16 samples in `_find_similar`, the
  rest in ONNX/fastembed init. So the JOIN dominates 0.3.0 encode time; 0.3.2
  removes it and encode is then ~1 s.

## NOT verified
- OS page cache NOT dropped between runs; fresh 398 MB DB copies and the source
  `/root/memdio/index.db` may be page-cached. No cold-cache/disk-cold measurement.
- Store is a copy of a 3222-memory snapshot, not live production traffic; no
  writers other than the 2 concurrent encodes; no larger stores tested.
- No remote benchmarking (no Mac Mini / Agent37); single host, CPU load not
  controlled. A-run spread was 73.7-88.2 s and B 0.9-1.5 s.
- py-spy is wall-clock sampling at 20 Hz, one A run and one very short B run
  (16 samples); function attribution is statistical, not exact.
- Only one short content string ("timing probe") was measured; longer content
  (>50 chars) would also run `_detect_contradictions` (a second `_find_similar`),
  expected to roughly double the 0.3.0 penalty but not measured here.
- 0.3.0 concurrency has 2 trials, 0.3.2 has 2; no stress beyond 2 processes.
