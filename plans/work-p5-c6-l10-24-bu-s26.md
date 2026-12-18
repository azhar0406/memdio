# P5-C6-L10-24-BU-S26 — L10–24 of `c6-loader-pipeline-parity-s24.txt`, verbatim

**Task:** quote lines 10–24 verbatim of `c6-loader-pipeline-parity-s24.txt` (L24 is the file's last line, so the
window runs from the `Python` version line to the `Skip/failure check` line).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call, and **no pytest run** — the loader
pipeline run was not re-executed.
**Capture:** **2026-12-17T18:34Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the **worktree** file is
**`phase5-results/c6-loader-pipeline-parity-s24.txt`**. `find` returns exactly two paths: the worktree file and the
final-snapshot tree copy `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt`,
which is **byte-identical** (`cmp`). The final-s24 manifest (1,542 entries) lists the path once at 1,895 B /
`f157e654…`; the stable-s24 manifest (691 entries) has **no** entry, because the file was written at
**07:15:00Z**, before the final freeze but after the stable snapshot's own capture — and that stable snapshot is
exactly the one this record names on L9 (`Snapshot manifest sha256 : dbaf5a1d…cd91`, verified in §5). No file was
created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | **1,895 bytes** |
| Lines | **24** (24 LF, 0 CR, final `\n` present — `split(b"\n")` gives 25 parts with an empty tail) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| birth / mtime / mode | `2026-12-17 07:15:00.088089558Z` / `2026-12-17 07:15:00.089089558Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII | **none — the whole file is pure ASCII**, so chars = bytes on every line of the window |

Birth and mtime differ by one millisecond in the same second, so the record was written once and not touched
afterwards; the frozen final-snapshot copy confirms it.

## 2. L10–24, verbatim (byte-exact block)

```
Python                   : Python 3.11.2
Pytest                   : pytest 9.2.0
Host OS                  : Debian GNU/Linux 12 (bookworm)
Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux

============================= FULL TEST OUTPUT =============================
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".
  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 11.59s
=========================== END FULL TEST OUTPUT ===========================

Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```

Line map — the window is the **tail of the header block plus the whole captured test output and verdict**:

- **L10–L13** the last four header fields: `Python`, `Pytest`, `Host OS` and `Host/uname`.
- **L14** empty separator.
- **L15** the `FULL TEST OUTPUT` banner.
- **L16–L18** the merged pytest warning: the `pytest_asyncio/plugin.py:306:` deprecation line, its 369-byte
  continuation paragraph, and the 2-space-indented `warnings.warn(…)` source line.
- **L19** the progress line: **12 dots**, padding, `[100%]`.
- **L20** the summary `12 passed in 11.59s`.
- **L21** the `END FULL TEST OUTPUT` banner.
- **L22** empty separator.
- **L23–L24** the verdict lines: `Exit code: 0` and `Skip/failure check       : 0 skipped, 0 failed`.

The window ends at end-of-file. Above it, **L1/L3** are 80-`=` rules around the title (L2), and **L4–L9** carry the
command (`.venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` under `MEMDIO_PARITY_REQUIRE=1`), the
working directory, the UTC start/end stamps (`07:14:38Z`/`07:14:50Z`), the capture-time HEAD `64fae9be…`, and the
snapshot manifest digest.

## 3. Per-line measurements (L10–L24)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L10 | 40 | 40 | 669–708 | 0 | 0 |
| L11 | 39 | 39 | 710–748 | 0 | 0 |
| L12 | 57 | 57 | 750–806 | 0 | 0 |
| L13 | 137 | 137 | 808–944 | 0 | 0 |
| L14 | 0 | 0 | 946–946 | 0 | 0 |
| L15 | 76 | 76 | 947–1,022 | 0 | 0 |
| L16 | 185 | 185 | 1,024–1,208 | 0 | 0 |
| L17 | 369 | 369 | 1,210–1,578 | 0 | 0 |
| L18 | 76 | 76 | 1,580–1,655 | 2 | 0 |
| L19 | 79 | 79 | 1,657–1,735 | 0 | 0 |
| L20 | 19 | 19 | 1,737–1,755 | 0 | 0 |
| L21 | 76 | 76 | 1,757–1,832 | 0 | 0 |
| L22 | 0 | 0 | 1,834–1,834 | 0 | 0 |
| L23 | 12 | 12 | 1,835–1,846 | 0 | 0 |
| L24 | 46 | 46 | 1,848–1,893 | 0 | 0 |

Span **bytes 669–1,893 = 1,225 bytes** (the fifteen lines joined by fourteen newlines); the L24-terminating
newline is byte **1,894**, which is the file's last byte (size 1,895 = 0-based offsets 0–1,894). The window is
**1,211 content bytes + 14 newline bytes = 1,225 bytes**, and because the file is pure ASCII the character
count equals the byte count. **L14 and L22 are the only empty lines**, **no line has trailing whitespace**, and the
only leading indentation is the two spaces on **L18** (`  warnings.warn(…)`); everything else starts at column 0.

## 4. Byte-exactness traps

- **L10–L13 and L24 share a 25-column label field**: the label is padded with spaces so the colon lands at index
  **25** and the value starts at index 27. That means `Python` + **19** spaces, `Pytest` + 19, `Host OS` + 18,
  `Host/uname` + 15, and `Skip/failure check` + 7 — five different padding widths for the same visual column.
- **L13 is the densest header line** (137 B): it contains the host token `a7yr9xquq7`, the kernel
  `7.0.0-38-generic`, a **mid-line `#38-Ubuntu`** (a `#` that is kernel-build content, not a comment marker),
  `PREEMPT_DYNAMIC`, a **double space** in `Fri Sep  4`, and the trailing `x86_64 GNU/Linux`. The uname string
  must be quoted as-is, without a hostname completion.
