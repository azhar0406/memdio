# WORK — P5 C14 aggregate facts, live verification (s26)

**Task:** verify the C14 aggregate facts in the latest reports, read-only.

**Mode:** READ-ONLY. Only this report file was written in the workspace. All checks parsed JSON and
read text/bytes; no fixture, round doc, evidence, source or plan file was edited; no Git-mutating
command; no benchmark/subprocess test run.

**Capture:** 2026-12-17T14:10:22Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**"Latest reports" checked** (C14 reports by mtime): `work-p5-c14-round-check-s26.md` (14:02),
`review-work-p5-c14-round-consistency-fix-s25.md` (14:00),
`work-p5-c14-measures-facts-s26.md` (13:57), `work-p5-c14-round-names-s26.md` (13:48),
`work-p5-c14-median-recheck-s26.md` (13:47), `work-p5-c14-variance-s26.md` (13:43),
`work-p5-c14-aggregate-count-s26.md` (13:36), `work-p5-c14-aggregates-s26.md` (13:35).

## 1. The four aggregate JSONs — all median facts reproduce

Paths: `phase4-results/{mac2,a37}/results/{short,long}/postfix-parity-{mac,a37}.json`.
For each, `statistics.median(workloads.<sub>.speedup.per_round)` was recomputed and compared to
the stored `median_of_rounds`; `per_round` was compared element-by-element with the five referenced
round docs' `gate_snapshot.codec.speedup` and with `workloads.<sub>.codec.speedup_per_round`.

| Aggregate | `median_of_rounds` | recomputed median | `per_round ==` round docs | `per_round ==` codecPer |
|---|---:|---:|:--:|:--:|
| mac2/short | 0.9710127329896368 | 0.9710127329896368 ✓ | 5/5 ✓ | ✓ |
| mac2/long | 0.9700022028564146 | 0.9700022028564146 ✓ | 5/5 ✓ | ✓ |
| a37/short | 1.2577068955445934 | 1.2577068955445934 ✓ | 5/5 ✓ | ✓ |
| a37/long | 0.9385577780568831 | 0.9385577780568831 ✓ | 5/5 ✓ | ✓ |

All four constants match exactly (float equality, **0 mismatches**), reproducing
`work-p5-c14-aggregates-s26.md:35–65`, `work-p5-c14-median-recheck-s26.md:13–23` and
`work-p5-c14-measures-facts-s26.md:13–18`. The distinct *median-of-medians* values also reproduce:
`speedup.median` / `codec.speedup_median` = 0.9751053389721112 (mac2/short), 0.9682738323980042
(mac2/long), 1.3368439902900107 (a37/short), 0.7852852551383576 (a37/long); `codec.speedup_median_of_rounds`
equals `median_of_rounds` in all four — the conflation warning at `aggregates-s26.md:70–75` holds.

## 2. Round docs — 20/20 match every report form

- Each aggregate's `artifacts[]` has **5** entries; `workloads.<sub>.round_files` basenames equal
  the `artifacts[].file` basenames (**4/4 aggregates**, 20 entries).
- For **20/20** round JSONs the live file exists and its size and sha256 equal the values in the
  aggregate `artifacts[]`. All 20 have `rounds_total = 5` and `valid = true`.
- Each of the four `postfix-MANIFEST.txt` files lists all 5 round names with matching bytes and
  sha256 (**5/5 per directory**), and each `postfix-parity-summary.md` embedded manifest block does
  likewise (**5/5 per directory**). This reproduces `work-p5-c14-round-check-s26.md:12–19` and
  `work-p5-c14-round-names-s26.md:23–31` (20/20, zero mismatches).
- Aggregate fixture hashes match the round-check report: `8c3ddcdf…` (mac2/short), `dda42798…`
  (mac2/long), `c1ff374a…` (a37/short), `150d596e…` (a37/long).
- `claim_eligible` is **not** a field in any of the 20 in-scope round docs (0/20), reproducing the
  corrected `review-work-p5-c14-round-consistency-fix-s25.md:9` (RC1 resolution).
- `gate_snapshot.required_speedup = 1.3` in all 20 in-scope round docs; the two gate-failure
  strings cited in the review (`:20`) exist in the archived pre-rerun `mac/` docs, not in the
  in-scope set. `decision_grade` is **true for both mac2 aggregates, false for both a37** (`:20`).

## 3. Evidence record and counts

- `phase5-results/c14-phase4-schema-fixture.json`: **9,403 B**, `criterion: 14`, `overall: PASS`,
  4 fixture entries — reproduces `review-work-p5-c14-round-consistency-fix-s25.md:19`.
- C14 JSON count in `phase5-results/` root: **1 unique** (`c14-phase4-schema-fixture.json`) plus
  3 snapshot copies (final/s24/nested), all 9,403 B; **0** root files named "aggregate" or "round"
  — reproduces `work-p5-c14-aggregate-count-s26.md:12–21`.
- Older `phase4-results/mac/` tree: **2** JSON aggregates (4 `postfix-parity-*` files including
  summary companions), **10** live round docs under `results/`, **5** archived pre-rerun docs —
  reproduces the review's RC2 resolution (`:10`). Repo-wide `postfix-timing-*` count is **35**
  at this capture; the earlier "30" in the fix report (Appendix A1) and the review's "35" note
  (`:24`) are both point-in-time observations of a shared worktree, not a defect.
- `phase4-results` is git-clean (`git status --porcelain -- phase4-results` empty); the 20 in-scope
  round docs are git-tracked.

## 4. Verdict

All C14 aggregate facts reproduce live: four median constants equal the recomputed medians, 20/20
round docs match fixture/manifest/summary records by size and hash, the evidence record and all
count/presence claims hold. No mismatch or defect found. This was a read-only recomputation and
file check — no measurement benchmark, no criterion acceptance; nothing was rerun or regenerated.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-aggregate-facts-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.
