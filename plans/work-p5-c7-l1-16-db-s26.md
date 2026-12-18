# P5-C7-L1-16-DB-S26 — all 16 lines of `c7-optout-leg-s24.txt`, verbatim

**Task:** quote all 16 lines of `c7-optout-leg-s24.txt` verbatim.
**Answer:** the window is **the whole file** — **16 lines**, a **1,255-byte** block at byte offsets
**0–1,254**: the opt-out command with its two test files, the Python/pytest versions, the `uname -a`
host line, the UTC stamp, the short HEAD, the s24 snapshot-manifest SHA-256, a blank, a `---` rule,
the two-line `pytest-asyncio` deprecation warning plus its indented continuation, the `[100%]`
progress line, `16 passed in 14.72s`, the closing `---` and `Exit Code: 0`. The file has **16 LF and
a final LF**, so the block is **1,255 B** while the file is **1,256 B**: the final newline at byte
1,255 sits outside the block. The window is **pure ASCII**, hence **1,240 content bytes = 1,240
characters** plus 15 newlines.
**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, review, decision,
evidence, index or fixture file was edited; no Git-mutating command; **no test, no build, no
benchmark**; no network call. The recorded `pytest` run was **not** re-executed (only version
queries were issued).
**Capture:** **2026-12-17T20:49Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The target resolves to exactly one live path: **`phase5-results/c7-optout-leg-s24.txt`**.
`ls phase5-results/c7*` returns only this file, so there is no same-family sibling that could be
mistaken for it: no `-final-s24`, no per-host variant and no second `-s24` twin. The eight names in
`phase5-results/INDEX.md` row 7 (`c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`) are
**planned names, not files on disk**; none exists and the row itself says **PENDING**.

Snapshot binding: the target is in the **final** manifest (`source-snapshot-final-s24`, 1,542
entries, captured `07:51:12Z`) as **1,256 B / `7cf065056d82…`**, and its `tree/` copy is
byte-identical to the live file. It is **absent** from `source-snapshot-s24` (691 entries,
`04:34:00Z`) because it was born `2026-12-17T06:51:55Z`, after that capture. No file was created,
moved or renamed by this task.

One naming trap is worth stating up front: L6 cites the **s24** manifest digest `dbaf5a1d…`, while
the file itself is bound by the **final** manifest (`b3944c7e…`). The two are different objects and
both statements are true; see §5 and §6.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size | **1,256 bytes** (`wc -c` = `stat` size) |
| Lines | **16** (`wc -l` = 16; 16 LF; **L16 is terminated**, final byte `0x0a`) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `55287bf8dd8214417537a61932ecf391abeb00d3`; only commit `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-17 06:51:55.297023526Z` / `2026-12-17 06:51:55.298023526Z` / `644` |
| Charset | **pure ASCII**: 0 non-ASCII code points and 0 bytes at or above 128 in the whole file |
| Blanks / tabs / CR / trailing spaces | blank lines only at **L7 and L11**; 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest line | **429 B (L10)**; next longest **185 B (L9)** |
| Leading spaces | exactly **2 spaces on L12**; 0 on the other 15 lines |
| Structure | header L1–L6; blank L7; `---` L8; warning L9–L12; progress L13; summary L14; `---` L15; exit L16 |

Arithmetic that must close: **1,240 content bytes = 1,240 characters** (pure ASCII), and
**1,240 + 16 newlines = 1,256 B** total. The quoted block is the 16 lines joined by **15** newlines
= **1,255 B**, one byte short of the file.
## 2. L1–16, verbatim (byte-exact block)

Line numbers are **1 through 16**. The block is the file's own bytes, with no line-number prefixes
and no re-wrapping; it is the whole file, and it does **not** include the final LF at byte 1,255.

```text
Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
Versions: Python 3.11.2, pytest 9.2.0
Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
UTC: Thu Dec 17 06:51:07 UTC 2026
HEAD: 64fae9b
Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91

---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
................                                                         [100%]
16 passed in 14.72s
---
Exit Code: 0
```

## 3. Line map

