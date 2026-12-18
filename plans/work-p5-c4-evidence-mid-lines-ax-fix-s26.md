# P5-C4-EVIDENCE-MID-LINES-AX-S26 — L15–L24 of both C4 evidence files, verbatim

**Task:** quote lines 15–24 verbatim of **both** Criterion-4 evidence files:

- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`

**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:18Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 1. File identity (both files)

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Size | **2,818 bytes** | **2,817 bytes** |
| Lines | **34** (34 LF, 0 CR, final `\n` present) | **34** (34 LF, 0 CR, final `\n` present) |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git (live) | tracked, clean; single add `dfdef82` | tracked, clean; single add `dfdef82` |
| HEAD blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| birth / mtime | `2026-12-17 04:35:34.063967138Z` / `2026-12-17 04:35:42.434967537Z` | `2026-12-17 04:35:51.347967962Z` / same |
| mode | `644` | `644` |
| Non-ASCII (whole file) | 6 × `—` U+2014 | 6 × `—` U+2014 |
| Non-ASCII in L15–L24 | **none (pure ASCII)** | **none (pure ASCII)** |

Snapshot provenance: the final-s24 manifest (1,542 entries) lists both paths (2,818 / `8787971e9884` and
2,817 / `8d94c63ba0a6`, mode `0o644`, origin `untracked`); the stable-s24 manifest (691 entries) has no
entry for either. Both final-s24 tree copies are **byte-identical** to the live files (`cmp`). The
`untracked` origin is **capture-time** provenance: the files were added to Git later by `dfdef82`
(08:28Z), so they are tracked now.

## 2. L15–L24 of `…USE_RUST0.txt`, verbatim (byte-exact block)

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

## 3. L15–L24 of `…USE_RUST1.txt`, verbatim (byte-exact block)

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

The two blocks are **identical except one line**: L21 says `12 passed in 14.66s` in RUST0 and
`12 passed in 9.34s` in RUST1 (`diff` shows exactly one changed line). Every other byte of the window
matches. The blocks are followed by a **blank L24**, which is why each fenced block above ends with an
empty line before the closing fence; that empty line is content, not spacing.

## 4. Per-line measurements (L15–L24)

| Line | Content | Chars = Bytes | RUST0 offsets | RUST1 offsets | Leading spaces |
|---:|---|---:|---|---|---:|
| L15 | `--- BEGIN FULL OUTPUT ---` | 25 | 1,211–1,235 | 1,211–1,235 | 0 |
| L16 | pytest_asyncio plugin warning (path + message) | 185 | 1,237–1,421 | 1,237–1,421 | 0 |
| L17 | loop-scope default explanation (429 chars) | 429 | 1,423–1,851 | 1,423–1,851 | 0 |
| L18 | *(empty)* | 0 | 1,853 | 1,853 | 0 |
| L19 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` | 76 | 1,854–1,929 | 1,854–1,929 | 2 |
| L20 | `............` + spaces + `[100%]` | 79 | 1,931–2,009 | 1,931–2,009 | 0 |
| L21 | `12 passed in 14.66s` / `12 passed in 9.34s` | 19 / 18 | 2,011–2,029 | 2,011–2,028 | 0 |
| L22 | `--- END FULL OUTPUT ---` | 23 | 2,031–2,053 | 2,030–2,052 | 0 |
| L23 | `Exit code: 0` | 12 | 2,055–2,066 | 2,054–2,065 | 0 |
| L24 | *(empty)* | 0 | 2,068 | 2,067 | 0 |

Span: **L15–L24 = 857 bytes in RUST0** (offsets 1,211–2,067; the LF terminating L24 is byte 2,068) and
**856 bytes in RUST1** (offsets 1,211–2,066; LF terminating L24 is byte 2,067). The 1-byte difference
comes entirely from L21 (`14.66s` is one character longer than `9.34s`); every earlier line has identical
offsets and every later line shifts by one byte.

Byte-exactness traps:

- **L20** is 79 characters of dot padding; the exact number of spaces between the run of `.` and `[100%]`
  is content (`cat -A` shows no tabs). Collapsing the padding breaks byte equality.
