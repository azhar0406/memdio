# P6-C2-Q5-FACTS-S26 — Live README banner-state and hash facts for Phase 6 Criterion 2

**Task:** Verify, live and read-only, (1) whether the Phase 6 C2 Q5 `UNVERIFIED` banner is
present in `README.md`, and (2) the hash / size / line facts of `README.md` itself.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence
file was edited; no Git mutation; no benchmark; no network.
**Capture:** 2026-12-17 (session 26 inspection), UTC.

## 1. Live facts (re-measured at inspection)

| Fact | Live value |
|---|---|
| `README.md` exists, git-tracked | yes (`git ls-files --error-unmatch` clean) |
| `README.md` lines / bytes | 353 lines, 13,663 bytes |
| `README.md` SHA-256 (live) | `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` |
| Performance table location | L20–26 under `## Performance` (header L18) |
| Footnote `¹` location | L28 (unchanged text: "single-run measurements … Provenance (host, n, date) not found in the repo. …") |
| `## Installation` heading | L30 |
| `UNVERIFIED` occurrences in `README.md` | **0** (`grep -n "UNVERIFIED" README.md` → exit 1) |
| Four-line banner block at L27 | **absent** — L27 is the blank line between the table and the footnote |

## 2. Banner state: NOT IMPLEMENTED

- The live L18–30 excerpt is **identical to the pre-banner baseline**: the table at L20–26,
  the blank line at L27, the `¹` footnote at L28, and `## Installation` at L30. There is no
  inserted block anywhere and no `UNVERIFIED` string anywhere in the file.
- The Q5 options document (`plans/phase6-c2-q5-perf-table-options-s24.md:18–25`) **proposes**
  the four-line block as the recommended edit for option B ("leave L18–26 exactly as it stands
  … insert a four-line UNVERIFIED banner block immediately after the table (line 27)"), but a
  proposal is not an implementation: its own review of that options file
  (`plans/review-phase6-c2-q5-perf-table-options-s24.md`) returned **Verdict: CHANGES_REQUESTED**,
  and no authorized owner has made the README edit since.
- **Conclusion: the Q5 banner is NOT implemented.** The current live README is the baseline the
  options doc was written against. The first missing-banner occurrence that C2 evidence should
  record is this fact: 0 occurrences of `UNVERIFIED` at L27 (table-end) and file-wide.

## 3. Consistency with other C2 records

| Record | Claim | Consistent? |
|---|---|---|
| `plans/work-p6-c2-live-verify-s25.md` L116–131 excerpt | shows the same pre-banner L18–30 state (no banner in its own "Current State" block) | ✓ |
| `plans/review-work-p6-c2-live-verify-s25.md` RC-1 | "Live README.md:18-30 … no `UNVERIFIED` occurrence anywhere in README" → banner absent (CHANGES_REQUESTED against the Q5-PASS claim in the live-verify doc) | ✓ |
| `plans/phase6-c2-q5-perf-table-options-s24.md` | defines the exact four-line banner text and insertion point (L27) | ✓ (as proposal) |
| Q5 options review (`review-phase6-c2-q5-perf-table-options-s24.md`) | CHANGES_REQUESTED — no implementation closed | ✓ |

No live file claiming the banner is already present is consistent with the tree; every live
observation is of the pre-banner baseline.

## 4. Exact table row literals (for later diffing against a bannered README)

```
| Store memory | 67ms¹ |
| Retrieve memory | 15ms¹ |
| Word search (FTS5) | <1ms¹ |
| Semantic search | 150ms¹ |
| MCP server cold start | 127ms¹ |
```

## Verdict

**Banner state: NOT IMPLEMENTED** (0 occurrences of `UNVERIFIED` in `README.md`, baseline
pre-edit tree at L18–30). `README.md` live hash:
`0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`
(353 lines / 13,663 bytes). This is the first purpose-built Q5 banner-state record; the C2-2
verification row should cite this report as its live fact source rather than the earlier
live-verify doc whose Q5-PASS line was already invalidated by `review-work-p6-c2-live-verify-s25.md`.

---
*Read-only. No source, plan, decision or evidence file was modified. No benchmark. No Git mutation.*