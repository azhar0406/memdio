# P5-C7-L1-16-BY-S26 — all 16 lines of `c7-optout-leg-s24.txt`, verbatim

**Task:** quote all 16 lines verbatim of `c7-optout-leg-s24.txt` — the file is 16 lines long, so the assigned range
is the whole record.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call, and **no pytest run** — the opt-out
leg was not re-executed.
**Capture:** **2026-12-17T18:53Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned basename resolves to exactly one path,
**`phase5-results/c7-optout-leg-s24.txt`** (the criterion-7 opt-out leg record). `find` returns exactly **two**
paths: the live file and the final-snapshot tree copy
`phase5-results/source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt`, which is **byte-identical**
(`cmp`). The final-s24 manifest (1,542 entries) lists the path once at 1,256 B / `7cf06505…`; the stable-s24
manifest (691 entries) has **no** entry, and cannot have one: it was captured at **04:34:00Z**, while this file was
born at **06:51:55Z**, more than two hours later. There is **exactly one content variant** of the artifact.

There is no sibling file sharing this stem in the worktree; the only near-name is the CI matrix the INDEX row
describes (`c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`, eight CI files, marked PENDING). No file
was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Size | **1,256 bytes** |
| Lines | **16** (16 LF, 0 CR, final `\n` present — `split(b"\n")` gives 17 parts with an empty tail) |
| Content bytes | **1,240** (1,256 − 16 newlines) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `55287bf8dd8214417537a61932ecf391abeb00d3` |
| birth / mtime / mode | `2026-12-17 06:51:55.297023526Z` / `2026-12-17 06:51:55.298023526Z` / `644` |
| Tabs / CR / non-ASCII | **0 / 0 / 0** — the file is pure ASCII end to end, so chars = bytes on every line |
| Empty lines | **exactly two**: L7 and L11 (both zero bytes) |
| Trailing whitespace | **none on any line**; leading whitespace only on L12 (two spaces) |
| Longest line | **L10, 429 B**; shortest non-empty line is L8/L15 (3 B each) |

Birth and mtime differ by one millisecond in the same second, so the record was written once and not touched
afterwards; the frozen final-snapshot copy confirms it.

## 2. The whole file, verbatim (byte-exact block, L1–L16)

```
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

Line map:

- **L1** the recorded command — two environment assignments (`MEMDIO_PARITY_REQUIRE=1` and the opt-out
  `MEMDIO_USE_RUST=0`), the relative interpreter `.venv/bin/python`, `-m pytest -q`, and **two** test-file arguments.
- **L2** `Versions: Python 3.11.2, pytest 9.2.0` — one inline, comma-separated line.
- **L3** the `uname` host line, starting with the bare label `Host: ` (no `#`), carrying the host token
  `a7yr9xquq7`, the kernel `7.0.0-38-generic`, the mid-line `#38-Ubuntu` build tag, `PREEMPT_DYNAMIC` and a
  **single** space in `Fri Sep 4`.
- **L4** `UTC: Thu Dec 17 06:51:07 UTC 2026` — the run timestamp, 48 seconds before the file's own birth time.
- **L5** `HEAD: 64fae9b` — the capture-time commit in **7-character** form.
- **L6** the snapshot digest the run cited, `Snapshot Manifest SHA256: dbaf5a1d…cd91`.
- **L7** a blank line.
- **L8** `---` — a three-hyphen separator.
- **L9** the 185-byte pytest-asyncio deprecation line (`plugin.py:306:`), with the option name in double quotes.
- **L10** the 429-byte continuation paragraph, unwrapped, ending `Set it to "fixture-scope" to keep the current
  behavior.`
- **L11** a blank line.
- **L12** pytest's indented source echo (`  warnings.warn(...)`), the only indented line in the file.
- **L13** the progress line: **16** dots, **57** spaces, `[100%]` = 79 bytes.
- **L14** `16 passed in 14.72s`.
- **L15** `---` — the second three-hyphen separator.
- **L16** `Exit Code: 0` — the final line and the file's only verdict.

