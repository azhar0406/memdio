# P5-C15-L1-14-FACTS-BA-S26 — Lines 1–14 (verbatim) of `c15-parity-doc-set-equality.txt`

**Task:** Quote lines 1–14 of `phase5-results/c15-parity-doc-set-equality.txt` verbatim, with SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A`/`nl`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…f3df`, tracked and clean (HEAD blob
`2adfcc8e…`). Lines 1–14 are the opening of the evidence: the "command 1 (set-equality check)" header and the
start of the embedded Python `-c` script that compares the `tests/test_*.py` filenames listed in `PARITY.md`
against those actually on disk matching `tests/test_*parity*.py`. The window ends on the `missing` line
(line 14), mid-script. Line 12 contains a non-ASCII character: the set-intersect symbol `∩` (U+2229).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size (bytes) | 2,342 |
| Lines (`wc -l`) | 41 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked / clean | yes / 0 changes |

## Lines 1–14 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `Exact command 1 (set-equality check, run from /home/node/work/memdio):` |
| 2 | `    .venv/bin/python -c "` |
| 3 | `    import re, sys, glob, fnmatch` |
| 4 | `    from pathlib import Path` |
| 5 | `    md = Path('PARITY.md').read_text()` |
| 6 | `    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))` |
| 7 | `    actual = set(glob.glob('tests/test_*parity*.py'))` |
| 8 | `    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}` |
| 9 | `    missing = actual - listed` |
| 10 | `    extra = listed_parity - actual` |
| 11 | `    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))` |
| 12 | `    print('listed ∩ parity-glob:', sorted(listed_parity))` |
| 13 | `    print('actual (tests/test_*parity*.py on disk):', sorted(actual))` |
| 14 | `    print('missing (actual - listed):', sorted(missing))` |

Raw verbatim (no prefix):

```
Exact command 1 (set-equality check, run from /home/node/work/memdio):
    .venv/bin/python -c "
    import re, sys, glob, fnmatch
    from pathlib import Path
    md = Path('PARITY.md').read_text()
    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))
    actual = set(glob.glob('tests/test_*parity*.py'))
    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}
    missing = actual - listed
    extra = listed_parity - actual
    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))
    print('listed ∩ parity-glob:', sorted(listed_parity))
    print('actual (tests/test_*parity*.py on disk):', sorted(actual))
    print('missing (actual - listed):', sorted(missing))
```

## Notes on the window

- **Line 1** — the command-1 header (set-equality check).
- **Lines 2–14** — the opening of an embedded Python `-c` script (indented 4 spaces). It reads `PARITY.md`,
  extracts all `tests/test_*.py` filenames via regex, globs the actual `tests/test_*parity*.py` files, forms
  the parity-subset, and computes `missing` and `extra` for the set-equality comparison.
- **Line 12** — the non-ASCII character is the set-intersect symbol `∩` (U+2229) in `listed ∩ parity-glob`.
- The window stops mid-script (on the `missing` print), so lines 15+ (which print `actual`/`missing`/`extra`
  results and the `SET EQUALITY: PASS` verdict) are outside this window.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 1–14 of `c15-parity-doc-set-equality.txt` (2,342 B / 41 L, tracked and clean, blob `2adfcc8e…`) are
quoted verbatim above. This window holds the command-1 (set-equality) header and the opening of the embedded
Python `-c` script that derives the listed and actual parity-test filename sets; the non-ASCII `∩` (U+2229)
appears on line 12. The script's actual/passed results lie beyond line 14.
