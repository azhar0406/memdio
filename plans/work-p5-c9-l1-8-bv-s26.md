# WORK — L1–8 verbatim of c9-no-tolerance-grep.txt (s26-BV)

**Task:** quote lines 1–8 verbatim of `phase5-results/c9-no-tolerance-grep.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run (the `grep -rnE` command quoted
below is evidence text, not a check executed here).

**Capture:** 2026-12-17T18:41:04Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c9-no-tolerance-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **720 B** |
| Lines | **13 lines** (`wc -l` = 13 = `splitlines()`; newline-terminated) — L1–8 is the header/slice; L9–L13 hold the scope continuation and result |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** |
| MD5 | `7b67fc0f3c21609a779226efeaacb7de` |
| Git blob / commit / mtime / mode | `b191395581c1384684454a8bb4db1d6709346e85` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the file, all in L13 (U+2014 em dash) — L1–8 is pure ASCII |
| Copies | 4 byte-identical copies: the live file plus three snapshot copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L1–8 — verbatim (line number + `|` prefix added only for display)

```
1|Exact command (run from /home/node/work/memdio):
2|    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
3|Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4|Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp: 2026-12-16T18:45:09Z
6|
7|Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
8|supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
```

L1–8 content bytes (UTF-8, excluding LF) sum to **574 B**. L2 uses a 4-space indent; all other lines
in the slice are at column 0. L6 is empty. L1 uses a plain header line; L3–L5 are `Label: value`
metadata; L7–L8 begin the scope note. The slice is pure ASCII (the file's only non-ASCII byte, an
em dash in L13, is outside this slice).

The file is the criterion-9 negative-grep evidence: L1 the exact command's provenance; L2 the
command `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
(4-space indent); L3–L5 tool versions (GNU grep 3.8, Bash 5.2.15), Debian host and UTC stamp
`2026-12-16T18:45:09Z`; L6 blank; L7–L8 the start of the scope note — the file set is verbatim per
`plans/phase5-exit-criteria.md` and the supervisor decision in `decisions.md` (2026-12-13), ending
mid-sentence at `tests/test_rust_dsp_cross_language.py`. Note: the scope note **continues at L9**
(`is out of scope and was not scanned.`), and L11–L13 carry the negated exit 0 and empty output —
these are outside the requested L1–8 slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 8 quoted lines against the source `splitlines()` confirms **L1–L8 are
byte-exact**, including the 4-space indent on L2, the full regular expression with its escaped
`pytest\.approx` and single quotes, the blank L6, and the fixed-column metadata. Line count confirmed
two ways: `wc -l` = 13 and `splitlines()` = 13. L1–8 content = 574 B; the whole file is 13 lines, of
which this task quotes the first 8.

## Consistency with existing reports

- Identity (720 B / 13 lines / SHA `a3e5cb74…9e1d` / MD5 `7b67fc0f…9b7de` / blob `b1913955` /
  `dfdef82` / mtime 2026-12-16T18:45:20Z) matches `review-work-p5-c9-approval-status-s26.md:10`,
  `review-work-p5-c9-claims-s26.md:8`, `review-work-p5-c9-grep-facts-s26.md:9`,
  `work-p5-c9-approval-status-s26.md:34`, `work-p5-c9-claims-s26.md:22`,
  `work-p5-c9-claims-check-s26.md:13,27`, `work-p5-c9-claims-check-fix-s26.md:23,37`, and
  `work-p5-c9-c10-c15-status-fix-s24.md:44`.
- Quoted content matches prior line-level quotes: the criterion-9 command at L2 (criterion 9 proof in
  `plans/phase5-exit-criteria.md`; also `phase5-red-inventory.md` / `phase5-rust-parity-plan.md`), the
  tool versions at L3–L5, and the scope note at L7–L8. The whole-file reports
  `work-p5-c9-l1-13-bc-s26.md` / `-bd-s26.md` / `-bm-s26.md` / `-bo-s26.md` / `-bp-s26.md` /
  `-bu-s26.md` / `-facts-az-s26.md` quote all 13 lines; the same L1–8 slice is quoted in
  `work-p5-c9-l1-8-bh-s26.md` / `-bl-s26.md`. No conflicting quote found.
- Context note: this is the C9 negative-grep evidence — the inverted grep found no tolerance usages
  (`pytest.approx`, `max_diff <`, `1e-N`) in the criterion-9 file set, giving negated exit 0 with an
  empty match set. This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–8 of `phase5-results/c9-no-tolerance-grep.txt` are quoted verbatim above and verified byte-exact.
Source file: 13 lines / 720 B / SHA-256 `a3e5cb74…9e1d` (MD5 `7b67fc0f…9b7de`) / blob
`b1913955…6e85`, tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-l1-8-bv-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
