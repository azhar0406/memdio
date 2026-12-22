# P5-C10-L1-9-BP-S26 — all 9 lines of `c10-no-pymc-grep.txt`, verbatim

**Task:** quote all 9 lines of `c10-no-pymc-grep.txt` verbatim (the file is exactly 9 lines, so this is the
whole file).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call. The only command executed was
the file's own read-only `grep` pipeline, re-run to check that its recorded empty match set still holds (§5).
**Capture:** **2026-12-17T18:17Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the unique live file is **`phase5-results/c10-no-pymc-grep.txt`**
(criterion-10 evidence). `find` returns **four** paths: the worktree file plus three snapshot copies
(`phase5-results/source-snapshot-final-s24/tree/…`, `…/source-snapshot-s24/tree/…`, and the nested stable copy
inside final-s24), all **byte-identical** (`cmp`). The stable-s24 manifest (691 entries) lists the path once
and the final-s24 manifest (1,542 entries) lists it twice, all at 447 B / `311b2b005cb5…` / mode `0o644` /
origin `untracked`. `untracked` is capture-time state — the file is tracked now (single `dfdef82` add). No
file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Size | **447 bytes** |
| Lines | **9** (9 LF, 0 CR, final `\n` present — `split(b"\n")` gives 10 parts with an empty tail) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** |
| MD5 | `51ae4e7121db859b887483d1f63163cc` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` |
| birth / mtime / mode | `2026-12-16 18:20:02.347055176Z` / `2026-12-16 18:45:20.384127561Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII | exactly **1** code point: one `—` U+2014 on **L9** (3 UTF-8 bytes, i.e. +2 over ASCII) |

## 2. All 9 lines, verbatim (byte-exact block)

```
Exact command (run from /home/node/work/memdio):
    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

The nine lines joined by eight newlines are **446 bytes**; the file adds the newline that terminates L9,
giving **447**. The block above reproduces the lines exactly and therefore ends without a visible final
newline — the terminating `\n` is the only byte not representable inside a fence.

Line map:

- **L1** command label (`Exact command (run from /home/node/work/memdio):`) — states the working directory.
- **L2** the inverted grep **pipeline**, four-space indented, verbatim as run.
- **L3** tool versions: `grep (GNU grep) 3.8` and `GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)`.
- **L4** host OS: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.
- **L5** UTC timestamp `2026-12-16T18:45:09Z`.
- **L6** empty line.
- **L7** `Exit code: 0 (expected: inverted grep found no matches)`.
- **L8** `Output:`.
- **L9** the recorded output, four-space indented: `(no output — empty match set)`.

Unlike the 13-line c9 record, this file has **no scope paragraph**: after the header the file goes straight
from the blank L6 to the exit line L7.

## 3. Per-line measurements (L1–L9)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 48 | 48 | 0–47 | 0 | 0 |
| L2 | 105 | 105 | 49–153 | 4 | 0 |
| L3 | 83 | 83 | 155–237 | 0 | 0 |
| L4 | 70 | 70 | 239–308 | 0 | 0 |
| L5 | 35 | 35 | 310–344 | 0 | 0 |
| L6 | 0 | 0 | 346–346 | 0 | 0 |
| L7 | 55 | 55 | 347–401 | 0 | 0 |
| L8 | 7 | 7 | 403–409 | 0 | 0 |
| L9 | 33 | 35 | 411–445 | 4 | 0 |

Span **bytes 0–445 = 446 bytes** (the nine lines joined by eight newlines); the L9-terminating newline is
byte **446**, which is the file's last byte (size 447 = 0-based offsets 0–446). Only **L2** and **L9** are
indented (exactly four spaces each), and **L9** is the only line whose chars (33) differ from its bytes (35).
**No line has trailing whitespace**, and L6 is the only empty line.

## 4. Byte-exactness traps

- **L2 is a two-stage pipeline, not a single grep.** The **`!`** applies to the *pipeline*, the first stage is
  `grep -rn '_PyMC' …`, and the second is **`| grep -v 'DSP'`** — a pipe (not alternation), a `-v`, and the
  quoted literal `DSP`. Drop the filter, the `-v`, or the quotes and the recorded command no longer reproduces.
- **L2's file set is narrower than criterion 9's**: `tests/test_*parity*.py`,
  `tests/test_codec_parity_matrix.py` and **`PARITY.md`** — a Markdown document, not a test module — with no
  `tests/test_codec_determinism.py` and no `memdio-rs/tests/byte_parity.rs`. The two criteria's command lines
  must not be "harmonised".
- **`_PyMC` keeps the leading underscore and the exact mixed case**, inside single quotes.
- **L2 holds a `|`**, so any **Markdown-table** rendering must escape it as `\|`; that escaping is a rendering
  convention, not the file's bytes — this report therefore quotes the file in a plain fence and keeps L2
  unescaped there.
- **L9 is not an empty line.** It is four spaces then `(no output — empty match set)` with an em dash U+2014
  between two spaces. It is prose standing in for the empty match set; substituting a blank line, or `-`/`–`,
  changes both the bytes and the meaning.
- **L6 is completely empty** and sits between the timestamp (L5) and the exit line (L7); with only nine lines,
  there is no room for the scope note a reader familiar with c9 might expect.
- **L3 contains parentheses and a semicolon**: `5.2.15(1)-release` and `3.8;`.
- **L4's kernel token is abbreviated**: `Linux 7.0.0-38-generic x86_64` — no hostname and no `#38-Ubuntu SMP`
  build string.
- **L5 is 11 seconds earlier than the file's mtime** (`18:45:09Z` recorded vs `18:45:20.384Z` written) — the
  stamp is the capture time, not the write time.
