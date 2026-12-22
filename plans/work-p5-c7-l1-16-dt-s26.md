# P5-C7-L1-16-DT-S26 — all 16 lines of `c7-optout-leg-s24.txt`, verbatim

**Task:** quote all 16 lines verbatim of `c7-optout-leg-s24.txt`.
**Answer:** the file is **exactly 16 lines**, so the whole file is quoted below: a **1,255-byte** block
at byte offsets **0–1,254**, made of **1,240 content bytes = 1,240 characters** (the window is pure
ASCII) plus **15** newlines; the file's 16th newline sits at byte **1,255**, making **1,256 B**. The
content is the criterion-7 local opt-out record: the command with `MEMDIO_USE_RUST=0`, versions, host,
UTC, HEAD, the s24 manifest digest, the `pytest_asyncio` warning, a `16 passed` progress line and
`Exit Code: 0`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded `pytest` run was **not** re-executed.
**Capture:** **2026-12-17T21:29Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c7-optout-leg-s24.txt` (`ls phase5-results |
grep c7` returns only it). It must not be confused with:

| Path | Role |
|---|---|
| **`phase5-results/c7-optout-leg-s24.txt`** | **the target**: this 16-line, 1,256-B local Debian/py3.11 `USE_RUST=0` record |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | the c4 matrix record for the same interpreter; a different file with a different content |
| `phase5-results/INDEX.md` row 7 | expects an **8-file** `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` matrix, marked PENDING; it does not name this local file (see §7) |
| `plans/phase5-exit-criteria.md:11` | criterion 7, whose command L1 spells out |

No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size | **1,256 bytes** (`wc -c` = `stat` size) |
| Lines | **16** (`wc -l` = 16; 16 LF; L16 terminated; 0 CR) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `55287bf8dd8214417537a61932ecf391abeb00d3`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 06:51:55.297023526Z` / `2026-12-17 06:51:55.298023526Z` / `644` |
| Charset | **pure ASCII**: 0 non-ASCII bytes in the whole file |
| Blanks | **L7** and **L11** (both 0 B) |
| Leading spaces | **L12 = 2**; every other line starts at column 0 |
| Trailing spaces / tabs / CR | none / none / none |
| Longest lines | **429 B (L10)**, 185 B (L9), 146 B (L1) |
| Structure | L1 command; L2 versions; L3 host; L4 UTC; L5 HEAD; L6 manifest digest; L7 blank; L8 `---`; L9–L10 warning; L11 blank; L12 warning source line; L13 progress; L14 result; L15 `---`; L16 exit code |

Arithmetic that closes: **1,240 content bytes = 1,240 characters** (pure ASCII), **1,240 + 16 = 1,256
B** for the file, and the fenced block below is **1,240 + 15 = 1,255 B** because it excludes the final
LF at byte 1,255.

## 2. All 16 lines, verbatim (byte-exact block)

Line numbers are 1 through 16; the block is the file's own bytes with no prefixes and no re-wrapping.
It starts at byte 0 and does **not** include the final LF at byte 1,255.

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

- **L1** `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` (146 B) — the criterion-7 command with the venv interpreter spelled out.
- **L2** `Versions: Python 3.11.2, pytest 9.2.0` (37 B).
- **L3** `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` (115 B).
- **L4** `UTC: Thu Dec 17 06:51:07 UTC 2026` (33 B).
- **L5** `HEAD: 64fae9b` (13 B).
- **L6** `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (90 B).
- **L7** blank (0 B).
- **L8** `---` (3 B).
- **L9** the first `pytest_asyncio` warning line, absolute path + `:306: PytestDeprecationWarning: …` (185 B).
- **L10** the second warning line, the 429-B paragraph starting `The event loop scope for asynchronous fixtures …` (429 B, longest line).
- **L11** blank (0 B).
- **L12** `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (76 B, **2 leading spaces**).
- **L13** 16 progress dots, padding, `[100%]` (79 B).
- **L14** `16 passed in 14.72s` (19 B).
- **L15** `---` (3 B).
- **L16** `Exit Code: 0` (12 B).

Counts: 16 lines = 7 header lines (L1–L6 plus L8 separator) + 2 blanks (L7, L11) + 2 warning lines
(L9–L10) + 1 warning-source line (L12) + 1 progress line (L13) + 1 result line (L14) + 1 separator
(L15) + 1 exit line (L16).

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
**1,240 content bytes = 1,240 characters** plus **15** newlines. L16 ends at byte 1,254; its LF sits
at **1,255**, the file's last byte (hence 1,256 B). Every line has equal char and byte counts (pure
ASCII). Only L12 is indented (exactly 2 spaces); no line has trailing whitespace.

