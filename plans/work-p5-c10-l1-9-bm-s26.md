# WORK — all 9 lines verbatim of c10-no-pymc-grep.txt (s26-BM)

**Task:** quote all 9 lines verbatim of `phase5-results/c10-no-pymc-grep.txt` (whole file).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run (the `_PyMC` grep quoted below is
evidence text, not a check executed here).

**Capture:** 2026-12-17T18:07:52Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c10-no-pymc-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **447 B** |
| Lines | **9 lines** (`wc -l` = 9 = `splitlines()`; newline-terminated) — the whole file |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** |
| MD5 | `51ae4e7121db859b887483d1f63163cc` |
| Git blob / commit / mtime / mode | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the file, all in L9 (one U+2014 em dash) |
| Snapshot copies | 3 further copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) — all **byte-identical** |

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

All 9 lines' content bytes (UTF-8, excluding LF) sum to **438 B**. Indentation: L2 and L9 use a
4-space indent; all other lines are at column 0. L6 is empty. The only non-ASCII character is the
U+2014 em dash in L9 (`no output — empty match set`).

The file is the criterion-10 negative-grep evidence: L1 the exact command's provenance; L2 the
command `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md |
grep -v 'DSP'` (4-space indent); L3–L5 tool versions (GNU grep 3.8, Bash 5.2.15), Debian host and
UTC stamp `2026-12-16T18:45:09Z`; L6 blank; L7 `Exit code: 0 (expected: inverted grep found no
matches)` — this is the **negated-pipeline** exit: the **first** (unfiltered) grep exits **0** with two
DSP-only `PARITY.md` matches, `grep -v DSP` and the unnegated pipeline exit **1**, so the negated command
exits **0**; L8 `Output:`;
L9 `    (no output — empty match set)` (4-space indent).

## Byte-exact verification

A programmatic diff of all 9 quoted lines against the source `splitlines()` confirms **L1–L9 are
byte-exact**, including the 4-space indents on L2 and L9, the em dash on L9, the blank L6, and the
full command text with its single quotes. Line count confirmed two ways: `wc -l` = 9 and
`splitlines()` = 9 (all agree, newline-terminated). The whole file is quoted; no lines omitted.

## Consistency with existing reports

- Identity (447 B / 9 lines / SHA `311b2b00…7a4c` / blob `d86eb476` / `dfdef82` / mtime
  2026-12-16T18:45:20Z) matches `review-work-p5-c10-c15-verify-s26.md:19`,
  `review-work-p5-c10-claims-s26.md:8`, `review-work-p5-c10-exit-facts-s26.md:22`,
  `review-work-p5-c10-header-check-s26.md:9`, `review-work-p5-c10-header-verify-s26.md:8`,
  `review-work-p5-c10-lastline-verify-fix-s26.md:12`,
  `work-p5-c10-approval-status-check-s26.md:32`, `work-p5-c10-approval-status-s26.md:30`, and the
  prior whole-file quote `work-p5-c10-l1-9-bd-s26.md`.
- Quoted content matches prior line-level quotes: the command at L2 (criterion 10 proof at
  `plans/phase5-exit-criteria.md:14`; also `phase5-red-inventory.md:253`,
  `phase5-rust-parity-plan.md:334`), the negated exit at L7
  (`review-p5-c10-c11-status-recheck-s24.md:40`, `review-p5-c10-c11-c15-verify-fix-s24.md:19` — first
  grep rc 0 (two DSP-only PARITY.md matches), grep -v DSP rc 1, unnegated pipeline rc 1, negated command
  exit 0, two DSP-only PARITY.md matches filtered out), and L9's empty output.
  No conflicting quote found.
- Context note: this is the C10 negative-grep evidence — the raw grep emits two `PARITY.md`
  DSP-only matches which the `grep -v 'DSP'` filter removes, yielding an empty match set and negated
  exit 0 (local-only, criterion 10 in `phase5-exit-criteria.md:14`). This report merely quotes lines;
  it makes no criterion-status claim.

No discrepancy found.

## Verdict

All 9 lines of `phase5-results/c10-no-pymc-grep.txt` are quoted verbatim above and verified
byte-exact. Source file: 9 lines / 447 B / SHA-256 `311b2b00…7a4c` (MD5 `51ae4e71…63cc`) / blob
`d86eb476…9fd`, tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-l1-9-bm-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
