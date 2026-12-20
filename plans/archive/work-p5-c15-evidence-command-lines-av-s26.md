# P5-C15-EVIDENCE-COMMAND-LINES-AV-S26 — L1-24 of `c15-parity-doc-set-equality.txt`

**Task:** quote lines 1-24 verbatim of `phase5-results/c15-parity-doc-set-equality.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size / lines | 2,342 B / 41 lines |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |

## L1-24 (verbatim)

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
    print('extra (listed_parity - actual):', sorted(extra))
    if missing or extra:
        print('SET EQUALITY: FAIL')
        sys.exit(1)
    print('SET EQUALITY: PASS')
    "
Exact command 2 (forbidden wording check):
    grep -niE 'approximate[[:space:]]+parity' PARITY.md
Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
```

L14 contains a set-intersection sign (`∩`, U+2229) in `listed ∩ parity-glob`. Code lines are indented 4 spaces. All lines end with a single LF.

## Result

L1-24 quoted verbatim above: the set-equality check command (PARITY.md listed tests vs on-disk parity glob), the forbidden-wording grep command, tool versions and host OS. Whole file: 2,342 B, 41 lines, SHA-256 `5d62a968…f3df`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-evidence-command-lines-av-s26.md` | created (this report) |
