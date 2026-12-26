# Agent rules: never touch the live store (s78)

Standing rules after incident s77 (see D-027 in `decisions.md` and the
diagnostics at `/home/node/tmp/opencode/incident-s77-diagnostics.md`): worker
`memdio` commands ran against the live production store
`/root/memdio/index.db` during Task AT. Documentation only; no product code
changed. Date: 2026-12-25. Author: developer agent (Task AU).

## Checklist

- (a) Every `memdio` command run from a repo or worktree uses a throwaway HOME,
  never the real store.
- (b) The installed 0.3.2 is for work notes only.
- (c) The live store is only ever opened through a read-only backup copy.
- (d) Worker review reports must state HOME and DB path used for each `memdio`
  command.
- (e) Delete own `mktemp` directories and report `/home/node` free before and
  after.
- (f) Before reporting any task that changes Python files, run the exact lint
  and format commands from `.github/workflows/ci.yml` and report their output.

## Known follow-ups

- 3 rows with NULL embeddings (ids `84d63908...`, `34cc9546...`,
  `2233da96...`), cause unknown, only keyword-searchable.
- Delete of `15cdd16a` after the AT release (by full UUID, after a backup).
- Migration note says take a backup before upgrading.
