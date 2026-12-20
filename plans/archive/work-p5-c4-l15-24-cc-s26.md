# P5-C4-L15-24-CC-S26 — L15–24 of both C4 evidence files, verbatim

**Task:** quote lines 15–24 verbatim of **both** C4 evidence files —
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and `…USE_RUST1.txt`. In each file the window is the whole raw
pytest output: the begin banner, the pytest-asyncio warning block, the progress line, the pass summary, the end
banner, the exit line and its trailing blank line.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call, and **no pytest run** — neither leg
of the codec matrix was re-executed.
**Capture:** **2026-12-17T19:07Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

"Both C4 evidence files" resolves to exactly **two** paths, and they are the only two `c4-codec-matrix-*` files in
the worktree:

- **A** = `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (the opt-out leg)
- **B** = `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (the opt-in leg)

Each has **one** snapshot tree copy under `phase5-results/source-snapshot-final-s24/tree/phase5-results/`, and each
copy is **byte-identical** to its live file (`cmp` plus `sha256sum`). The final-s24 manifest lists both paths once
each, at the exact live sizes and digests. The stable-s24 manifest (691 entries, captured
`2026-12-17T04:34:00Z`) lists **neither**: both files were born at `04:35:34Z` and `04:35:51Z`, i.e. after that
capture. There are **no other variants** and no sibling names such as `-USE_RUST0-py3.12-…`; the 16-cell
`{py}×{os}` matrix was superseded for C4 (see `phase5-results/INDEX.md:14`). No file was created, moved or renamed.

## 1. File identity

| Property | A — `…USE_RUST0.txt` | B — `…USE_RUST1.txt` |
|---|---|---|
| Size | **2,818 bytes** | **2,817 bytes** |
| Lines | **34** (34 LF, 0 CR, final `\n` present) | **34** (34 LF, 0 CR, final `\n` present) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git | tracked, clean (`git status --porcelain` empty); single add `dfdef82` | tracked, clean; single add `dfdef82` |
| HEAD blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| birth / mtime (UTC) | `04:35:34.063967138Z` / `04:35:42.434967537Z` | `04:35:51.347967962Z` / `04:35:51.347967962Z` |
| Mode | `644` | `644` |
| Tabs / CR | 0 / 0 | 0 / 0 |
| Non-ASCII (whole file) | **6** em dashes U+2014 on L1 (×2), L4, L11, L13, L25 — **all outside the window** | same six, same lines |
| Non-ASCII in L15–L24 | **none — the window is pure ASCII in both files** | **none** |
| Empty lines (whole file) | L18 and L24 — **both inside the window** | L18 and L24 — both inside |
| Lines that differ between A and B | **L1, L2, L8, L21** only | (same four) |

The two files share every byte except four lines: L1 (`USE_RUST=0` vs `USE_RUST=1`, same length), L2 (own file
name), L8 (the env-assignment prefix of the command) and L21 (the timing). **Only L21 is inside the window**, and
it is one character shorter in B (`9.34s` vs `14.66s`), which is exactly the 2,818 − 2,817 = **1-byte** file-size
difference.

## 2. L15–24, verbatim (two byte-exact blocks)

**A — `…USE_RUST0.txt`, L15–L24:**

```
--- BEGIN FULL OUTPUT ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 14.66s
--- END FULL OUTPUT ---
Exit code: 0

```

**B — `…USE_RUST1.txt`, L15–L24:**

```
--- BEGIN FULL OUTPUT ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 9.34s
--- END FULL OUTPUT ---
Exit code: 0

```

Line map — the window is the **entire raw stdout body**, and it is the only part of either evidence file that is
machine output rather than a hand-written header:

- **L15** `--- BEGIN FULL OUTPUT ---` — the opening banner: three hyphens, a space, five words, a space, three
  hyphens. No `#` marker.
- **L16** the **185-byte** `pytest_asyncio/plugin.py:306:` deprecation line, with the option name in double quotes.
- **L17** the **429-byte** continuation paragraph, unwrapped, ending `… Set it to "fixture-scope" to keep the
  current behavior.`
- **L18** a blank line.
- **L19** the **two-space-indented** `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`
  source echo — the only indented line in the window.
