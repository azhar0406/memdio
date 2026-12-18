# P5-C10-L1-9-DH-S26

**Task:** Quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim (the
whole file is 9 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl -ba`, and an in-memory Python byte-level rescan of
the L1-L9 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **fifteenth** s26 cover of the C10 L1-L9 window (a
fresh report under the new task ID `DH`). Fourteen earlier s26 reports already exist on
disk for the same range, cited in the cross-check (plus one facts-only variant). All fifteen covers (including this
one) quote the same L1-L9 from the same stable s24 artifact. This report re-derives the
table **fresh from the live source** (not re-used from any earlier report) and
re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Lines (`wc -l`) | 9 |
| Bytes (`wc -c`) | 447 |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **1 line** (L9 — the em-dash `—` in `(no output — empty match set)`) |
| **Trailing-space lines (whole file)** | **0** |
| **Empty lines (whole file)** | **L6** (the single interior blank line separating the header from the Output block) |
| **Window size L1-L9 (incl. NL)** | 445 bytes (the window is the 9 lines with their newlines = the file's 447 B minus the trailing NL that terminates L9) |
| **Window non-ASCII** | **1** (L9 em-dash) |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **1** (L6) |
| **Longest line in window** | L2 = **105 c** (the `! grep -rn '_PyMC' …` command line) |
| **Whole-file structure** | header (L1-L5: Exact command / Tool version / Host OS / UTC timestamp), blank line (L6), Output block (L7 = `Exit code: 0`, L8 = `Output:`, L9 = the em-dash note `    (no output — empty match set)`) |

## 2. L1-L9, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 9 lines; **1 row is truly empty** (L6 — rendered as `(empty line)`); the
remaining 8 rows are non-empty. The file is a **mixed header + output block** (not pure
`#`-comment, not pure `key=value`, not a bordered frame): the header uses
`Key: value` with a colon; L2 (the command) is indented 4 spaces under the L1 label; L7
is the exit-code line; L8 is the bare `Output:` label; L9 is the 4-space-indented
em-dash note. The single non-ASCII character in the file is the **em-dash** (U+2014) on
L9. The **inverted-grep** command on L2 (`! grep -rn '_PyMC' …`) is the criterion-10
probe: criterion 10 asserts that the string **`_PyMC`** appears **nowhere** in the
parity test files (the absence is what proves criterion 10 — no pymc conditional-branch
in the parity tests). The expected result is **no matches** (an empty match set), which
is exactly what L7 and L9 report (`Exit code: 0`, `(no output — empty match set)`).
Each row's backtick-wrapped span is re-verified byte-for-byte against the live source
(first and last backtick indices extracted; the span between them compared to
`lines[n-1]`).

| **L1** | `Exact command (run from /home/node/work/memdio):` |
| **L2** | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` |
| **L3** | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **L4** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L5** | `UTC timestamp: 2026-12-16T18:45:09Z` |
| **L6** | (empty line) |
| **L7** | `Exit code: 0 (expected: inverted grep found no matches)` |
| **L8** | `Output:` |
| **L9** | `    (no output — empty match set)` |


## 3. Line-level reading

All 9 lines are part of a short evidence file for the criterion-10 no-`_PyMC` grep
check. The file is pure ASCII except for the em-dash on L9; there are no trailing-space
lines; L6 is the only blank line.

- **L1** — `Exact command (run from /home/node/work/memdio):` — introduces the command.
- **L2** — `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`
  (4-space indent; the inverted `grep` searches parity-related test files and `PARITY.md`
  for `_PyMC` while excluding lines containing `DSP`).
- **L3** — `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` —
  records the tools used.
- **L4** — `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` — host
  OS/kernel details.
- **L5** — `UTC timestamp: 2026-12-16T18:45:09Z` — the capture UTC timestamp.
- **L6** — `(empty line)` — blank separator.
- **L7** — `Exit code: 0 (expected: inverted grep found no matches)` — records the expected
  result: the inverted grep found no matches, so the shell command exits 0.
- **L8** — `Output:` — output section label.
- **L9** — `    (no output — empty match set)` — 4-space-indented note that the grep output was
  empty, with an em-dash (the file’s only non-ASCII character).

## 4. Cross-check

- **File identity**: 9 L / 447 B / `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`
  — tracked, clean, NL-terminated. **0 drift** vs the live measure.
- **Byte-exactness of the table**: all 9 rows in §2 were re-derived from the live file in
  this session and re-verified byte-for-byte (first/last backtick extraction; **0
  mismatches**). Window = 445 B including newlines.
- **Window statistics**: 1 non-ASCII line (L9 em-dash), 0 trailing-space lines, 1
  truly-empty line (L6), longest line L2 (105 c).
- **Repeat-window consistency**: this is the **fifteenth** s26 cover of L1-L9. The
  fourteen earlier s26 covers on disk for the same range are:
  - `work-p5-c10-l1-9-bc-s26.md` (1,555 B, `81abb634…`)
  - `work-p5-c10-l1-9-bd-s26.md` (5,371 B, `7f37ea9d…`)
  - `work-p5-c10-l1-9-bl-s26.md` (825 B, `48c00693…`)
  - `work-p5-c10-l1-9-bm-s26.md` (5,683 B, `60ec3ee1…`)
  - `work-p5-c10-l1-9-bo-s26.md` (833 B, `a52dfece…`)
  - `work-p5-c10-l1-9-bp-s26.md` (12,454 B, `f97d881c…`)
  - `work-p5-c10-l1-9-bu-s26.md` (4,825 B, `53260186…`)
  - `work-p5-c10-l1-9-cc-s26.md` (833 B, `941f6560…`)
  - `work-p5-c10-l1-9-cf-s26.md` (9,397 B, `8ad5ed88…`)
  - `work-p5-c10-l1-9-cw-s26.md` (1,563 B, `7e434b43…`)
  - `work-p5-c10-l1-9-cz-s26.md` (6,120 B, `890a17fa…`)
  - `work-p5-c10-l1-9-db-s26.md` (1,563 B, `18204f4a…`)
  - `work-p5-c10-l1-9-de-s26.md` (6,306 B, `74d5e128…`)
  - `work-p5-c10-l1-9-dt-s26.md` (5,093 B, `f31c8cd4…`)

  A facts-only variant, `work-p5-c10-l1-9-facts-az-s26.md` (3,584 B, `5cb150a5…`), also
  exists for this range but is not a full verbatim report. All full verbatim covers are
  consistent with the live source (0 drift, no contradiction).
- **Meaning of exit code 0**: because the command begins with `!` (shell inversion), an
  empty grep result is the expected success condition. The recorded exit code 0 plus the
  explicit `(no output — empty match set)` note together support the criterion-10
  assertion that `_PyMC` does not occur in the specified parity-related files after
  excluding `DSP` lines.

## 5. Conclusion

`phase5-results/c10-no-pymc-grep.txt` is **9 lines / 447 B**, SHA-256
**`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`**, tracked, clean,
**newline-terminated**, and **pure ASCII except for the em-dash on L9**. **All 9 lines**
(the whole file, 445 B including newlines) are quoted byte-exact above. The file records
an inverted `grep` for `_PyMC` over parity-related files and `PARITY.md`, with tool
versions, host/OS, UTC timestamp `2026-12-16T18:45:09Z`, expected exit code 0, and an
explicit note that the output was an empty match set. **0 drift** vs the live measure
and the fourteen earlier s26 L1-L9 covers; the grep command was **not** re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl -ba`, and an in-memory Python byte-level scan for
non-ASCII / trailing-space / leading-space / length over the L1-L9 window) were used.*
