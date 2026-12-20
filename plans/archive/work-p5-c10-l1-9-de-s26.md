# WORK — all 9 lines verbatim of c10-no-pymc-grep.txt (s26-DE)

**Task:** quote all 9 lines (the whole file) of `phase5-results/c10-no-pymc-grep.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no grep, build, benchmark
or network run was performed (the grep command quoted below is evidence text, not a check executed
here).

**Capture:** 2026-12-17T20:58:49Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). This whole file was quoted earlier as tasks
`-bc/-bd/-bl/-bm/-bo/-bp/-bu/-cc/-cf/-cw/-cz/-db`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c10-no-pymc-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **447 B** (= 438 B of line content + 9 LF) |
| Lines | **9 lines** (`wc -l` = 9 = `splitlines()` = newline count; newline-terminated) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** |
| MD5 | `51ae4e7121db859b887483d1f63163cc` |
| Git blob / commit / mtime / mode | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes — a single em dash (U+2014) on L9 |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L1–9 — verbatim, whole file (line number + `|` prefix added only for display)

```
1|Exact command (run from /home/node/work/memdio):
2|    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
3|Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4|Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp: 2026-12-16T18:45:09Z
6|
7|Exit code: 0 (expected: inverted grep found no matches)
8|Output:
9|    (no output — empty match set)
```

All 9 lines' content bytes (UTF-8, excluding LF) sum to **438 B**; with the 9 line-feed bytes the file
is 447 B. L6 is an empty line; L2 and L9 have 4 leading spaces; all other lines are at column 0. L9
carries an em dash (U+2014) in `(no output — empty match set)`, preserved byte-exact. The `|` prefixes
are display-only additions.

The file is the C10 no-`_PyMC`-grep evidence: L1 the label `Exact command (run from
/home/node/work/memdio):`; L2 the exact 4-space-indented filtered grep command
`! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`;
L3 grep/bash versions; L4 host OS; L5 UTC timestamp 2026-12-16T18:45:09Z; L6 empty; L7
`Exit code: 0 (expected: inverted grep found no matches)`; L8 `Output:`; L9 the 4-space-indented
`(no output — empty match set)`.

## Byte-exact verification

A programmatic diff of all 9 quoted lines against the source `splitlines()` confirms **L1–L9 are
byte-exact**, including the exact filtered grep command on L2 (with the `| grep -v 'DSP'` filter), the
version/host strings (L3/L4), the UTC timestamp (L5), the empty line (L6), the exit-code line (L7), and
the em dash on the indented L9. Line count confirmed three ways: `wc -l` = 9, newline count = 9 and
`splitlines()` = 9 (newline-terminated). Slice content = 438 B (whole file = 447 B). All four copies
are byte-identical (whole file, not just this slice).

## Consistency with existing reports

- Identity (447 B / 9 lines / SHA `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` / MD5 `51ae4e7121db859b887483d1f63163cc` / blob `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` /
  `dfdef82` / mtime 2026-12-16T18:45:20Z) matches `review-p5-c10-c11-status-recheck-s24.md:12`,
  `review-work-p5-c10-c15-status-s25.md:52`, `review-work-p5-c10-c15-verify-s26.md:19`,
  `review-work-p5-c10-claims-s26.md:8`, `review-work-p5-c10-exit-facts-s26.md:22`,
  `review-work-p5-c10-final-approval-s26.md:10`, `review-work-p5-c10-header-check-s26.md:9`,
  `review-work-p5-c10-header-verify-s26.md:8`, and the earlier exact-range reports
  `work-p5-c10-l1-9-bc/bd/bl/bm/bo/bp/bu/cc/cf/cw/cz/db-s26.md`.
- Quoted content matches prior line-level quotes: the exact filtered grep command, the grep/bash
  versions, `Exit code: 0` and `(no output — empty match set)` appear in those companions and in
  `work-p5-c10-l1-9-facts-az-s26.md`. Note `review-work-p5-c10-c15-verify-s26.md:19` records that the
  raw grep emits exactly two `PARITY.md` DSP-only matches (L20/L46) which the `grep -v 'DSP'` filter
  removes — consistent with the command on L2 and the empty output on L9; this report merely quotes.
- Context note: C10 is the no-`_PyMC` grep evidence (filtered grep found no matches, exit 0); this
  report quotes the whole file. It makes no criterion-status claim.

No discrepancy found.

## Verdict

All 9 lines of `phase5-results/c10-no-pymc-grep.txt` are quoted verbatim above and verified byte-exact
(438 B content / 447 B file). Source file: 9 lines / 447 B / SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` (MD5 `51ae4e7121db859b887483d1f63163cc`) /
blob `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd`, tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z.
This was a read-only quote and identity check — no grep, test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-l1-9-de-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
