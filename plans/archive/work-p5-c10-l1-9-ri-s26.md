# P5-C10-L1-9-RI-S26 — Verbatim Quote of c10-no-pymc-grep.txt Lines 1–9

**Task:** Quote all 9 lines verbatim of `phase5-results/c10-no-pymc-grep.txt`; write `plans/work-p5-c10-l1-9-ri-s26.md`.

## Source

- File: `phase5-results/c10-no-pymc-grep.txt`
- Size: 447 bytes; 9 LF-terminated lines (9 LF bytes, file ends with a newline)
- sha256sum: `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`
- Git: tracked (`git ls-files` shows it); `git status --porcelain --untracked-files=no -- phase5-results/c10-no-pymc-grep.txt` → empty (tracked-clean, untracked files not shown)
- HEAD at capture: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- git diff: none

## Line-by-Line Verbatim Quote

### L1 (48 bytes, pure ASCII)

```
Exact command (run from /home/node/work/memdio):
```

### L2 (105 bytes, pure ASCII)

```
    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
```

### L3 (83 bytes, pure ASCII)

```
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
```

### L4 (70 bytes, pure ASCII)

```
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
```

### L5 (35 bytes, pure ASCII)

```
UTC timestamp: 2026-12-16T18:45:09Z
```

### L6 (0 bytes — empty line)

```

```

### L7 (55 bytes, pure ASCII)

```
Exit code: 0 (expected: inverted grep found no matches)
```

### L8 (7 bytes, pure ASCII)

```
Output:
```

### L9 (35 bytes, non-ASCII — one em-dash)

```
    (no output — empty match set)
```

L9 non-ASCII bytes: byte 226 (`0xe2`) at offset 15, byte 128 (`0x80`) at offset 16, byte 148 (`0x94`) at offset 17 — the UTF-8 sequence `e2 80 94` = U+2014 (em dash), followed by ` empty match set)`. Decoded L9: `    (no output — empty match set)`.

All other lines are pure ASCII (no bytes ≥ 0x80). Line-by-line byte counts: L1=48, L2=105, L3=83, L4=70, L5=35, L6=0, L7=55, L8=7, L9=35.

## Byte Count Summary

- Total: 447 bytes
- LF-terminated lines: 9 (file ends with trailing newline; L9 is LF-terminated)
- Pure-ASCII lines: L1, L2, L3, L4, L5, L6 (empty), L7, L8
- Non-ASCII line: L9 only (em-dash U+2014 at offset 15–17)

## Status

- All 9 lines quoted verbatim and verified byte-for-byte against the live source.
- No source files were modified.
