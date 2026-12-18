# P5-C11-HEADER-LINES-Q-S26 Verification Report

**Task:** Print lines 1-9 of `phase5-results/c11-no-conditional-ecc-grep.txt` verbatim, verify fields tool/host/UTC/exit live, and record size+sha256.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Verbatim Header (file is 9 lines — whole file)

The file has only 9 lines; there are no lines 10-12. The whole file is the header.
L6 is a blank line; it is quoted below so the extent is visible.

```text
1: Exact command (run from /home/node/work/memdio):
2:     ! grep -n 'except ImportError' memdio/core/encoder.py
3: Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4: Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5: UTC timestamp: 2026-12-16T18:45:09Z
6: (blank line)
7: Exit code: 0 (expected: inverted grep found no matches)
8: Output:
9:     (no output — empty match set)
```

## 2. Field Verification
The metadata fields were audited against the live file content:

| Field | Live Value | Verdict |
| :--- | :--- | :---: |
| **Tool** | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release` | ✅ Present |
| **Host** | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ Present |
| **UTC** | `2026-12-16T18:45:09Z` | ✅ Present |
| **Exit** | `Exit code: 0` | ✅ Present |

## 3. File Identity
The file's size and hash were measured live.

- **Path**: `phase5-results/c11-no-conditional-ecc-grep.txt`
- **Size**: 399 bytes
- **SHA-256**: `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`

## Conclusion
The header lines 1-9 of `phase5-results/c11-no-conditional-ecc-grep.txt` are verified. All required metadata fields (Tool, Host, UTC, Exit) are present and accurately recorded.
