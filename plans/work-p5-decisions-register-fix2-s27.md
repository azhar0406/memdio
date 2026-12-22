# Phase 5 decisions register fix2 (s27)

**Verdict: FIXED** — all `CHANGES_REQUESTED` items from
`plans/review-work-p5-decisions-register-fix-s27.md` resolved. Read-only audit fix;
only this report was written. No decision/ledger/PARITY/source edit, no git mutation.

**Fix applied to:** `plans/work-p5-decisions-register-fix-s27.md`
(against `plans/review-work-p5-decisions-register-s27.md`).
**Capture:** 2026-12-18, repo `/home/node/work/memdio`, HEAD `e1b9066`.

## Changes made

1. **`v1797581928` line range `222–232` → `223–232`.** Live check: `decisions.md:222` is
   a blank separator and the heading `## v1797581928 …` is at `decisions.md:223`, with
   Options 224, "Votes:" label 225, five vote lines 226–230, Decision 231, Reason 232
   (file is 232 lines). Both citations now `223–232` — the report line 11 (`§0` item 1)
   and the `§1` table row 30. The off-by-one parenthetical ("the review's `:223–232` is
   off by one line") was dropped, since the review's `223–232` was correct.

2. **Entry-count sentence corrected.** Old: "nine Phase 5 vote/decision entries plus the
   MSRV record entry" (arithmetically inconsistent with the 9-row table). New (line 32–33):
   "**eight vote/decision entries (seven votes + the supervisor scoping) plus the MSRV
   record entry** (9 rows)".

## Verification against live `decisions.md`

- Row count in `§1` = **9 data rows**, matching "(9 rows)":
  - Votes (7): `v1797096405` `:127`, `v1797096661` `:144`, `v1797482289` `:164`,
    `v1797482345` `:175`, `v1797491336` `:190`, `v1797565949` `:208`, `v1797581928` `:223`.
  - Supervisor scoping (1): `Supervisor decision 2026-12-13` `:161`.
  - MSRV record (1): `Phase 5 C12 MSRV exception` `:205`.
  - `eight vote/decision entries (7 votes + 1 scoping) + 1 MSRV record` = **9 rows**. ✓
- `v1797581928` entry spans `decisions.md:223–232` (heading → Reason). ✓
- No lingering `222–232`, "nine Phase 5 …", or off-by-one note remain in the file.