- **L20** the progress line: **12 dots**, **61 spaces**, `[100%]` = 79 bytes.
- **L21** the pass summary — `12 passed in 14.66s` in A, `12 passed in 9.34s` in B.
- **L22** `--- END FULL OUTPUT ---` — the closing banner, 23 bytes.
- **L23** `Exit code: 0` — capital `E`, lower-case `c`, one space after the colon, no padding, no verdict word.
- **L24** a blank line — the window ends here; L25 starts the hand-written result commentary (`# Result: PASS. …`).

Above the window sit L1–L14: title, own file name, criterion quote, capture stamp, working directory, the exact
command, interpreter and pytest versions, host OS, `uname -a`, the “Ubuntu SMP is only the kernel string” note and
the gate statement. Below it sit L25–L34: the PASS result, the “skipped does not appear” assertion, the 12-test
required set and the skip-policy verdict.

## 3. Per-line measurements (L15–L24)

**A — `…USE_RUST0.txt`:**

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L15 | 25 | 25 | 1,211–1,235 | 0 | 0 |
| L16 | 185 | 185 | 1,237–1,421 | 0 | 0 |
| L17 | 429 | 429 | 1,423–1,851 | 0 | 0 |
| L18 | 0 | 0 | 1,853 | 0 | 0 |
| L19 | 76 | 76 | 1,854–1,929 | 2 | 0 |
| L20 | 79 | 79 | 1,931–2,009 | 0 | 0 |
| L21 | 19 | 19 | 2,011–2,029 | 0 | 0 |
| L22 | 23 | 23 | 2,031–2,053 | 0 | 0 |
| L23 | 12 | 12 | 2,055–2,066 | 0 | 0 |
| L24 | 0 | 0 | 2,068 | 0 | 0 |

**B — `…USE_RUST1.txt`:**

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L15 | 25 | 25 | 1,211–1,235 | 0 | 0 |
| L16 | 185 | 185 | 1,237–1,421 | 0 | 0 |
| L17 | 429 | 429 | 1,423–1,851 | 0 | 0 |
| L18 | 0 | 0 | 1,853 | 0 | 0 |
| L19 | 76 | 76 | 1,854–1,929 | 2 | 0 |
| L20 | 79 | 79 | 1,931–2,009 | 0 | 0 |
| L21 | 18 | 18 | 2,011–2,028 | 0 | 0 |
| L22 | 23 | 23 | 2,030–2,052 | 0 | 0 |
| L23 | 12 | 12 | 2,054–2,065 | 0 | 0 |
| L24 | 0 | 0 | 2,067 | 0 | 0 |

For **A** the span is **bytes 1,211–2,068 = 858 bytes** = 848 content bytes + all **ten** line terminators (nine
between the lines plus L24’s own); the block quoted above (the ten lines joined by nine newlines) is **857 bytes**.
L24’s newline is byte 2,068 and L25 begins at byte **2,069**. For **B** the span is **bytes 1,211–2,067 = 857
bytes** = 847 content + ten terminators, and the joined block is **856 bytes**; L24’s newline is byte 2,067 and L25
begins at byte **2,068**. Both windows are pure ASCII, so chars = bytes everywhere; **L18 and L24 are empty** (shown
with a single offset because they occupy no bytes), **no line has trailing whitespace**, and the only leading
whitespace is the **two spaces on L19**.

## 4. Byte-exactness traps

- **This window contains no `#` character at all.** Unlike the c1/c2/c3/c6/c7 header quotes, L15–L24 are raw
  process output: the banners, the warning, the progress line and the summary are unmarked, so any rule that
  “quotes the comment lines” or strips lines that do not start with `#` deletes the whole window.
- **Two blank lines are inside the window, not around it.** L18 sits *between* the warning paragraph and its source
  echo; L24 closes the output block before the commentary resumes. Both are zero-byte lines terminated by a lone
  `\n`; dropping either changes the count from 10 and shifts every later offset by one.
- **Only L21 differs between the two files** — and it is the whole reason the sizes differ. `12 passed in 14.66s`
  (A, 19 B) versus `12 passed in 9.34s` (B, 18 B). Everything else in the window is byte-identical, including the
  12 dots of L20.
