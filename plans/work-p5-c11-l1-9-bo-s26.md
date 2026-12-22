# WORK — all 9 lines verbatim of c11-no-conditional-ecc-grep.txt (s26-BO)

**Task:** quote all 9 lines verbatim of `phase5-results/c11-no-conditional-ecc-grep.txt` (whole file).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run (the `except ImportError` grep
quoted below is evidence text, not a check executed here).

**Capture:** 2026-12-17T18:15:13Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **399 B** |
| Lines | **9 lines** (`wc -l` = 9 = `splitlines()`; newline-terminated) — the whole file |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** |
| MD5 | `5c49a476b86662ec935668f3568a9afa` |
| Git blob / commit / mtime / mode | `004f8a83f6d800016d71de4d8e8e76616075dcbd` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the file, all in L9 (one U+2014 em dash) |
| Snapshot copies | 3 further copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) — all **byte-identical** |

## L1–9 — verbatim, whole file (line number + `|` prefix added only for display)

```
1|Exact command (run from /home/node/work/memdio):
2|    ! grep -n 'except ImportError' memdio/core/encoder.py
3|Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4|Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp: 2026-12-16T18:45:09Z
6|
7|Exit code: 0 (expected: inverted grep found no matches)
8|Output:
9|    (no output — empty match set)
```

All 9 lines' content bytes (UTF-8, excluding LF) sum to **390 B**. Indentation: L2 and L9 use a
4-space indent; all other lines are at column 0. L6 is empty. The only non-ASCII character is the
U+2014 em dash in L9 (`no output — empty match set`).

The file is the criterion-11 negative-grep evidence: L1 the exact command's provenance; L2 the
command `! grep -n 'except ImportError' memdio/core/encoder.py` (4-space indent); L3–L5 tool versions
(GNU grep 3.8, Bash 5.2.15), Debian host and UTC stamp `2026-12-16T18:45:09Z`; L6 blank; L7
`Exit code: 0 (expected: inverted grep found no matches)` — this is the **negated** exit, the raw
grep exits 1 with no matches; L8 `Output:`; L9 `    (no output — empty match set)` (4-space indent).

## Byte-exact verification

A programmatic diff of all 9 quoted lines against the source `splitlines()` confirms **L1–L9 are
byte-exact**, including the 4-space indents on L2 and L9, the em dash on L9, the blank L6, and the
full command text with its single quotes. Line count confirmed two ways: `wc -l` = 9 and
`splitlines()` = 9 (all agree, newline-terminated). The whole file is quoted; no lines omitted.

## Consistency with existing reports

- Identity (399 B / 9 lines / SHA `8c002f6e…3ad11e` / blob `004f8a83` / `dfdef82` / mtime
  2026-12-16T18:45:20Z) matches `review-work-p5-c11-evidence-name-s26.md:9,14`,
  `review-work-p5-c11-evidence-sha-s26.md:9`, `review-work-p5-c11-evidence-size-s26.md:9`,
  `review-work-p5-c11-exit-facts-s26.md:7`, `review-work-p5-c11-header-facts-s26.md:9`,
  `work-p5-c11-approval-status-check-s26.md:13`, `work-p5-c10-c11-status-recheck-fix-s24.md:113`,
  `work-p5-c10-c11-status-recheck-s24.md:84`, and the prior whole-file quote
  `work-p5-c11-l1-9-bd-s26.md`.
- Quoted content matches prior line-level quotes: the command at L2 (criterion 11 proof at
  `plans/phase5-exit-criteria.md:15`; also `phase5-rust-parity-plan.md:336`,
  `phase5-red-inventory.md:252`, `phase5-verify-script-map.md:69`), the negated exit at L7
  (`review-p5-c10-c11-status-recheck-s24.md:13`, `review-p5-c10-c11-c15-verify-fix-s24.md:20` — raw
  grep rc 1, negated exit 0), and L9's empty output (`review-work-p5-c11-exit-facts-s26.md:7`).
  No conflicting quote found.
- Scope note: the C16 truncation companion (`phase5-c16-truncation-companion-draft-fix-s24.md:392,492`,
  `-s24.md:340`) flags that this grep covers **`memdio/core/encoder.py` only**, not the decode paths
  where the D4 allegation lived; separate live checks cover those paths. This report merely quotes
  lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

All 9 lines of `phase5-results/c11-no-conditional-ecc-grep.txt` are quoted verbatim above and
verified byte-exact. Source file: 9 lines / 399 B / SHA-256 `8c002f6e…3ad11e` (MD5 `5c49a476…6afa`) /
blob `004f8a83…dcbd`, tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z. This was a read-only
quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-l1-9-bo-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
