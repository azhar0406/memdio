# P5-C9-L1-13-RJ-S26 — Verbatim Quote of c9-no-tolerance-grep.txt Lines 1–13

**Task:** Quote L1–13 verbatim of `phase5-results/c9-no-tolerance-grep.txt`; write `plans/work-p5-c9-l1-13-rj-s26.md`.

## Source

- File: `phase5-results/c9-no-tolerance-grep.txt`
- Size: 720 bytes; 13 LF-terminated lines (file ends with a trailing newline)
- sha256sum: `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`
- Git: tracked (`git ls-files` shows it); `git status --porcelain --untracked-files=no -- phase5-results/c9-no-tolerance-grep.txt` → empty (tracked-clean)
- HEAD at capture: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`

## Line-by-Line Verbatim Quote

### L1 (48 bytes, pure ASCII)

```
Exact command (run from /home/node/work/memdio):
```

### L2 (173 bytes, pure ASCII)

```
    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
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

### L7 (78 bytes, pure ASCII)

```
Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
```

### L8 (87 bytes, pure ASCII)

```
supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
```

### L9 (36 bytes, pure ASCII)

```
is out of scope and was not scanned.
```

### L10 (0 bytes — empty line)

```

```

### L11 (55 bytes, pure ASCII)

```
Exit code: 0 (expected: inverted grep found no matches)
```

### L12 (7 bytes, pure ASCII)

```
Output:
```

### L13 (35 bytes, non-ASCII — one em-dash)

```
    (no output — empty match set)
```

L13 non-ASCII bytes: byte 226 (`0xe2`) at offset 15, byte 128 (`0x80`) at offset 16, byte 148 (`0x94`) at offset 17 — the UTF-8 sequence `e2 80 94` = U+2014 (em dash), followed by ` empty match set)`. Decoded L13: `    (no output — empty match set)`.

All other lines are pure ASCII (no bytes ≥ 0x80). Line byte counts: L1=48, L2=173, L3=83, L4=70, L5=35, L6=0, L7=78, L8=87, L9=36, L10=0, L11=55, L12=7, L13=35.

## Status

- All 13 lines quoted verbatim and verified byte-for-byte against the live source.
- No source files were modified.