## 3. Per-line measurements (L1–L16)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 146 | 146 | 0–145 | 0 | 0 |
| L2 | 37 | 37 | 147–183 | 0 | 0 |
| L3 | 115 | 115 | 185–299 | 0 | 0 |
| L4 | 33 | 33 | 301–333 | 0 | 0 |
| L5 | 13 | 13 | 335–347 | 0 | 0 |
| L6 | 90 | 90 | 349–438 | 0 | 0 |
| L7 | 0 | 0 | 440 | 0 | 0 |
| L8 | 3 | 3 | 441–443 | 0 | 0 |
| L9 | 185 | 185 | 445–629 | 0 | 0 |
| L10 | 429 | 429 | 631–1,059 | 0 | 0 |
| L11 | 0 | 0 | 1,061 | 0 | 0 |
| L12 | 76 | 76 | 1,062–1,137 | 2 | 0 |
| L13 | 79 | 79 | 1,139–1,217 | 0 | 0 |
| L14 | 19 | 19 | 1,219–1,237 | 0 | 0 |
| L15 | 3 | 3 | 1,239–1,241 | 0 | 0 |
| L16 | 12 | 12 | 1,243–1,254 | 0 | 0 |

Span **bytes 0–1,254 = 1,255 bytes** (the sixteen lines joined by fifteen newlines); the L16-terminating newline
is byte **1,255**, which is the file's last byte, so the file is **1,255 + 1 = 1,256 bytes**. The window is
**1,240 content bytes + 16 newline bytes = 1,256 bytes**, and because the file is pure ASCII the character
count equals the byte count everywhere. **L7 and L11 are the only empty lines** (the table shows them with a single
offset because they occupy no bytes — the newline after each is the byte following that position), **no line has
trailing whitespace**, and the only leading whitespace in the whole file is the two spaces on **L12**.

## 4. Byte-exactness traps

- **The two blank lines are structural, not incidental.** L7 separates the header block from the warning, and L11
  sits *inside* the warning block, between the paragraph and the source echo. Dropping either changes the line
  count from 16 and shifts every offset below it by one.
- **The separators are `---`, three hyphens**, and there are exactly two (L8, L15). Unlike the c1/c2/c3/c6/c12
  records there are **no 80-wide `=` or `-` rules** in this file, and no title block, so a "strip the rules" pass
  written for those files would delete both separators here.
- **L3 has a single space in `Fri Sep 4`**, where the c3 record's host line (`L5`) and the c6 record's (`L13`) contain
  `Fri Sep  4` with **two** spaces. The rest of the string is character-for-character identical (verified by
  comparing `c7 L3[6:]` with `c3 L5[8:]`, which differ only at that space), so this file's host line has been
  whitespace-collapsed somewhere in its production. It must be quoted as-is; "restoring" the second space would
  make it disagree with the bytes, and "fixing" the other records to match would corrupt them.
