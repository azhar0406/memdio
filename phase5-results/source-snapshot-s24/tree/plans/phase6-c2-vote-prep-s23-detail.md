# Phase 6 C2 Vote Prep — Session 23 — Detail File

## Task Completed

Created `plans/phase6-c2-vote-prep-s23.md` with precise decision questions and options for:
- Q1 GEMINI live disposition
- Q2 memdio-issues disposition
- Q5 README perf-table sourcing

## No Edits Made

**CRITICAL:** No edits to README.md, GEMINI.md, or memdio-issues.md. No git mutations.

## Current State Summary

**Live facts verified (2026-12-16):**
- `GEMINI.md`: ABSENT, gitignored (`.gitignore` L200)
- `AGENTS.md`: ABSENT at repo root
- `memdio-issues.md`: Present, 376 B, tracked, dated log
- `README.md` perf table: L18-26 (5 rows), footnote L28
- Phase 4 evidence dirs exist: `phase4-results/mac2/results/`, `mac/results/`, `composed2/results`

**Reference counts (live tree):**
- `GEMINI` references: **158** lines across files
- `memdio-issues` references: **75** lines across files

## Vote Prep Contents

### Q1 — GEMINI live disposition
**Option A (Strict Delete):** Delete file, update 158 refs, remove from .gitignore, single agent pointer
**Option B (Lenient Banner):** Re-create with banner, 0 ref updates, .gitignore stays, two pointers

### Q2 — memdio-issues disposition
**Option A (Keep at Root):** No change, 0 ref churn, root keeps .md
**Option B (Move to docs/history/):** `git mv`, update 75 refs, cleaner root, archive move-not-delete

### Q5 — README perf-table sourcing
**Option A (Verify):** Trace each number to ≥5-repeat median+IQR, update footnote, highest confidence
**Option B (Banner):** Add UNVERIFIED marker, no number changes, low risk, scope limited to L18-26

## Cross-Ruling Notes

- All three rulings gate only C2; C1 and C3 can run in parallel
- Plans' "8 root .md" snapshot no longer matches tree
- No rulings touch `docs/releases/phase0/*` (frozen) or re-introduce D-007 1.3x claim
- `check_relative_links.py` exits 2 (FAIL=86, 85 `.cao-tasks` links) — cannot be C2 exit gate until scoped

## Files Referenced

- `plans/phase6-execution-plan.md` (L25, L39, L50, L51, L72, L85, L86, L87, L157, L158, L197, L198, L201, L213)
- `plans/phase6-docs-consolidation-plan.md` (L29, L31, L36, L101, L121, L123, L125, L149, L150, L245-247, L248-249, L250, L336, L381, L407, L408, L409, L420, L444)
- `plans/phase6-docs-merge-map.md` (L45, L46, L52-56, L198, L199, L209)
- `plans/phase6-chunk-precheck.md` (C2 row, flag 1)
- `plans/readme-link-check-20261212.md`
- `decisions.md` (D-007 L50-60)
- `.gitignore` (L200)
- `status.md` (L284)
- `README.md` (L18-26, L28)
- `memdio-issues.md` (376 B, session 4 entry)
