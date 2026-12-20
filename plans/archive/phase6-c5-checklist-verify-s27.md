# Phase 6 C5 Checklist SHA Verify (s27) — read-only

## Target artifacts
- Approved C5 checklist **fix3**: `plans/phase6-c5-execution-checklist-fix3-s24.md`
- Live status summary: `plans/phase6-c5-checklist-status-s27.md`
- Review record: `plans/review-phase6-c5-execution-checklist-fix3-s24.md`
- Status log entry: `status.md` line ~3720 (C5 latest verdict)
- Approved C5 checklist fix3 citation: `sha f40f611ab1f3ff1203a338238ea27ac468dc8b6bf17f2583c7270c2301f943fe`, **19,673 B**, **337 lines** (per `status.md` and `work-p6-c5-checklist-fix3-check-r-s26.md`).

## Live file / review citations
| Artifact | Path | Size (B) | Lines | SHA-256 |
|---|---|---|---|---|
| Fix3 execution checklist (live) | `plans/phase6-c5-execution-checklist-fix3-s24.md` | 19,673 | 337 | `f40f611ab1f3ff1203a338238ea27ac468dc8b6bf17f2583c7270c2301f943fe` |
| Mtime (live) | same | 2026-12-17 07:59:51.763217907 +0000 | — | — |
| Review record | `plans/review-phase6-c5-execution-checklist-fix3-s24.md` | 2,882 B | 28 | (summary; verdict APPROVED) |
| Required-changes review | `plans/review-phase6-c5-execution-checklist-fix2-s24.md` | 26,028 B | 382 | (referenced as basis for fix3) |
| Status-s27 summary | `plans/phase6-c5-checklist-status-s27.md` | 4,437 B | 69 | (claims fix3 337 lines) |

## Discrepancies found
1. **`plans/phase6-c5-checklist-status-s27.md` does NOT match fix3's live stats.** It reports **4,437 B / 69 lines** while the approved fix3 file is **19,673 B / 337 lines** with SHA `f40f611a…`. Its header even reads `(`plans/phase6-c5-execution-checklist-fix3-s24.md`, 337 lines), approved by` but the body is truncated after line 69.
2. **Status-s27 is truncated/incomplete** (69 lines total, cut mid-document) and therefore cannot be relied on as a full verification source.
3. **Status.md (line ~31852)** states: *"approved: C5 checklist latest verdict is APPROVED: fix3 (19,673 B / 337 lines, sha f40f611a…) reviewed APPROVED at plans/review-phase6-c5-execution-checklist-fix3-s24.md; both fix2 CHANGES_REQUESTED items verified closed … C5 itself remains BLOCKED."* This confirms fix3's stats and approval, but notes C5 overall remains BLOCKED and that the s27 prep fix is a separate, unreviewed artifact.
4. **Review file** `review-phase6-c5-execution-checklist-fix3-s24.md` (28 lines, 2,882 B) verifies fix3 against fix2's required changes; it does not itself contain the fix3 size/lines/sha, so cross-referencing relies on `status.md` and `work-p6-c5-checklist-fix3-check-r-s26.md`.

## Conclusion
- The **live fix3 file** `plans/phase6-c5-execution-checklist-fix3-s24.md` is byte-identical to its expected stats: 19,673 B, 337 lines, sha `f40f611a…`.
- `plans/phase6-c5-checklist-status-s27.md` is **stale/incorrect** (wrong size/lines, truncated). Do **not** treat it as authoritative.
- C5 checklist fix3 is **APPROVED** per `review-phase6-c5-execution-checklist-fix3-s24.md` and `status.md`; however, C5 itself remains **BLOCKED** until further action.
- No edits were made; this report records the discrepancies only.
