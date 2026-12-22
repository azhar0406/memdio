# Review — Phase 6 C4 Execution Checklist (s24)

**Verdict: CHANGES_REQUESTED.** The checklist's core edit (Step 1) is verbatim-faithful and the gate
matches the addendum's supervisor execution order, but three required fixes remain: a stale link-gate
baseline, a weakened P7 predicate, and a missing pre-execution re-grep step.

## Verified strengths

- **Addendum text is verbatim.** The Step 1 block is byte-identical to prep §1.3 and to
  `work-phase6-c4-addendum-draft-s23.md:§2` (diffed clean).
- **Insertion point matches prep §1.3 and the live tree:** after the Phase 0 table's last row
  (pre-insertion L57, the `| Auth packet | … |` row) and before `## Blocked on explicit user
  authorization` (L59). Live anchors confirmed: `READY, NOT DELETED` at L55 only; `grep -nw D5` →
  {55, 63, 75, 86}; the three root duplicates and `.cao-tasks/20261205-phase0-resume` absent;
  `status.md:159` present; ops-docs L101/L126 (no-rewrite / Phase 0 table superseded) as cited.
- **Gate aligns with addendum §7 items 1–5** (mechanism, boundary, independent owner, exec-plan
  amendment, row-10 BUMP confirmation). Item 4's three sub-items are correctly merged.
- **Steps 2 and 3 match their sources:** row-10 no-op/BUMP per addendum §5 (L75 ×2 + L98 ×1,
  "11 live" already flagged stale, 8-file count already correct); recheck §4 amendment deferred to
  the independent owner per prep §2/§4 (C4 records, not edits).
- **Status is honest:** "DRAFT (Awaiting Supervisor Execution Order)" — decisions.md carries no C4
  addendum entry yet, so the gate is genuinely open.

## Required changes

1. **§3 link-gate baseline is stale.** "current baseline is FAIL=86" was the prep-era capture
   (~04:00Z); the live checker now reports `Scanned 2005 files, 872 links, OK=528 WARN=0 FAIL=344`
   (exit 2). A delivery gate that says "result recorded" must carry the current number or cite the
   capture time — otherwise the C4 record will quote a figure that is three hours and two orders of
   magnitude stale at execution time.
2. **P7 is weaker than prep P7.** Checklist: "No unqualified 'copies remain' assertions **in the
   addendum**". Prep P7: `"copies remain" not in plan` — the whole of `plans/phase-plan.md`. The
   point of the predicate is to catch a stale "copies remain" *anywhere* in the phase plan (the
   recheck's corrected sentence has exactly that clause); scoping it to the addendum misses it.
   Restore the whole-file scope (or state both scopes).
3. **Pre-execution re-grep is missing.** Prep §8 runs five commands immediately before C4 edits
   (`READY, NOT DELETED` → L55; `grep -nw D5` → {55,63,75,86}; recheck title match; four-path
   `os.path.lexists`; `git status --short`). The checklist's ordered sequence starts at the edit
   with no re-verification step, so concurrent drift (the exact failure mode prep §8 guards) would
   go unnoticed. Add it as a Step 0 or a preamble to §2.

## Minor notes (non-blocking)

4. Checklist omits prep §6.2's C4-scoped dispositions (item 5 — D4 commit-status verify in
   `phase-plan.md`; item 12 — E5 runbook path if kept live). Completeness gap, not a gate defect.
5. Checklist P4 is a 3-token subset ("D5 supersession", "verified absent", "D-006") of prep P4's
   ~10 tokens plus the date check. Weaker but not wrong; consider citing prep P4 verbatim.
6. P3 merges prep P3 (READY-count) and P5 (four frozen D5 lines) into one predicate — acceptable,
   but the merged wording ("preserved exactly once") is looser than prep's per-fragment checks.
7. Basis line cites `work-phase6-c4-prep-fix-s23.md` "(approved prep)" — that is the fix *record*;
   the prep itself is `phase6-c4-prep-s23.md` (the review APPROVED both). Cite the prep.
8. Gate item 5 relocates addendum §7 item 5's "link gate remains red" clause into §3 without
   noting the split; fine, but a one-line note would keep the mapping auditable.

*Read-only review; no source edits; live anchors and the checker re-run once each.*
