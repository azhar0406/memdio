# Phase 6 — Archive Summary Update Prep (session 23, revised)

**Date:** 2026-12-17 · **Mode:** READ-ONLY prep (no source edits, no file moves, no commit/push).
**Owns:** this file only (`plans/phase6-archive-summary-prep-s23.md`).
**Sources:** `plans/archive/CONSOLIDATION-SUMMARY.md` (stub), `plans/phase6-c3-prep-s23.md`,
`plans/phase6-c5-prep-s23.md`, `plans/review-phase6-archive-summary-prep-s23.md`,
`plans/phase6-execution-plan.md`.

**Purpose:** the exact checklist and appendix content for updating the final
`CONSOLIDATION-SUMMARY.md` after C1–C6 execution. No moves are executed here.

---

## 0. Governing summary path — PREREQUISITE (review item 6)

**Conflict:** `plans/phase6-execution-plan.md` §2 rows 12–13 and §3 check 5 name
`plans/archive/phase0/CONSOLIDATION-SUMMARY.md`, while the C5 file set (§4) and the existing stub
name the flat `plans/archive/CONSOLIDATION-SUMMARY.md`. `plans/phase6-c5-prep-s23.md` §12 chose the
`phase0/` path as governing and preserves the flat stub byte-for-byte.

**This prep requires an explicit supervisor resolution before C5 writes anything.** Until it
exists, the checklist below uses `<GOVERNING-SUMMARY-PATH>` and both candidates are listed. C5 must
not silently write both or edit a preserved draft.

| candidate path | source backing it | treatment of the other |
|---|---|---|
| `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` | execution plan rows 12–13/check 5; C5-prep §12 | flat stub preserved byte-for-byte, carried forward |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | C5 file set (§4); existing stub; C3-prep §4 | the phase0 path must be removed from the execution plan first |

**Ownership:** C5 alone writes the governing summary. C3 never touches it; no other chunk writes
either path. The visibility check in §5 must name the same resolved path.

---

## 1. Current state of the summary stub

`plans/archive/CONSOLIDATION-SUMMARY.md` (42 lines, untracked) catalogues 11 planned migration rows
(C1/C2/C3/C4), the Flag 4 flat-path rename and the disjoint-file rule. It is a **planned** record,
not an execution log: no row is evidence that a move happened. Its rows must be preserved, and each
one's actual disposition recorded (done / not done / blocked / superseded), never silently upgraded.