- **L1** the opt-out command: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest
  -q` followed by `tests/test_codec_parity_matrix.py` and `tests/test_codec_determinism.py` (146 B).
- **L2** `Versions: Python 3.11.2, pytest 9.2.0` (37 B).
- **L3** the `Host: ` + `uname -a` line (115 B) — its hostname token is quoted evidence only.
- **L4** `UTC: Thu Dec 17 06:51:07 UTC 2026` (33 B).
- **L5** `HEAD: 64fae9b` — a **7-character** short SHA (13 B).
- **L6** `Snapshot Manifest SHA256: dbaf5a1d…cd91` (90 B), the digest of the **s24** manifest.
- **L7** blank — separator between header and output.
- **L8** `---` (3 B).
- **L9** the first line of the pytest-asyncio deprecation warning: absolute `plugin.py:306` prefix,
  the warning class and the “option … is unset.” sentence (185 B).
- **L10** the warning's second line: one **429-B** physical line carrying the whole “event loop
  scope …” paragraph.
- **L11** blank — closes the warning message.
- **L12** the traceback-style continuation `  warnings.warn(PytestDeprecationWarning(…))`, exactly
  **2 leading spaces** (76 B).
- **L13** progress line: **16 dots**, **57 spaces**, `[100%]` (79 B).
- **L14** `16 passed in 14.72s` (19 B).
- **L15** `---` (3 B).
- **L16** `Exit Code: 0` (12 B) — capital `C` in `Code`.

Counts: **16 lines** = 6 header lines (L1–L6) + 2 blanks (L7, L11) + 2 rules (L8, L15) + 3 warning
lines (L9, L10, L12) + 1 progress line (L13) + 1 summary (L14) + 1 exit line (L16). Exactly **one**
line has leading spaces (L12, two); no tabs, no CR, no trailing whitespace.

## 4. Per-line measurements (L1–L16)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 146 | 146 | 0–145 | 0 | 0 |
| L2 | 37 | 37 | 147–183 | 0 | 0 |
| L3 | 115 | 115 | 185–299 | 0 | 0 |
| L4 | 33 | 33 | 301–333 | 0 | 0 |
| L5 | 13 | 13 | 335–347 | 0 | 0 |
| L6 | 90 | 90 | 349–438 | 0 | 0 |
| L7 | 0 | 0 | 440–440 | 0 | 0 |
| L8 | 3 | 3 | 441–443 | 0 | 0 |
| L9 | 185 | 185 | 445–629 | 0 | 0 |
| L10 | 429 | 429 | 631–1,059 | 0 | 0 |
| L11 | 0 | 0 | 1,061–1,061 | 0 | 0 |
| L12 | 76 | 76 | 1,062–1,137 | 2 | 0 |
| L13 | 79 | 79 | 1,139–1,217 | 0 | 0 |
| L14 | 19 | 19 | 1,219–1,237 | 0 | 0 |
| L15 | 3 | 3 | 1,239–1,241 | 0 | 0 |
| L16 | 12 | 12 | 1,243–1,254 | 0 | 0 |

Span **bytes 0–1,254 = 1,255 bytes**; the fenced block is the same **1,255 bytes**, made of
**1,240 content bytes = 1,240 characters** plus **15** newlines. L16 ends at byte 1,254 and
its LF sits at **1,255**, the file's last byte (hence 1,256 B). Because the file is pure ASCII, bytes
and characters coincide line by line; indentation is **0 on 15 lines** and exactly **2 spaces on
L12**; there are no tabs, no CR and no trailing spaces.
## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 command, env vars and two test paths | ✅ both files exist and are tracked (`tests/test_codec_parity_matrix.py` is 526 lines, `tests/test_codec_determinism.py` is 222 lines); the env-var names and the two paths are the ones criterion 7 names |
| L2 `Python 3.11.2, pytest 9.2.0` | ✅ live `.venv/bin/python --version` = `Python 3.11.2`; `.venv/bin/python -m pytest --version` = `pytest 9.2.0` |
| L3 `uname -a` line | ⚠️ matches live `uname -a` in hostname, kernel (`7.0.0-38-generic`), build string, architecture and the `Fri Sep 4 09:10:14 UTC 2026` stamp, but **not byte-for-byte**: live prints `Fri Sep  4` (two spaces, kernel day padding) while the record has `Fri Sep 4` (one space) |
| L4 `Thu Dec 17 06:51:07 UTC 2026` | ✅ `2026-12-17` is a **Thursday**; the stamp is **48 s before** the file's birth `06:51:55Z`, the expected compose-after-run gap |
| L5 `HEAD: 64fae9b` | ✅ the 7-char prefix resolves uniquely to `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, an object of type `commit` and an **ancestor of HEAD `e1b9066`** |
| L6 `dbaf5a1d4f64…a5cd91` | ✅ byte-exact `sha256sum phase5-results/source-snapshot-s24/manifest.json`; the **final** manifest is `b3944c7e…`, a different object |
| L8 and L15 `---` | ✅ each is exactly three `-` characters; they are output separators, not Markdown rules |
| L9 `plugin.py:306 … PytestDeprecationWarning: … is unset.` | ✅ equals the absolute path, `:306: PytestDeprecationWarning: ` and the **first logical line** of the installed `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` constant, character for character (185 B) |
| L10 the 429-B “event loop scope …” paragraph | ✅ equals the **second logical line** of the same constant, character for character (429 B = 429 B), straight double quotes included |
| L12 `  warnings.warn(…)` | ✅ equals **two spaces** plus `plugin.py` line 306's statement after stripping that source line's 8-space indentation (2 + 74 = 76 B) |
| L13 `................` … `[100%]` | ✅ exactly **16 dots** and **57 spaces** before `[100%]`; 16 equals the **12 + 4 = 16** test functions defined in the two named test files |
| L14 `16 passed in 14.72s` | 🔒 record-level result, consistent with the 16-test roster, but **not re-run** here |
| L16 `Exit Code: 0` | 🔒 record-level exit status; criterion 7 requires exit 0 and the file records it |
| Criterion 7 fit (`plans/phase5-exit-criteria.md:11`) | 📄 the criterion names `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` and requires exit 0, Local-only; the file records the same env vars and files through `.venv/bin/python -m pytest -q` and `Exit Code: 0` at L16 |
| Protected hostname token in L3 | 📄 quoted evidence only: no command was sent to that host and the instance was not touched |
## 6. Byte-exactness traps

