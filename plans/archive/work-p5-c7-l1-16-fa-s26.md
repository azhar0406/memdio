# P5-C7-L1-16-FA-S26 — all 16 lines of `c7-optout-leg-s24.txt`, verbatim

**Task:** quote all 16 lines of `c7-optout-leg-s24.txt` verbatim.
**Answer:** the file is **exactly 16 newline-terminated lines**, so the whole file is quoted below: a
**1,255-byte** block at byte offsets **0–1,254**, made of **1,240 content bytes = 1,240 characters**
(the file is pure ASCII) plus **15** newlines; the 16th newline sits at byte **1,255**, making
**1,256 B**. The content is the criterion-7 **opt-out leg** record for one `MEMDIO_USE_RUST=0` pytest
run: the command over the two codec test files, versions, host, UTC stamp, short HEAD, stable-snapshot
manifest digest, then the full output (pytest-asyncio warning, progress line, `16 passed in 14.72s`)
and `Exit Code: 0`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded opt-out pytest run was **not** re-executed; its results are quoted as record-level values
and cross-checked statically.
**Capture:** **2026-12-17T22:00Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c7-optout-leg-s24.txt`. Its position between
the two snapshot captures is unambiguous:

| Path | Size / lines | SHA-256 | Role |
|---|---:|---|---|
| **`phase5-results/c7-optout-leg-s24.txt`** | **1,256 B / 16** | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** | **the target** (born 2026-12-17 06:51:55Z) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` | 1,256 B / 16 | `7cf06505…` | final-s24 copy (captured 07:51:12Z), byte-identical |
| stable-s24 tree | — | — | **no copy**: that snapshot was captured `04:34:00Z`, 2 h 18 min before the file existed |

The stable-s24 manifest lists nothing for this name; the final-s24 manifest lists the path pair
(`size: 1256`, `origin: untracked`). No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size | **1,256 bytes** (`wc -c` = `stat` size) |
| Lines | **16** (`wc -l` = 16; 16 LF; L16 terminated; 0 CR) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `55287bf8dd8214417537a61932ecf391abeb00d3`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-17 06:51:55.297023526Z` / `2026-12-17 06:51:55.298023526Z` / `644` |
| Charset | **pure ASCII** — 1,240 bytes = 1,240 characters |
| Blanks | **L7** and **L11** (both 0 B) |
| Leading spaces | **2** on L12 only; the other 15 lines start at column 0 |
| Trailing spaces / tabs / CR | none / none / none |
| Longest line | **429 B (L10)**, the second pytest-asyncio warning line |
| Layout | L1–L6 header fields; L7 blank; L8 `---`; L9–L10 warning; L11 blank; L12 `warnings.warn(...)`; L13–L14 progress and result; L15 `---`; L16 exit code |

Arithmetic that closes: **1,240 content bytes = 1,240 characters** (pure ASCII) and **1,240 + 16 =
1,256 B** for the file; the fenced block below is **1,240 + 15 = 1,255 B** because it excludes the
final LF at byte 1,255.

## 2. All 16 lines, verbatim (byte-exact block)

Line numbers are 1 through 16; the block is the file's own bytes with no prefixes and no re-wrapping.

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

- **L1** `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`.
- **L2** `Versions: Python 3.11.2, pytest 9.2.0`.
- **L3** `Host:` the Ubuntu-build kernel string with `Fri Sep 4` (single space; see §5).
- **L4** `UTC: Thu Dec 17 06:51:07 UTC 2026`.
- **L5** `HEAD: 64fae9b` (short form).
- **L6** `Snapshot Manifest SHA256: dbaf5a1d…` (the stable-s24 manifest).
- **L7** blank.
- **L8** `---` separator.
- **L9** the `PytestDeprecationWarning` opening line naming `pytest_asyncio/plugin.py:306`.
- **L10** its 429-B continuation, the longest line in the file.
- **L11** blank.
- **L12** `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`, indented 2 spaces.
- **L13** sixteen dots, padding, `[100%]`.
- **L14** `16 passed in 14.72s`.
- **L15** `---` separator.
- **L16** `Exit Code: 0`.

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
ASCII); only L12 is indented, L7 and L11 are empty, and no line has trailing whitespace.

## 5. What the file records, and what reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L1 command | ✅ criterion 7 at `plans/phase5-exit-criteria.md:11` is `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0; L1 adds the local `.venv/bin/python` prefix and the `-m` form |
| L1 test files | ✅ both files exist: `tests/test_codec_parity_matrix.py` and `tests/test_codec_determinism.py` |
| L2 versions | ✅ live `.venv` reports Python **3.11.2** and pytest **9.2.0** |
| L3 host | ⚠️ the hostname, kernel and build stamp match, but live `uname -a` has **two** spaces in `Fri Sep  4 09:10:14 UTC 2026` while L3 has **one** (`Fri Sep 4`); the recorded line is therefore whitespace-normalised, not a byte-for-byte `uname -a` copy (contrast C6 L13, which keeps the double space) |
| L4 UTC stamp | ✅ `Thu Dec 17 2026` is the correct weekday for that date; the file was born `06:51:55.297Z`, 48 s after the recorded `06:51:07Z` |
| L5 HEAD | ✅ `64fae9b` is the short form of `64fae9be3e4e…`, an ancestor of the current HEAD (`git merge-base --is-ancestor` exits 0) and the base commit of both snapshots |
| L6 manifest digest | ✅ live `phase5-results/source-snapshot-s24/manifest.json` still hashes to `dbaf5a1d…` and passes `sha256sum -c manifest.sha256`; it was the only manifest existing at 06:51 |
| L9–L12 warning | ✅ reproducible statically: `pyproject.toml` sets `asyncio_mode = "auto"` but no `asyncio_default_fixture_loop_scope`, and `pytest_asyncio/plugin.py:306` is exactly the quoted `warnings.warn(...)` call |
| L13 progress | ✅ the recorded line has **16** dots |
| L14 `16 passed` | ✅ the two test files define **12 + 4 = 16** `def test_` functions |
| L16 exit code | ✅ `Exit Code: 0`, as criterion 7 requires |
| Snapshot copy | ✅ the final-s24 tree copy has the same SHA-256 and size; the stable snapshot predates the file |