- **L1 is relative where other records are absolute.** It uses `.venv/bin/python` (not
  `/home/node/work/memdio/.venv/bin/python` as on c3's `command:` line), carries **two** env assignments in the
  order `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0`, and passes the two test files in a fixed order
  (`test_codec_parity_matrix.py` then `test_codec_determinism.py`). One space between tokens, no quotes, no
  continuation.
- **L2 is an inline list**, `Versions: Python 3.11.2, pytest 9.2.0`, with exactly one comma and no line breaks —
  a different header convention from the `Label : value` blocks used by the c1/c2/c3/c6 records.
- **L5 is a seven-character SHA**, `64fae9b`, where the c1/c3/c6 headers print the full 40-hex commit. The short
  form is not a truncation artefact to be expanded.
- **L6 names a manifest that predates the file.** `dbaf5a1d…cd91` is the **stable-s24** manifest digest (captured
  04:34:00Z); this file was written at 06:51:55Z, so the manifest it cites cannot contain it. The manifest that does
  contain it is the later **final-s24** one, `b3944c7e…`. Both facts are true and must not be swapped; the key
  spelling is also unusual — `Snapshot Manifest SHA256` with no dot in `Manifest`.
- **L9 and L10 are the long warning variant.** L9 is the 185-byte `plugin.py:306:` line with the option name in
  double quotes; L10 is the **429-byte** paragraph that ends with `Set it to "fixture-scope" to keep the current
  behavior.` The c6 record carries a shorter **369-byte** wording of the same warning, so the two are not
  interchangeable; L10 contains **seven** quoted tokens (14 `"` characters), one colon and no semicolons.
- **L12 begins with exactly two spaces** — the indented `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`
  source echo, the only indented line in the file.
- **L13's padding is 57 spaces**, and the dot count is **16** — equal to the pass count on the next line. The c3
  record's equivalent line has 11 dots and 62 spaces, so the width is pytest's, not a constant to reuse.
- **L14's `14.72s` belongs to this run only.** c3 ran the same kind of gate in `1.29s` and c6 in `11.59s`; these are
  different runs and must not be reconciled.
- **L16 is `Exit Code: 0`** — capital `E`, capital `C`, one space after the colon, and no trailing text, PASS word
  or `#` marker. c3 writes `exit code: 0` (lower case) and c1 writes `Exit code     : 0  →  PASS` (padded, with an
  arrow); three files, three shapes, all correct as written.
- **The file is minimal**: it has no explicit verdict keyword (no `C7-VERDICT=…`), no `VERIFY SUMMARY` block, no
  `Run N` label and no rules. Its binding evidence (UTC, HEAD, manifest digest) is inside the file rather than in a
  header above it, so the whole file — not a slice — is the quote, and nothing here may be "completed" from the
  style of the other records.

## 5. What the file asserts, and which parts reproduce read-only

| Claim (line) | Live read-only check |
|---|---|
| The command runs the two codec test files with `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0` (L1) | ✅ both files exist and are tracked-clean: `tests/test_codec_parity_matrix.py` (22,337 B) and `tests/test_codec_determinism.py` (7,668 B); the same two files and flags are the criterion-7 proof command in `plans/phase5-exit-criteria.md:11` |
| `16 passed in 14.72s` (L14) and 16 progress dots (L13) | ✅ the two test files contain **12** and **4** top-level `test_` functions respectively — **16** in total, with no `parametrize` — so the dot count, the pass count and the static test inventory agree arithmetically; the timing itself is taken on the record |
| `Python 3.11.2, pytest 9.2.0` (L2) | recorded versions; they match the c1 and c3 records captured on the same host earlier the same morning; **not** re-queried by running the tools |
| Host line (L3) | ✅ the string equals the c3/c6 host line with the double space in `Fri Sep  4` collapsed to one — everything else (kernel, build tag, `PREEMPT_DYNAMIC`, date, `x86_64 GNU/Linux`) is identical |
| `UTC: Thu Dec 17 06:51:07 UTC 2026` (L4) | consistent with the file's birth at `06:51:55Z` (48 s later, i.e. written after the run) and with the toolchain-fix rebuild at `07:47Z`, which came later still |
| `HEAD: 64fae9b` (L5) | ✅ the same commit as the `64fae9be…` header lines in the c1/c2/c3/c6 records; the live HEAD is `e1b9066`, so this is a capture-time value, not current state |
| `Snapshot Manifest SHA256: dbaf5a1d…cd91` (L6) | ✅ exactly the live `sha256sum` of `phase5-results/source-snapshot-s24/manifest.json` (captured 04:34:00Z, 691 entries) — the digest existed before this file and therefore lists no entry for it |
| Warning block (L9, L10, L12) | ✅ L9 and L10 are **byte-identical** to the c3 record's L63 and L64 (185 B and 429 B), so the same pytest-asyncio wording was captured on both runs; L12's source echo is the same line in both |
| `Exit Code: 0` (L16) | recorded verdict; **not re-executed** — no pytest, cargo or maturin run was performed here |

So the identity, the host environment, the cited manifest, the test inventory and the warning text all verify against
the live tree; only the run's own timing and exit status rest on the record.

## 6. What the file is (and what it is not)

It is the **complete criterion-7 evidence for the opt-out leg**: with `MEMDIO_PARITY_REQUIRE=1` still set (parity
required) but `MEMDIO_USE_RUST=0` (the Rust accelerator opted out), the two codec test files pass 16 of 16 and the
process exits 0. It is deliberately minimal — six header lines, a warning block, one progress line, one summary, one
exit line — and it is the only record of that run.

It is **not** a snapshot of the tree and contains no hashes of its own files: it names a manifest digest (L6) that
predates it, and its HEAD (L5) is the abbreviated capture-time commit. It is also not the opt-in counterpart (the
c12/c3 records cover the native path) and not the CI matrix of eight `USE_RUST0` combinations that `INDEX.md` row 7
describes; this is a single local run.

Criterion 7 itself is `plans/phase5-exit-criteria.md:11`, tagged **Local-only**:
`MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py
tests/test_codec_determinism.py` exits 0. The file supplies exactly that command (with the `.venv/bin/python -m`
prefix), its 16-pass summary and the exit status; it does not re-run the gate.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c7-l1-16-bg-s26.md:17–19` | 1,256 B, sha `7cf06505…3ca58`, 16 lines; L14 `16 passed in 14.72s`; L13 16 dots | ✅ identical |
| `work-p5-c7-l1-16-bu-s26.md:12–13,31,40` | 1,256 B / 16 lines / same sha; the full-file description (command with `MEMDIO_USE_RUST=0`, versions, host, UTC, HEAD, manifest sha, warning, dots, `Exit Code: 0`) | ✅ identical |
| `work-p5-c7-l1-16-bw-s26.md:22,24,51,62` | same identity; content bytes **1,240** + 16 LF = 1,256; L7 and L11 blank; `Exit Code: 0` final | ✅ identical (this report adds the per-line offsets, the indent census and the host-spacing finding) |
| `work-p5-c7-l1-11-bc-s26.md:17–18,77` | the L1–L11 header quote, same 1,256 B / `7cf06505…` identity | ✅ non-overlapping prefix of this file |
| `work-p5-c7-footer-j-s26.md:13,23,25,39` | 16 lines, so L16 is final; footer L12–L16; 1,256 B; L14 `16 passed in 14.72s` | ✅ |
| `work-p5-c7-tail-lines-ai-s26.md:16–21,29` | 1,256 B, sha, tail `---` (L15) / `Exit Code: 0` (L16) | ✅ |
| `work-p5-c7-tail-exact-ay-s26.md` | tail lines of the same file | ✅ same bytes |
| `work-p5-c7-distinct-variants-v-s26.md:21–22,30–31` | exactly **one** content variant and exactly **one** snapshot copy (final-s24 tree); 1,256 B / 16 lines / `7cf06505…` / md5 `03b86dec…` | ✅ reproduced, including the md5 |
| `work-p5-c7-manifest-entries-u-s26.md:12–13,20–21` | manifest entry 1,256 B / same sha, live match | ✅ |
| `review-work-p5-c7-evidence-sha-check-s26.md:8–11` | sha, live size 1,256 B, 16 lines, trailing newline; the older 1,312-byte claim in `work-p5-c7-evidence-lines-s26.md` is wrong | ✅ 1,256 B confirmed; the 1,312-byte figure is not supported by the live file |
| `review-work-p5-c7-files-s26.md:9,11` | identity plus content spot-checks (L1 command, L2 versions, L4 UTC, L5 HEAD, L13 16 dots, L14, L16) | ✅ every cited line matches |
| `review-work-p5-c7-optout-exit-s26.md:13` | tracked, 1,256 B / 16 lines / sha; command, 16-pass summary and exit-0 marker match; the two test files hold 12 and four test functions | ✅ independently recounted here (12 + 4 = 16) |
| `review-work-p5-c7-optout-claims-s26.md`, `-optout-claims-check-s26.md`, `work-p5-c7-optout-claims-s26.md`, `-claims-fix-s26.md` | opt-out claim reviews of this record | ✅ consistent (no differing size, line count or hash) |
| `phase5-results/INDEX.md:17` (row 7) | names `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8) as **PENDING**, cross-referenced to the c4/c5 `USE_RUST=0` cells | ⚠️ observation only: the row describes the eight-file CI matrix and does not name this `-s24` local record; no edit made |