- **The block is one byte shorter than the file.** 16 lines joined by 15 newlines = **1,255 B**,
  while `wc -c` = **1,256 B**. Appending the final LF to the block makes it 1,256 B and is wrong for
  a line quote; calling the file 1,255 B is wrong for the file.
- **This window is pure ASCII.** 1,240 bytes = 1,240 characters; a curly quote or other non-ASCII
  look-alike in the warning text would break the equality.
- **The warning text uses straight double quotes** around `asyncio_default_fixture_loop_scope`,
  `function`, `class`, `module`, `package`, `session` and `fixture-scope`. They are ASCII `"`;
  typographic quotes would change the bytes.
- **Two blank lines, not one.** L7 separates header from output; L11 separates the warning message
  from its continuation. Dropping either changes the line count and the 1,240 arithmetic.
- **L10 is a single 429-B physical line.** It must not be re-wrapped at the sentence boundaries
  visible in the prose.
- **L12 has exactly 2 leading spaces** and is the only indented line in the file.
- **L3's spacing is not live `uname -a` spacing.** The live tool prints `Fri Sep  4` (two spaces);
  the record has `Fri Sep 4` (one). Do not “correct” the quote to match today's tool output, and do
  not claim a byte-identical `uname -a` copy.
- **L5 is a 7-char short SHA.** It cannot be compared with the 40-hex HEAD used by other evidence
  headers; expanding it in place changes the bytes.
- **L6 cites the s24 manifest, not the final one.** `dbaf5a1d…` is
  `source-snapshot-s24/manifest.json`; the final manifest is `b3944c7e…`. The file is nevertheless
  listed in the final manifest (born before that capture), so “file in final manifest” and “manifest
  hash in L6” refer to two different manifests.
- **L13's dot count is data.** 16 dots encode 16 tests: 12 in `test_codec_parity_matrix.py` plus 4
  in `test_codec_determinism.py`.
