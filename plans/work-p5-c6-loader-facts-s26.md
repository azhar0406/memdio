# P5 C6 — live verification of the loader-parity claims in `plans/work-p5-c6-files-s26.md` (s26)

**Task:** verify the C6 loader-parity claims in `plans/work-p5-c6-files-s26.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no test run, no benchmark, no network.
**Cutoff:** 2026-12-17 **14:34:47–14:35:13Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Target doc: 5,802 B, 83+ lines, mtime
**13:17:10Z**, HEAD `e1b9066` as stated ✓.

## 1. Criterion and scoping — correct

`plans/phase5-exit-criteria.md:10` verbatim: "**Loader contract passes.** Proof:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0.
**Local-only.**" ✓ matches §1. `plans/phase5-ci-evidence-plan.md:29` row 6 marks the leg
**Local-only** and `:59` lists the 16-cell names ✓.

## 2. Evidence-of-record table (§2) — exact

| Claim | Live at cutoff | Result |
|---|---|---|
| `phase5-results/c6-loader-pipeline-parity-s24.txt` exists, 1,895 B, sha `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, tracked | size **1,895**, sha256 **identical full string**, `git ls-files` tracked, `git diff HEAD` **clean**, mtime 07:15:00Z | **MATCH** |
| Snapshot copy `source-snapshot-final-s24/tree/phase5-results/…` exists, same size/hash ("byte-identical") | 1,895 B, same sha, tracked | **MATCH** |
| "No other C6 evidence artifact": `ls phase5-results/c6*` → only #1; `find … -iname '*c6*'` (excl. snapshot trees) → only #1 | both exactly so; **20** snapshot-tree copies exist inside snapshot trees (incl. nested trees), all byte-identical copies | **MATCH**, with note: the doc names only the final-snapshot copy (#2); the other 19 are intra-snapshot duplicates, not new artifacts |

## 3. Cross-checks (§3) — all three independent records match

1. `plans/work-p5-index-update-proposal-fix-s24.md:128` (row U12): "1,895 |
   `f157e654…c08c0` | row 6 (local-only)" ✓ exact.
2. `phase5-results/source-snapshot-final-s24/manifest.json`: entry
   `size: 1895`, `sha256: f157e654…c08c0`, `origin: untracked` ✓ (manifest recorded the
   then-untracked state; file is tracked now — consistent, not a contradiction).
3. File header: `Command : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_loader_pipeline_parity.py` (`:4`), `12 passed in 11.59s` (`:20`), `Exit code: 0`
(`:23`), HEAD `64fae9b` (`:8`) ✓ — all present as described.
4. `plans/review-p5-c6-evidence-s24.md` **APPROVED** ✓ (cites the same file, 12 passed, exit 0).
5. §3 close: s25 rerun at `e1b9066` documented in `work-p5-c6-loader-parity-s25.md`
   ("12 passed in 13.47s", "Criterion 6's stated proof (exit 0) is met at HEAD `e1b9066`") ✓,
   and **no s25/s26 evidence text file persisted** ✓ (absent list below).

## 4. Absent list (§4) — all confirmed

Generic `c6-loader-pipeline-parity.txt`, `-final-s24.txt`, `-local-debian-s24.txt`, any
s25/s26 C6 evidence file, and `phase5-results/ci/` — **all absent**; `c6-loader-contract-*`
matrix files: **0 of 16** ✓.

## 5. "Matrix not required" + stale INDEX row (§4 tail) — holds

`plans/work-p5-index-update-proposal-fix-s24.md:249` row 6 reads verbatim: "Criterion 6 is
Local-only; 12 passed in 11.59s, exit 0. The 16-cell matrix name is not required." ✓.
`phase5-results/INDEX.md:16` still row 6 = 16-cell names, **PENDING** ✓ stale. Flagged by
`plans/review-work-p5-evidence-tree-s25.md` RC-1 (`:15` "Replace the false C5/C6/C7
PENDING/no-evidence rows", `:28`) ✓ — as the doc states.

## 6. Related records (§5) — every size and hash exact

`tests/test_loader_pipeline_parity.py` 18,049 B / `ce94813c…` ✓ with **exactly 12** `def test_`
functions ✓ (both counting methods); `work-p5-c6-evidence-s24.md` 1,148 B / `0aa277a2…` ✓;
`review-p5-c6-evidence-s24.md` 1,076 B / `10db95d3…` **APPROVED** ✓; `work-p5-c6-loader-parity-s25.md`
1,224 B / `10eaa405…` ✓; `review-work-p5-c6-loader-parity-s25.md` 2,244 B / `21d21391…`
**APPROVED** ✓. Minor observation verified: `phase5-results/local-evidence.md:160` lists
"| `tests/test_loader_pipeline_parity.py` | 11 |" vs live **12** ✓.

## 7. Verdict (§6) assessment

The doc's "**PRESENT — PASS** (as evidence-of-record)" summary is supportable as written: the
1,895 B / `f157e654…` identity triangulates across proposal U12, the snapshot manifest and the
file's own header; nothing required is missing; the only recorded defect (stale `INDEX.md:16`
PENDING row) is real and already tracked. One caveat worth stating plainly (the doc implies but
does not say): **criterion 6 itself is still not closed** — the s24/s25 approvals bind the
evidence artifact and the rerun report, not criterion acceptance; both approvals bind to the
evidence artifacts / rerun report, not to criterion closure, consistent with the series-wide
"no closure verdict" finding. Nothing was inferred as a verdict here.

## 8. Read-only compliance

Commands: `date`, `git rev-parse/status/diff/ls-files`, `stat`, `find`, `ls`, `sed`, `awk`,
`grep`, `wc`, `sha256sum`-equivalent `sha256sum`, `python3` (manifest read). Only this file
written; no Git mutation, no pytest, no benchmark, no network.
