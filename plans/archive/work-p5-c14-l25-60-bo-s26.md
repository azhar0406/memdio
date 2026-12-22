# P5-C14-L25-60-BO-S26 — Lines 25–60 (verbatim) of `c14-phase4-schema-fixture.json`

**Task:** Quote lines 25–60 of `phase5-results/c14-phase4-schema-fixture.json` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **275 lines / 9,403 bytes**, SHA-256 `8828a0f0…defcb`, tracked and clean (HEAD blob
`dd901da2…`). Lines 25–60 (36 lines) sit in the first aggregate of the `fixtures` array. They hold the
tail of the short-workload `round_docs` (the five `postfix-timing-mac-short-r0N.json` entries), the
closing of that array, the `"workload": "short"` and `"n_round_docs": 5` keys, the opening of the
`checks` array, and the first four accuracy checks — `accuracy.python.status`, `accuracy.rust.status`,
`accuracy.wrong_fraction_max`, and `accuracy.known_divergences` — each asserting a value, observing it,
and returning `verdict: PASS`. The window ends inside the fifth check,
`accuracy.python.decode_errors_total == 0` (line 60). The window is **pure ASCII** (verified with
`grep -P '[^\x00-\x7F]'`).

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

## Lines 25–60 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 25 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",` |
| 26 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",` |
| 27 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",` |
| 28 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",` |
| 29 | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"` |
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
| 46 | `        {` |
| 47 | `          "check": "accuracy.wrong_fraction_max",` |
| 48 | `          "asserted": "accuracy.wrong_fraction_max == 0.0",` |
| 49 | `          "observed": 0.0,` |
| 50 | `          "verdict": "PASS"` |
| 51 | `        },` |
| 52 | `        {` |
| 53 | `          "check": "accuracy.known_divergences",` |
| 54 | `          "asserted": "accuracy.known_divergences == []",` |
| 55 | `          "observed": [],` |
| 56 | `          "verdict": "PASS"` |
| 57 | `        },` |
| 58 | `        {` |
| 59 | `          "check": "accuracy.python.decode_errors_total",` |
| 60 | `          "asserted": "accuracy.python.decode_errors_total == 0",` |

Raw verbatim (no prefix):

```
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
        {
          "check": "accuracy.wrong_fraction_max",
          "asserted": "accuracy.wrong_fraction_max == 0.0",
          "observed": 0.0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy.known_divergences",
          "asserted": "accuracy.known_divergences == []",
          "observed": [],
          "verdict": "PASS"
        },
        {
          "check": "accuracy.python.decode_errors_total",
          "asserted": "accuracy.python.decode_errors_total == 0",
```

## Notes on the window

- **Lines 25–29** — the last five of five `round_docs` entries for the short workload, each a
  `postfix-timing-mac-short-r0N.json` path (r01–r05).
- **Line 30** — closes the `round_docs` array (`]`).
- **Line 31** — `"workload": "short"`.
- **Line 32** — `"n_round_docs": 5`.
- **Line 33** — opens the `checks` array (`[`).
- **Lines 34–39** — check 1: `accuracy.python.status` asserted `== PASS`, observed `PASS`, verdict
  `PASS`.
- **Lines 40–45** — check 2: `accuracy.rust.status` asserted `== PASS`, observed `PASS`, verdict
  `PASS`.
- **Lines 46–51** — check 3: `accuracy.wrong_fraction_max` asserted `== 0.0`, observed `0.0`, verdict
  `PASS`.
- **Lines 52–57** — check 4: `accuracy.known_divergences` asserted `== []`, observed `[]`, verdict
  `PASS`.
- **Lines 58–60** — opens check 5: `accuracy.python.decode_errors_total`, asserted `== 0` (the window
  cuts mid-check; `observed`/`verdict` follow on line 61+).

## Non-ASCII check

`sed -n '25,60p' c14-phase4-schema-fixture.json | grep -P '[^\x00-\x7F]'` matched nothing — the window
is pure ASCII (standard JSON: quotes, colons, braces, brackets, digits, letters, spaces, commas, and
dots).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 25–60 of `c14-phase4-schema-fixture.json` (9,403 B / 275 L, tracked and clean, blob `dd901da2…`)
are quoted verbatim above. This 36-line window spans the tail of the short-workload `round_docs` (the
five `postfix-timing-mac-short-r0N.json` entries), the closing of that array, the `"workload": "short"`
and `"n_round_docs": 5` keys, the opening of the `checks` array, and the first four accuracy checks
(`accuracy.python.status`, `accuracy.rust.status`, `accuracy.wrong_fraction_max`,
`accuracy.known_divergences`) — each asserting, observing, and returning `PASS`. The window cuts inside
the fifth check (`accuracy.python.decode_errors_total == 0`). The window is pure ASCII.