- **L16 spells `Exit Code`** with a capital `C`; the lowercase `exit code: 0` form used by other
  evidence files is a different byte string.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c7*.md` against all contiguous windows of this file found
**8 exact blocks** (including the whole-file block) and **1 display-prefixed block**; the relevant
records are below.

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c7-l1-16-bu-s26.md` (47 L) | L1–16 block | ✅ 1,255 B, byte-identical to live L1–L16 |
| `work-p5-c7-l1-16-by-s26.md` (246 L) | L1–16 block | ✅ 1,255 B, byte-identical |
| `work-p5-c7-l1-16-cf-s26.md` (47 L) | L1–16 block | ✅ 1,255 B, byte-identical |
| `work-p5-c7-l1-16-cw-s26.md` (47 L) | L1–16 block | ✅ 1,255 B, byte-identical |
| `work-p5-c7-l1-16-cz-s26.md` (230 L) | L1–16 block | ✅ 1,255 B, byte-identical |
| `work-p5-c7-evidence-command-lines-aw-s26.md` (47 L) | L1–16 block | ✅ 1,255 B, byte-identical |
| `work-p5-c7-evidence-head-r-s26.md` (24 L) | L1–10 block | ✅ 1,060 B, byte-identical to live L1–L10 |
| `work-p5-c7-tail-exact-ay-s26.md` (19 L) | L12–16 block | ✅ 193 B, byte-identical to live L12–L16 |
| `work-p5-c7-l1-16-bw-s26.md` (104 L) | L1–16 block | ⚠️ display-prefixed (`NNN\|`): 1,294 B as shown = 1,255 + 39 (the 16 prefixes: 9 × 2 B + 7 × 3 B); stripping them reproduces live L1–L16 |
| `work-p5-c7-l1-11-bc-s26.md` (100 L) | L1–11 as a table | ✅ table-based (no fenced block); states **16 L / 1,256 B / `7cf06505…`**, which matches |
| `work-p5-c7-l1-16-bg-s26.md` (107 L) | L1–16 as a table | ✅ table-based (no fenced block); states **16 L / 1,256 B / `7cf06505…`**, which matches |
| `phase5-results/INDEX.md:17` (row 7) | opt-out leg as `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8 files), **PENDING** | ⚠️ the row describes a **planned 8-file matrix**, none of which is on disk; the only c7 opt-out file present is this target |
| `plans/phase5-exit-criteria.md:11` | criterion 7: opt-out/fallback leg exits 0 with both env vars; Local-only | ✅ same env vars and test files; the file records `Exit Code: 0` at L16 |
| Snapshot manifests and tree | target 1,256 B / `7cf06505…` in the **final** manifest; tree copy identical; absent from the s24 manifest | ✅ reproduced; L6's `dbaf5a1d…` is the **s24** manifest, not the final one |

No record gives a different size, digest or span for L1–L16 of this file. The anomalies found are the
whitespace-normalized `uname` line (L3) and the stale INDEX row, neither of which changes the quoted
bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `cmp`, `grep -c`,
  `grep -n`, `sed -n`, `uname -a`, `date -u`, `.venv/bin/python --version`,
  `.venv/bin/python -m pytest --version` (version query only), `git status --porcelain`,
  `git rev-parse`, `git cat-file -t`, `git merge-base --is-ancestor`, `git log`, plus a
  `.venv/bin/python` pass that split the file (`split(b"\n")` → 17 parts, last empty), computed the
  per-line chars/bytes/offsets and leading/trailing spaces, the blank/tab/CR/non-ASCII censuses, the
  block/span arithmetic, the 16-dot/57-space composition of L13, the equality of L9/L10/L12 against
  the installed `pytest_asyncio` constant and source line 306, the `uname -a` comparison, the
  test-function census, and extraction/re-comparison of every fenced block in `plans/*c7*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live
  L1–L16 (16 lines, 1,255 bytes); it was not retyped.
- No test, `pytest` run, build, benchmark or gate was executed; nothing was executed on the host
  quoted inside L3.

Only `plans/work-p5-c7-l1-16-db-s26.md` was written. No source, plan, review, decision, evidence,
index or fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-l1-16-db-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:49Z; sizes, hashes, offsets and Git states are capture-time.*