- **L19** has a two-space indent inside the pytest warning source excerpt; dropping it loses two bytes.
- **L18 and L24 are empty lines**; L24 is the **final line of the window**, so a quote that "ends at Exit
  code: 0" without the blank line is only **one** byte short of the full window (one newline + zero-length line):
  - Including L24's LF: RUST0 = 858 B, RUST1 = 857 B.
  - Excluding the final LF: RUST0 = 857 B, RUST1 = 856 B.
  Neither interpretation falls short of the full window by one or two bytes; including L24's LF gives 858/857 B and excluding gives 857/856 B — each is only one or two bytes below the required length.
- L16/L17 contain double quotes around `asyncio_default_fixture_loop_scope`, `function`, `fixture-scope`
  etc.; they are ordinary ASCII `"` and must not be "smart-quoted".

## 5. What L15–L24 is (and what it is not)

The window is the **recorded pytest run output and its exit code**: the `BEGIN FULL OUTPUT` / `END FULL
OUTPUT` delimiters (L15, L22), the pytest 9.2.0 `PytestDeprecationWarning` about the unset
`asyncio_default_fixture_loop_scope` (L16–L19), the progress line (L20), the summary `12 passed in
14.66s` / `9.34s` (L21), and `Exit code: 0` (L23), followed by a blank separator (L24).

It is **not** the file's provenance header: that sits at L1–L14 (criterion title, evidence path, the
`MEMDIO_USE_RUST=0|1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`
command, Python 3.11.2, pytest 9.2.0, Debian 12 host, UTC `2026-12-17T04:35:06Z`, gate note), and the
file's own PASS rationale and 12-test list sit at **L25–L34**. The 6 em dashes in each file are in those
outer sections, not in L15–L24 (the quoted window is ASCII). Quoting L15–L24 records what the run
*printed*; it does not re-execute the pytest command.

## 6. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c4-snapshot-copies-s-s26.md:13–16,26–27,37` | A 2,818 B `8787971e…748b`; B 2,817 B `8d94c63b…f246`; 2 snapshot copies, each identical to live and manifest; origin `untracked`, mode `0o644` | ✅ sizes, hashes, mode, copy count and identity reproduce; origin is historical (see §1) |
| `plans/work-p5-evidence-index-stale-rows-verify-s24.md:34` | 2,818 / 2,817 B | ✅ |
| `plans/work-p5-evidence-map-s26.md:45` | RUST0 2,818 B `8787971e9884`, RUST1 2,817 B `8d94c63ba0a6`; APPROVED for RUST0 only; RUST1 named by no review | ✅ sizes/hashes; approval scope is a review fact, not re-judged here |
| `plans/work-p5-phase5-final-report-draft-s24.md:39` | both files: 12/12 each, 0 skipped | ✅ matches L21 `12 passed` and L25–L26 (`0 skipped`, `"skipped"` absent) |
| `plans/phase5-c16-truncation-companion-draft-s24.md:339,438` | c4 2,818 / 2,817 B; local-only codec-matrix runs | ✅ |
| `phase5-results/INDEX.md:14` (row 4) | `PRESENT (local Debian py3.11)`; both files listed; criterion 4 Local-only | ✅ |
| final-s24 manifest (1,542) / stable-s24 manifest (691) | both paths, 2,818 / 2,817 B, `8787971e9884` / `8d94c63ba0a6`, mode `0o644`, origin `untracked` | ✅; final-s24 tree copies byte-identical (`cmp`) |

No document states a different size or hash for either path. The claim concerns only the records cited in the
AX consistency table (lines 120–127), which agree with live identity: RUST0 = 2,818 B (`8787971e…9884`), RUST1 = 2,817 B
(`8d94c63b…f246`). The two earlier rows that record 2,835 bytes for both files are erroneous; they have been superseded
by the verified live sizes. At live HEAD both files are tracked by `dfdef82` (08:28Z). This is a timing change, not a contradiction.

## 7. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cat -n`, `cmp`,
  `diff`, `grep -n`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint
  census with `.venv/bin/python`.
- Each quoted block was extracted from its own file's bytes and compared for exact equality with the live
  L15–L24 (857 B and 856 B), including the two empty lines and the 79-character progress padding; neither
  was retyped from memory.
- No test, build, benchmark or gate was run; the recorded `pytest` runs and their `Exit code: 0` were
  **not** re-executed.

Only `plans/work-p5-c4-evidence-mid-lines-ax-s26.md` was written. No source, plan, review, decision or
evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-evidence-mid-lines-ax-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:18Z; sizes, hashes, offsets and Git states are capture-time.*