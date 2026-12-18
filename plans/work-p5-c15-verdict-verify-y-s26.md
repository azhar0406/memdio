# P5-C15-VERDICT-VERIFY-Y-S26 — Verbatim quote of the c15 PASS verdict line and exit line (with line numbers)

**Task:** Quote the c15 PASS verdict line and exit line(s) of
`phase5-results/c15-parity-doc-set-equality.txt` verbatim, with line numbers.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`, `sed`, `cat`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`phase5-results/c15-parity-doc-set-equality.txt` is **41 lines / 2,342 bytes**, tracked and clean (HEAD
blob `2adfcc8e…`). The PASS verdict is recorded in two places — the set-equality gate (line 33,
`SET EQUALITY: PASS`) and the overall verdict block (lines 40–41, `Verdict: PASS …`) — and the exit lines
are line 34 (`Exit code 1: 0`) and line 38 (`Exit code 2: 1 …`). All are quoted verbatim below with their
exact line numbers. My independent read-only re-runs of both gates reproduce the evidence exactly.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size (bytes) | 2,342 |
| Lines (`wc -l`) | 41 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked / clean | yes / 0 changes |

## The PASS verdict lines (verbatim)

**Overall verdict** — lines 40–41 (a single verdict spanning two physical lines):

```
40:Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
41:files in both directions; no "approximate parity" wording in PARITY.md.
```

**Set-equality gate PASS** — line 33:

```
33:    SET EQUALITY: PASS
```

## The exit lines (verbatim)

**Exit line 1 (set-equality gate)** — line 34:

```
34:Exit code 1: 0
```

**Exit line 2 (forbidden-wording gate)** — line 38:

```
38:Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)
```

## Cross-check (read-only, independent)

- **Set-equality gate.** Re-running the evidence's Python set-equality check live reproduces it:
  `missing = []`, `extra = []`, and `SET EQUALITY: PASS` — matching lines 31–33 of the evidence.
- **Forbidden-wording gate.** `grep -niE 'approximate[[:space:]]+parity' PARITY.md` returns **no matches**
  (grep exit status 1, as the evidence notes "expected for forbidden-wording gate"), matching lines
  37–38 (`(no output — empty match set)` / `Exit code 2: 1`).

## Notes

- Line 33 (`    SET EQUALITY: PASS`) is indented by 4 spaces (it is indented Python-output text inside the
  quoted command block output); the verdict at line 40 (`Verdict: PASS …`) has no leading indentation.
- The em dash `—` in lines 37 and 40 is a multi-byte UTF-8 sequence (confirmed via `cat -A`), matching the
  verbatim content.

## Read-only confirmation

`git status --porcelain` shows the pre-existing baseline changes ` M memdio-issues.md` and ` M status.md`
(both shared-worktree changes present before this task and untouched by it). No file under
`phase5-results` was created, moved, deleted, or modified; no Git-mutating command was run; no benchmark
was executed. The only new artifact is this report.

## Conclusion

The c15 PASS verdict and exit lines, quoted verbatim with line numbers, are:

- **Verdict (lines 40–41):** `Verdict: PASS — filenames listed in PARITY.md equal the existing
  tests/test_*parity*.py` / `files in both directions; no "approximate parity" wording in PARITY.md.`
- **Set-equality PASS (line 33):** `    SET EQUALITY: PASS`
- **Exit line 1 (line 34):** `Exit code 1: 0`
- **Exit line 2 (line 38):** `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`

Both gates reproduce exactly under independent read-only re-runs.