No record states a different size, line count or hash for this path, and no prior quote of these 16 lines disagrees
with the bytes above.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files`, `git log`, plus `hashlib` re-hashing, byte
  splitting (`split(b"\n")` → 17 parts), offset arithmetic, run-length counts of spaces (L13's 57, L12's two-space
  indent), dot counts, quote/colon/semicolon counts on L10, a per-line codepoint census, a JSON manifest lookup of
  both snapshots with their `captured_at_utc`, a cross-file comparison of the host lines (c7 L3 vs c3 L5 vs c6 L13)
  and of the warning lines (c7 L9/L10 vs c3 L63/L64), and a read-only count of `test_` functions in the two cited
  test files, with `.venv/bin/python` and coreutils.
- The quoted block is the file's own bytes, compared for exact equality with all sixteen live lines (`cmp` for the
  whole file, then a Python equality check of the extracted block); it includes both blank lines, both `---`
  separators, the 185-byte and 429-byte warning lines, the 57-space padding and the final `Exit Code: 0`. It was
  not retyped.
- No test, build, benchmark or gate was run; `pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
  was **not** re-executed under either `MEMDIO_USE_RUST` setting.

Only `plans/work-p5-c7-l1-16-by-s26.md` was written. No source, plan, review, decision or evidence file was edited;
no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-l1-16-by-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:53Z; sizes, hashes, offsets and Git states are capture-time.*