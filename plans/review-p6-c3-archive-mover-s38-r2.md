# Re-review r2: C3 archive mover fix (s38)

**Verdict: APPROVED.** The sequential-run defect is fixed, and all requested regression guards and documentation checks pass. No required changes.

## Requested fix verification

- `py_compile` passed with bytecode redirected outside the repository. The real `--dry-run` exited 0 with `rows_archive=3308`, `held_skipped=279`, `eligible=3029`, `planned=3029`, `already_moved=0`, and `executed=0`; Git status under `plans/` and branch `phase5-parity` were unchanged.
- In an external temporary Git fixture, the default invocation was a non-mutating dry-run and `--apply` on the wrong branch was refused without changes.
- On `phase6-archive` in that fixture, `--apply --limit 1` moved only `plans/a.md` (`executed=1`, `already_moved=0`). The following `--apply --all` exited 0 with `already_moved=1`, `eligible=3`, `planned=3`, and `executed=3`; it skipped the pilot row and moved all remaining eligible rows.
- All four eligible destinations existed and their sources were absent afterward. Held and KEEP LIVE rows remained untouched. A third `--apply --all` was an idempotent no-op: `already_moved=4`, `eligible=0`, `planned=0`, `executed=0`.
- Source missing with signed destination present is counted and excluded from `eligible`/`planned`. Source and destination both missing still aborts; destination existing while source remains also aborts before mutation.
- Basename, protected-file, outside-`plans/archive`, duplicate-destination, nonpositive-limit, and manifest-SHA guards still refuse. Basename and destination-location validation occurs before the `already_moved` branch, so an existing destination cannot bypass those defenses.
- `--log PATH` help now says it appends summary JSON, and the result explicitly states that an explicit log is written in both dry-run and apply modes. The dry-run/apply summary fields and `already_moved` wording match the implementation.

## Repository state

All apply operations were confined to `/home/node/tmp/opencode/`; temporary fixtures and redirected bytecode were removed. No real repository moves, branch switch, staging, commit, or push occurred. Live status has zero rename/delete entries and zero staged entries; `plans/archive/` still contains only `CONSOLIDATION-SUMMARY.md`.

`memdio encode` timed out after 60 seconds and returned no memory ID; this verdict is based on direct code inspection and executed read-only/fixture checks.
