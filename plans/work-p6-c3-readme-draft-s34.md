# Phase 6 C3 — README draft report (s34)

**Task:** scaffold `plans/README.md` (lean index, no moves).
**Spec:** `plans/work-p6-c3-readme-draft-s34.md` (overwritten with this report; original spec backed up to `/home/node/tmp/opencode/work-p6-c3-readme-draft-s34-spec-backup.md`).

## What was created
- `plans/README.md` — 66 lines, new file, lean index map (Status / Classification legend / How to find things / Link gate / Ownership & next steps / Out of scope). Not a full listing of ~6000 files.
- Nothing pre-existing moved, renamed, staged, committed, or deleted.

## Link gate
- Command: `python3 scripts/check_relative_links.py --root .` (exit=2; `scripts/c3_link_gate.py` does NOT exist — strict/archive-warn modes unavailable; recorded, not invented).
- Baseline (2026-12-19, after README creation): 7602 Markdown files scanned, 986 relative links, OK=594, WARN=0, FAIL=392 — all FAILs in plans/ scratch/verification docs; zero FAILs originate from `plans/README.md` (`grep -c 'plans/README.md'` → 0).
- Manual resolve check: every relative link in the README resolves (`./c3-archive-manifest.json`, `./archive/`, `./archive/CONSOLIDATION-SUMMARY.md`, `./phase6-docs-consolidation-plan.md`, `./phase6-c3-prep-fix-s24.md`, `./phase6-execution-plan.md`, `../README.md`, `../docs/README.md`, `../status.md`, `../backlog.md`, `../decisions.md`, `../memdio-issues.md`, `../rust-ai-tooling.md`) — all OK.
- Acceptance: FAIL=0 originating from `plans/README.md` — met.

## Git state
- `git status --porcelain -- plans` → all untracked (`??`) entries; no R/D/M on existing files (verified via `git status --porcelain -- plans | grep -v '^??'` → empty).
- `git diff --stat` for plans/ → empty. (Repo-wide diff shows the user's own pre-existing rulings recorded in root `decisions.md`/`status.md` — not touched by this task.)
- `plans/archive/` unchanged — still only `CONSOLIDATION-SUMMARY.md`.

## Contents of plans/README.md (sections)
- Status: manifest `plans/c3-archive-manifest.json` is a draft PENDING USER SIGN-OFF (rev 1); no files moved; post-signature flat `git mv` to `archive/<filename>` for non-live/non-deferred rows.
- Classification legend: KEEP LIVE (cited evidence + live controls) / ARCHIVE CANDIDATE (everything else) / DEFER/USER-GATED (9 rows: e6-acceptance-checklist.md, e6-verify-completion.md, release-cut-workflow.md + 6 phase6-c7-deferred-plan-fix*.md); cited evidence never moved.
- Links: root live docs (7) + approved live Phase 6 controls (3) + manifest + archive destination + CONSOLIDATION-SUMMARY.md.
- Ownership/next steps: manifest refresh + user signature required before any `git mv`; C1/C3 reconciliation noted; C7 dependency `release-cut-workflow.md` explicitly not linked as live.

## Non-claim
This README is a draft index. It asserts nothing the signed manifest would not back. No `git mv`, rename, delete, or stage of anything in `plans/` occurred.
