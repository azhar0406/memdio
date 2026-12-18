# P5-C10-EVIDENCE-CHECK-AO-S26 — c10-no-pymc-grep.txt size/sha/exit-line + L1–L9 verbatim

**Task:** Verify the size, SHA-256, and exit line of `phase5-results/c10-no-pymc-grep.txt` and quote
lines 1–9.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C10 grep command was **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| **Lines (`wc -l`)** | **9** |
| **Bytes (`wc -c`)** | **447 B** |
| **SHA-256 (full)** | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Git | tracked, clean |
| mtime | 2026-12-16 18:45:20Z |
| Final byte | `\n` (newline-terminated; 9 `\n` bytes = 9 physical lines) |
| Non-ASCII | 1 em-dash (U+2014) on L9 |

## 2. Size / SHA / exit-line verification

| Check | Value | Status |
|---|---|---|
| Size | 447 B | ✅ matches the final-s24 manifest entry (447) and the earlier C10 manifest tasks |
| SHA-256 | `311b2b00…7e07a4c` | ✅ matches the manifest record and the earlier C10 tasks byte-for-byte |
| Exit line (L7) | `Exit code: 0 (expected: inverted grep found no matches)` | ✅ exit code 0, as the "no-PyMC" criterion requires |
| Output line (L9) | `    (no output — empty match set)` | ✅ empty match set, corroborating the exit-0 / no-match claim |

- The criterion-10 proof is an **inverted** grep (leading `!`): it must find **no** `_PyMC` occurrence
  in the parity test files / `PARITY.md` (after filtering the `DSP` line with `grep -v 'DSP'`).
- L7 records **exit 0** ("inverted grep found no matches") and L9 records **no output** (empty match
  set) — both consistent with a PASS for the no-PyMC criterion.

## 3. Lines 1–9 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `Exact command (run from /home/node/work/memdio):` |
| **L2** | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` |
| **L3** | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **L4** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L5** | `UTC timestamp: 2026-12-16T18:45:09Z` |
| **L6** | *(empty line)* |
| **L7** | `Exit code: 0 (expected: inverted grep found no matches)` |
| **L8** | `Output:` |
| **L9** | `    (no output — empty match set)` (em-dash `—`) |

(L2's `\|` is shown escaped for markdown-table clarity; the raw byte is a single `|` character, as in
`… PARITY.md | grep -v 'DSP'`.)

### Line-level notes
- **L1** — command label ("run from /home/node/work/memdio", the repo root).
- **L2** — the exact **inverted** grep: `! grep -rn '_PyMC' tests/test_*parity*.py
  tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` — searches for `_PyMC` across the
  `*parity*` test modules + `PARITY.md`, then drops any line mentioning `DSP`.
- **L3** — tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release, x86_64-pc-linux-gnu.
- **L4** — host: Debian GNU/Linux 12 (bookworm), kernel 7.0.0-38-generic, x86_64.
- **L5** — UTC capture timestamp `2026-12-16T18:45:09Z` (consistent with the mtime 18:45:20Z).
- **L6** — blank separator.
- **L7** — **exit code 0** (the criterion's required outcome; the note says "inverted grep found no
  matches").
- **L8** — `Output:` label.
- **L9** — the recorded output: no output (empty match set), with the em-dash separator.

## 4. Cross-check

The earlier C10 tasks this session (manifest-diff AD/AG) recorded this same file as **447 B /
`311b2b00…`** in both manifests and all 4 on-disk copies — **live re-measure matches** (no drift).

## 5. Conclusion

`phase5-results/c10-no-pymc-grep.txt` is **9 L / 447 B**, SHA-256 **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`**,
tracked, clean. Its **exit line (L7) is `Exit code: 0`** (inverted grep found no matches) and its
**output line (L9) is `(no output — empty match set)`**, consistent with the criterion-10 no-PyMC
proof (`! grep -rn '_PyMC' … | grep -v 'DSP'` over the parity test files + `PARITY.md`). All 9 lines
quoted byte-exact above. **0 discrepancies; the grep was not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C10 command was not re-executed.*