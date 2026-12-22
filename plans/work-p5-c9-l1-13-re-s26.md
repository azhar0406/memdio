# P5-C9-L1-13-RE-S26 — all 13 lines of `c9-no-tolerance-grep.txt`, verbatim

**Task:** quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded grep was **not** re-run.
**Capture:** 2026-12-18T03:46Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 1. Verdict

`phase5-results/c9-no-tolerance-grep.txt` is **13 lines / 720 bytes**, tracked and clean, SHA-256
`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`. It is a short evidence record, not a log: the criterion-9 no-numeric-tolerance grep command,
the tool and host versions, the UTC stamp, the scope note, the exit code and an empty output block.
Quoted as a block the 13 lines are **719 bytes** at offsets **0–718**: **707 content bytes = 705
characters + 2** (the single U+2014 em dash on L13) plus **12** newlines; the file's 13th newline
terminates L13 and brings the file to 720 B.

Two structural traps are preserved below: **empty lines L6 and L10**, and **4-space indents** on L2
and L13. There are no tabs, no CR bytes and no trailing spaces; the longest line is L2 (173 B).

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size | 720 B |
| Lines | 13 (`wc -l` = 13; final newline present; no CR) |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Git | tracked, clean (`git status --porcelain` empty for this path) |
| Copies on disk | exactly one (`find phase5-results -name c9-no-tolerance-grep.txt` → 1) |
| mtime | `2026-12-16 18:45:20.384127561Z` |
| Own timestamp | `2026-12-16T18:45:09Z` (L5), 11 s before the file mtime |
| Non-ASCII | one character: U+2014 on L13 at byte offset 699 |
| Empty lines | L6, L10 |
| Leading spaces | L2 and L13, 4 each; no other line is indented |
| Trailing spaces / tabs / CR | none / none / none |
| Longest line | L2 = 173 B; then L8 87 B, L3 83 B, L7 78 B |
| Snapshot | in `phase5-results/source-snapshot-final-s24/manifest.json` as 720 B, same digest, origin `untracked` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | whole file, L1–L13 |
| Byte offsets (block) | 0–718 inclusive |
| Block bytes | **719** |
| Content bytes | 707 |
| Characters | 705 |
| Multi-byte excess | +2 (single U+2014 on L13) |
| Newlines inside block | 12 |
| Check | 705 + 2 + 12 = 719 ✅ |
| File bytes incl. L13 terminator | 720 |

## 4. Per-line account (13 rows)

| Line | Chars | Bytes | Byte offsets | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 48 | 48 | 0–47 | 0 | 0 |
| L2 | 173 | 173 | 49–221 | 4 | 0 |
| L3 | 83 | 83 | 223–305 | 0 | 0 |
| L4 | 70 | 70 | 307–376 | 0 | 0 |
| L5 | 35 | 35 | 378–412 | 0 | 0 |
| L6 | 0 | 0 | 414–414 | 0 | 0 |
| L7 | 78 | 78 | 415–492 | 0 | 0 |
| L8 | 87 | 87 | 494–580 | 0 | 0 |
| L9 | 36 | 36 | 582–617 | 0 | 0 |
| L10 | 0 | 0 | 619–619 | 0 | 0 |
| L11 | 55 | 55 | 620–674 | 0 | 0 |
| L12 | 7 | 7 | 676–682 | 0 | 0 |
| L13 | 33 | 35 | 684–718 | 4 | 0 |

Every row was recomputed from the live bytes; the offsets tile the block exactly and every line has
chars = bytes except L13 (33 chars / 35 bytes, the em dash).

## 5. Verbatim block (L1–L13, no prefixes)

The block below is the file's own bytes, unprefixed and unwrapped; the final newline of the file is
outside the block.

```text
Exact command (run from /home/node/work/memdio):
    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
is out of scope and was not scanned.

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

## 6. Content walkthrough

- **L1** — `Exact command (run from /home/node/work/memdio):`.
- **L2** — the command itself, indented 4 spaces: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'` over the
  four-path criterion-9 set (`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`,
  `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`).
- **L3–L4** — tool/host provenance: `grep (GNU grep) 3.8`, `GNU bash 5.2.15(1)-release`, Debian
  GNU/Linux 12 bookworm, kernel `7.0.0-38-generic`, x86_64.
- **L5** — `UTC timestamp: 2026-12-16T18:45:09Z`.
- **L6** — empty.
- **L7–L9** — scope note: the verbatim criterion-9 file set per the exit criteria and the
  2026-12-13 supervisor decision, with `tests/test_rust_dsp_cross_language.py` out of scope and not
  scanned.
