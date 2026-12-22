# P5-C15-FULL-FACTS-AZ-S26 — SHA-256 / size / lines and L30–41 (verbatim) of `c15-parity-doc-set-equality.txt`

**Task:** Verify the SHA-256, size, and line count of `phase5-results/c15-parity-doc-set-equality.txt`, and
quote lines 30–41 verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A`/`nl` (whitespace markers), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…f3df`, tracked and clean (HEAD blob
`2adfcc8e…`). Lines 30–41 are the file's final 12 lines: the set-equality result (`SET EQUALITY: PASS`), the
two command exit codes, the forbidden-wording grep output (empty, exit 1), and the final wrapped
`Verdict: PASS` line. Em dashes (—, U+2014) appear on lines 37 and 40.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size (bytes) | 2,342 |
| Lines (`wc -l`) | 41 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c15-parity-doc-set-equality.txt` | 41 |
| Bytes | `wc -c c15-parity-doc-set-equality.txt` | 2,342 |
| SHA-256 | `sha256sum c15-parity-doc-set-equality.txt` | `5d62a968…f3df` |

## Lines 30–41 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 30 | `    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']` |
| 31 | `    missing (actual - listed): []` |
| 32 | `    extra (listed_parity - actual): []` |
| 33 | `    SET EQUALITY: PASS` |
| 34 | `Exit code 1: 0` |
| 35 | *(blank)* |
| 36 | `Forbidden-wording grep output:` |
| 37 | `    (no output — empty match set)` |
| 38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| 39 | *(blank)* |
| 40 | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` |
| 41 | `files in both directions; no "approximate parity" wording in PARITY.md.`

Raw verbatim (no prefix):

```
    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
    missing (actual - listed): []
    extra (listed_parity - actual): []
    SET EQUALITY: PASS
Exit code 1: 0

Forbidden-wording grep output:
    (no output — empty match set)
Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)

Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
files in both directions; no "approximate parity" wording in PARITY.md.
```

## Notes on the window

- **Lines 30–32** — the set-equality comparison: `actual`, `missing` (empty `[]`), and `extra` (empty `[]`).
- **Line 33** — `SET EQUALITY: PASS` (both lists identical).
- **Line 34** — `Exit code 1: 0` (command 1, the set-equality script, exited 0).
- **Line 36** — the forbidden-wording grep header.
- **Line 37** — `(no output — empty match set)` (em dash U+2014); no forbidden wording was found.
- **Line 38** — `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` — exit 1 is the expected
  outcome for the forbidden-wording gate (no match = pass).
- **Line 40–41** — the final verdict, wrapped across two lines: `Verdict: PASS — filenames listed in PARITY.md
  equal the existing tests/test_*parity*.py files in both directions; no "approximate parity" wording in
  PARITY.md.` (em dash U+2014 on line 40).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`c15-parity-doc-set-equality.txt` is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…f3df`, tracked and clean
(blob `2adfcc8e…`). Its final 12 lines (L30–41) are quoted verbatim above: the set-equality result
(`SET EQUALITY: PASS`, with empty missing/extra lists), the two command exit codes (`0` and `1`), the empty
forbidden-wording grep output, and the final wrapped `Verdict: PASS`. All facts are internally consistent —
the filename sets match in both directions and no "approximate parity" wording is present.
