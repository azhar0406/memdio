# Review — P6 C2 disposition final decision table (B1–B6 / O1–O4), s24

**Verdict: CHANGES_REQUESTED.** The table is a faithful, well-cited distillation of fix3 and
its review — every fix3 reference, every B/O row, the RC2a–d carry-through, the gate line, the
typo split, and the bottom line all verify — but §5's two mention-count rows are carried from
fix3's 07:56Z scope while being presented as re-verified at 08:26Z, and one drift is not noted.

## What verifies (the bulk of the table)

- **Fix3 refs:** §2 = L203–252, §3 = L254–290, §4 = L291–421, §6.1 = L492–505, §6.2 =
  L507–515, §6 = L507–512 — all resolve to the cited headings ✓. No fix4 exists ✓ (fix3 is the
  current governing analysis, 32,593 B, 07:57Z).
- **§1 rulings:** Q1 "A — retire + banner" = fix3 §2.4; Q2 "A — keep at root" = fix3 §3.3;
  Q5 "B now; A only as a separate benchmark task" = fix3 §4.5 — all match ✓. In-C2 bytes (3 banner
  line + B1=0; Q2 all 0; Q5 0) match fix3 §6.1 ✓.
- **§2 B1–B6 / §3 O1–O4:** verbatim-consistent with fix3 §6.1/§6.2 (owners, statuses, the
  "not optional for criterion" nuance on O1) ✓. B5's gate line reproduces: `.cao-tasks` = 355 of
  359, plus the 4 typo findings = 359 ✓ (live re-run; the 101 live + 258 archive split holds).
- **§4 RC1/RC2a–d:** faithful to `review-phase6-c2-disposition-analysis-fix3-s24.md` —
  RC1's exact-literal qualification ("absent as exact literals, not necessarily absent as
  evidence"), RC2a's "remove" wording, RC2b's zero-pointer-criterion nuance, RC2c's gate-blocked
  rule, RC2d's typo independence (3 of 4 typo findings are archived copies — verified: 3
  snapshot-tree + 1 live) ✓.
- **§5 other rows:** GEMINI.md/AGENTS.md absent ✓; `.gitignore` L199/L200 ✓; `memdio-issues.md`
  376 B tracked ✓; README perf table unchanged with footnote L28 ✓; strict checker
  rc=2 / OK=531 / FAIL=359 reproduces live ✓; typo split 1 live + 3 archived ✓.
- **§6 bottom line:** consistent with fix3's conclusion (record B1, supersede B2/B3, authorize
  AGENTS.md or amend the criterion, verify or banner the README numbers, close C4, run the
  checker) ✓.

## The one defect — §5's carried mention-count rows

1. **"GEMINI tracked mentions 64 lines / 15 files — none"** and **"memdio-issues 39 lines /
   15 files (+2)"** are *carried* from fix3's 07:56Z capture, where the 15-file scope was fix3
   §2.1's explicit live set (`.gitignore`, `plans/phase-plan-r3.md`, … `status.md`). The table
   never states this scope, yet labels §5 "re-verified 2026-12-17T08:25:34Z–08:26Z".
2. Under no current measurement do these reproduce: live `git grep -n GEMINI` = 1537 lines /
   213 files (all); restricted to fix3's 15-file set = **65 lines** (+1 vs the table's "none");
   memdio-issues = 81 files / 965 lines (all), 35 lines in that 15-file set — "39 / 15" matches
   nothing now. The +2 drift note covers memdio-issues, but the **+1 GEMINI drift is not noted**
   ("none" is claimed).
3. The same pattern appeared in earlier reviews: a carried number with an unstated scope,
   presented as fresh. Here it is confined to §5 and does not disturb the ruling content.

## Required change

1. In §5, either (a) state the scope for the two mention-count rows (e.g. "fix3 §2.1's 15-file
   live set, carried from the 07:56Z capture") or (b) re-measure both counts at the current
   instant with the scope explicit, and note the GEMINI +1 drift instead of "none".

## Optional (non-blocking)

1. §5's header could carry a one-line scope definition for every row (tracked-file scope vs
   checker scope vs file-stat scope) so future drift rows are self-explanatory.
2. The "Drift?" column mixes "none" and "+N lines" semantics; a footnote distinguishing
   drift-in-value from drift-in-scope would help.

*Read-only review: one live re-run of the strict checker, greps, stats, and the two source
analyses; no source/plan/README edits, no benchmarks, no git mutations.*
