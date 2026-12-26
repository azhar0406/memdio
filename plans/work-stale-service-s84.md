# Work note — stale `opencode serve --service` re-ran old tasks (s84, D-028)

**Date:** 2026-12-26
**Decision:** D-028 in `decisions.md`
**Scope:** documentation only. Local commit only; never push; no memdio. Do not touch
`memdio/` code, tests, workflows, tags, `phase5-results/`, or old Phase 5/6 plans.

## Date
2026-12-26. An orphaned `opencode serve --service` process re-ran stale tasks and wrote drift
into the working tree.

## Root cause
A leftover `opencode serve --service` process (pid **6177**, parent **init**, started
**05:36:54 UTC**) was still alive after its worker terminals had closed. It kept running,
re-ran old tasks, and wrote files between **05:55 and 07:39 UTC**. The last write it made was
`plans/work-p5-c13-stageA-blocked-s32.md`.

## Files written
### Tracked (reverted with `git checkout`)
- `memdio/cli/main.py` — added a warmup command
- `README.md`
- `scripts/c3_*.py`
- several `plans/c3-*` files
- several phase5 files

### Untracked (archived then removed)
- `tests/test_coldstart_warmup_v031.py`
- `tests/test_rust_fallback_warning.py`
- `phase5-results/ci/.staging-50458577521`
- three untracked notes: `plans/work-p5-c13-*` and `plans/review-work-p5-c13-*`

## Recovery / backup paths
- Tracked edits reverted with `git checkout`; patch backup of the dirty tree:
  `/home/node/dirty-worktree-20261226.patch`
- Untracked files archived and removed: `/home/node/stale-untracked-20261226.tgz`
- User stopped the service and two stale `cao-ctl watch` processes (`cao-13fc3909`,
  `cao-222b4aa3`) at about **10:38 UTC**.

## Recurrence
4th occurrence: 2026-12-22, 2026-12-23 (twice), 2026-12-26.

## Standing rule (verbatim)
Before any deploy or restart run `pgrep -af 'opencode serve --service|cao-ctl watch'` and report
leftovers to the user; if modified tracked files appear that you did not assign, stop and tell
the user, do not revert them yourself.
