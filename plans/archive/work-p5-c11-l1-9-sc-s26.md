# P5-C11-L1-9-SC-S26 — c11-no-conditional-ecc-grep.txt 9-Line Verbatim Quote

**Task:** Quote all 9 lines verbatim of `phase5-results/c11-no-conditional-ecc-grep.txt`; write `plans/work-p5-c11-l1-9-sc-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- `phase5-results/c11-no-conditional-ecc-grep.txt` — tracked (`git ls-files --error-unmatch` succeeded)
- File sha256: `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`
- 9 lines, 399 bytes, plain LF, no CR, 0 trailing spaces
- 3 non-ASCII bytes, all in line 9 (em-dash U+2014, 3-byte UTF-8)
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git log -1 --format='%H %s'` on the file: `dfdef82edec067880cca8b6592adbfaa01eddc3f wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`
- `git status --porcelain --untracked-files=no -- phase5-results/c11-no-conditional-ecc-grep.txt`: empty (clean)
- Overall `git status --porcelain --untracked-files=no`: 3 tracked modified files (`decisions.md`, `memdio-issues.md`, `status.md`), none related to this evidence file

## Line Identification

The source file contains exactly 9 LF-terminated lines (last LF at offset 398; total 399 bytes). Per-line byte counts:

| Line | Bytes | Offset start |
|------|--------|-------------|
| 1    | 48     | 0           |
| 2    | 57     | 49          |
| 3    | 83     | 107        |
| 4    | 70     | 191        |
| 5    | 35     | 262        |
| 6    | 0      | 298        |
| 7    | 55     | 299        |
| 8    | 7      | 355        |
| 9    | 35     | 363        |

(content bytes: 48+57+83+70+35+0+55+7+35 = 390, plus 9 LF bytes = 399 total bytes.)

## Exact Text — every line, verbatim

Line-numbered view:

```
1: Exact command (run from /home/node/work/memdio):
2:     ! grep -n 'except ImportError' memdio/core/encoder.py
3: Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4: Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5: UTC timestamp: 2026-12-16T18:45:09Z
6: (empty line)
7: Exit code: 0 (expected: inverted grep found no matches)
8: Output:
9:     (no output — empty match set)
```

Byte-exact verbatim block (byte-identical to the source content — verified with `cmp` after extracting):

```
Exact command (run from /home/node/work/memdio):
    ! grep -n 'except ImportError' memdio/core/encoder.py
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

Line 9 contains the only non-ASCII bytes in the file:

- offset **378**: `0xE2`
- offset **379**: `0x80`
- offset **380**: `0x94`

These are UTF-8 encoding of **U+2014** (EM DASH). No other non-ASCII bytes anywhere in the file.

## Exact Match Check

- `git ls-files --error-unmatch phase5-results/c11-no-conditional-ecc-grep.txt` → `phase5-results/c11-no-conditional-ecc-grep.txt` (tracked)
- `git status --porcelain --untracked-files=no -- phase5-results/c11-no-conditional-ecc-grep.txt` → empty (clean)
- File sha256: `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` (matches `wc -l` = 9 and `wc -c` = 399)
- `cat -A` line-by-line: plain LF `$` endings, line 6 empty (`$`), no trailing spaces, no CR
- Verbatim block extracted from the report and compared to the live file with `cmp` → byte-identical (0 differences)

## Status

- The 9 lines of `c11-no-conditional-ecc-grep.txt` are quoted verbatim and verified byte-exact against the live source.
- No source files were modified.
