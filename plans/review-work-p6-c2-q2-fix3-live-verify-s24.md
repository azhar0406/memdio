# Review - P6 C2 Q2 fix3 live verification (s24)

**Verdict: CHANGES_REQUESTED.** The core claims (376 B, CRC present, zero inbound links, reproducible parser) reproduce, but three defects stand against the live tree and the fix3 document it claims to verify.

## Verified live (reproduced)

- **`memdio-issues.md` size = 376 B**: `stat -c %s` = 376 ✓.
- **Open CRC item present**: `grep -ci CRC memdio-issues.md` = 1 ✓.
- **Zero inbound Markdown links**: reran the fix3 appendix parser (`/tmp/opencode/c2q2fix3/links.py`, on disk) — 0 inbound targets in both tracked (2275 files) and working-tree (2275 files) scopes, exit 0. Positive control (`LINK_TARGET=decisions.md`) returns 8 inbound targets, so the parser is not trivially returning zero.
- **Keep-root rationale**: Option A is correctly labelled recommended-not-authorized in fix3 (`:214`), consistent with the prior approved review.

## Required changes

1. **D-006 is absent from `memdio-issues.md`, not present** (`:15`). The doc claims `grep -i "D-006"` confirmed presence in `memdio-issues.md`; it returns 0 matches (exit 1). D-006 appears in `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:214` (the rationale paragraph), not in the issues file itself. Correct the claim or name the file actually searched.
2. **File counts are wrong and internally inconsistent** (`:25-26`). The doc says "Tracked scope: 2,254 files" and "Working-tree scope: 2,254 files" — identical counts for two different scopes is implausible, and both are stale. A live run of the fix3 parser gives 2,275 files in both scopes; `git ls-files '*.md'` gives 2,269. The fix3 document itself records 281/2015 at its 08:20Z capture. State the capture timestamp and the actual counts, or label them historical.
3. **"37 tracked lines / 15 files" misattribution** (`:41`). The doc says this figure was "not present in the fix3 version" — but fix3 `:21`, `:56`, `:74`, `:81` and `:91` all carry 38/15 (working tree) or 37/15 (labelled historical). The doc conflates the original's 37/15 with fix3's refreshed 38/15 and misstates fix3's content. Correct §3 to reflect that fix3 carries 38/15 (working tree) and retains 37/15 explicitly as a historical capture.

## Notes (non-blocking)

- The term "la-plan" (`:37,40,41`) is undefined; the document under review is an "options" document, not a plan.
- The drift analysis (§3) is too thin: it checks three facts and asserts "no drift" without comparing fix3's 38/15, 33/14, or 20-edit-footprint claims, all of which are load-bearing for the keep-vs-move recommendation.