## 5. What the file records, and what reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L1 is the criterion-7 command | ✅ criterion 7 is **`plans/phase5-exit-criteria.md:11`**: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`; L1 equals `Command: ` + that span with `pytest` replaced by `.venv/bin/python -m pytest` (programmatic compare returned True) |
| L2 versions | ✅ live `.venv/bin/python --version` = `Python 3.11.2`; live `pytest --version` = `pytest 9.2.0` |
| L3 host | ✅ equals live `uname -a` prefixed by `Host: ` after normalizing the kernel's **two** spaces before `Sep  4` to the file's **one** — the only difference |
| L4 UTC | ✅ 17 Dec 2026 is a **Thursday**, matching `Thu`; the recorded `06:51:07Z` is **48.3 s before** the file's birth (`06:51:55.297Z`) |
| L5 HEAD `64fae9b` | ✅ an ancestor of the current HEAD (merge-base ancestor test exit 0) |
| L6 snapshot digest | ✅ `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` is the SHA-256 of `phase5-results/source-snapshot-s24/manifest.json` (211,935 B); the final manifest is `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| L9 warning line 1 | ✅ equals `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: ` + the installed `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` first logical line (185 B) |
| L10 warning line 2 | ✅ equals that constant's second logical line, character for character (429 B) |
| L12 warning source | ✅ equals two spaces + `plugin.py` line 306's `warnings.warn(...)` statement after stripping the source's 8-space indent (76 B) |
| L13 progress | ✅ exactly **16** dots and **57** padding spaces before `[100%]`; 16 equals the 16 tests in the two command files (`test_codec_parity_matrix.py` 12 + `test_codec_determinism.py` 4) |
| L14 `16 passed in 14.72s` | 🔒 record-level result consistent with the 16-test roster; not re-run here |
| L16 `Exit Code: 0` | 🔒 record-level exit status; criterion 7 requires exit 0 |
| Tracking and snapshots | ✅ tracked, blob `55287bf8…`; **absent** from the s24 manifest (born `06:51:55Z`, after its `04:34:00Z` capture) and **present** in the final manifest at 1,256 B / `7cf06505…`; the final `tree/` copy is byte-identical |

## 6. Byte-exactness traps

- **16 lines is the whole file.** There is no partial window; dropping L7 or L11 (the blanks) or L15
  (the second `---`) changes both the line count and the 1,240-B content.
- **The block is 1,255 B, the file 1,256 B.** The single difference is the final LF at byte 1,255; a
  block that includes it is the file, not a line quote.
- **Pure ASCII, so bytes = chars on every line.** A non-ASCII dash would break the 1,240 = 1,240
  equality; there is none.
- **L10 is one 429-B physical line** and must not be re-wrapped at sentence boundaries; L9 (185 B) and
  L1 (146 B) are likewise single lines.
- **L12 keeps exactly two leading spaces** (pytest's display indent), and the statement inside it is
  the source line with its 8-space indent stripped — changing either changes the bytes.
- **The key name is `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET`**, and the warning references
  `plugin.py:306` with the absolute `/home/node/work/memdio/.venv/...` prefix; shortening the path or
  the constant name changes L9–L12.
- **16 dots and 57 spaces** in L13: the dot count is the test count, the padding aligns `[100%]`.
- **The `---` lines L8 and L15 are identical 3-B lines** in different roles and must both survive.
- **`16 passed` is not `16 tests` evidence by itself**; it matches the 12 + 4 test functions in the
  two files named on L1.

## 7. Consistency with other records

A scan of every fenced block in `plans/work-p5-c7*.md` against the whole file finds **9 exact
reports**, each with a 1,255-B block identical to live L1–L16:

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c7-evidence-command-lines-aw-s26.md` | whole file block | ✅ 1,255 B, byte-identical |
| `work-p5-c7-l1-16-bu-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-by-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-cf-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-cw-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-cz-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-db-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-dh-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-dk-s26.md` | whole file block | ✅ 1,255 B |
| `work-p5-c7-l1-16-bw-s26.md` | whole file block | ⚠️ display-prefixed `N|`: 1,294 B = 1,255 + 39 (16 labels: 9 two-byte `1|`–`9|` + 7 three-byte `10|`–`16|`); stripping them reproduces L1–L16 |
| `work-p5-c7-l1-16-de-s26.md` | whole file block | ⚠️ display-prefixed `N|`: 1,294 B, same 39-byte label overhead; strips to the same 1,255 B |
| `work-p5-c7-l1-16-bg-s26.md` | per-line table | ✅ table rows quote 1,256 B / `7cf06505…`; no block |
| `work-p5-c7-l1-11-bc-s26.md` | L1–L11 window | ✅ partial window; states 16 L / 1,256 B / `7cf06505…` for the file |
| `plans/phase5-exit-criteria.md:11` | criterion 7 command | ✅ L1 equals it with the venv interpreter spelled out |
| `phase5-results/INDEX.md:17` (row 7) | 8-file `USE_RUST0` matrix, **PENDING** | ⚠️ the row names `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` and does not cite this local `-s24` file; the local record is real and tracked, while the matrix is still pending. INDEX-owner record, not edited here |
| Snapshot manifests | absent from s24 (post-capture birth); final 1,256 B / `7cf06505…`; tree identical | ✅ reproduced |

No checked record gives a different text, size or digest for this file. The only deltas are
presentation prefixes in two reports and the stale INDEX row.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `grep -n`, `uname -a`,
  `date`, `.venv/bin/python --version`, `.venv/bin/python -m pytest --version` (version query only),
  `git status --porcelain`, `git rev-parse`, `git merge-base --is-ancestor`, `git log`, plus a
  `.venv/bin/python` pass that split the file on `\n` (16 parts), computed per-line
  chars/bytes/offsets/leading/trailing spaces, the blank/CR/tab/non-ASCII censuses, the block/span
  arithmetic, the L3 `uname` normalization, the two-file test census, the `pytest_asyncio` constant
  comparisons, and extraction/re-comparison of every fenced block in `plans/work-p5-c7*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with all
  16 lines (1,255 bytes); it was not retyped.
- No `pytest` run, build, benchmark or gate was executed; nothing was executed on the host quoted
  inside L3.

Only `plans/work-p5-c7-l1-16-dt-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-l1-16-dt-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:29Z; sizes, hashes, offsets and Git states are capture-time.*