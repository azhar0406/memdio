# P5-C14-L1-45-EC-S26 — Lines 1–45 (verbatim) of `c14-phase4-schema-fixture.json`

**Task:** Quote lines 1–45 of `phase5-results/c14-phase4-schema-fixture.json` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **275 lines / 9,403 bytes**, SHA-256 `8828a0f0…defcb`, tracked and clean (HEAD blob
`dd901da2…`). Lines 1–45 (45 lines) are the **head** of this criterion-14 fixture JSON. It is a single
well-formed JSON document whose body describes criterion 14 ("Phase 4 schema remains compatible.") — the
absence of the `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py` plus the seven `accuracy.*`
checks over four committed fixtures. Line 1 is the opening brace; the top-level keys are `criterion`,
`plan`, `cli_subcommand_check`, `fixtures`, and (beyond line 45) further check fixtures. The window
covers: the `cli_subcommand_check` object (`invocation`, `has_aggregate_subcommand: false`, the
`options_listed` array of ten `--` flags, and `verdict: "PASS"`), the opening of the `fixtures` array,
the **first** fixture (`mac2/short`) with its `aggregate_path`, five `round_docs`, `workload: "short"`,
`n_round_docs: 5`, and the opening of its `checks` array with the first two check objects
(`accuracy.python.status` and `accuracy.rust.status`, each with `asserted`, `observed: "PASS"`, and
`verdict: "PASS"`). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`)
and uses consistent two-space indentation with no trailing whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size (bytes) | 9,403 |
| Lines (`wc -l`) | 275 |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| Git blob | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c14-phase4-schema-fixture.json` | 275 |
| Bytes | `wc -c c14-phase4-schema-fixture.json` | 9,403 |
| SHA-256 | `sha256sum c14-phase4-schema-fixture.json` | `8828a0f0…defcb` |

## Lines 1–45 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `{` |
| 2 | `  "criterion": 14,` |
| 3 | `  "plan": "plans/phase5-exit-criteria.md",` |
| 4 | `  "cli_subcommand_check": {` |
| 5 | `    "invocation": "python memdio-rs/bench/run_repeats.py --help",` |
| 6 | `    "has_aggregate_subcommand": false,` |
| 7 | `    "options_listed": [` |
| 8 | `      "--host",` |
| 9 | `      "--workload",` |
| 10 | `      "--rounds",` |
| 11 | `      "--seed",` |
| 12 | `      "--gate-dir",` |
| 13 | `      "--workdir",` |
| 14 | `      "--attestation",` |
| 15 | `      "--out",` |
| 16 | `      "--dry-run",` |
| 17 | `      "--selftest"` |
| 18 | `    ],` |
| 19 | `    "verdict": "PASS"` |
| 20 | `  },` |
| 21 | `  "fixtures": [` |
| 22 | `    {` |
| 23 | `      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",` |
| 24 | `      "round_docs": [` |
| 25 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",` |
| 26 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",` |
| 27 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",` |
| 28 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",` |
| 29 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json",` |
| 30 | `      ],` |
| 31 | `      "workload": "short",` |
| 32 | `      "n_round_docs": 5,` |
| 33 | `      "checks": [` |
| 34 | `        {` |
| 35 | `          "check": "accuracy.python.status",` |
| 36 | `          "asserted": "accuracy.python.status == PASS",` |
| 37 | `          "observed": "PASS",` |
| 38 | `          "verdict": "PASS"` |
| 39 | `        },` |
| 40 | `        {` |
| 41 | `          "check": "accuracy.rust.status",` |
| 42 | `          "asserted": "accuracy.rust.status == PASS",` |
| 43 | `          "observed": "PASS",` |
| 44 | `          "verdict": "PASS"` |
| 45 | `        },` |

Raw verbatim (no prefix):

```
{
  "criterion": 14,
  "plan": "plans/phase5-exit-criteria.md",
  "cli_subcommand_check": {
    "invocation": "python memdio-rs/bench/run_repeats.py --help",
    "has_aggregate_subcommand": false,
    "options_listed": [
      "--host",
      "--workload",
      "--rounds",
      "--seed",
      "--gate-dir",
      "--workdir",
      "--attestation",
      "--out",
      "--dry-run",
      "--selftest"
    ],
    "verdict": "PASS"
  },
  "fixtures": [
    {
      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",
      "round_docs": [
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"
      ],
      "workload": "short",
      "n_round_docs": 5,
      "checks": [
        {
          "check": "accuracy.python.status",
          "asserted": "accuracy.python.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
        {
          "check": "accuracy.rust.status",
          "asserted": "accuracy.rust.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
```

## Notes on the window

- **Lines 2–3** — top-level scalar keys: `criterion: 14` and the `plan` reference
  (`plans/phase5-exit-criteria.md`).
- **Lines 4–20** — the `cli_subcommand_check` object: `invocation` (the `--help` call on
  `run_repeats.py`), `has_aggregate_subcommand: false`, the `options_listed` array of ten flags
  (`--host` … `--selftest`, the last without a trailing comma), and `verdict: "PASS"`.
- **Lines 21–45** — the opening of the `fixtures` array and the **first** fixture (`mac2/short`): the
  opening `{` (line 22), `aggregate_path`, the `round_docs` array of five round paths (lines 24–30,
  `postfix-timing-mac-short-r01` through `r05`), `workload: "short"`, `n_round_docs: 5`, and the opening
  of the `checks` array with the first two check objects (`accuracy.python.status` and `accuracy.rust.status`),
  each asserting `== PASS`, observing `PASS`, and verdict `PASS`.
- Indentation is a consistent two spaces per nesting level (2/4/6/8/10/12 spaces through this window).
- Every line ends with a single `$` (LF) and carries no trailing whitespace (confirmed via `cat -A`).

## Non-ASCII check

`sed -n '1,45p' c14-phase4-schema-fixture.json | grep -P '[^\x00-\x7F]'` matched nothing — the window is
pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-`
escape sequences). All strings use ASCII double quotes.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–45 of `c14-phase4-schema-fixture.json` (9,403 B / 275 L, tracked and clean, blob `dd901da2…`)
are quoted verbatim above. This 45-line window is the head of the criterion-14 fixture JSON: the
`criterion`/`plan` scalars, the full `cli_subcommand_check` object (`has_aggregate_subcommand: false`,
the ten `--` options, `verdict: "PASS"`), and the opening of the `fixtures` array with the first
`mac2/short` fixture (`aggregate_path`, five `round_docs`, `workload: "short"`, `n_round_docs: 5`) and
the first two `checks` (`accuracy.python.status` and `accuracy.rust.status`, each observing and asserting
`PASS`). The window is pure ASCII with consistent two-space indentation and no trailing whitespace.
