# P5-C10-COMMAND-LINE-W-S26 — command and exit lines of `c10-no-pymc-grep.txt`

**Task:** quote the exact command line and exit line of `phase5-results/c10-no-pymc-grep.txt` with line numbers.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Size / lines | 447 B / 9 lines |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |

## Command line (L2)

```
    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
```

With its 4-space indent, L2 begins with `    ! grep …`; the command substring (after the indent) is 101 characters plus the trailing LF (102 bytes), matching the criterion-10 command at `plans/phase5-exit-criteria.md:14` exactly.

## Exit line (L7)

```
Exit code: 0 (expected: inverted grep found no matches)
```

L7 records exit 0 with the expected-result parenthetical; consistent with the inverted grep producing an empty match set (L9).

## Result

L2 = `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` (4-space indent, byte-identical to the criterion); L7 = `Exit code: 0 (expected: inverted grep found no matches)`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-command-line-w-s26.md` | created (this report) |