- **L16 is 185 bytes and contains literal double quotes** around `asyncio_default_fixture_loop_scope`; it also
  embeds an absolute venv path with a `:306:` line number.
- **L17 is 369 bytes and is not wrapped**: it names the future default (`"function"` scope) and ends with the
  five-quoted-scope list `"function", "class", "module", "package", "session".` — note the **colon before the
  list** (`scopes are:`) and the final full stop *after* the closing quote.
- **L18 begins with exactly two spaces** — it is pytest's indented source echo
  (`warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`), not a top-level line.
- **L19 is mostly padding**: **12** `.` then **61** spaces then `[100%]` = 79 bytes. The dot count equals the pass
  count, so trimming the spaces or the dots breaks the record.
- **L15 and L21 are different banners of the same width (76 B)**: `FULL TEST OUTPUT` is framed by **29** `=` on
  each side (29 + 18 + 29), while `END FULL TEST OUTPUT` is framed by **27** (27 + 22 + 27). Neither is an
  80-byte rule like L1/L3.
- **L20's duration is `11.59s`** — this is the loader pipeline run; the c3 parity record shows `1.29s` and the c8
  green record has its own timings. Those numbers belong to different runs and must not be "corrected" to match.
- **L23 is exactly `Exit code: 0`** (no trailing text, no `#` prefix, lower-case `code`), and **L24 is the only
  line with two numbers on it** (`0 skipped, 0 failed`) — the comma matters.
- **L9 (just above the window) has a space before its colon** (`Snapshot manifest sha256 : …`), unlike L10–L13:
  the header mixes both alignment styles within four lines.

## 5. What the window asserts, and which parts reproduce read-only

| Claim (line) | Live read-only check |
|---|---|
| Snapshot manifest digest on L9 is `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | ✅ **exactly** the live `sha256sum` of `phase5-results/source-snapshot-s24/manifest.json`, i.e. the record names the stable-s24 snapshot (the final-s24 manifest is a different digest, `b3944c7e…`) |
| `Python 3.11.2` (L10), `pytest 9.2.0` (L11), Debian 12 (L12) | recorded values; they match the paired c3 record captured minutes earlier on the same host (Python 3.11.2, same kernel/uname string) |
| Warning text (L16–L18) | ✅ internally exact: L16 is the same **185-byte** `plugin.py:306:` deprecation line that appears in the c3 record, and the paragraph on L17 is the older pytest-asyncio wording (it lists the five valid scopes) — the two files' warnings differ in length (369 vs 429 B), so they are **not** interchangeable |
| 12 progress dots (L19) and `12 passed in 11.59s` (L20) | ✅ the dot count equals the reported pass count; the widths re-add exactly (12 + 61 + 6 = 79) |
| `Exit code: 0` (L23) and `0 skipped, 0 failed` (L24) | recorded verdict; **not re-executed** — no pytest, cargo or loader run was performed here |
| Banner geometry (L15/L21) | ✅ arithmetic exact: 29 + 18 + 29 = 76 and 27 + 22 + 27 = 76 |

So the *environment* claims (manifest digest, host, versions) still verify, and the *output* geometry is
self-consistent; only the run itself is taken on the record's word.

## 6. What the window is (and what it is not)

It is the **result half** of the criterion-6 evidence: the final header fields, the complete captured pytest
output (warning + progress + summary), and the two verdict lines — 12 passed, exit 0, nothing skipped or failed.

It is **not** the invocation. L4's command line (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_loader_pipeline_parity.py`), the working directory (L5), the UTC window (L6–L7), the capture-time HEAD
`64fae9b` (L8) and the snapshot digest (L9) all sit **above** the window; L1–L3 are the title block. The window
contains no command, no timestamp and no hash of its own, so it cannot by itself tie the output to a revision —
that binding is in L4–L9.

