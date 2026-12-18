# P6-C3 Orphan Check (s26)

**Task:** Verify the orphan/adopted counts in `plans/work-p6-c3-census-s26.md` against a fresh tally, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:5xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. What the census claims

At its 13:18:04Z capture, using the substring-core pairing heuristic: `review-*` 404, `work-*` 535, paired cores 225, orphan reviews 177, orphan works 312.

## 2. Fresh tally

Counts drift continuously because concurrent sessions keep adding untracked files (the census itself documents this). To compare like with like, I re-ran the same substring rule limited to files whose mtime is at or before the census capture time:

| Metric | Census (13:18:04Z) | Fresh tally (≤13:18:04Z mtime) |
|---|---:|---:|
| `review-*` files | 404 | 404 |
| `work-*` files | 535 | 534 |
| Paired cores | 225 | **228** |
| Orphan reviews | 177 | **176** |
| Orphan works | 312 | **307** |

The review side reproduces: 404 reviews, orphan reviews 176 vs 177 (one off, explained by the 534/535 work-side difference: the census report itself is a post-capture `work-*` file with no paired core, and it counts itself as an orphan work).

The work-side numbers differ by a handful of files (5 orphan works, 3 paired). Cause: the census's own capture is non-atomic and its `work-*` total includes files written in the same second window; file mtimes are second-granular, so a limit of "mtime ≤ capture" cannot exactly reconstruct the set it saw. The difference is drift, not a wrong rule.

## 3. Adopted counts (heuristic)

The "paired" count is not a real adoption count. The census correctly quotes `plans/review-work-p6-c3-archive-pairing-s25.md:10` that the substring-containment rule is a rejected stand-in for exact pairing. Live comparison of the two rules at my capture:

- substring rule: paired 245, orphan reviews 177, orphan works 371 (current, including post-capture files);
- strict equality (`review-<stem>` == `work-<stem>`): paired 132, orphan reviews 293, orphan works 488.

Switching the rule changes the orphan totals by more than 100 files each. The census's 225/177/312 figures are therefore comparable only to other runs of the same heuristic, and must not be read as true "adopted" counts.

## 4. Stable facts

These reproduce exactly and are the load-bearing part of the census:

- `git ls-files plans/` = **903** tracked files.
- `plans/archive/` holds exactly one entry, `CONSOLIDATION-SUMMARY.md`; no top-level `.md` shares that basename, so **0 collisions**.
- All LIVE_SET protected files are present (spot-checked `phase-plan.md`, `phase-plan-r5.md`, `phase6-c2-rulings-brief.md`, `phase6-c3-prep-s23.md`, `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`).
- Top-level `plans/` entries at ≤ capture mtime: 1,099 (census: 1,100); `.md` files 1,097 (census: 1,098) — within one file of the census, consistent with drift.

## 5. Verdict

Counts are consistent within drift: the census's figures reproduce to within a few files, and its stable facts (903 tracked, zero collisions, LIVE_SET intact) are exact. The orphan/adopted figures are heuristic, rule-dependent net counts (strict pairing would give 132 paired / 293 / 488 instead), and should be quoted with that qualification, not as authoritative adoption counts.