- **The one-byte size gap shifts B’s offsets after L21.** Both files start L15 at 1,211 and L21 at 2,011, and they
  agree byte-for-byte through L20; but A’s L21 is 19 B and B’s is 18 B, so A’s L22–L24 start at 2,031 / 2,055 /
  2,068 while B’s start at 2,030 / 2,054 / 2,067. Offsets computed on one file are wrong for the other from L22
  onward.
- **The two banners are asymmetric.** `--- BEGIN FULL OUTPUT ---` is **25 B**; `--- END FULL OUTPUT ---` is **23 B**
  (shorter by the two letters of “BEGIN”); both use exactly three hyphens on each side and single spaces. There are
  **no 80-wide `=` or `-` rules** anywhere in either file, so a “strip the rule” pass written for the c3/c6/c12
  records would delete nothing here and could miss the banner structure entirely.
- **L16/L17/L19 are byte-identical to the warning captured in the c3 and c7 records** (c3 L63/L64/L66, c7 L9/L10/L12):
  185 B, 429 B, 76 B. L17 is the **long 429-byte** wording; the c6 record carries a shorter **369-byte** variant of
  the same warning. The two wordings are not interchangeable.
- **L20’s padding is 61 spaces**, and the dot count is **12**, matching the 12 passes on the next line. The c7
  record’s equivalent line has 16 dots and 57 spaces; the width is pytest’s, not a constant.
- **L23’s shape is its own.** `Exit code: 0` — capital `E`, lower-case `c`, single space, no padding, no `PASS` and
  no arrow. Compare c7 `Exit Code: 0` (capital `C`), c3 `exit code: 0` (all lower case) and c1
  `Exit code     : 0  →  PASS` (padded, with an arrow): four records, four shapes, each correct as written.
- **L21’s timing belongs to this run only.** A ran in `14.66s`, B in `9.34s`; c7 ran `16 passed in 14.72s` and c3
  `11 passed in 1.29s`. None of these may be “reconciled”.
- **The windows are pure ASCII while the files are not.** Each file carries six em dashes, on L1 (two), L4, L11,
  L13 and L25 — every one outside L15–L24. A file-level character count therefore exceeds the window’s byte count
  in neither direction, but the asymmetry still has to be stated, because L1’s two em dashes make that line
  84 chars / 88 B while every window line has chars = bytes.

## 5. What the windows assert, and which parts reproduce read-only

| Claim | Live read-only check |
|---|---|
| A ran `12 passed in 14.66s`, B ran `12 passed in 9.34s` (L21) | recorded timings; not re-measured. The **count** is corroborated: `tests/test_codec_parity_matrix.py` (22,337 B, tracked-clean) contains exactly **12** top-level `def test_` functions and no `parametrize`, so 12 dots = 12 collected = 12 passed both statically and on the record |
| Both legs exited `0` (L23) | recorded verdicts; **not re-executed** — neither `MEMDIO_USE_RUST=0` nor `MEMDIO_USE_RUST=1` pytest run was performed here |
| The warning block (L16, L17, L19) | ✅ identical 185 / 429 / 76-byte lines appear in the c3 and c7 records captured the same morning, so the pytest-asyncio wording is the same across records |
| The progress line’s 12 dots and `[100%]` (L20) | ✅ pytest renders one dot per passing test; 12 dots, 61 spaces and `[100%]` are arithmetically consistent with 12 collected tests |
| File identity and snapshot binding | ✅ final-s24 manifest entries: A `2,818` / `8787971e…748b`, B `2,817` / `8d94c63b…f246`; both tree copies are byte-identical to the live files (`cmp`, `sha256sum`) |
| The command, versions, host and gate (L1–L14, above the window) | unchanged from the c1/c3/c7 records: `MEMDIO_PARITY_REQUIRE=1` gate, Python 3.11.2, pytest 9.2.0, Debian 12, kernel `7.0.0-38-generic` |
| Criterion-4 outcome | L25 (below the window) states `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored`, and L27 says the 12-test set was collected with `--collect-only -q`; neither line is part of the quote |

So the counts, the warning text, the file identity and the snapshot binding all verify against the live tree; only
the two timings and the recorded exit code rest on the records themselves.

## 6. What the windows are (and what they are not)