- **L10** — empty.
- **L11** — `Exit code: 0 (expected: inverted grep found no matches)`.
- **L12** — `Output:`.
- **L13** — 4-space-indented `(no output — empty match set)`; the em dash is the file's only
  non-ASCII byte.

## 7. Consistency with earlier reproductions

A scan of every fenced block in `plans/work-p5-c9-l1-13-*.md` against the joined 13 lines finds **39
fenced reproductions** — **32 exact** at 719 B and **7 display-prefixed** (`N|` labels that strip
back to the same 719 B; 749 B with the labels, i.e. +30 bytes of `N|` prefixes over 13 lines). Seven
further reports present the record without a fenced byte block and are not counted. All 39 fenced
copies agree with the live bytes.

| Record | Live check |
|---|---|
| `work-p5-c9-l1-13-bo-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-bp-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-bu-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-bw-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-cb-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-cc-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-cf-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-cz-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-de-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-dh-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-dt-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-ea-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-ee-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-eo-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-facts-az-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-ff-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-gh-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-hj-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-if-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-ih-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-il-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-in-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-iu-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-ix-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-jg-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-jl-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-jn-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-js-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-jx-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-jz-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-ku-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-lm-s26.md` | ✅ 719 B, byte-identical |
| `work-p5-c9-l1-13-bc-s26.md` | ⚠️ display-prefixed `N\|`: 749 B = 719 + 30 label overhead |
| `work-p5-c9-l1-13-cw-s26.md` | ⚠️ display-prefixed `N\|`: 749 B = 719 + 30 label overhead |
| `work-p5-c9-l1-13-db-s26.md` | ⚠️ display-prefixed `N\|`: 749 B = 719 + 30 label overhead |
| `work-p5-c9-l1-13-ib-s26.md` | ⚠️ display-prefixed `N\|`: 749 B = 719 + 30 label overhead |
| `work-p5-c9-l1-13-iq-s26.md` | ⚠️ display-prefixed `N\|`: 749 B = 719 + 30 label overhead |
| `work-p5-c9-l1-13-kb-s26.md` | ⚠️ display-prefixed `N\|`: 749 B = 719 + 30 label overhead |
| `work-p5-c9-l1-13-lj-s26.md` | ⚠️ display-prefixed `N\|`: 749 B = 719 + 30 label overhead |
| `work-p5-c9-l1-13-bd-s26.md` | ⚠️ presentation without a fenced byte block; all 13 lines match |
| `work-p5-c9-l1-13-bm-s26.md` | ⚠️ presentation without a fenced byte block; all 13 lines match |
| `work-p5-c9-l1-13-fa-s26.md` | ⚠️ presentation without a fenced byte block; all 13 lines match |
| `work-p5-c9-l1-13-hv-s26.md` | ⚠️ presentation without a fenced byte block; all 13 lines match |
| `work-p5-c9-l1-13-jv-s26.md` | ⚠️ presentation without a fenced byte block; all 13 lines match |
| `work-p5-c9-l1-13-qt-s26.md` | ⚠️ presentation without a fenced byte block; all 13 lines match |
| `work-p5-c9-l1-13-qv-s26.md` | ⚠️ presentation without a fenced byte block; all 13 lines match |

## 8. Cross-checks

| Cited record | Claim | Live check |
|---|---|---|
| `plans/phase5-exit-criteria.md:13` (criterion 9) | the same `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'` over `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`, exits 0, local-only | ✅ L2 carries that exact pattern and the same four-path set; L11 records exit 0 and L13 records an empty match set |
| `decisions.md:163–164` (supervisor decision 2026-12-13) | the criterion-9 grep runs on its verbatim file set only; `tests/test_rust_dsp_cross_language.py` is out of scope | ✅ L7–L9 restate the same scope and the exclusion |
| `phase5-results/INDEX.md:19` (row 9) | `c9-no-tolerance-grep.txt`, **PRESENT, NOT ACCEPTANCE-GRADE**; "its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed." | ⚠️ stale against this content: L2 **is** the criterion-9 form with the inverted `!` and the correct four-path set, and the snapshot captured at 2026-12-17T07:51:12Z already carries this same 720 B / `a3e5cb748619` file. The row was not re-scored here (read-only); it is reported as a register discrepancy, not corrected |
| `phase5-results/source-snapshot-final-s24/manifest.json` | snapshot membership of this path | ✅ entry present: 720 B, same digest, origin `untracked` |

## 9. Read-only statement

This report is `plans/work-p5-c9-l1-13-re-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `hash-object`, `status`,
`rev-parse`). No cargo, pytest, grep evidence run or benchmark command was executed; the recorded
`grep` was quoted, not re-run.
