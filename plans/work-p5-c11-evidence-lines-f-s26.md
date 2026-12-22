# P5-C11-EVIDENCE-LINES-F-S26 — size, lines and sha256 of c11-no-conditional-ecc-grep.txt

**Task:** Record the size, line count and SHA-256 of
`phase5-results/c11-no-conditional-ecc-grep.txt` live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the C11 inverted grep was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Lines (`wc -l`) | **9** |
| Bytes (`wc -c` / `stat %s`) | **399** |
| SHA-256 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| mtime | 2026-12-16 18:45:20Z |
| mode | 0644 |
| Git | tracked; `git status --porcelain` empty (clean) |

## 2. Key recorded content (cross-check)

The 9-line record, in order (from `cat -A`):

| Line | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -n 'except ImportError' memdio/core/encoder.py` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | (blank) |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8 | `Output:` |
| 9 | `(no output — empty match set)` |

- **L2** is the inverted criterion-11 proof command (`!0 grep -n 'except ImportError'
  memdio/core/encoder.py`); it is byte-identical to the command quoted in
  `plans/phase5-exit-criteria.md:15`.
- **Header complete:** tool version (L3), host OS (L4), UTC (L5) all present.
- **Result:** `Exit code: 0 (expected: inverted grep found no matches)` (L7) with an empty match
  set (L8–9).

## 3. Conclusion

`phase5-results/c11-no-conditional-ecc-grep.txt` is **399 bytes / 9 lines** with SHA-256
`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`; it is git-tracked and clean
(mtime 2026-12-16 18:45:20Z). The record is header-complete (tool/host/UTC) and reports the
criterion-11 inverted grep at `Exit code: 0` with an empty match set. **Values recorded exactly:
399 B / 9 L / the full 64-hex digest above.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark or command re-run.*