They are the **only machine-produced part** of the C4 evidence: the exact stdout of `pytest -q` for the codec matrix
in each accelerator mode — deprecation warning, source echo, 12-dot progress line, the pass summary in that leg’s
time, the end banner and the shell exit code.

They are **not** the header (L1–L14: title, criterion quote, capture stamp, command, interpreter, host, gate) and
**not** the result commentary (L25–L34: PASS statement, “skipped” absence claim, 12-test required set, skip-policy
verdict). They are also not the binding to a revision or snapshot: unlike the c1/c2/c3/c6/c7 headers, **neither C4
file records a HEAD, a snapshot id or a manifest digest** — that gap is documented in
`review-work-p5-c4-header-compliance-s26.md:13–14`, and the file-to-snapshot binding here comes from the final-s24
manifest, not from the files’ own bytes.

Criterion 4 itself is `plans/phase5-exit-criteria.md:8`, tagged **Local-only**:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. The two windows document both
accelerator modes of that command.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c4-l15-24-bv-s26.md:11–12,23,38,44,48` | same two ranges; A 2,818 B, B 2,817 B; only L21 differs; L24 empty in both; L17 long warning | ✅ identical (this report adds the two offset columns, the span/content arithmetic and the ±1-byte offset shift) |
| `work-p5-c4-l15-24-bm-s26.md:11–19,25–31` | the same two ranges as bare quotes | ✅ same bytes |
| `work-p5-c4-l25-34-bt-s26.md:20–21,112–113` | 34 L; A 2,818 B / `8787971e`, B 2,817 B / `8d94c63b`; L25 starts the trailing window | ✅ consistent: this window ends at L24, L25 at byte 2,069 (A) / 2,068 (B) |
| `work-p5-c4-l1-14-bc-s26.md:20–21,26,121–122` | L1–L14 header quote; the 1-byte delta is L21 (`14.66s` vs `9.34s`) | ✅ same attribution |
| `work-p5-c4-l1-10-by-s26.md`, `-bh-s26.md`, `-bl-s26.md` | L1–L10 quotes; L15 banner and L21 result line named | ✅ non-overlapping |
| `work-p5-c4-snapshot-copies-s-s26.md:13–16,37` | one snapshot copy per file, identical, matching the manifest | ✅ reproduced with `cmp` and `sha256sum` |
| `review-work-p5-c4-evidence-facts-s26.md:8` | A 2,818 B / `8787971e`, B 2,817 B / `8d94c63b`, both tracked-clean | ✅ |
| `review-work-p5-c4-files-s26.md:9,11,12` | identity; L21 timings; L25 result; INDEX row 4 claims 12/12, 0 skipped, both exit 0 | ✅ every cited line matches |
| `review-work-p5-c4-header-compliance-s26.md:13–14` | no HEAD/snapshot/manifest/source hash in either file; live digests `8787971e…748b` / `8d94c63b…f246` | ✅ |
| `phase5-results/INDEX.md:14` (row 4) | both legs PRESENT (local Debian py3.11), both exit 0, 12/12 passed, 0 skipped, “never ubuntu” | ✅ observation only: it names exactly these two files; no edit made |

No record states a different size, line count or hash for either path, and no prior quote of L15–L24 disagrees with
the bytes above.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files`, `git log`, plus `hashlib` re-hashing, byte
  splitting (`split(b"\n")` → 35 parts per file), offset arithmetic, per-line char/byte counts, a leading-space
  census, dot/space counts on L20, a whole-file line-by-line diff of A against B, a per-line em-dash census, a
  JSON manifest lookup in both snapshots, and a read-only count of `def test_` functions in
  `tests/test_codec_parity_matrix.py`, with `.venv/bin/python` and coreutils.
- Each quoted block was extracted from its own file’s bytes and compared for exact equality with the live L15–L24
  (A a 857-byte block inside an 858-byte span, B a 856-byte block inside a 857-byte span — including both banners,
  the two blank lines, the two-space indent on L19, the
  61-space padding on L20 and the differing L21); neither was retyped.
- No test, build, benchmark or gate was run; neither `MEMDIO_USE_RUST=0` nor `MEMDIO_USE_RUST=1` pytest run was
  re-executed.

Only `plans/work-p5-c4-l15-24-cc-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l15-24-cc-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:07Z; sizes, hashes, offsets and Git states are capture-time.*