# P5-C6-L1-24-EW-S26 — all 24 lines of `c6-loader-pipeline-parity-s24.txt`, verbatim

**Task:** quote all 24 lines of `c6-loader-pipeline-parity-s24.txt` verbatim.
**Answer:** the file is **exactly 24 newline-terminated lines**, so the whole file is quoted below: a
**1,894-byte** block at byte offsets **0–1,893**, made of **1,871 content bytes = 1,871 characters**
(the file is pure ASCII) plus **23** newlines; the 24th newline sits at byte **1,894**, making
**1,895 B**. The content is the criterion-6 **loader-pipeline parity** record for one required-native
pytest run: the command, cwd, UTC window, recorded HEAD and snapshot-manifest digest, Python and
pytest versions, host, the full test output (pytest-asyncio warning, progress line, `12 passed in
11.59s`), and the `exit code: 0` plus `0 skipped, 0 failed` summary.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded pytest run was **not** re-executed; its results are quoted as record-level values and
cross-checked statically.
**Capture:** **2026-12-17T21:58Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c6-loader-pipeline-parity-s24.txt`. The
snapshot trees tell a clean story about its age:

| Path | Size / lines | SHA-256 | Role |
|---|---:|---|---|
| **`phase5-results/c6-loader-pipeline-parity-s24.txt`** | **1,895 B / 24** | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** | **the target** (born 2026-12-17 07:15:00Z) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` | 1,895 B / 24 | `f157e654…` | final-s24 copy (captured 07:51:12Z), byte-identical |
| stable-s24 tree | — | — | **no copy**: that snapshot was captured `04:34:00Z`, 2 h 41 min before the file existed |

The final-s24 manifest lists the path pair once (`size: 1895`, `origin: untracked`), the stable-s24
manifest lists nothing for this name. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | **1,895 bytes** (`wc -c` = `stat` size) |
| Lines | **24** (`wc -l` = 24; 24 LF; L24 terminated; 0 CR) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-17 07:15:00.088089558Z` / `2026-12-17 07:15:00.089089558Z` / `644` |
| Charset | **pure ASCII** — the whole file is 1,871 bytes = 1,871 characters |
| Blanks | **L14** and **L22** (both 0 B) |
| Leading spaces | **2** on L18 only; the other 23 lines start at column 0 |
| Trailing spaces / tabs / CR | none / none / none |
| Longest line | **369 B (L17)**, the second pytest-asyncio warning line |
| Layout | L1–L3 banner and title; L4–L13 header fields; L14 blank; L15 output banner; L16–L20 test output; L21 closing banner; L22 blank; L23–L24 exit and summary |

Arithmetic that closes: **1,871 content bytes = 1,871 characters** (pure ASCII) and **1,871 + 24 =
1,895 B** for the file; the fenced block below is **1,871 + 23 = 1,894 B** because it excludes the
final LF at byte 1,894.

## 2. All 24 lines, verbatim (byte-exact block)

Line numbers are 1 through 24; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
================================================================================
Criterion 6 evidence: loader pipeline parity passes in required native parity mode
================================================================================
Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
Working directory        : /home/node/work/memdio
UTC start                : 2026-12-17T07:14:38Z
UTC end                  : 2026-12-17T07:14:50Z
HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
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

## 3. Line map

- **L1/L3** the 80-character `=` banners; **L2** `Criterion 6 evidence: loader pipeline parity passes in required native parity mode`.
- **L4** `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`.
- **L5** `Working directory        : /home/node/work/memdio`.
- **L6–L7** `UTC start : 2026-12-17T07:14:38Z` and `UTC end : 2026-12-17T07:14:50Z`.
- **L8** `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
- **L9** `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- **L10–L12** Python 3.11.2, pytest 9.2.0, Debian GNU/Linux 12 (bookworm).
- **L13** the full `uname` line (`Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP … x86_64 GNU/Linux`).
- **L14** blank.
- **L15** `============================= FULL TEST OUTPUT =============================`.
- **L16** the `PytestDeprecationWarning` opening line naming `pytest_asyncio/plugin.py:306`; **L17** its 369-B continuation (longest line).
- **L18** `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`, indented 2 spaces.
- **L19** twelve dots, padding, `[100%]`; **L20** `12 passed in 11.59s`.
- **L21** `=========================== END FULL TEST OUTPUT ===========================`.
- **L22** blank.
- **L23** `Exit code: 0`; **L24** `Skip/failure check       : 0 skipped, 0 failed`.

## 4. Per-line measurements (L1–L24)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 80 | 80 | 0–79 | 0 | 0 |
| L2 | 82 | 82 | 81–162 | 0 | 0 |
| L3 | 80 | 80 | 164–243 | 0 | 0 |
| L4 | 117 | 117 | 245–361 | 0 | 0 |
| L5 | 49 | 49 | 363–411 | 0 | 0 |
| L6 | 47 | 47 | 413–459 | 0 | 0 |
| L7 | 47 | 47 | 461–507 | 0 | 0 |
| L8 | 67 | 67 | 509–575 | 0 | 0 |
| L9 | 91 | 91 | 577–667 | 0 | 0 |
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

Span **bytes 0–1,893 = 1,894 bytes**; the fenced block is the same **1,894 bytes**, made of
**1,871 content bytes = 1,871 characters** plus **23** newlines. L24 ends at byte 1,893; its LF sits
at **1,894**, the file's last byte (hence 1,895 B). Every line has equal char and byte counts (pure
ASCII); only L18 is indented, L14 and L22 are empty, and no line has trailing whitespace.

## 5. What the file records, and what reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L2 criterion 6 | ✅ `plans/phase5-exit-criteria.md:10` carries criterion 6, the loader contract |
| L4 command | ✅ criterion 6 is `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0; L4 adds the local `.venv/bin/python` prefix |
| L5 cwd | ✅ `/home/node/work/memdio`, and `tests/test_loader_pipeline_parity.py` exists there |
| L6–L7 UTC window | ✅ record-level 12-second run `07:14:38Z`–`07:14:50Z`; the file was born `07:15:00.088Z`, 10 s later |
| L8 HEAD | ✅ `64fae9be3e4e…` is an ancestor of the current HEAD (`git merge-base --is-ancestor` exits 0) and is the base commit recorded by both snapshots |
| L9 snapshot manifest digest | ✅ live `phase5-results/source-snapshot-s24/manifest.json` hashes to `dbaf5a1d…` and `sha256sum -c manifest.sha256` reports `OK`; the final-s24 manifest is `b3944c7e…`, so the record cites the stable-s24 manifest, the only one that existed at 07:14 |
| L10–L12 versions | ✅ live `.venv` reports Python **3.11.2** and pytest **9.2.0**; `/etc/os-release` is Debian GNU/Linux 12 (bookworm) |
| L13 uname | ✅ live `uname -a` is byte-for-byte the same string, kernel `7.0.0-38-generic` with the `#38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026` build stamp |
| L16–L18 warning | ✅ reproducible statically: `pyproject.toml` sets `asyncio_mode = "auto"` but no `asyncio_default_fixture_loop_scope`, and `pytest_asyncio/plugin.py:306` is exactly the quoted `warnings.warn(...)` call (`_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` is defined at `:277`) |
| L19 progress | ✅ the recorded line has **12** dots |
| L20 `12 passed` | ✅ `tests/test_loader_pipeline_parity.py` defines **12** `def test_` functions |
| L23–L24 result | ✅ `exit code: 0` and `0 skipped, 0 failed` match criterion 6's exit-0 requirement |
| Snapshot copy | ✅ the final-s24 tree copy has the same SHA-256 and size; the stable snapshot predates the file, hence no copy there |

