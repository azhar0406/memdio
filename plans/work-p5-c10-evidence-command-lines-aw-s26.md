# P5-C10-EVIDENCE-COMMAND-LINES-AW-S26 — verbatim all 9 lines of c10-no-pymc-grep.txt

**Task:** Quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C10 grep command was
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| **Lines (`wc -l`)** | **9** |
| **Bytes (`wc -c`)** | **447 B** |
| **SHA-256** | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Git | tracked, clean |
| mtime | 2026-12-16 18:45:20Z |
| Final byte | `\n` (newline-terminated; 9 `\n` bytes = 9 physical lines) |
| Non-ASCII | 1 em-dash (U+2014 `—`) on L9 |

The file is exactly 9 lines, so L1–L9 is the **entire** file.

## 2. All 9 lines verbatim (byte-exact, `cat -A`)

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

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output); L9 is the
final line.

### Reading of the lines

- **L1** — command label: the exact command, run from the repo root `/home/node/work/memdio`.
- **L2** — the **exact command** (4-space-indented, verbatim): an **inverted** grep (`!`):
  `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`
  — a recursive case-sensitive search for the `_PyMC` token across the `*parity*` test modules and
  `PARITY.md`, with the `DSP`-mentioning lines filtered out. *(The `\|` above is shown escaped for
  the Markdown table; the raw byte is a single `|`.)*
- **L3** — tool versions: GNU grep 3.8, GNU bash 5.2.15(1)-release, x86_64-pc-linux-gnu.
- **L4** — host: Debian GNU/Linux 12 (bookworm), kernel 7.0.0-38-generic, x86_64.
- **L5** — the UTC capture timestamp `2026-12-16T18:45:09Z` (consistent with the mtime 18:45:20Z).
- **L6** — blank separator.
- **L7** — the **exit line**: `Exit code: 0 (expected: inverted grep found no matches)` — exit code
  **0**, the required outcome for an **inverted** grep (pass = no `_PyMC` occurrences found).
- **L8** — `Output:` label.
- **L9** — the recorded output: `(no output — empty match set)`, with the em-dash separator —
  corroborating the exit-0 / no-match claim.

## 3. Cross-check

- Identity (9 L / 447 B / sha `311b2b00…`) and L1–L9 match the earlier C10 evidence-facts task
  (`work-p5-c10-evidence-check-ao-s26.md`) **exactly** — live re-measure confirms **0 drift**.
- The content establishes **criterion 10 (no PyMC)**: the inverted `! grep -rn '_PyMC' …` returned
  **exit 0** (L7) with an **empty match set** (L9), i.e. no `_PyMC` occurrence in the parity test
  files or `PARITY.md` (after the `DSP` filter).

## 4. Conclusion

`phase5-results/c10-no-pymc-grep.txt` is **9 lines / 447 B**, SHA-256
**`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`**, tracked, clean,
newline-terminated, with 1 em-dash on L9. **All 9 lines** (the whole file) are quoted byte-exact
above: the command label (L1), the exact inverted `_PyMC` grep (L2), tool versions (L3), host (L4),
UTC (L5), a blank (L6), **`Exit code: 0`** (L7), `Output:` (L8), and the empty-match-set note (L9).
**0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C10 grep was not re-executed.*