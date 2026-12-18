# P5-C9-L1-13-BO-S26 — all 13 lines of `c9-no-tolerance-grep.txt`, verbatim

**Task:** quote all 13 lines of `c9-no-tolerance-grep.txt` verbatim (the file is exactly 13 lines, so this is
the whole file).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call. The recorded grep was **not**
re-executed.
**Capture:** **2026-12-17T18:13Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the unique live file is
**`phase5-results/c9-no-tolerance-grep.txt`** (criterion-9 evidence). `find` returns **four** paths: the
worktree file plus three snapshot copies (`phase5-results/source-snapshot-final-s24/tree/…`,
`…/source-snapshot-s24/tree/…`, and the nested stable copy inside final-s24), all **byte-identical**
(`cmp`). The stable-s24 manifest (691 entries) lists the path once and the final-s24 manifest (1,542 entries)
lists it twice (worktree path + nested stable copy), all at 720 B / `a3e5cb748619…` / mode `0o644` / origin
`untracked`. `untracked` is capture-time state — the file is tracked now (single `dfdef82` add). No file was
created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size | **720 bytes** |
| Lines | **13** (13 LF, 0 CR, final `\n` present — `split(b"\n")` gives 14 parts with an empty tail) |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** |
| MD5 | `7b67fc0f3c21609a779226efeaacb7de` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `b191395581c1384684454a8bb4db1d6709346e85` |
| birth / mtime / mode | `2026-12-16 18:17:39.390048359Z` / `2026-12-16 18:45:20.384127561Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII | exactly **1** code point: one `—` U+2014 on **L13** (3 UTF-8 bytes, i.e. +2 over ASCII) |

## 2. All 13 lines, verbatim (byte-exact block)

```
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

The thirteen lines joined by twelve newlines are **719 bytes**; the file adds the newline that terminates L13,
giving **720**. The block above reproduces the lines exactly and therefore ends without a visible final
newline — the file's terminating `\n` is the only byte not representable inside a fence.

Line map:

- **L1** command label (`Exact command (run from /home/node/work/memdio):`) — states the working directory.
- **L2** the **inverted** extended grep, four-space indented, verbatim as run.
- **L3** tool versions: `grep (GNU grep) 3.8` and `GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`.
- **L4** host OS: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.
- **L5** UTC timestamp `2026-12-16T18:45:09Z`.
- **L6** empty line.
- **L7–L9** the scope statement, wrapped over three lines and ending in a full stop on L9.
- **L10** empty line.
- **L11** `Exit code: 0 (expected: inverted grep found no matches)`.
- **L12** `Output:`.
- **L13** the recorded output, four-space indented: `(no output — empty match set)`.

## 3. Per-line measurements (L1–L13)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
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

Span **bytes 0–718 = 719 bytes** (the thirteen lines joined by twelve newlines); the L13-terminating
newline is byte **719**, which is the file's last byte (size 720 = 0-based offsets 0–719). Only **L2** and
**L13** are indented (exactly four spaces each) and **L13** is the only line whose chars (33) differ from its
bytes (35). **No line has trailing whitespace**, and only L6/L10 are empty.

## 4. Byte-exactness traps

- **L2 contains the sharpest characters in the file** and they are all content:
  - the leading **`!`** (inverted match) after four spaces — drop it and the command means the opposite;
  - `pytest\.approx` keeps a **literal backslash** before the dot (an ERE escape inside single quotes);
  - two **`|`** alternation bars separating `pytest\.approx`, `max_diff *<` and `1e-[0-9]`;
  - `max_diff *<` has a **space then `*`** (zero-or-more spaces) then `<`;
  - `1e-[0-9]` is a character class, not a number;
  - file globs `tests/test_*parity*.py` and the literal paths `tests/test_codec_parity_matrix.py`,
    `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`.
  Because L2 holds `|`, any **Markdown-table** rendering of this line must escape the bars as `\|`, which is a
  rendering convention, **not** the file's bytes — this report therefore quotes the file in a plain fence and
  keeps L2 unescaped there.
- **L13 is not an empty line.** It is four spaces then `(no output — empty match set)` with an em dash
  U+2014 between two spaces. The parenthetical is prose that stands in for the empty match set; replacing it
  with a blank line, or with `-`/`–`, breaks both the byte count and the meaning.
- **L6 and L10 are completely empty**, and they are the only two blank lines; they separate the header block,
  the scope note and the result block.
- **The scope sentence is wrapped mid-clause**: L7 ends with `… and the`, L8 starts at **column 0** with
  `supervisor decision …`, and L9 ends `is out of scope and was not scanned.` Quoting only L7 or reflowing the
  three lines destroys the wrap.
- **L3 contains parentheses and a semicolon**: `5.2.15(1)-release` (verbatim bash version string) and
  `3.8;` before `GNU bash`.
- **L4's kernel token is abbreviated**: `Linux 7.0.0-38-generic x86_64` — no hostname and no `#38-Ubuntu SMP`
  build string (unlike the `uname -a` lines in other evidence files); it must not be "completed".