## 6. Byte-exactness traps

- **The file is exactly 24 lines.** There is no partial window; dropping the blank L14 or L22 changes
  both the line count and the 1,871-B content.
- **The warning spans three lines plus no blank** (L16, L17, L18); re-wrapping L17 (369 B) or joining
  it to L18 breaks the byte count.
- **L18 alone is indented 2 spaces**; that indentation is payload.
- **L1/L3/L15/L21 are literal `=` banner lines**, not Markdown rules; their exact lengths differ.
- **L19's dots are exactly 12** literal `.` characters, not an ellipsis.
- **Pure ASCII throughout**, so bytes = chars on every line.
- **The header fields use padded labels** (`Command                  : …`, `Skip/failure check       : …`);
  collapsing the padding is byte-visible.
- **No trailing whitespace, tabs or CR**; `cat -A` shows only `$` end-of-line markers.
- **The final LF at byte 1,894** is not part of the fenced block; the file still ends with it.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c6*.md` against the whole file finds **19 block
reproductions** — **16 exact** and **3 display-prefixed** (`N|` labels that strip back to the same
1,894 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c6-evidence-command-lines-av-s26.md` | all 24 lines | ✅ 1,894 B, byte-identical |
| `work-p5-c6-l1-24-bd-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-bj-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-bp-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-bt-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-cb-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-cf-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-cp-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-cu-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-cv-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-cz-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-db-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-dh-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-dk-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-dp-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-dt-s26.md` | all 24 lines | ✅ 1,894 B |
| `work-p5-c6-l1-24-bk-s26.md` | all 24 lines | ⚠️ display-prefixed `N|`: 1,957 B = 1,894 + 63 label overhead; strips to 1,894 B |
| `work-p5-c6-l1-24-ct-s26.md` | all 24 lines | ⚠️ display-prefixed `N|`: 1,957 B, same overhead |
| `work-p5-c6-l1-24-em-s26.md` | all 24 lines | ⚠️ display-prefixed `N|`: 1,957 B, same overhead |
| `plans/phase5-exit-criteria.md:10` | criterion 6 | ✅ same test file, `MEMDIO_PARITY_REQUIRE=1`, `exits 0` |
| `phase5-results/INDEX.md:16` (row 6) | `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16), **PENDING** | ⚠️ the row describes a different 16-file contract matrix and still says PENDING, while this single `-s24` record is present and passing; the naming schemes do not match |
| Snapshot manifests | final-s24 lists the file (`size: 1895`, `f157e654…`); stable-s24 has no entry | ✅ consistent with the file's 07:15 birth between the two captures |

No checked record gives a different text, size or digest for the 24 lines. The only deltas are the
three presentation prefixes and the stale INDEX row.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `grep -n`, `uname -a`,
  `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`, `git status --porcelain`,
  `git ls-files`, `git ls-tree`, `git rev-parse`, `git log`, `git show -s`, `git merge-base
  --is-ancestor`, `sha256sum -c manifest.sha256` in both snapshot directories, plus a
  `.venv/bin/python` pass that split the file on `\n` (24 parts), computed per-line chars/bytes/
  offsets/leading/trailing spaces, the blank/CR/tab/ASCII censuses, the sums (1,871 + 24 = 1,895;
  1,871 + 23 = 1,894), the dot and `def test_` counts, and extraction/re-comparison of every fenced
  block in `plans/*c6*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with all
  24 lines (1,894 bytes); it was not retyped.
- No pytest run, build, benchmark or gate was executed; the snapshot checks were the shipped
  read-only verifiers (`sha256sum -c`).

Only `plans/work-p5-c6-l1-24-ew-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-24-ew-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:58Z; sizes, hashes, offsets and Git states are capture-time.*
