# P5-C10-L1-9-SH-S26 — c10-no-pymc-grep.txt, All 9 Lines Verbatim

**Task:** Quote all 9 lines verbatim of `c10-no-pymc-grep.txt`; write `plans/work-p5-c10-l1-9-sh-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- Source: `phase5-results/c10-no-pymc-grep.txt` (tracked; `git ls-files --error-unmatch` succeeded)
- Report path: `plans/work-p5-c10-l1-9-sh-s26.md`
- File sha256: `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`
- 9 lines, 447 bytes total, plain LF (0 CR)
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git log -1 --format='%H %s'` on the file: `dfdef82edec067880cca8b6592adbfaa01eddc3f wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`
- `git status --porcelain --untracked-files=no -- phase5-results/c10-no-pymc-grep.txt`: empty (clean)

## Per-line breakdown

| Line | Bytes (content) | Abs start | LF at | Notes |
|---|---|---|---|---|
| 1 | 48 | 0 | 48 | ASCII |
| 2 | 105 | 49 | 154 | ASCII |
| 3 | 83 | 155 | 238 | ASCII |
| 4 | 70 | 239 | 309 | ASCII |
| 5 | 35 | 310 | 345 | ASCII |
| 6 | 0 | 346 | 346 | empty line |
| 7 | 55 | 347 | 402 | ASCII |
| 8 | 7 | 403 | 410 | ASCII |
| 9 | 35 | 411 | 446 | non-ascii at local 15 (abs 426): 0xE2 0x80 0x94 |

## Exact Text — all 9 lines, verbatim
```
Exact command (run from /home/node/work/memdio):
    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

## Exact Match Check

- The fenced block above is byte-identical to `phase5-results/c10-no-pymc-grep.txt` (verified by extracting the fenced region and comparing 447 bytes).
- Non-ASCII bytes: line 9 contains one em-dash (U+2014) at local offsets 15–17 (absolute offsets 426–428), UTF-8 `E2 80 94`. No other non-ASCII bytes exist in the file.
- No CR; plain LF endings throughout. Line 6 is empty (0 content bytes, 1 LF byte). Line 9 ends with the em-dash as its last content byte.
- `wc -l -c` reports 9 lines / 447 bytes; `sha256sum` reports `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`.

## Status

- All 9 lines quoted verbatim; byte-exact against the live source.
- No source files were modified.
