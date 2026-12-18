# WORK — L1–13 verbatim + sha of c9-no-tolerance-grep.txt (s26-BC)

**Task:** quote lines 1–13 verbatim of `phase5-results/c9-no-tolerance-grep.txt`, with SHA-256.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:30:39Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c9-no-tolerance-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **720 B** |
| Lines | **13 lines** (`wc -l` = 13 = `splitlines()`; newline-terminated) — L1–13 is the whole file |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** |
| MD5 | `7b67fc0f3c21609a779226efeaacb7de` |
| Git blob / commit / mtime / mode | `b191395581c1384684454a8bb4db1d6709346e85` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 3 non-ASCII bytes (U+2014 em dash on L13) |

## L1–13 — verbatim (line number + `|` prefix added only for display)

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

Byte counts (UTF-8, excluding LF): L1 48, L2 173 (4-space indent), L3 83, L4 70, L5 35, L6 0 (blank),
L7 78, L8 87, L9 36, L10 0 (blank), L11 55, L12 7, L13 35 (4-space indent, 3-byte em dash) —
**sum 707 B**; + 13 LF = 720 B = the file size.

The file is the complete criterion-9 evidence artifact: L1–L5 the exact command and header (command
with 4-space indent, GNU grep 3.8 / bash 5.2.15, Debian 12 host, UTC `2026-12-16T18:45:09Z`), L6
blank, L7–L9 the scope note (`test_rust_dsp_cross_language.py` out of scope), L10 blank, L11–L13 the
exit marker (`Exit code: 0 (expected: inverted grep found no matches)`), `Output:`, and the indented
`(no output — empty match set)`.

## Byte-exact verification

A programmatic diff of the 13 quoted lines against the source `splitlines()` confirms **L1–L13 are
byte-exact**, including L2's 4-space indentation of the negated grep command, the two blank lines
L6 and L10, L11's parenthetical, L12 `Output:`, and L13's 4-space-indented `(no output — empty match
set)` with the single U+2014 em dash. Line count confirmed two ways: `wc -l` = 13 and `splitlines()`
= 13 (newline-terminated, so both agree). Content bytes (707) + 13 LF = 720 B, matching `stat`.

## Consistency with existing reports

- Identity (720 B / 13 lines / SHA `a3e5cb74…9e1d` / blob `b191395` / `dfdef82` / mtime
  2026-12-16T18:45:20Z) matches `review-work-p5-c9-approval-status-s26.md:10`,
  `review-work-p5-c9-grep-facts-s26.md:9`, `work-p5-c9-approval-status-s26.md:34`,
  `work-p5-c9-c10-c15-status-fix-s24.md:44`, `work-p5-c9-claims-check-s26.md:13,27`,
  `work-p5-c9-claims-s26.md:22`, `work-p5-c9-criteria-exact-aa-s26.md:55`,
  `work-p5-c9-criteria-exact-ad-s26.md:151`, `work-p5-c9-criteria-exact-ae-s26.md:52`, and
  `work-p5-c9-evidence-claims-s26.md:15`.
- Quoted content matches the prior full 13-line quote in
  `work-p5-c9-evidence-command-lines-aw-s26.md` (byte-for-byte), plus line-level quotes in
  `review-work-p5-c9-grep-facts-s26.md:12` (L11/L12/L13) and
  `work-p5-c9-approval-status-s26.md:34` (header + exit marker + scope note + output). No conflicting
  quote found.
- Context note: four copies of this file exist outside `.git` (live plus three in two nested snapshot
  trees), all 720 B / 13 lines / same SHA (`work-p5-c9-claims-check-s26.md:27`); this report quotes the
  live `phase5-results/` copy. No criterion-status claim is made here.

No discrepancy found.

## Verdict

L1–13 of `phase5-results/c9-no-tolerance-grep.txt` are quoted verbatim above and verified byte-exact.
Source file: 13 lines / 720 B / SHA-256 `a3e5cb74…9e1d` (MD5 `7b67fc0f…dc42`) / blob `b1913955…0e85`,
tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z. This was a read-only quote and identity check
— no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-l1-13-bc-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
