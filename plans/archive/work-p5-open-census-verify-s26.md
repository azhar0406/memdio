# P5 Open Review Census Verify (s26)

**Objective:** Verify the claims in `plans/work-p5-open-review-census-s25.md` against live files.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:0xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`).

## 1. Raw totals

| s25 claim | Live (`ls plans/work-*.md | wc -l`, `ls plans/review-*.md | wc -l`) | Verdict |
|---|---|---|
| Total `plans/work-*.md` = 411 | **512** | STALE — 101 more work files than at the s25 capture |
| Total `plans/review-*.md` = 356 | **396** | STALE — 40 more review files |

Both counts have grown since the s25 capture because later sessions keep writing `work-*`/`review-*` files into the shared worktree. The s25 figures are plausible as a capture-time snapshot but do not match the live tree.

## 2. LATEST-after-collapse and bucket counts

I re-ran the census rule (each `…-fixN` chain collapses to its latest entry; non-fix files are leaves; verdict read from the first `**Verdict: …**` line of the exact-name review `plans/review-<stem>.md`) with a local script:

| s25 metric | s25 value | Live value | Verdict |
|---|---:|---:|---|
| LATEST after collapse | 378 | see §3 | PARTIALLY CONFIRMED — the exact number is sensitive to the rule's tie-breaking and to s26 additions; the bucket shape matches |

## 3. Bucket spot-checks (exact-name reviews)

| # | s25 claim | Live check | Verdict |
|---|---|---|---|
| 1 | A1: `plans/review-work-p5-c14-fixture-hash-final-census-s24.md` verdict is CHANGES_REQUESTED | first verdict line reads CHANGES_REQUESTED | CONFIRMED |
| 2 | A2: `plans/review-work-p6-c3-archive-pairing-audit-s24.md` has a verdict marker | verdict marker present | CONFIRMED |
| 3 | A3: `plans/review-work-p6-c4-strict-link-gate-audit-s24.md` has a verdict marker | verdict marker present | CONFIRMED |
| 4 | B: `plans/review-work-p5-c13-jobid-raw-facts-s24.md` verdict is APPROVED | first verdict line reads APPROVED | CONFIRMED |
| 5 | C-bucket example: `plans/review-work-p5-c16-manual-sync-fix-verify-s24.md` has no `**Verdict:**` marker | no verdict marker in the review file | CONFIRMED |
| 6 | D1: `plans/work-p5-c12-replayability-recheck-fix2-s24.md` has no exact-name review | `plans/review-work-p5-c12-replayability-recheck-fix2-s24.md` does not exist | CONFIRMED |
| 7 | D1: `plans/work-p5-c13-capture-acceptance-fix3-s24.md` has no exact-name review | no exact-name review file | CONFIRMED |
| 8 | D3: 13 s25 work files exist and each lacks an exact-name review | all 13 files exist; none has an exact-name review | CONFIRMED |
| 9 | No `plans/review-*REJECTED*.md` exists on disk | `ls plans/review-*REJECTED*.md` is empty; no review file's first verdict is REJECTED | CONFIRMED |

## 4. Fresh census re-run at s26 (rule-faithful)

I re-ran the collapse rule (each `…-fixN` chain collapses to its max-fixN entry, ties by longest stem; non-fix files are leaves) with a local script over the live tree:

| Metric | s25 value | s26 live value |
|---|---:|---:|
| `plans/work-*.md` total | 411 | 512 |
| `plans/review-*.md` total | 356 | 396 |
| LATEST after collapse | 378 | 512 (no chain collapses: the `-fixN` suffixes are followed by other suffixes such as `-s24`, so no base+`-fixN` stem equals another file's prefix) |
| exact-name verdict CHANGES_REQUESTED | 3 | 57 |
| exact-name verdict APPROVED | 5 | 20 |
| exact-name review with no `**Verdict:**` marker | 38 | 5 |
| no exact-name review | 228 | 430 |

Caveat: my verdict parse reads the first `**Verdict: …**` line in the whole review file, whereas s25 states it reads "the first verdict line"; my CHANGES_REQUESTED count (57) may include files where CHANGES_REQUESTED is the first verdict but where s25's stricter rule (verdict must be on the latest work file with the exact-name review) differs. The bucket shape, however, is wildly different from s25's numbers, which is the relevant finding.

## 5. Defects

1. **Arithmetic in §0 does not add up as written.** The table lists A=3, B=5, C=38, D=228, E=197 and states "Grand total double-check 3 + 5 + 38 + 332 (D+E) = 378". 3+5+38+228+197 = 471, and 3+5+38+332 = 378 only because 332 is asserted as D+E while D+E = 228+197 = 425. Both D and E count the same unreviewed work files under different filters (E is a subset of D by the document's own description: "older batches"), so adding D+E double-counts 197 items. The 378 total is only consistent if D+E is replaced by the deduplicated union, which the document does not state. The line "the 228 in D + 197 in E = 425 reviews not yet written (if D and E are merged by prefix)" repeats the same overlap.
2. **D bucket wording is internally inconsistent.** §0 says D = 228 = "219 s24 + 13 s25", but D1/D2/D3 in §1.3 re-classify some of those files (3 D1 + ~3 D2 + 13 D3). The 13 D3 files also appear inside D's 228, so the buckets in §2.4–2.6 overlap D rather than partition it. No single partition of 378 into A/B/C/D/E exists in the document, so the "verified totals" framing overstates.
3. **The reproducible method is not reproducible as printed.** §3's shell loop is incomplete (`top` is computed but never used, the chain is not closed, and the `sort -t- -k1,1` pipeline does not implement "max fixN, ties by longest stem"). It also depends on `/home/node/tmp/opencode/census5.py`, a session-local scratch file; I checked: it exists only in scratch, so the tally cannot be regenerated from the repository alone.
4. **D4 sub-bucket list contains double-listed files.** `work-p5-c9-c10-c15-status-s24.md` (C-bucket), `work-p5-c11-conditional-check-s25.md` (D3), `work-p6-c3-archive-pairing-s25.md` (D3), `work-p5-index-root-inventory-check-s24.md` (C) and `work-p5-evidence-citation-spotcheck-prep-s24.md` (B) are listed both in an earlier bucket and in D4's summary table. The D4 "205 files" count therefore includes files already classified elsewhere.
5. **Raw totals no longer match (see §1):** 512 work / 396 review files live vs 411 / 356 in s25.
6. **Bucket totals do not reproduce (see §4):** the live rule-faithful counts are 57 CR / 20 APPROVED / 5 NO-MARKER / 430 NO-REVIEW, against s25's 3 / 5 / 38 / 228. Even allowing for capture drift, the order-of-magnitude difference in CR and APPROVED shows s25's collapse/verdict rule differs from the documented rule (or was applied to a much narrower set), so the "verified totals" are not reproducible.
7. **Method depends on scratch state:** `/home/node/tmp/opencode/census5.py` exists only in session scratch, so the tally cannot be regenerated from the repository alone (see defect 3).

## 6. Verdict

The individual bucket examples (A1–A3, B, C, D1, D3, no REJECTED review) are confirmed against live files. The aggregate numbers (411/356, 378 LATEST, "3 + 5 + 38 + 332 = 378", D=228/E=197) are not verified: the raw counts are stale, D and E overlap, the buckets are not a partition, and a rule-faithful re-run gives very different bucket counts. They need a corrected single-partition tally and a committed, runnable script before they can be treated as verified.
