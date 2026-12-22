# P5-C15-EVIDENCE-EXIT-LINES-AO-S26 — Verdict / exit-code lines of `c15-parity-doc-set-equality.txt` with line numbers

**Task:** Quote all verdict / exit-code lines of
`phase5-results/c15-parity-doc-set-equality.txt`, with their line numbers.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `nl`, `grep`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file has **41 lines / 2,342 bytes**, tracked and clean (HEAD blob `2adfcc8e…`). Its verdict / exit-code
tokens fall into two groups: (a) the two conditional `print` branches embedded in the Python `-c` script
(lines 17 and 19 — these are source, not the observed run), and (b) the observed run's verdict and exit
codes (lines 33, 34, 38, and the final verdict on lines 40–41). All are quoted verbatim below with line
numbers.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size (bytes) | 2,342 |
| Lines (`wc -l`) | 41 |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked / clean | yes / 0 changes |

## Verdict / exit-code lines (verbatim, with line numbers)

**Conditional branches in the embedded script (source, lines 16–19):**

| Line | Content |
|---:|---|
| 16 | `    if missing or extra:` |
| 17 | `        print('SET EQUALITY: FAIL')` |
| 18 | `        sys.exit(1)` |
| 19 | `    print('SET EQUALITY: PASS')` |

**Observed run results:**

| Line | Content |
|---:|---|
| 33 | `    SET EQUALITY: PASS` |
| 34 | `Exit code 1: 0` |
| 38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| 40 | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` |
| 41 | `files in both directions; no "approximate parity" wording in PARITY.md.` |

Full verbatim reproduction (from `nl -ba`):

```
17:        print('SET EQUALITY: FAIL')
19:    print('SET EQUALITY: PASS')
33:    SET EQUALITY: PASS
34:Exit code 1: 0
38:Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)
40:Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
41:files in both directions; no "approximate parity" wording in PARITY.md.
```

## Interpretation

- **Lines 17 / 19** — the two mutually-exclusive `print` branches of the set-equality check: `FAIL` (with
  `sys.exit(1)`) if `missing or extra`, else `PASS`. These are the program's source; the run took the
  `PASS` branch.
- **Line 33** — the observed set-equality output verdict: `SET EQUALITY: PASS` (matches lines 31–32, which
  show `missing` and `extra` both empty `[]`).
- **Line 34** — exit code of command 1 (the set-equality script): `0` (success).
- **Line 38** — exit code of command 2 (the forbidden-wording `grep -niE 'approximate[[:space:]]+parity'
  PARITY.md`): `1` with the annotation `grep no-match, expected for forbidden-wording gate` — i.e. no
  forbidden wording was found, which is the required outcome.
- **Lines 40–41** — the final verdict line (wrapped across 40–41): `Verdict: PASS — filenames listed in
  PARITY.md equal the existing tests/test_*parity*.py files in both directions; no "approximate parity"
  wording in PARITY.md.`

All verdict/exit tokens are internally consistent: set-equality passed (exit 0, line 34) and the
forbidden-wording gate found no matches (exit 1, expected, line 38), yielding an overall `Verdict: PASS`
(lines 40–41).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

The verdict / exit-code lines of
`phase5-results/c15-parity-doc-set-equality.txt` (41 lines / 2,342 B, tracked and clean, blob
`2adfcc8e…`) are, verbatim with line numbers: conditional source branches at lines 17
(`print('SET EQUALITY: FAIL')`) and 19 (`print('SET EQUALITY: PASS')`); the observed run's
`    SET EQUALITY: PASS` (line 33), `Exit code 1: 0` (line 34),
`Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` (line 38), and the final wrapped
verdict on lines 40–41 (`Verdict: PASS — filenames listed in PARITY.md equal the existing
tests/test_*parity*.py files in both directions; no "approximate parity" wording in PARITY.md.`). The
overall verdict is `PASS`.
