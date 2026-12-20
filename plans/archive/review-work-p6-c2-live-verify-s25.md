# Review — P6 C2 Q1/Q2/Q5 live verification (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed at branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
Reviewed-plan SHA-256: `4522db551e7ad43bcac97d4619c1096b65a04b66e98d2c6f59fc9dbf8f258f6c`.
No source, plan, evidence, or Git file was modified; no benchmark or Git mutation was run. This review
file is the only file written.

## Required changes

### RC-1 — Reverse the Q5 “implemented / PASS” finding: the banner is absent

Affected lines: 6, 100–114, 133–139, 147–148, 176, 180, and 182.

Live `README.md:18-30` contains the performance table at L20–26, the original footnote at L28, and
`## Installation` at L30. There is no four-line block at L27–30 and no `UNVERIFIED` occurrence anywhere
in README. The review plan's own “README.md Lines 18–30 (Current State)” excerpt also shows no banner,
directly contradicting its separate banner table and verdict.

The cited Q5 options document does not establish implementation. It labels insertion a **recommended
immediate action** and says “Edit `README.md` … insert four-line block”
(`plans/phase6-c2-q5-perf-table-options-s24.md:15-27,85-92,104-106`). That is a proposed edit, not a
completed disposition.

**Required correction:** mark Q5 **NOT IMPLEMENTED / PENDING**, remove all “banner present,” “exact
banner text matches,” “correctly implemented,” and Q5 PASS claims, and record that Option B still
requires an authorized README edit. The table values and footnote themselves do match the live README;
retain those narrow verified facts and the documented risk list.

### RC-2 — Do not present the Q2 historical reference estimate as a live confirmation

Affected lines: 64–66, 75, 92, 176, 179, and 182.

“Confirmed in plan” only restates the estimate; it is not a live count. The underlying audit,
`plans/phase6-c2-mem-dio-issues-ref-audit-s23.md:8-12,44-49`, reports **15 unique files / 35 line
matches** and separately calls 75 an approximate project-wide impact estimate. The Q2 options file also
merely repeats “15 files, with 75 total references.”

A pre-review literal `memdio-issues.md` search over the current non-Git tree, excluding preserved source
snapshots and the reviewed plan itself, already found **98 files / 375 occurrences**. A different count
can be used only if its tokens, roots, exclusions, and treatment of untracked files are explicitly
defined; the old 15/75 figures cannot be marked as current live verification without that recount.

**Required correction:** label 15/75 as historical estimates or provide a fresh reproducible count and
scope, and remove the unconditional live-PASS mark for the reference row. The root file itself is
tracked, 4 lines / 376 bytes, and its quoted CRC entry is exact, including “not reproduced by the
supervisor,” future integrity-check action, and “No secrets involved.” Those facts support keeping the
root file but do not validate the stale reference count.

Also distinguish the source plan from the new live observation: the Q2 options file says CRC handling
was not present in the reference audit and remained “pending further review”; the CRC documentation is
independently present in `memdio-issues.md` itself.

### RC-3 — Update the stale link-checker result and narrow the Q1 link statement

Affected lines: 154–157.

`FAIL=86` is not the current strict-link result. The live s25 report,
`plans/work-p6-link-check-live-s25.md`, records **OK=531, WARN=0, FAIL=359**, exit 2, with the same
counts on its confirmation run. In that report, 86 is the historical s23 baseline and the count copied
in each preserved snapshot class, not the current total. Replace the current-status claim with the
current result or explicitly time-bind it to the old baseline.

The narrow Q1 claim of **zero Markdown links targeting GEMINI.md** was independently confirmed. However,
“only tracked mentions exist” is not a valid live-tree statement in a worktree containing untracked
plans and reviews that mention GEMINI.md. Limit the conclusion to link-target impact rather than
asserting that all mentions are tracked.

### RC-4 — Correct the executive and final verdicts

Affected lines: 6, 12, and 174–182.

“✅ All disposition notes are accurate,” “No discrepancies found,” and “100% accurate” are falsified by
the absent Q5 banner, stale link total, and unverified Q2 count. Replace them with a mixed verdict:
Q1's no-op state is verified; Q2's root/CRC facts are verified but its reference-count claim needs
re-scoping; Q5 Option B is not implemented. Do not claim completion of all three dispositions.

## Q1 facts independently confirmed

GEMINI.md and AGENTS.md are absent, untracked, ignored at `.gitignore:200` and `:199` respectively, and
have no Git history. The displayed path-scoped `git status GEMINI.md` output reproduces, including the
path-scoped “working tree clean” message despite unrelated repository changes. No Markdown link target
to GEMINI.md was found. These facts support the narrow Q1 no-op/zero-pointer conclusion; they do not
rescue the report-wide verdict.
