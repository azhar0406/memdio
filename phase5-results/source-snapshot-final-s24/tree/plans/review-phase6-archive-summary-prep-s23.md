# Review — Phase 6 archive-summary prep S23

**Verdict: CHANGES_REQUESTED**

## Verified facts

- The existing `plans/archive/CONSOLIDATION-SUMMARY.md` is a 42-line, untracked draft with 11 catalogued decision/move rows, the Flag 4 flat-path rename, and ownership notes. The prep correctly intends to **append**, preserve filenames, and have C5 maintain the audit trail.
- `plans/phase6-c3-prep-s23.md:73` labels its 203 rows as a 2026-12-16 snapshot, and `:404` explicitly says not to hard-code 203. Its §4 requires one manifest row per move and `:392` requires the same rows to be appended to the summary.
- The current revised C5 procedure instead contains **160 frozen C3 move rows** and **94 protected LIVE files** (`phase6-c5-prep-s23.md:48,226-241,271`). Its manifest can also contain C1 and authorized C2 moves (`:573-591`), and its summary validator requires one summary row per manifest line plus creation, C2-decision, and C4-edit records (`:671-675`).
- No execution has yet produced the audit trail: `plans/reference-manifest.txt` is absent, the flat summary is the only regular file currently in `plans/archive/`, and the four C1 source documents remain at their old paths with their legacy-plan destinations absent.
- The shared tree continues to drift. At this review there are 274 top-level `plans/*.md` files; the old C3 exclusion command would select 262. This reinforces that a dynamic candidate count is not an executed-move count.

## Required changes

1. **Replace the stale/unsupported move total and the “all artifacts” outcome.** `phase6-archive-summary-prep-s23.md:54` calls `~203+` a confirmed execution-plan row, but the current execution-plan row 11 says `~236` dynamic candidates, C3's 203 is historical, and revised C5 freezes 160 C3 rows. Derive the final count and identities only from the reviewed, actually executed move log; do not substitute any of these candidate counts. Change `:43` from “All `plans/` root artifacts successfully consolidated” to completion of the **approved move set only**, explicitly retaining the protected LIVE set.

2. **Append the full actual per-file audit, not just an aggregate and manifest pointer.** The proposed appendix at `:32-44` omits the per-file rows required by C3 `:392` and revised C5 V6. Include each executed source → destination row (and the required chunk/scope/date/integrity fields), while preserving the existing 11 stub rows and recording their actual disposition rather than turning contingencies into completed moves. Include C1 moves, any authorized C2 disposition, required creations, and C4 edits in the final C5 record. Use the actual execution date, not a hard-coded 2026-12-17, and record exceptions or blocked items rather than signing them off as complete.

3. **Replace count-only manifest/tree checks with exact, scoped set verification.** `:24` cannot require the C3 archive total to equal all of `wc -l plans/reference-manifest.txt`, because the revised manifest also supports C1 moves to `docs/history/legacy-plans/` and a contingent C2 move. `:64` also subtracts `reference-manifest.txt` from an archive listing even though that file is at `plans/reference-manifest.txt`, and `ls | wc -l` does not establish file identities. Compare exact source/destination tuples by chunk and destination against the frozen set and C3 execution log, rejecting omissions, extras, duplicates, collisions, and unexpected content changes; verify basename preservation and actual destination/source disposition as in revised C5 V1–V7.

4. **Cover the complete, authorized reference-rewrite inventory and stop calling proposals confirmed.** `:55-57` labels the parent-link rewrite, typo repair, and manifest generation “Confirmed,” although C3 `:332,340,400-403` leaves the content edits and ownership subject to supervisor confirmation. Make them conditional until authorized and record only verified executed edits. The checklist at `:26` also omits the ten moved-file links to LIVE sibling `phase-plan.md`/`phase-plan-r5.md`; revised C5 §7 defines 69 exact edits: 57 parent links, 10 sibling links, one inbound link, and one typo. Verify that complete authorized row set and target resolvability, not merely the two classes named by this prep.

5. **Restore the absolute link gate and retain identity comparison.** The proposed appendix's `FAIL delta = 0` at `:39` repeats the criterion rejected by the C3/C5 reviews. A stable aggregate can hide new broken links offset by repairs. Revised C5 V5 requires no new broken `(path,line,target)` identity, and §11 requires `python3 scripts/check_relative_links.py --root . --strict` to exit 0 with `FAIL=0 WARN=0`. Use both; keep final sign-off blocked until remediation makes the absolute gate pass.

6. **Resolve and record the governing summary path before C5 writes.** The prep's flat path agrees with C3 `:392` and the existing stub, but its listed C5 source currently selects `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` and says to preserve the flat draft byte-for-byte (`phase6-c5-prep-s23.md:702-717`). The execution plan is also internally split: rows/checks at `:92,140` name the phase0 path while the C5 file set at `:175` names the flat path. Add an explicit prerequisite for one authorized path/ownership resolution, then use that same path in the appendix and visibility check; do not silently write both or edit a preserved draft.

## Assessment

The prep has the right high-level purpose—append a completion record without renaming leaf files—but it is not yet an accurate or fail-closed C3/C5 checklist. No source files were modified, no moves or benchmarks were performed, and no git-mutating commands were used during this review.
