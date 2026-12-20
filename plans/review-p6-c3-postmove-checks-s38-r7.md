# Re-review r7: C3 post-move checks s38

**Verdict: APPROVED.** Both r6 findings are fixed, all prior executed regressions pass, and no further changes are required.

## r6 fixes verified

- The document is exactly 45 lines (`wc -l`), satisfying the maximum. Line 1 now specifies integer `already_moved:N`, matching the mover summary schema.
- The exact snippet was run with a supplied zero-byte log: `LOG EMPTY: .../empty.log`, exit 1. A whitespace-only log likewise produced `LOG EMPTY`, exit 1. The nonblank-line guard runs before reconciliation, so empty input cannot leave `expected=None` and silently skip count validation.
- Changes 2 and 3 remain intact: exact 0/2/3 CLI semantics, numeric baseline, Phase 5/link-gate order, repeated remainder checks, and distinct pilot/final JSON paths are present.

## Prior tests re-executed

- Live `phase6-archive` repository: `reconcile_ok executed_dests= 100`, exit 0, matching the already-staged pilot state; status was byte-for-byte unchanged by execution.
- Real line-delimited mover schema with integer `executed: 2`: tracked rename + untracked archive file produced `executed_dests= 2`, exit 0.
- Cumulative `executed: 1` + `executed: 1`, followed by `executed: 0` with integer `already_moved: 2`: `executed_dests= 2`, exit 0.
- Missing log, unreadable log (directory), and malformed JSON each exited 1 with `LOG MISSING`, `LOG UNREADABLE`, or `LOG INVALID`.
- Unsigned untracked archive file: `BAD`, exit 1. Signed untracked destination outside `plans/archive/`: `BAD`, exit 1. Signed changed basename: `BAD`, exit 1.
- Expected count 3 versus two detected moves: `EXEC COUNT MISMATCH`, exit 1. Expected count 2 versus no detected moves in a valid-HEAD repository: `EXEC COUNT MISMATCH`, exit 1.

## Verification state

All fixture mutations were under `/home/node/tmp/opencode/`; the fixture was removed. The reviewer performed no repository moves, branch switches, staging, commits, or pushes. The pre-existing `phase6-archive` status remained unchanged through all checks; this report is the reviewer's only repository write.

`memdio encode` timed out after 60 seconds and returned no memory ID; the verdict is based on direct document inspection and exact-snippet execution.
