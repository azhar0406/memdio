# Review — P6 C4 route check (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-c4-route-check-s26.md` (6,968 B; SHA-256
`aeb3d8895b7386e9567d4919906e6207e861d57bdbedca5ae5bdfbce2f8b2d5b`) against the complete
citation set in `plans/work-p6-c4-latest-state-s26.md`, the cited files, review chronology, and live
phrase searches.

## Required changes

1. **Complete the sibling-file and line-range census; `6/6` and `11/11` are not valid completeness
   claims.** The source cites **nine** unique `plans/` files, but check §§2–3 omit these three:
   - `plans/work-p6-c4-addendum-targets-fix2-s26.md` — **4,906 B / 60 lines**, cited at
     latest-state `:22` as `:12–22,52–54`;
   - `plans/work-p6-c4-d5-block-s26.md` — **5,070 B / 68 lines**, cited at latest-state `:22` as
     `:41–47,63–67`;
   - `plans/work-p6-c4-linkgate-verify-s26.md` — **7,033 B / 122 lines**, cited at latest-state
     `:24` as `:18–27,83–113`.
   All three files exist, all six omitted ranges are in bounds, and their content supports the
   source's addendum, lifecycle-policy, and link-gate statements. Add them to §§2–3, change the
   unique-file total to **9/9**, and rebuild the range total and the conclusion at `:96–102` from
   the complete inventory rather than repeating `11/11` or “No missing citation.”

2. **Correct the mislabeled citations and section mappings.**
   - Check `:43` presents `phase-plan.md:55,63,75,86` as a citation “as written in latest-state,”
     but latest-state only names `plans/phase-plan.md` at `:22`; it supplies none of those line
     numbers. Either remove that row from the as-written inventory or label it supplemental
     corroboration from `route-verify-fix:54–55` / `d5-auth:14`.
   - Check `:40` says review `L5–13` are the three required changes. The Required changes section
     is **L5–10**, with the three numbered items at **L7–9**; **L11–13** are the separate Verified
     section.
   - Check `:78–79` assigns `route-verify-fix:L117–143` to RC2. Those lines remain part of RC1;
     **RC2 is L144–186** (RC1 is L94–142, followed by a blank line). Correct the RC mapping.
   - Check `:77–78` says latest-state matches the review “verbatim.” Latest-state accurately
     summarizes the three corrections but does not reproduce them word-for-word; use “summarizes”
     or “matches in substance.”

3. **Scope or correct the self-referential phrase-count claims at `:14–15`, `:48–55`, and
   `:98–99`.** The check report itself contains both exact phrases, so a post-write
   `grep over plans/*.md` cannot return only the two named documents. The current live results are
   two files for `route/authority` (latest-state plus this check) and three for `link-gate authority
   conflict` (the FIX, this check, and a later FIX review). If the intended evidence is a pre-write
   scan, state its timestamp and explicitly exclude the check's own output; otherwise rerun and
   report a timestamped count with any exclusions. Do not describe the one-file results as an
   unqualified live property.

## Independently verified

- Latest-state is 6,254 B / 44 lines and untracked, with the quoted title. The six files that the
  check did list have the stated sizes/line counts; `phase-plan.md` and `phase6-ops-docs.md` are
  tracked. Their displayed D5 rows and dated-addendum rules match the cited lines.
- The exact `D5 supersession` marker is absent from `phase-plan.md`; its only supersede/supersession
  wording is the distinct whole-file SUPERSEDED banner at line 1.
- `review-work-p6-c4-route-verify-s26.md` is CHANGES_REQUESTED at 13:30:11Z and has exactly three
  numbered required changes. The FIX addresses them in substance. Both cited 14-line addendum
  copies are 1,360 B with SHA-256 `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`.
- The review-absence statements are valid at the check's 14:32:58Z creation time. The D5-auth,
  D5-block, and route-FIX reviews were created later at 14:33:20Z, 14:59:34Z, and 15:02:15Z;
  the link-gate review remains absent. These later files do not retroactively invalidate the
  capture-time claims, but must not be mistaken for the current state.
- The cited records support three conditional validator options without operative route authority,
  the unresolved link-gate criterion, the recorded `OK=531 / WARN=0 / FAIL=359` exit-2 result, and
  the conservative BLOCKED/no-execution disposition.

No test bodies, validator runs, builds, benchmarks, network calls, source edits, evidence edits, or
Git mutations were performed. Only this review file was written.