- **L7 states the expectation** (`expected: inverted grep found no matches`) alongside the exit `0`; the
  parenthetical is part of the record, and L8's `Output:` label is the only line that ends in a colon before
  the result.

## 5. The recorded empty match set still reproduces

The file records `Exit code: 0` and an empty output. That is not an internal contradiction: the **raw** first
stage is not empty. Re-running the pipeline read-only at capture time:

| Stage | Live result |
|---|---|
| `grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md` | **2 matches, both in `PARITY.md`**: L20, which says `_PyMC` (pointing at `tests/test_rust_dsp_cross_language.py` **L163–171**) "appears only as a DSP-signal cross-check", and L46, the N5 table row naming `_PyMC` a "DSP sub-reference" |
| `… \| grep -v 'DSP'` | **empty output, exit status 1** |
| `! … \| grep -v 'DSP'` | **empty output, exit status 0** — exactly what L7/L9 record |

Both raw hits are dropped because each line contains the literal token `DSP` (in `DSP-signal` and
`DSP sub-reference`); `grep -v` is substring-based and case-sensitive, so the filter is what makes the match
set empty. This agrees with `plans/review-work-p5-c10-c15-verify-s26.md:19` ("the raw grep emits exactly two
`PARITY.md` DSP-only matches (lines 20, 46); the filtered command emits nothing and exits 0"). This was a
read-only re-scan; no test, build or benchmark was run.

## 6. What the file is (and what it is not)

It is the **criterion-10 local evidence record**: the exact inverted pipeline, tool and host versions, the UTC
stamp, `Exit code: 0`, and an empty match set. **L2 is an exact substring of the proof command printed in
`plans/phase5-exit-criteria.md:14`** (criterion 10, tagged **Local-only**), machine-checked with a byte-level
`in` test.

It is **not** a record of test results (no pytest output, no counts, no PASS verdict) and carries no
`C10-VERDICT` line. It cannot by itself show which source revision was scanned beyond the timestamp, and it
says nothing about the two `PARITY.md` hits that the filter removes — a reader who only sees the empty output
would not know they exist, which is why §5 records them.

**Observation (not an edit):** `phase5-results/INDEX.md:20` (row 10) still describes this artifact as
`PRESENT, INCOMPLETE HEADER`, "Untracked", and "Missing tool version/host/UTC header per plan S3". Live, the
file **is** tracked and clean, and L3 (grep 3.8 / bash 5.2.15), L4 (Debian host) and L5 (UTC stamp) supply
exactly the header fields the row says are missing. The row is stale; no edit was made here.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c10-l1-9-bl-s26.md` | same nine lines quoted in a `text` fence | ✅ same content line for line (that report carries no identity table; this one measures it) |
| `work-p5-c10-l1-9-bc-s26.md`, `work-p5-c10-l1-9-bd-s26.md` | earlier independent quotes of the same file | ✅ same lines |
| `review-work-p5-c10-claims-s26.md:8` | 447 B, SHA-256 `311b2b005cb5…`, tracked and clean | ✅ |
| `review-work-p5-c10-exit-facts-s26.md:22–23` | 447 B / 9 lines, same SHA, tracked and clean | ✅ |
| `review-work-p5-c10-header-check-s26.md:9` | 447 B, same SHA, mtime 2026-12-16 18:45, tracked, clean porcelain | ✅ |
| `review-work-p5-c10-header-verify-s26.md:8` | 447 B / 9 lines, LF only, ends with newline, same SHA, mode 644, mtime 18:45:20 | ✅ |
| `review-work-p5-c10-lastline-s26.md:13` | last line is `(no output — empty match set)` with indentation; L7 records exit 0; command matches criterion 10 | ✅ L9/L7 exactly |
| `review-work-p5-c10-lastline-verify-fix-s26.md:12–14` | only top-level `c10*` evidence file; 447 B, nine lines, same SHA, mtime | ✅ `find` shows one worktree file (plus snapshot copies) |
| `review-work-p5-c10-c15-status-s25.md:52` | 447 bytes, clean in the worktree, added by `dfdef82` | ✅ |
| `review-p5-c10-c11-status-recheck-s24.md:12` | 447 B, 18:45Z, records the same | ✅ |
| `review-work-p5-c10-c15-verify-s26.md:19` | criterion at `:14`; two raw `PARITY.md` DSP-only matches (L20, L46); filtered empty, exit 0; 447 B and same SHA | ✅ reproduced in §5 |
| `plans/phase5-ci-evidence-plan.md:33` | criterion 10 `Local-only`; `c10-no-pymc-grep.txt` | ✅ |
| manifests (691 / 1,542) | 447 B, `311b2b005cb5…`, `0o644`, `untracked`; final-s24 also lists the nested stable copy | ✅ both entries |

No record states a different size, hash or line count for this path.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`, `git log -1`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 10 parts), offset arithmetic, a per-line codepoint
  census, a manifest lookup, an exact-substring comparison of L2 against `plans/phase5-exit-criteria.md:14`,
  and one read-only re-run of the file's own grep pipeline (raw / filtered / negated, exit statuses 0, 1, 0),
  with `.venv/bin/python` and GNU grep 3.8 as recorded.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live nine
  lines (446 bytes, including the four-space indents on L2/L9, the single empty L6, the pipeline pipe and
  the em dash on L9); it was not retyped.
- No test, build or benchmark was run; no source file was executed or imported.

Only `plans/work-p5-c10-l1-9-bp-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-l1-9-bp-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:17Z; sizes, hashes, offsets and Git states are capture-time.*