# P5-C14-FIXTURE-KEYS-AO-S26 — Top-level JSON keys of `c14-phase4-schema-fixture.json` with line numbers

**Task:** List all top-level JSON keys of `phase5-results/c14-phase4-schema-fixture.json` with their line
numbers.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `nl`, `sed`, `python3` (JSON parse + line-number scan), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file has **5 top-level keys**, in this order. Each is a direct child of the root object (2-space
indentation). Types and values are included for completeness.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size (bytes) | 9,403 |
| Lines | 276 (`nl`); `wc -l` reports 275 because the final `}` has no trailing newline |
| Git blob | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` |
| Tracked / clean | yes / 0 changes |

## Top-level keys (verbatim, with line numbers)

| Line | Key | Type | Value / size |
|---:|---|---|---|
| 2 | `criterion` | int | `14` |
| 3 | `plan` | string | `plans/phase5-exit-criteria.md` |
| 4 | `cli_subcommand_check` | object | 4 members |
| 21 | `fixtures` | array | 4 elements |
| 275 | `overall` | string | `PASS` |

Full verbatim key lines (from `nl -ba`):

```
2:  "criterion": 14,
3:  "plan": "plans/phase5-exit-criteria.md",
4:  "cli_subcommand_check": {
21:  "fixtures": [
275:  "overall": "PASS"
```

Notes:

- The root object opens on line 1 (`{`) and closes on line 276 (`}`, no trailing newline).
- `cli_subcommand_check` (line 4) is a nested object whose four members are `invocation`,
  `has_aggregate_subcommand`, `options_listed`, and `verdict`.
- `fixtures` (line 21) is an array of 4 fixture objects (each with an `aggregate_path` and `round_docs`).
- The final verdict string is `"PASS"` on line 275.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`phase5-results/c14-phase4-schema-fixture.json` (276 lines / 9,403 B, tracked and clean, blob
`dd901da2…`) has **5 top-level keys** in order: `criterion` (line 2, int `14`), `plan` (line 3, string
`plans/phase5-exit-criteria.md`), `cli_subcommand_check` (line 4, object), `fixtures` (line 21, array of 4),
and `overall` (line 275, string `"PASS"`).