## 6. Byte-exactness traps

- **The file is exactly 16 lines.** There is no partial window; dropping L7 or L11 changes both the
  line count and the 1,240-B content.
- **L10 is 429 B, a single long line**; re-wrapping the warning breaks the byte count.
- **L12 alone is indented 2 spaces**; that indentation is payload.
- **L8 and L15 are bare `---` separators**, not horizontal rules.
- **L13's dots are exactly 16** literal `.` characters, not an ellipsis.
- **The `Host:` line collapses the kernel's double space** to one; restoring `Fri Sep  4` would add a
  byte, and the file as shipped is what must be quoted.
- **Pure ASCII throughout**, so bytes = chars on every line.
- **Header labels use `: ` separators with single spaces** (`Command: `, `Versions: `, `Host: `,
  `UTC: `, `HEAD: `, `Exit Code: `); `Snapshot Manifest SHA256: ` is the one multi-word label.
- **No trailing whitespace, tabs or CR**; `cat -A` shows only `$` end-of-line markers.
- **The final LF at byte 1,255** is not part of the fenced block; the file still ends with it.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c7*.md` against the whole file finds **14 block
reproductions** — **12 exact** and **2 display-prefixed** (`N|` labels that strip back to the same
1,255 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c7-evidence-command-lines-aw-s26.md` | all 16 lines | ✅ 1,255 B, byte-identical |
| `work-p5-c7-l1-16-bu-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-by-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-cf-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-cw-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-cz-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-db-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-dh-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-dk-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-dt-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-ee-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-eo-s26.md` | all 16 lines | ✅ 1,255 B |
| `work-p5-c7-l1-16-bw-s26.md` | all 16 lines | ⚠️ display-prefixed `N|`: 1,294 B = 1,255 + 39 label overhead; strips to 1,255 B |
| `work-p5-c7-l1-16-de-s26.md` | all 16 lines | ⚠️ display-prefixed `N|`: 1,294 B, same overhead |
| `plans/phase5-exit-criteria.md:11` | criterion 7 | ✅ same two test files, both env vars, `exits 0` |
| `phase5-results/INDEX.md:17` (row 7) | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8), **PENDING** | ⚠️ the row describes an 8-file cross-OS matrix and still says PENDING, while this single `-s24` record is present and passing; naming schemes differ |
| Snapshot manifests | final-s24 lists the file (`size: 1256`, `7cf06505…`); stable-s24 has no entry | ✅ consistent with the 06:51 birth between the two captures |

No checked record gives a different text, size or digest for the 16 lines. The only deltas are the
two presentation prefixes, the stale INDEX row and the normalised `Host:` spacing.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `grep -n`, `uname -a`,
  `date -u -d`, `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`, `git status
  --porcelain`, `git ls-files`, `git ls-tree`, `git rev-parse`, `git log`, `git show -s`,
  `git merge-base --is-ancestor`, `sha256sum -c manifest.sha256` in the snapshot directory, plus a
  `.venv/bin/python` pass that split the file on `\n` (16 parts), computed per-line chars/bytes/
  offsets/leading/trailing spaces, the blank/CR/tab/ASCII censuses, the sums (1,240 + 16 = 1,256;
  1,240 + 15 = 1,255), the dot and `def test_` counts, and extraction/re-comparison of every fenced
  block in `plans/*c7*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with all
  16 lines (1,255 bytes); it was not retyped.
- No pytest run, build, benchmark or gate was executed.

Only `plans/work-p5-c7-l1-16-fa-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-l1-16-fa-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T22:00Z; sizes, hashes, offsets and Git states are capture-time.*
