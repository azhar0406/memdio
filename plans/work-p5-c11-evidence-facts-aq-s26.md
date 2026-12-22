# P5-C11-EVIDENCE-FACTS-AQ-S26 — c11-no-conditional-ecc-grep.txt size/sha/lines + exit line

**Task:** Verify the size, SHA-256, line count, and exit line of
`phase5-results/c11-no-conditional-ecc-grep.txt` (the canonical C11 evidence file).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C11 grep command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| **Lines (`wc -l`)** | **9** |
| **Bytes (`wc -c`)** | **399 B** |
| **SHA-256** | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| Git | tracked, clean |
| mtime | 2026-12-16 18:45:20Z |
| Final byte | `\n` (newline-terminated; 9 `\n` bytes = 9 physical lines) |
| Non-ASCII | 1 em-dash (U+2014) on L9 |

## 2. Exit line + full line inventory (L1–L9, byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `Exact command (run from /home/node/work/memdio):` |
| **L2** | `    ! grep -n 'except ImportError' memdio/core/encoder.py` |
| **L3** | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **L4** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L5** | `UTC timestamp: 2026-12-16T18:45:09Z` |
| **L6** | *(empty line)* |
| **L7** | `Exit code: 0 (expected: inverted grep found no matches)` |
| **L8** | `Output:` |
| **L9** | `    (no output — empty match set)` (em-dash `—`) |

### Exit line

- **L7 (the exit line):** `Exit code: 0 (expected: inverted grep found no matches)` — the file records
  **exit code 0**, which is the required outcome for this **inverted** grep.
- **L9 (the output line):** `    (no output — empty match set)` — corroborates the exit-0 / no-match
  claim (the grep produced no output).

## 3. What the evidence proves (criterion 11)

- Criterion 11: **no conditional ECC / fallback** — the ECC code path in `memdio/core/encoder.py`
  must **not** be gated behind an `except ImportError` (i.e. ECC must not silently degrade to a
  fallback when a native/optional import is absent).
- The proof is an **inverted** grep: `! grep -n 'except ImportError' memdio/core/encoder.py`.
  - It passes (exit 0) only if the pattern `except ImportError` appears **nowhere** in
    `memdio/core/encoder.py`.
  - L2 records the exact command; L7 records exit 0; L9 records the empty match set — all three
    together establish that no `except ImportError` guard exists in the ECC encoder file.

## 4. Cross-check

- The earlier C11 task this session (`work-p5-c11-evidence-lines-f-s26.md`) recorded this same file as
  **399 B / 9 L / sha `8c002f6e…`**, L3 tool / L4 host / L5 UTC `2026-12-16T18:45:09Z` / L7
  `Exit code: 0` / L9 empty match — **live re-measure matches** (no drift).

## 5. Conclusion

`phase5-results/c11-no-conditional-ecc-grep.txt` is **9 lines / 399 B**, SHA-256
**`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`**, tracked, clean. Its **exit line
(L7) is `Exit code: 0 (expected: inverted grep found no matches)`** and its output line (L9) is the
empty match set — together with the exact command (L2, `! grep -n 'except ImportError'
memdio/core/encoder.py`) establishing criterion 11's no-conditional-ECC proof. **0 discrepancies; the
grep was not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C11 command was not re-executed.*