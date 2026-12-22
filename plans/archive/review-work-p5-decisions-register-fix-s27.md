# Review — Phase 5 decisions register fix (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed: `plans/work-p5-decisions-register-fix-s27.md` (read-only fix of
`plans/work-p5-decisions-register-s27.md` per `plans/review-work-p5-decisions-register-s27.md`).
The missing vote is now included and the line-count correction is right, but the new line
citation for `v1797581928` is wrong and a count sentence is off.

## Required changes

1. **`v1797581928` is cited as `222–232`; the correct range is `223–232`.** At §0 item 1
   (line 11-12) the report says `decisions.md:222–232` and claims "the review's `:223–232`
   is off by one line"; §1 row (line 31) also says `222–232`. Live: line 222 is a blank
   separator and the heading `## v1797581928 …` is at `decisions.md:223`, with Options 224,
   "Votes:" 225, five vote lines 226-230, Decision 231, Reason 232. The original review's
   `223–232` was correct; the "off by one" claim is the error. Fix both citations and drop
   the off-by-one parenthetical.

2. **The entry-count sentence at line 33-35 is arithmetically wrong.** It says "nine Phase 5
   vote/decision entries plus the MSRV record entry", but the §1 table has nine rows total:
   seven votes (`v1797096405`, `v1797096661`, `v1797482289`, `v1797482345`, `v1797491336`,
   `v1797565949`, `v1797581928`) + the supervisor scoping row + the MSRV record = 9. Say
   "eight vote/decision entries (seven votes + the supervisor scoping) plus the MSRV record
   entry" (9 rows) to match the table.

## Verified

- The vote is present with 5 A vote lines (2441e95b, 92a9ff44, a43584f8, b6f8cc8c, cf29fd6c),
  Decision A and a Reason citing S4/S7/N2 and Ruling B.
- Line counts: `decisions.md` is 206 lines at HEAD and 232 in the working tree; the s27
  header's "221" matched neither. Corrected.
- §4 is correctly narrowed to D3/D5 with D3-ECC removed.
- Ruling A/B labels, MSRV repo state, C3 offsets and user-owned items remain consistent
  with the earlier review's verified findings.
