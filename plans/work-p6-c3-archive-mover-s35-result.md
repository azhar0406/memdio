# Work result — C3 archive mover tooling (s35) — NO MOVES EXECUTED
Date: 2026-12-19 (updated s38 fix) | Developer | Dry-run/self-test only.
No move/rename/delete/branch/stage/commit/push in the real repo.

## Files
- `scripts/c3_archive_move.py` (~235 lines, Python 3 stdlib only) — new, untracked.
- `plans/work-p6-c3-archive-mover-s35-result.md` — this report.

## Script design
- Verifies signed manifest SHA on every run (`sha256sum` == bfa34125…f1ab); refuses nonzero; never rewrites manifest.
- Selects only `disposition == "ARCHIVE CANDIDATE"`; sorts by `path` ascending (deterministic).
- Destination = row `destination` (flat `plans/archive/<basename>`).
- Preflight aborts before any mutation on: source AND destination both missing;
  destination collision between rows; destination already exists while source still
  present (collision); protected `CONSOLIDATION-SUMMARY.md` would be touched;
  destination basename != source basename (defense-in-depth); destination outside
  plans/archive; `--limit <= 0`.
- **already_moved (s38 fix):** a row whose signed source is missing on disk AND whose
  signed destination already exists under plans/archive/ is treated as already_moved
  (skipped, counted in summary as `already_moved`, never planned). This makes
  sequential runs possible: `--apply --limit 100` then `--apply --all` skips the moved rows.
- Hold exclusion: reads `--hold-json` (default plans/c3-external-refs-s35.json).
- Modes: `--dry-run` (DEFAULT, no mutation); `--apply --limit N`; `--apply --all`.
- `--apply` requires git branch == phase6-archive; tracked -> `git mv`, untracked -> `mv`.
- Prints JSON summary: rows_archive, held_skipped, eligible, planned, already_moved,
  executed, first/last path, errors.
- `--log PATH` appends summary JSON (writes on BOTH dry-run and apply when given);
  the DEFAULT log path (/home/node/tmp/opencode/c3-archive-move.log.json) is apply-only.
- No commit/push anywhere.

## Hold predicate (from plans/c3-external-refs-s35.json)
- Held = rows where `count > 0` OR `hits` nonempty. rows_held=279, rows_eligible=3029.
- Dry-run with hold file absent: WARNING + 0 held, exit 0. --apply: requires hold file.

## Acceptance: exact commands + outputs
1. `python3 -m py_compile scripts/c3_archive_move.py` -> OK (exit 0).
2. `python3 scripts/c3_archive_move.py --dry-run` (branch phase5-parity) ->
   `{"rows_archive": 3308, "held_skipped": 279, "eligible": 3029, "planned": 3029,
   "already_moved": 0, "executed": 0, "first_path": "plans/phase5-c16-…s24.md",
   "last_path": "plans/work-phase6-c1-…fix2-s24.md", "errors": []}` exit 0.
3. `git status --porcelain -- plans` unchanged (69); branch unchanged (phase5-parity);
   `plans/archive/` still only CONSOLIDATION-SUMMARY.md.

## Self-test (temp fixture under /home/node/tmp/opencode/, no real-repo contact)
- TWO-RUN SEQUENCE PASS: Run1 `--apply --limit 1` -> executed=1, already_moved=0, rc0;
  Run2 `--apply --all` -> already_moved=1, eligible=3, executed=3, rc0. Held row untouched.
- Guards all refuse (rc1): both source+dest missing; dest-exists+source-exists collision;
  basename mismatch; limit<=0; sha mismatch; protected-file destination.

## Repository state
- Branch: phase5-parity (unchanged). phase6-archive not created.
- No staging/commit/push. plans/archive/ unchanged (only CONSOLIDATION-SUMMARY.md).
- Only new untracked file in repo: scripts/c3_archive_move.py + this report.

## Verdict
Script built, fixed (already_moved skip for sequential runs), and self-tested.
Dry-run + two-run sequence + all guards pass. NO MOVES EXECUTED.
Ready for user-approved pilot-100 on local branch phase6-archive after hold-list review.
