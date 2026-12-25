# Task AM (s79) — release prep for memdio 0.3.3 (local only)

Date: 2026-12-26. Branch: `phase6-archive`. No push, no tag, no PyPI upload, no main.
Code commit: `46d2bd8` (release prep); this report is committed separately.

## Changes
- `pyproject.toml`: version `0.3.2` -> `0.3.3`.
- `memdio/__init__.py`: `__version__ = "0.3.3"`.
- `README.md`: `pip show memdio` example -> `Version: 0.3.3`.
- `CHANGELOG.md`: `## Unreleased` -> `## 0.3.3 - 2026-12-26` with honest notes:
  NEW narrow `vec_side` (automatic additive backfill on first open, backup before
  upgrading, rollback removes table/index and `memdio_meta` `vec_side` marker;
  386 MiB / 3.3k-row store scan 61/298 ms -> 2.3/4.3 ms, results identical);
  FIX first-run WAL-mode race; FIX silent first-run model-cache check; CHANGED
  modest shared relation scan + CLI fast exit, whole short encode ~5-9%; OPT-IN
  `MEMDIO_USE_RUST` needs source-built native extension, native wheel not on
  PyPI, default unchanged; Known 3 old rows have no embedding.
  One `## 0.3.2` section retained; no `## Unreleased`.
- `decisions.md` D-026: recorded user CONFIRMED items 3, 4, 6, 7, 8 on
  2026-12-25 with the stated conditions, and native FLAC encode starts only
  after 0.3.3 is released.
- `tests/test_release_version_s79.py`: asserts `__version__`, pyproject,
  README, CHANGELOG heading/count are 0.3.3-consistent. `encoder_version` code
  untouched (stays 3).
- `docs/releases/v0.3.3/`: not added because 0.3.2 has no `docs/releases/v0.3.2/`
  directory (pattern has only `v0.3.0`).
- Targeted guard run: `tests/test_release_version_s79.py tests/test_docs_optin_wired.py`
  -> **7 passed**.

## Build (throwaway venv, never system pip)
```
$ python -m build --outdir .../am033-dist
Successfully built memdio-0.3.3.tar.gz and memdio-0.3.3-py3-none-any.whl
build rc=0
$ twine check .../am033-dist/*
memdio-0.3.3-py3-none-any.whl: PASSED
memdio-0.3.3.tar.gz: PASSED
twine rc=0
```
Second clean venv installed the WHEEL (with `[search]`), cwd outside repo:
`memdio.__file__ = .../am033-wheel-venv/lib/python3.11/site-packages/memdio/__init__.py`,
version 0.3.3; `memdio --help` rc=0; `memdio encode` stored
`e4074e8d-ffe7-4258-a9d6-ac47064d9e2c`; `memdio search` found 1 memory, rc=0.
All under a throwaway HOME and temp fastembed cache; no live store used.

## Upgrade tests (throwaway HOMEs/venvs/copies)
(a) 0.3.2 from PyPI, 200 texts (6.0 MB store), 30 queries baseline:
- before tables: no `vec_side`; after 0.3.3 wheel open: `open_s=0.00867`,
  `side_count=200`, `emb_count=200`, marker `1`.
- **30/30 identical top-10**, max score diff **0.0**.
(b) downgrade to 0.3.2 on migrated store: read one row
  `f13e15ed-255b-4312-9fff-10598b6c8396`, wrote `78b3cea4-a0d3-42db-9232-a3bdb1ec1ec0`
  (`new_in_side=0`). Upgrade to 0.3.3: row present, `new_in_side_after_upgrade=1`,
  semantic search top-5 contains new id, side/emb count 201/201.
