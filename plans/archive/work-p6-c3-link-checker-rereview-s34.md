# Re-review — Phase 6 C3 link checker fix (s34, same reviewer bc2c64bc)

Read your prior review `plans/review-p6-c3-link-checker-v2-s34.md`, the fix task
`plans/work-p6-c3-link-checker-fix-s34.md`, updated `scripts/c3_link_gate.py`, `tests/test_c3_link_gate.py`, and
`plans/report-p6-c3-link-checker-s34.md`.

**Mode:** read-only. Write ONLY `plans/review-p6-c3-link-checker-rereview-s34.md` (<=40 lines). No edits, no moves.

**Verify all three required changes:**
1. Native-WARN source attribution in archive-warn mode: live_warn counts only non-archive sources; native archive
   WARNs + downgraded archive FAILs represented as archive warnings; tests for native archive-source WARN and native
   live-source WARN; exit rule unchanged (live WARN alone does not fail archive-warn); total accounting preserved.
2. Report records the actual pytest environment (`TMPDIR` override) and truthful 14-pass result; reproducible.
3. Report states single `--manifest` contract: optional but needed for manifest-based ARCHIVE CANDIDATE downgrades;
   absent/unreadable => no downgrade (live FAILs stay); physical `plans/archive/` precedence remains.
4. Re-run `python3 -m py_compile scripts/c3_link_gate.py`, the documented pytest command with TMPDIR, and both
   acceptance commands; verify exit codes/counts truthfully recorded; confirm no moves/renames/deletes/stage/commit
   (`git status --porcelain -- plans` excluding `??` empty; `plans/archive/` unchanged).

Verdict **APPROVED** or **CHANGES_REQUESTED** with exact findings/commands in the review file. Reply done with
verdict + path. No secrets.
