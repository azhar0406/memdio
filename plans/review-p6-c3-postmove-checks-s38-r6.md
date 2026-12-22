# Re-review r6: C3 post-move checks s38

**Verdict: CHANGES_REQUESTED.** The real-schema and reconciliation fixes work in the required scenarios, but an empty supplied log is still accepted and the document exceeds its line limit.

## Executed checks that pass

The exact snippet was extracted from the current document and run against the live repository and isolated Git fixtures:

- Live repository: `reconcile_ok executed_dests= 0`, exit 0.
- Real line-delimited mover summary with integer `executed: 2`: tracked rename + untracked archive file produced `executed_dests= 2`, exit 0.
- Cumulative log entries `executed: 1` + `executed: 1`, followed by an idempotent entry with `executed: 0` and integer `already_moved: 2`: `executed_dests= 2`, exit 0.
- Missing log, unreadable log (directory), and malformed JSON each exited 1 with the corresponding clear error.
- Unsigned untracked `plans/archive/unsigned.md`: `BAD`, exit 1; archive discovery through `git ls-files` is restored.
- Signed untracked destination outside `plans/archive/`: `BAD`, exit 1. Signed changed basename also exited 1.
- Expected count 3 versus two detected moves: count mismatch, exit 1. Expected count 2 versus no detected moves in a valid-HEAD repository: count mismatch, exit 1.
- Changes 2 and 3 remain intact: exact 0/2/3 CLI semantics, baseline, Phase 5/link-gate ordering, repeated remainder checks, and distinct pilot/final JSON paths are present.

## Required fixes

1. **Reject an empty supplied log.** With the valid two-move fixture and a supplied zero-byte log, the snippet returned `reconcile_ok executed_dests= 2`, exit 0. No nonblank lines means `expected` remains `None`, silently disabling count validation. When a log argument is supplied, require at least one valid mover-summary record; empty/whitespace-only input must print `LOG INVALID` (or equivalent) and exit 1.
2. **Meet the 45-line document limit and correct the schema description.** `wc -l` reports 47 lines, not the required maximum 45. Trim at least two lines without dropping any verification stage. Line 1 also says `already_moved` is a list; `scripts/c3_archive_move.py` writes it as an integer (`len(already_moved)`), so change the header to `already_moved:N`.

## Verification state

All mutations were confined to `/home/node/tmp/opencode/`; the fixture was removed. No real repository moves, staging, commits, or pushes occurred. Live status retains zero rename/delete entries and zero staged entries, and `plans/archive/` contains only `CONSOLIDATION-SUMMARY.md`.

`memdio encode` timed out after 60 seconds and returned no memory ID; findings are from direct snippet execution and source inspection.
