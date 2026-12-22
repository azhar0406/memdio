# P5-C6-L14-24-BH-S26 — L14–L24 of `c6-loader-pipeline-parity-s24.txt`, verbatim

**Task:** quote lines 14–24 verbatim of `c6-loader-pipeline-parity-s24.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:47Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c6-loader-pipeline-parity-s24.txt` has **no root-level file**; the single file in the
tree with that basename is `phase5-results/c6-loader-pipeline-parity-s24.txt`, cited by prior reports
(`plans/work-p5-c6-evidence-command-lines-av-s26.md`, `plans/work-p5-c6-l1-9-be-s26.md`). The match is
unique, so this report quotes that file and names the full path in every table. No file was created,
moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | **1,895 bytes** |
| Lines | **24** (24 LF, 0 CR, final `\n` present) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`** |
| birth / mtime / mode | `2026-12-17 07:15:00.088089558Z` / `2026-12-17 07:15:00.089089558Z` / `644` |
| Encoding | **pure ASCII — zero bytes ≥ 0x80 in the whole file** (so no dashes, quotes or ellipsis characters to watch) |

Written at 07:15:00Z, **before** the final-s24 freeze (07:51:12Z) and after the stable-s24 capture
(04:34:00Z): the final-s24 manifest lists it at 1,895 B / `f157e6541ede…` / mode `0o644` / origin
`untracked` with a **byte-identical** tree copy (`cmp`), while the stable-s24 manifest (691 entries) has
no entry for it.

## 2. L14–L24, verbatim (byte-exact block)

```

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

The first line of the fenced block is the **empty L14** and the blank line before `Exit code: 0` is the
**empty L22**; both are real lines of the file, not spacing added by this report.

Line map: L14 blank (the blank separator that follows the header metadata) · L15 `FULL TEST OUTPUT`
opening rule · L16–L18 the pytest-asyncio `PytestDeprecationWarning` (location line, continuation
sentence, then the two-space-indented `warnings.warn(...)` frame line) · L19 the progress line
(12 dots, padding, `[100%]`) · L20 the result line `12 passed in 11.59s` · L21 closing rule · L22 blank ·
L23 `Exit code: 0` · L24 `Skip/failure check       : 0 skipped, 0 failed`.

## 3. Per-line measurements (L14–L24)

| Line | Chars = Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---|---:|---:|
| L14 | 0 | 946 (empty) | 0 | 0 |
| L15 | 76 | 947–1,022 | 0 | 0 |
| L16 | 185 | 1,024–1,208 | 0 | 0 |
| L17 | **369** | 1,210–1,578 | 0 | 0 |
| L18 | 76 | 1,580–1,655 | **2** | 0 |
| L19 | 79 | 1,657–1,735 | 0 | 0 |
| L20 | 19 | 1,737–1,755 | 0 | 0 |
| L21 | 76 | 1,757–1,832 | 0 | 0 |
| L22 | 0 | 1,834 (empty) | 0 | 0 |
| L23 | 12 | 1,835–1,846 | 0 | 0 |
| L24 | 46 | 1,848–1,893 | 0 | 0 |

Span **bytes 946–1,893 = 948 bytes** (the eleven lines joined by ten newlines). The L24-terminating
newline is byte **1,894**, which is the file's last byte (1,895 bytes = offsets 0–1,894). Chars = bytes
on every line because the file is pure ASCII; only L18 has leading whitespace, and no line has trailing
whitespace.

Byte-exactness traps:

- **L15 and L21 are both 76 bytes but they are not copies of one another**: L15 is **29** `=` + ` FULL TEST
  OUTPUT ` + **29** `=` (18 characters of text), while L21 is **27** `=` + ` END FULL TEST OUTPUT ` +
  **27** `=` (22 characters of text). Same width, different dash counts — copying one rule for the other
  silently changes four bytes.
- **L16 (185 B) and L17 (369 B) are single, unwrapped lines.** L16 is the warning location
  `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306:` followed by
  `PytestDeprecationWarning:` and the option name **in double quotes**
  (`"asyncio_default_fixture_loop_scope"`); L17 continues the same sentence, quoting the five valid
  scopes `"function"`, `"class"`, `"module"`, `"package"`, `"session"` in the same order. Wrapping either
  line to the report's column width is not byte-exact.
- **L18 is the only indented line** (two leading spaces) and contains
  `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` — all caps in the constant,
  two closing parentheses at the end.
- **L19 is exactly 12 dots, then 61 spaces, then `[100%]`** (12 + 61 + 6 = 79). The 12 dots match the
  `12 passed` count on L20, but the 61 padding spaces are content: trimming them to one space would
  destroy both the column alignment and the byte count.
