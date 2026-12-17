# Review — Phase 6 C6 test-matrix fix2 (s24)

**Verdict: APPROVED.** The revision addresses both required changes from `plans/review-phase6-c6-test-matrix-fix-s24.md`; the matrix remains correctly marked as a specification / C6 BLOCKED pending implementation and verification.

## Verified

- §1.1 and §3.1 now distinguish the three frozen states. The arithmetic is consistent: pre-patch 218 targets / 86 broken; A-only 133 targets / 1 broken typo, with the exact 85 `.cao-tasks` tuple set represented by `broken(pre) − broken(aonly)`; A+B 133 targets / no broken entries, with the typo alone represented by `broken(aonly) − broken(ab)`. The work explicitly rejects treating the 86-item pre/post delta as the 85-item skip set and keeps live counts as drift.
- T4 now uses `../.cao-tasks/prev/x.md` from `plans/archive/r.md`, asserts the resolved `<root>/plans/.cao-tasks/prev/x.md` path before asserting skip behavior, and keeps fixtures under the planned root (except the intended outside-root helper case T6). The path calculation agrees with the checker’s relative resolution rule and the C3 leaf-move plan.
- The matrix remains an unapplied proposal: Patch A and T1–T9 are not claimed as implemented or passing. This appropriately preserves the blocked disposition.

Read-only review. No tests or benchmarks were run; no source files were changed.
