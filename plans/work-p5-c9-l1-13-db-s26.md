# WORK — all 13 lines verbatim of c9-no-tolerance-grep.txt (s26-DB)

**Task:** quote all 13 lines (the whole file) of `phase5-results/c9-no-tolerance-grep.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no grep, build, benchmark
or network run was performed (the grep command quoted below is evidence text, not a check executed
here).

**Capture:** 2026-12-17T20:46:33Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). This whole file was quoted earlier as tasks
`-bc/-bd/-bm/-bo/-bp/-bu/-bw/-cb/-cc/-cf/-cw/-cz`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c9-no-tolerance-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **720 B** (= 707 B of line content + 13 LF) |
| Lines | **13 lines** (`wc -l` = 13 = `splitlines()` = newline count; newline-terminated) |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** |
| MD5 | `7b67fc0f3c21609a779226efeaacb7de` |
| Git blob / commit / mtime / mode | `b191395581c1384684454a8bb4db1d6709346e85` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes — a single em dash (U+2014) on L13 |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L1–13 — verbatim, whole file (line number + `|` prefix added only for display)

```
1|Exact command (run from /home/node/work/memdio):
2|    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
3|Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4|Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp: 2026-12-16T18:45:09Z
6|
7|Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
8|supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
9|is out of scope and was not scanned.
10|
11|Exit code: 0 (expected: inverted grep found no matches)
12|Output:
13|    (no output — empty match set)
```

All 13 lines' content bytes (UTF-8, excluding LF) sum to **707 B**; with the 13 line-feed bytes
the file is 720 B. L6 and L10 are empty lines; L2 and L13 have 4 leading spaces; all other lines are
at column 0. L13 carries an em dash (U+2014) in `(no output — empty match set)`, preserved byte-exact.
The `|` prefixes are display-only additions.

The file is the C9 no-numeric-tolerance grep evidence: L1 the label `Exact command (run from
/home/node/work/memdio):`; L2 the exact inverted-grep command (4-space indented)
`! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py
tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`; L3 grep/bash versions; L4 host OS;
L5 UTC timestamp 2026-12-16T18:45:09Z; L6 empty; L7–L9 the scope note (verbatim criterion-9 file set
per `plans/phase5-exit-criteria.md` and the 2026-12-13 `decisions.md` decision;
`tests/test_rust_dsp_cross_language.py` out of scope and not scanned); L10 empty; L11
`Exit code: 0 (expected: inverted grep found no matches)`; L12 `Output:`; L13 the 4-space-indented
`(no output — empty match set)`.

## Byte-exact verification

A programmatic diff of all 13 quoted lines against the source `splitlines()` confirms **L1–L13 are
byte-exact**, including the exact grep regex on L2 (with the escaped `\.` and `*`), the version/host
strings (L3/L4), the UTC timestamp (L5), the two empty lines (L6/L10), the scope prose (L7–L9), the
exit-code line (L11), and the em dash on the indented L13. Line count confirmed three ways: `wc -l` =
13, newline count = 13 and `splitlines()` = 13 (newline-terminated). Slice content = 707 B (whole
file = 720 B). All four copies are byte-identical (whole file, not just this slice).

## Consistency with existing reports

- Identity (720 B / 13 lines / SHA `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` / MD5 `7b67fc0f3c21609a779226efeaacb7de` / blob `b191395581c1384684454a8bb4db1d6709346e85` /
  `dfdef82` / mtime 2026-12-16T18:45:20Z) matches `review-work-p5-c9-approval-status-s26.md:10`,
  `review-work-p5-c9-claims-s26.md:8`, `review-work-p5-c9-evidence-header-b-s26.md:8`,
  `review-work-p5-c9-final-approval-s26.md:34`, `review-work-p5-c9-grep-facts-s26.md:9`,
  `review-work-p5-ev-c9-identity-s26.md:8`, and the earlier exact-range reports
  `work-p5-c9-l1-13-bc/bd/bm/bo/bp/bu/bw/cb/cc/cf/cw/cz-s26.md`.
- Quoted content matches prior line-level quotes: the exact inverted-grep command, the grep/bash
  versions, `Exit code: 0` and `(no output — empty match set)` appear in those companions and in
  `work-p5-c9-l1-13-facts-az-s26.md`. No conflicting quote found.
- Context note: C9 is the no-tolerance grep evidence (inverted grep found no matches, exit 0); this
  report quotes the whole file. It makes no criterion-status claim.

No discrepancy found.

## Verdict

All 13 lines of `phase5-results/c9-no-tolerance-grep.txt` are quoted verbatim above and verified
byte-exact (707 B content / 720 B file). Source file: 13 lines / 720 B / SHA-256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`
(MD5 `7b67fc0f3c21609a779226efeaacb7de`) / blob `b191395581c1384684454a8bb4db1d6709346e85`, tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z.
This was a read-only quote and identity check — no grep, test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-l1-13-db-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
