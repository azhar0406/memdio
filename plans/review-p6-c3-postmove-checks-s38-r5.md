# Re-review r5: C3 post-move checks s38

**Verdict: CHANGES_REQUESTED.** The synthetic-list tests demonstrate outside-destination and count validation, but the snippet is incompatible with the actual mover log and still misses required records.

## Passing checks

- Live repository: `reconcile_ok executed_dests= 0`, exit 0.
- External fixture with one tracked rename + one untracked archive file and a synthetic `{executed: [destination...], count: 2}` log: `executed_dests= 2`, exit 0.
- Unsigned destination included in that log: exit 1; signed changed basename: exit 1; signed destination outside `plans/archive/` included in the log: exit 1.
- Count mismatch: exit 1. Empty detected set with expected count 2 and a valid HEAD: `MISSING EXECUTED RECORD` + `EXEC COUNT MISMATCH`, exit 1.
- Prior CLI semantics, baseline, Phase 5/link-gate ordering, and distinct pilot/final report paths remain intact.

## Required fixes

1. **Use the mover's real log schema.** `scripts/c3_archive_move.py` writes `executed` as an integer and has no `count` key. With its actual summary (`{"executed": 2, "already_moved": 0, ...}`), this snippet crashes at `set(d.get("executed", []))`: `TypeError: 'int' object is not iterable`. Align mover and reconciliation on one documented schema containing the actual per-move source/destination records plus expected count; then test a successful positive run using that real schema, not only a synthetic incompatible fixture.
2. **Fail when a required log is missing.** Passing a nonexistent log path currently sets `d=None`/`expected=None`; the fixture returned `reconcile_ok executed_dests= 1`, exit 0. When a log argument is required/supplied, unreadable or missing JSON must produce a clear error and exit 1. Do not silently fall back to no expected count after an apply.
3. **Retain discovery of unsigned archive additions.** In the prior fixture, adding an untracked `plans/archive/unsigned.md` without adding it to the log now returns `executed_dests= 2`, exit 0. The r4 snippet rejected this through `git ls-files`; r5 removed that scan. Restore a checked `git ls-files --others --exclude-standard` scan for archive additions, while still using the executed record to detect untracked bad destinations outside the archive.

Keep the outside-prefix/basename checks and expected-count equality. For final-stage reconciliation, account explicitly for `already_moved` versus newly executed rows so pilot renames included in cumulative `git diff HEAD` do not create a false count mismatch.

## Verification

All mutations were confined to an external temporary fixture, removed afterward. No real repo moves, staging, commits, or pushes occurred; live status still has zero rename/delete entries and zero staged entries.

`memdio encode` timed out after 60 seconds and returned no memory ID; findings are from direct snippet execution.
