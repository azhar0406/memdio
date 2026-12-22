# P5 C6 evidence files — size and hash record (s26)

**Task:** check that the C6 evidence file(s) exist and record their sizes and SHA-256 hashes.
**Mode:** READ-ONLY. Only this file was written: no source, plan, decision or evidence file edited;
no Git mutation; no benchmark; no network.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

## 1. What "the C6 evidence files" are

Criterion 6 is the **loader contract / loader-pipeline parity** leg
(`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py`, exit 0). Both
`plans/phase5-exit-criteria.md` and `plans/phase5-ci-evidence-plan.md` (row 6, §3) mark it
**Local-only**, so the evidence of record is the `phase5-results/` text file, not a CI artifact.
Two on-disk artifacts qualify: the live evidence file and its copy inside the final snapshot of
record.

## 2. Evidence files that exist (size + SHA-256)

| # | Path | Exists | Size (B) | SHA-256 | Git |
|---|---|---|---|---|---|
| 1 | `phase5-results/c6-loader-pipeline-parity-s24.txt` | **yes** | **1,895** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | tracked, clean; committed in `dfdef82` (2026-12-17 08:28Z); blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`; mtime 07:15:00Z |
| 2 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | **yes** | **1,895** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | tracked; byte-identical to #1 (`cmp` → identical) |

No other C6 evidence artifact exists: `ls phase5-results/c6*` returns only #1, and
`find phase5-results -iname '*c6*'` (excluding snapshot trees) returns only #1.

## 3. Independent cross-checks (all match)

| Record | Recorded value | Measured | Match |
|---|---|---|---|
| `plans/work-p5-index-update-proposal-fix-s24.md:128` (U12) | 1,895 B · `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | same size · same hash | ✅ |
| Final manifest of record, `phase5-results/source-snapshot-final-s24/manifest.json` (`files[]`) | `size: 1895`, `sha256: f157e654…c08c0`, `origin: untracked`, `snapshot_path: tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | matches file #1 | ✅ |
| File header content | command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`; `Exit code: 0`; `12 passed in 11.59s`; `0 skipped, 0 failed`; UTC 07:14:38–07:14:50Z; HEAD `64fae9b`; Python 3.11.2; pytest 9.2.0; Debian 12 | read directly | ✅ |
| `plans/review-p5-c6-evidence-s24.md` (APPROVED) | cites the same file, 12 passed, exit 0 | matches | ✅ |

The file is the s24 run at HEAD `64fae9b`; the criterion was also re-run in s25 at HEAD `e1b9066`
(12 passed, exit 0 — `plans/work-p5-c6-loader-parity-s25.md`, review APPROVED), but **no s25/s26
evidence text file was persisted** for that run (see §4).

## 4. Checked and absent

| Expected name | Present |
|---|---|
| 16-cell matrix names `phase5-results/c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (`plans/phase5-ci-evidence-plan.md:29,59`) | **0/16** (`glob` empty) |
| `phase5-results/c6-loader-pipeline-parity.txt` (generic) | absent |
| `phase5-results/c6-loader-pipeline-parity-final-s24.txt` | absent |
| `phase5-results/c6-loader-pipeline-parity-local-debian-s24.txt` (proposed rename only) | absent |
| s25/s26 C6 evidence file | absent |
| `phase5-results/ci/` (planned CI artifact dir) | absent |

The 16 matrix names are **not required**: `plans/work-p5-index-update-proposal-fix-s24.md:249`
(row 6) states "Criterion 6 is Local-only; 12 passed in 11.59s, exit 0. The 16-cell matrix name is
not required." `phase5-results/INDEX.md:16` still marks C6 **PENDING** against those names — that row
is stale (already flagged by `plans/review-work-p5-evidence-tree-s25.md` RC-1) and is superseded by
the s24 index-update proposal row (PRESENT, local-only).

## 5. Related records (not evidence files; recorded for navigation)

| Path | Size (B) | SHA-256 | Note |
|---|---|---|---|
| `tests/test_loader_pipeline_parity.py` (subject) | 18,049 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` | exactly 12 `def test_` functions |
| `plans/work-p5-c6-evidence-s24.md` | 1,148 | `0aa277a2f6a3f3cb60b17d1994492434befb584ef2f5263258d7e4e624406b1c` | s24 evidence write-up |
| `plans/review-p5-c6-evidence-s24.md` | 1,076 | `10db95d37828032086b5ca83188be4b650b67170cd196a8a935f956dc2d34a59` | APPROVED |
| `plans/work-p5-c6-loader-parity-s25.md` | 1,224 | `10eaa4051088c3a375fe6e9e0732c962c8b407cc2365441003dacb3c30c7d3d0` | s25 rerun, 12 passed / exit 0 |
| `plans/review-work-p5-c6-loader-parity-s25.md` | 2,244 | `21d21391cbe96eab65bc346960b95394f9808104b337e4ae6d9e6eb603c6b2e5` | APPROVED |

Minor observation while checking (out of scope, no action taken): `phase5-results/local-evidence.md:160`
still lists `tests/test_loader_pipeline_parity.py` as **11** tests; the live file has **12**.

## 6. Verdict

**PRESENT — PASS.** The C6 evidence file of record
`phase5-results/c6-loader-pipeline-parity-s24.txt` exists, is tracked and clean, and its
**1,895 B / `f157e654…c08c0`** identity matches all three independent records (s24 index-update
proposal U12, the final snapshot manifest, and the file's own content header). Its snapshot copy is
byte-identical. Nothing the plan *requires* is missing; the 16-cell matrix names are explicitly not
required for this local-only criterion. The only defect found is the stale C6 row in
`phase5-results/INDEX.md` (PENDING vs PRESENT), already tracked by the s25 evidence-tree review.

---

*Read-only record. No fixture, evidence, source, plan or decision file was modified; no Git-mutating
command was run; no benchmark was executed.*