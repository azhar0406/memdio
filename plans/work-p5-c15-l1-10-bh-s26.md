# P5-C15-L1-10-BH-S26 — L1-10 of `c15-parity-doc-set-equality.txt`

**Task:** quote lines 1-10 verbatim of `phase5-results/c15-parity-doc-set-equality.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size / lines | 2,342 B / 41 lines |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |

## L1-10 (verbatim)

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
```

Code lines are indented 4 spaces. All lines end with a single LF.

## Result

L1-10 quoted above: the command label and the first 9 lines of the inline Python set-equality script (imports, PARITY.md read, listed/actual sets, parity-glob filter, missing/extra). Whole file: 2,342 B, 41 lines, SHA-256 `5d62a968…f3df`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-l1-10-bh-s26.md` | created (this report) |