- **L5 is 11 seconds earlier than the file's mtime** (`18:45:09Z` recorded vs `18:45:20.384Z` written): the
  stamp is the capture time, not the write time.
- **L11 states the expectation** (`expected: inverted grep found no matches`) and the exit `0`; both the
  number and the parenthetical are part of the record.

## 5. What the file is (and what it is not)

It is the **criterion-9 local evidence record**: the exact inverted zero-tolerance grep, the tool and host
versions, the UTC stamp, the scoped file set, `Exit code: 0`, and an empty match set. **L2 is byte-identical
to the proof command printed in `plans/phase5-exit-criteria.md:13`** (criterion 9, tagged **Local-only**) —
machine-checked as an exact substring; the file's three-line scope note restates the supervisor decision of
2026-12-13 recorded at `decisions.md:161` (the `tests/test_rust_dsp_cross_language.py` `1e-10` divide-by-zero
guard is out of scope and was not scanned).

It is **not** a record of test results (no pytest output, no PASS verdict, no counts), and it does not carry a
`C9-VERDICT` line. It is also **not** acceptance-grade on its own: the grep exits 0 because the match set is
empty, which is exactly what the criterion asks, but the file cannot prove which source revision was scanned
beyond the timestamp. Nothing here was re-executed.

**Observation (not an edit):** `phase5-results/INDEX.md:19` (row 9) still describes this artifact as
`PRESENT, NOT ACCEPTANCE-GRADE` and claims its command is "`grep -r -v ... plans/phase5-exit-criteria.md`" with
"no inverted `!`, wrong file set" and that the file is untracked. Every one of those claims is stale relative
to the live bytes: L2 **does** begin with `!`, it **does** name exactly the criterion-9 file set, and the file
**is** tracked and clean. INDEX rows are known-stale elsewhere in this tree; no edit was made here.

## 6. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c9-l1-13-bm-s26.md` | same file; 13 lines / 720 B / sha `a3e5cb74…` / 1 em dash on L13 (L1–L12 ASCII) | ✅ identical content; that report renders the lines inside a Markdown table, so the two `|` of L2 appear escaped as `\|` there — a table convention, not a different reading |
| `work-p5-c9-l1-13-bc-s26.md:26` | LF-only, 0 tabs, **3 non-ASCII bytes** (the U+2014 on L13) | ✅ same single code point, stated here as 1 code point / 3 UTF-8 bytes |
| `work-p5-c9-l1-13-bd-s26.md` | earlier independent quote of the same 13 lines | ✅ same content |
| `review-work-p5-c9-claims-s26.md:8–9` | 720 B / 13 lines / sha `a3e5cb74…` / blob `b1913955…` / mode 0644 / mtime 18:45:20Z / tracked-clean / 0 CRLF / 3 non-ASCII bytes; 4 copies; manifests 691→1 hit, 1,542→2 hits | ✅ every item reproduced |
| `review-work-p5-c9-grep-facts-s26.md:9` | 720 B / 13 lines / same sha and blob / mode 644 / mtime / tracked-clean / single touch `dfdef82` / LF only / ends with newline | ✅ |
| `review-work-p5-c9-claims-check-s26.md:29` | 720 B / 13 newline-terminated lines / sha / blob | ✅ |
| `review-work-p5-c9-evidence-sha-check-s26.md:9–10` | sha exact; 720 bytes | ✅ |
| `review-work-p5-c9-evidence-size-s26.md:12–14` | exists, tracked-clean, 720 bytes, same sha | ✅ |
| `review-work-p5-c9-approval-status-s26.md:10` | 720 B, mtime 18:45:20Z, tracked | ✅ |
| `review-p5-c9101115-audit-s23.md:5` | evidence-binding review naming this file (with c10/c11/c15) | ✅ path and identity |
| `plans/phase5-ci-evidence-plan.md:32` | criterion 9 `Local-only`; `c9-no-tolerance-grep.txt` = full grep command + empty match set | ✅ exactly L2 + L11–L13 |
| `plans/phase5-exit-criteria.md:13` | criterion 9 proof command and the scope note | ✅ L2 is an exact substring of that line |

No record states a different size, hash or line count for this path.

## 7. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`, `git log -1`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 14 parts), offset arithmetic, a per-line codepoint
  census, a manifest lookup, and the exact-substring comparison of L2 against
  `plans/phase5-exit-criteria.md:13`, with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  thirteen lines (719 bytes, including the four-space indents on L2/L13, the two empty lines, every
  metacharacter on L2 and the em dash on L13); it was not retyped.
- The grep command, the host/tool versions and the timestamps were **read, not re-executed**: no grep was run
  over the repository, so `Exit code: 0` here is the file's recorded value only.

Only `plans/work-p5-c9-l1-13-bo-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-l1-13-bo-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:13Z; sizes, hashes, offsets and Git states are capture-time.*