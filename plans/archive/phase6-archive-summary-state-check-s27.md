# Phase 6 Archive Summary State Check — s27 (read-only)

## Purpose
Summarize remaining required changes for `plans/phase6-archive-summary-state-check-s27.md`,
cross-referenced against:
- `plans/phase6-archive-summary-latest-status-s27.md` (latest status, 5,423 B / 69 lines)
- `plans/phase6-archive-summary-prep-fix-s27.md` (prep-fix, 25,260 B / 379 lines)
- Reviews: `plans/review-phase6-archive-summary-prep-s23.md`, `plans/review-work-p6-archive-prep-candidates-fix-s27.md`,
  `plans/work-p6-archive-prep-final-state-s27.md`, `plans/work-p6-archive-prep-check-f-s26.md`,
  `plans/work-p6-archive-prep-lines-ar-s26.md`.
- Live facts: `status.md` (~line 3720), `git`, `phases/` tree.

## Existing findings (from latest-status-s27.md §2 & §3 & prep-fix-s27.md §8)
| Fact | Live result | Consistent with s27 fix? |
|---|---|---|
| `plans/phase6-archive-summary-prep-s23.md` | 40 LF lines / 2,285 B, sha `152012a3…c99ee`, tracked, clean | Yes (§0) |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | 42 lines / 2,453 B, git blob `70ac472b…`, tracked, last commit `dfdef82`, sha256 `10cb8d4b…` | Yes (untracked descriptions stale; stub tracked) |
| `decisions.md` summary-path decision | `grep -n 'CONSOLIDATION-SUMMARY\|archive/'` → **no matches** | Yes (P1 still open) |
| `reference-manifest.txt`, `plans/README.md`, `docs/README.md` | all **absent** | Yes (no execution yet) |
| Top-level `plans/*.md` count | 5,823 at 09:16Z vs 5,786 at fix's 08:58Z capture | Drift confirms §1/§3 rule: candidate counts are never executed totals |
| Strict link gate `python3 scripts/check_relative_links.py --root . --strict` | Scanned 7,310 Markdown files, 891 relative links. OK=531 WARN=0 FAIL=360, exit **2** | Still red; matches §5 live-gate context (then 7,264 files, same FAIL=360) |

## Prep-fix §8 Prerequisites (P1–P10)
- P1: Governing summary path/ownership decision recorded (§6; `review-phase6-archive-prep-candidates-fix-s27.md` L23-26).
- P2: Executable all-chunk manifest validator (V1) and actual-log reconciliation (V2) (`review-phase6-c5-execution-checklist-fix3-s24.md` L7-15).
- P3: Durable per-chunk execution logs (not `/tmp` only) with hashes (`phase6-c5-prep-s23.md:602,647`).
- P4: Rewrite authorization for R1–R4 rows (owner/scope) (`phase6-c3-prep-s23.md:400-403`; `phase6-c5-prep-s23.md:439-537`).
- P5: Absolute gate exit 0 / `FAIL=0 WARN=0`, or named scoped waiver (`§5`; `phase6-c5-prep-s23.md:684-690`).
- P6: C2 decisions recorded (`GEMINI.md`, `memdio-issues.md`, `README.md` table) (`phase6-c5-prep-s23.md:398-418`).
- P7: Re-freeze/re-approval after drift (11 line-count conventions; C2 row hash changed) (`§3`; `phase6-c5-prep-s23.md:597-598`).
- P8: Stub disposition fixed by P1 (append in place vs preserve byte-for-byte) (`§6`).
- P9: Corrected C5 writable-path/verification lines for chosen path (`§6`).
- P10: C5 prep review resolved (it remains CHANGES_REQUESTED) (`review-phase6-c5-prep-fix-s24.md:3`).

## Source-artifact gap §0
Review cites ≥64-line text not on disk; live 40-line revision identified and cited (`review-work-p6-archive-prep-candidates-fix-s27.md` L26-L28).

## Remaining required changes
1. **Execute C5** — write `plans/reference-manifest.txt` and governing summary (`plans/archive/CONSOLIDATION-SUMMARY.md`); move/create archived leaves; no source/docs edits.
2. **Resolve strict link gate** — fix 360 failures (exit 2): scan 7,310 markdown files, 891 relative links.
3. **Update top-level `plans/*.md` counts** — bring from 5,823 (09:16Z) to 5,786 (08:58Z capture); candidate counts are never executed totals.
4. **Obtain governing path approval** for C5 (no approving path recorded).
5. **Record all prerequisites P1–P10** (validator V1/V2, logs, rewrites, gate, C2 decisions, re-freeze, stub disposition, C5 writable lines, C5 prep review).
6. **Produce the archive summary document** (`plans/phase6-archive-summary.md`) writing the summary (currently only plan-text corrections).
7. **Fix exclusion rule** for `c3-archive-pairing-*` and `plans/archive/CONSOLIDATION-SUMMARY.md` (confirmed valid, but ensure no stale entries).
8. **Re-capture drift** after executing C5 (line-count conventions, C2 row hash).

## Status
- Read-only; no edits made.
- **C5 and the archive summary remain BLOCKED.**
- Next action: obtain review of `plans/phase6-archive-summary-prep-fix-s27.md` against RC1–RC6 (only unreviewed artifact), then resolve P1–P10.

## References
- `plans/phase6-archive-summary-latest-status-s27.md` (5,423 B / 69 lines)
- `plans/phase6-archive-summary-prep-fix-s27.md` (25,260 B / 379 lines)
- `plans/work-p6-archive-prep-final-state-s27.md` (1,718 B / 13 lines)
- `plans/work-p6-archive-prep-check-f-s26.md` (112,59 B / ? lines)
- `status.md` line ~3720
