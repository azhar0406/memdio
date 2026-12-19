# Phase 6 C1 — Docs Archivist: completion record

## Task
Finish the C1 archive move in `docs/`: move the remaining 2 tracked planning
files into `docs/history/legacy-plans/` (2 were already moved previously),
create `docs/README.md` describing `history/` vs `releases/` vs
`legacy-plans/` and linking the 4 archived files, and run
`scripts/check_relative_links.py` before/after.

## Moves performed (tracked, filenames preserved)
`git mv` (4 total; 2 from prior phase, 2 this phase):
- docs/history/IMPLEMENTATION_PLAN.md        -> docs/history/legacy-plans/IMPLEMENTATION_PLAN.md   (prior)
- docs/history/MVP_PLAN.md                   -> docs/history/legacy-plans/MVP_PLAN.md               (prior)
- docs/history/memdio-complete-plan.md       -> docs/history/legacy-plans/memdio-complete-plan.md   (this phase)
- docs/history/progress-checklist.md         -> docs/history/legacy-plans/progress-checklist.md     (this phase)

Note: the task text named `mepio-complete-plan.md`; the actual tracked file is
`memdio-complete-plan.md` (typo in the task). Used the real name.

Result: `docs/history/` now contains only `legacy-plans/` (4 files).

## New file
- docs/README.md — explains docs/ layout (history/ = planning; history/legacy-plans/ = archived
  superseded plans; releases/ = benchmark/provenance evidence per phase) and links the 4 archived
  files via `history/legacy-plans/<file>.md`.

## Link-check delta (scripts/check_relative_links.py --root .)
Before (partial state, 2 of 4 moved):
  Scanned 7434 Markdown files, 891 relative link(s). OK=531 WARN=0 FAIL=360
  docs/ findings: 0 broken, 0 warnings.
After (all 4 moved + README):
  Scanned 7435 Markdown files, 895 relative link(s). OK=535 WARN=0 FAIL=360
  docs/ findings: 0 broken, 0 warnings.
C1 delta: +1 file scanned (the README), +4 relative links (README's links to the 4 archived plans,
all resolving OK), 0 new broken, 0 warnings. Overall FAIL stayed at 360 — those are pre-existing
breakages in plans/ and phase5-results/ (e.g. `plans/e6-verify-completion.md` -> missing
`.cao-tasks` targets), none under docs/ and none caused by this task.

Why docs/ stays clean: the moved files contain only in-file `#anchor` self-links (no cross-file
relative links), so moving them to legacy-plans/ keeps their internal links valid, and README
links to the now-existing targets resolve OK.

## git status --short docs
  R  docs/history/IMPLEMENTATION_PLAN.md -> docs/history/legacy-plans/IMPLEMENTATION_PLAN.md
  R  docs/history/MVP_PLAN.md           -> docs/history/legacy-plans/MVP_PLAN.md
  R  docs/history/memdio-complete-plan.md -> docs/history/legacy-plans/memdio-complete-plan.md
  R  docs/history/progress-checklist.md -> docs/history/legacy-plans/progress-checklist.md
  ?? docs/README.md
(status.md shows a pre-existing ` M` from 17:31, untouched here.)

## Constraint
Did not edit any file other than the new docs/README.md (and the tracked renames).