(c) prod backup copy (source opened `mode=ro`): the main backup file's size and
  mtime were unchanged before/after (size `411656192`, mtime_ns
  `1798209941520236091`), but SQLite's read-only open still created/updated the
  WAL sidecar `index-20261225-post-at.db-shm` (mtime moved to 2026-12-25
  17:18:31 UTC). No backup data was altered (`.db` and `-wal` unchanged); for
  future read-only backup copies use `immutable=1` or a plain file copy. Copy
  has 3286 rows,
  3283 embedded; dropped `vec_side`, `idx_memories_has_embedding`, marker.
  0.3.2 baseline 30 queries. 0.3.3 wheel open: **backfill+open 0.1791 s**
  (side_at_open=3283, marker `1`); after queries side/emb=3286/3286;
  **30/30 identical top-10**, max score diff **0.0**.

## Full suite — fresh clone at `46d2bd8`
First run failed only `tests/test_rust_extension.py::test_cargo_build` because the
pre-set shared `CARGO_TARGET_DIR=/home/node/cargo-target` had a read-only
pyo3 artifact. Rerun in the same fresh clone with a throwaway
`CARGO_TARGET_DIR` and throwaway HOME:
```
3477 passed, 133 skipped in 112.01s (0:01:52)
pytest rc=0
```
(No failures; 133 skips are pre-existing optional/environmental skips.)

## Acceptance check outputs
```
$ git status --short
 M NEEDS_USER.md
 M memdio-issues.md
 M status.md
?? plans/report-au-s77-done.md
?? plans/review-docs-sweep-ar-s76-r2.md
?? plans/review-docs-sweep-ar-s76.md
?? plans/review-relation-scan-scaling-aq-s75.md
?? plans/work-release-prep-033-am-s79.md
$ git log --oneline -8
46d2bd8 release(prep): memdio 0.3.3 - version bump, CHANGELOG, D-026 user confirmation, version guard
589561c docs(s77): record incident s77 (D-027) and standing agent rules for worker memdio use (plans/work-agent-rules-s78.md)
5fa446b docs(s77): fix CHANGELOG migration-note filename (docs/history/migration-vec-side-s77.md)
141eb6a feat(s77): narrow vec_side scan table — additive schema, batched resumable backfill on open, main-table fallback; scan 61ms/298ms -> 2.3ms/4.3ms on the prod-shaped store
d5e995d docs(s75): AS verification — relation-scan cost is per-byte (blobs dominate), side-table fix measured; corrections
9492a57 docs(s75): review fixes — recorded quantized-accuracy check + caveats, qualified loadavg/FK/ANN/SIMD claims
067a02d docs(s75): relation-scan scaling measurement note (AQ) — O(n) scan measured 3k..100k, quantized-scan + numpy alternatives, revisit at 50k
bdd51a2 docs(s76): fix dependabot.yml: nest groups under updates[0] (schema-valid)
```
(The `M NEEDS_USER.md`, `M memdio-issues.md`, `M status.md` and the other
untracked plans were pre-existing before Task AM and were left untouched.)

## Disk and cleanup
- `df -h /home/node` before: `49G 29G 21G 59%`.
- mid-test peak: `49G 32G 18G 65%`.
- after cleanup: `49G 29G 21G 59%` (`ls -d /home/node/tmp/am033-*` -> none).
- Deleted own venvs/copies/homes/logs: `/home/node/tmp/am033-*`
  (build venv, wheel venv, 0.3.2 venv, dist, fastembed cache, upgrade copies and
  HOMEs, clone, suite HOME, cargo target, logs).
- Reviewer fix (s79 follow-up): the leftover `/home/node/tmp/am033-suite-home`
  (the pytest throwaway HOME, containing only `.cache/kache`) was inspected and
  deleted; a leftover pytest-spawned `kache-engine` daemon (PID 25668, HOME
  `am033-suite-home`) was still recreating its cache and was stopped. Verified:
  `ls -d /home/node/tmp/am033-*` reports none, so no am033-* leftovers remain.
- Source prod backup: only the `-shm` sidecar was touched by the read-only WAL
  open (see (c)); no backup data altered. Live store never used. Every memdio
  command used a throwaway HOME.