Criterion 6 itself is `plans/phase5-exit-criteria.md:10`, tagged **Local-only**: `MEMDIO_PARITY_REQUIRE=1 pytest
-q tests/test_loader_pipeline_parity.py` exits 0. The window supplies the `12 passed` summary and the `Exit code:
0` line; it does not re-run the gate.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c6-l10-24-bb-s26.md`, `-bi-s26.md`, `-bm-s26.md`, `-bq-s26.md` | the same 15 lines quoted | ✅ byte-for-byte the same content in all four (they are bare quotes; this report adds the measurements) |
| `work-p5-c6-l1-24-bd-s26.md` | the whole 24-line file, 1,895 B / 24 lines / sha `f157e654…08c0`, 12 passed in 11.59s, exit 0, 0 skipped / 0 failed | ✅ identical; this window is its L10–L24 slice |
| `work-p5-c6-l1-9-be-s26.md`, `-bn-s26.md`, `-bo-s26.md`, `-br-s26.md` | the L1–L9 header quote | ✅ non-overlapping; L10 here is the first line after them |
| `work-p5-c6-l14-24-bh-s26.md`, `-bl-s26.md`, `-bo-s26.md`, `-bs-s26.md` | overlapping L14–L24 quotes | ✅ same lines at the overlap |
| `work-p5-c6-footer-j-s26.md:28–33,37–46` | L19 = 12 dots + padding + `[100%]` (`tr -cd '.'` = 12); L20 = `12 passed in 11.59s`; L23 = `Exit code: 0`; L24 = `Skip/failure check       : 0 skipped, 0 failed`; L22 blank separator | ✅ every item matches; the dot count is confirmed independently here (12 + 61 + 6 = 79) |
| `plans/work-p5-c6-evidence-exit-lines-ao-s26.md` | exit/skip lines at L23–L24 | ✅ |
| `review-work-p5-c6-approval-status-s26.md:12` | 1,895 B, sha `f157e654…`, tracked-clean, 12 passed / exit 0 at the older `64fae9b` | ✅ |
| `review-work-p5-c6-evidence-exist-check-s26.md:7–8` | 1,895 B / 24 lines / same sha / blob `cbcc1814…` / mode 644 / mtime 07:15:00Z / pure ASCII / 0 CRLF; exactly **2** copies (live + final tree); final manifest one row; s24 manifest 691 entries with **no** C6 row and manifest sha `dbaf5a1d…cd91` matching evidence line 9 | ✅ all reproduced, including the two-copy count and the L9 digest |
| `review-work-p5-c6-evidence-exist-s26.md:13–14` | 1,895 B / 24 lines / same sha / blob | ✅ |
| `review-work-p5-c6-exit-claims-check-s26.md:8`, `exit-claims-s26.md:12–13` | 1,895 B, same sha, tracked-clean | ✅ |
| `review-work-p5-c6-exit-verify-s26.md:11` | command, HEAD `64fae9b`, Python 3.11.2, pytest 9.2.0, Debian 12, `12 passed` | ✅ |
| `review-work-p5-c6-files-s26.md:15–16` | same identity; final-snapshot copy byte-identical; 12 passed / exit 0 / 0 skipped | ✅ |
| `plans/review-work-p5-c4567-recheck-fix-s26.md:16` | C6 evidence 1,895 B with sha `f157e654…` | ✅ |
| `phase5-results/INDEX.md:16` (row 6) | names `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) and marks the row **PENDING** | ⚠️ observation only: the row describes a 16-file CI matrix and does not name this `c6-loader-pipeline-parity-s24.txt` artifact (INDEX rows are known-stale elsewhere); no edit made |

No record states a different size, line count or hash for this path.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`, `git log -1`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 25 parts), offset arithmetic, run-length counts of spaces
  and `=` (label field 25, L19's 61 spaces, the 29/29 and 27/27 banner frames), a per-line codepoint census, a JSON
  manifest lookup, and `sha256sum` of both snapshot manifests, with `.venv/bin/python` and coreutils.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live L10–L24
  (1,225 bytes, including the two empty lines, the 2-space indent on L18, the 369-byte warning paragraph, the
  12 dots and 61 spaces on L19 and the padded colon on L24); it was not retyped.
- No test, build, benchmark or gate was run; the loader pipeline run (`12 passed in 11.59s`, exit 0) was **not**
  re-executed.

Only `plans/work-p5-c6-l10-24-bu-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l10-24-bu-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:34Z; sizes, hashes, offsets and Git states are capture-time.*