- **L20 has no padding at all**: `12 passed in 11.59s` (19 B), so the duration `11.59s` and the decimal
  point belong to the quotation.
- **L23 `Exit code: 0` uses a single space after the colon**, unlike L24's wide padding.
- **L24 pads its label**: `Skip/failure check` is 18 characters, followed by **seven spaces**, then the
  colon at index **25**, then ` 0 skipped, 0 failed`. That colon column matches the 25-column label field
  used on L4–L9 (`Command`, `Working directory`, `HEAD`, `Snapshot manifest sha256`), so collapsing the
  padding breaks the file's internal alignment.
- **Two empty lines (L14, L22)**: a quote that drops either loses a line and shifts every later offset by
  one.

## 4. What L14–L24 is (and what it is not)

The window is the **whole run body plus the verdict markers** of the C6 evidence file: the blank separator
after the header, the `FULL TEST OUTPUT` block (opening rule, the pytest-asyncio deprecation warning in
full, the 12-dot progress line ending `[100%]`, the `12 passed in 11.59s` result line, the closing rule),
a blank line, `Exit code: 0`, and the padded `Skip/failure check       : 0 skipped, 0 failed` line.

It is **not** the header: the command, working directory, UTC start/end, HEAD `64fae9b…` and snapshot
manifest sha are **L1–L13** (L1–L9 are quoted in `plans/work-p5-c6-l1-9-be-s26.md`; L10–L13 carry the
tool versions, the snapshot/baseline lines and the blank separator before L14).

Two content notes: the `PytestDeprecationWarning` on L16–L18 is a **warning about an unset asyncio fixture
loop scope**, not a test failure — it sits in captured stderr and does not change `Exit code: 0`; and this
file records only the **progress-dot line**, not per-test `test … ok` names (unlike the C2 record). So the
12 tests that passed are counted on L20, not enumerated here.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c6-evidence-command-lines-av-s26.md` (superset) | one fenced block = the whole file (joined 1,894 B of the 1,895-byte file); 1,895 B / 24 L, sha `f157e654…c08c0`, blob `cbcc1814…` | ✅ that block is byte-identical to the whole file and therefore ends with exactly this L14–L24 window (948 B) |
| `plans/work-p5-c6-l1-9-be-s26.md` §2 | L1–L9 block, 668 B, offsets 0–667 | ✅ contiguous, non-overlapping window of the same file |
| `plans/review-work-p5-c6-loader-content-s26.md:11` | "Exit code: 0" and the padded skip line; "a single 12-dot line and `12 passed in 11.59s`" | ✅ live L19 has exactly one dot run = **12** dots; L20, L23, L24 match |
| `plans/review-work-p5-c6-exit-claims-s26.md:17` | L20/L23/L24 exactly record **12 passed in 11.59s**, **Exit code: 0**, **0 skipped, 0 failed** | ✅ |
| `plans/work-p5-c6-exit-claims-check-s26.md:27` | recorded result at line 20 = `12 passed in 11.59s` | ✅ |
| `plans/work-p5-c6-evidence-exist-s26.md:65` | lines 19–20 = `............  [100%]` / `12 passed in 11.59s` | ✅ (that report compresses the 61 spaces; the file keeps them) |
| final-s24 manifest (1,542) | 1,895 B, `f157e6541ede…`, mode `0o644`, origin `untracked`; tree copy byte-identical | ✅ (`cmp`) |
| stable-s24 manifest (691) | no entry | ✅ expected: file created 07:15:00Z, after the 04:34:00Z capture |
| `phase5-results/INDEX.md:16` (row 6) | names the 16-file `c6-loader-contract-USE_RUST{0,1}-py3…` matrix and marks it `PENDING` | ⚠️ **neutral observation (read-only task):** row 6 does **not** name `c6-loader-pipeline-parity-s24.txt`; this file's presence is documented by the AV/BE reports and the snapshot manifest, not by that INDEX row. INDEX was **not** edited here |

No document states a different size or hash for this path.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cat -A`, `cmp`,
  `grep -n`, `find`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic, run-length
  counting of `=`, `.` and space characters, and a codepoint census with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L14–L24 (948 bytes, pure ASCII, including both empty lines, the 29-vs-27 `=` asymmetry, the 369-byte
  warning line, the 12-dot/61-space L19 and the seven-space padding on L24); it was not retyped from
  memory.
- No test, build, benchmark or gate was run; the recorded pytest run, its `12 passed in 11.59s` result and
  `Exit code: 0` were **not** re-executed, and the warning text was **not** regenerated.

Only `plans/work-p5-c6-l14-24-bh-s26.md` was written. No source, plan, review, decision or evidence file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l14-24-bh-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:47Z; sizes, hashes, offsets and Git states are capture-time.*