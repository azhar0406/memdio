# P5-C6-L1-12-CO-S26 — L1–12 of `c6-loader-pipeline-parity-s24.txt`, verbatim

**Task:** quote lines 1–12 verbatim of `c6-loader-pipeline-parity-s24.txt`.
**Answer:** the window is **12 lines**, **807 bytes** at byte offsets **0–806**, and it is the file's **whole
header**: two 80-`=` rules framing the criterion-6 title, then the nine padded `label : value` provenance lines
(command, working directory, UTC start/end, HEAD, snapshot manifest sha256, Python, pytest, host OS). The file is
pure ASCII, so the window is 796 characters and 796 bytes of content plus 11 newlines.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no pytest, no build, no benchmark**; no network call. The
recorded run was not re-executed.
**Capture:** **2026-12-17T19:59Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`c6-loader-pipeline-parity-s24.txt` resolves to exactly one live path,
**`phase5-results/c6-loader-pipeline-parity-s24.txt`** (1,895 B, 24 lines). The `c6-loader-contract-…` names that
`phase5-results/INDEX.md:16` asks for are a **different, not-yet-present** evidence family — no file matching
`c6-loader-contract*` exists yet — and the many `plans/work-p5-c6-*` / `plans/review-work-p5-c6-*` files are
reports *about* criterion 6, not copies of it. Snapshot binding is partial and expected:

- the file was **born `2026-12-17T07:15:00.088Z`**, i.e. **after** the stable capture
  (`source-snapshot-s24`, `04:34:00Z`, 691 entries), so that manifest has no entry and its tree has no copy;
- it was born **before** the final capture (`source-snapshot-final-s24`, `07:51:12Z`, 1,542 entries), which lists
  it once at 1,895 B / `f157e6541ede…` and stores one `cmp`-identical tree copy at
  `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt`;
- the nested `source-snapshot-s24/tree/…` copy under the final tree does not exist, because the stable tree never
  had the file.

No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | **1,895 bytes** |
| Lines | **24** (`wc -l` = 24; 24 LF; final newline present, **L24 is non-empty**) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`; the only commit touching it is `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-17 07:15:00.088089558Z` / `2026-12-17 07:15:00.089089558Z` / `644` |
| Charset | **pure ASCII**: 0 non-ASCII code points in the whole file, so characters = bytes everywhere |
| Blanks / tabs / CR / trailing spaces | blanks **L14 and L22** (both outside the window); 0 tabs, 0 CR, **0** lines with trailing whitespace |
| Longest line | **369 B**, L17 (the pytest-asyncio advice paragraph, outside the window) |
| Structure | header L1–L14, `FULL TEST OUTPUT` frame L15–L21, exit/verdict tail L22–L24 |

The window is interior at the bottom: L13 (below) is the 137-B `Host/uname` line, and L14 is a blank, so the
header proper is L1–L13 and this window quotes all of it except the uname line.

## 2. L1–12, verbatim (byte-exact block)

Line numbers are **1 through 12**; the block is the file's own bytes from its first byte, with no line-number
prefixes and no re-wrapping.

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
```

## 3. Line map

- **L1** an 80-`=` rule (80 bytes).
- **L2** the title, 82 bytes: `Criterion 6 evidence: loader pipeline parity passes in required native parity mode`.
- **L3** the matching 80-`=` rule.
- **L4–L12** nine `label : value` lines in a fixed padded style: the label is space-padded to **column 25**, the
  `:` sits at **column 26** on every one of the nine lines, and values start at **column 28**:
  - **L4** `Command` → `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` (117 B total);
  - **L5** `Working directory` → `/home/node/work/memdio` (49 B);
  - **L6** `UTC start` → `2026-12-17T07:14:38Z` (47 B);
  - **L7** `UTC end` → `2026-12-17T07:14:50Z` (47 B);
  - **L8** `HEAD` → `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (67 B; full 40-hex form, no short parenthetical);
  - **L9** `Snapshot manifest sha256` → `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (91 B; the 24-character label gets exactly one space before the `:`);
  - **L10** `Python` → `Python 3.11.2` (40 B);
  - **L11** `Pytest` → `pytest 9.2.0` (39 B);
  - **L12** `Host OS` → `Debian GNU/Linux 12 (bookworm)` (57 B).

Counts: **12 lines** = 3 framing lines (L1–L3) + 9 provenance lines (L4–L12); the window has **no blank line**
and no indented line. The next line, L13, is the uname string, and L14 is the blank that ends the header.

## 4. Per-line measurements (L1–L12)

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

Span **bytes 0–806 = 807 bytes**. The window is ASCII throughout, so the 12 lines carry
**796 bytes = 796 characters**, and the **11** terminators of L1–L11 give a fenced block of
content + 11 newlines = **807 bytes**, equal to the span. Because the window begins at byte 0 and L1 is
non-empty, the span and the block both start at the file's first character; L12 ends at 806, its LF is at 807,
and L13 starts at **808**. Indentation is 0 on all 12 lines; the only interior whitespace runs are the label
padding and the single space before each `:`.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| The command (L4) | ✅ `tests/test_loader_pipeline_parity.py` exists (18,049 B) and defines exactly **12** `def test_` functions, matching the `12 passed` line outside the window; the command matches criterion 6 (`plans/phase5-exit-criteria.md:10`) modulo the `.venv/bin/python -m` invocation |
| Working directory (L5) | ✅ `/home/node/work/memdio` exists and is this repository's root |
| UTC start/end (L6–L7) | 🔒 record-only: `07:14:38Z … 07:14:50Z` is the run window; **no pytest was re-run** for this task |
| `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` (L8) | ✅ that commit exists and is an **ancestor** of the current HEAD `e1b9066`, so the recorded revision is still in this history |
| `Snapshot manifest sha256 : dbaf5a1d…cd91` (L9) | ✅ it is the SHA-256 of `phase5-results/source-snapshot-s24/manifest.json` exactly (the **stable** manifest, not the final one, whose digest is `b3944c7e…5808`); the recorded digest therefore pins the snapshot that existed at run time |
| `Python : Python 3.11.2` (L10) | ✅ the repository interpreter reports `Python 3.11.2` |
| `Pytest : pytest 9.2.0` (L11) | ✅ the installed pytest reports `9.2.0` |
| `Host OS : Debian GNU/Linux 12 (bookworm)` (L12) | ✅ `/etc/os-release` has `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, and the uname line below the window names this host |
| Criterion 6 fit (`plans/phase5-exit-criteria.md:10`) | 📄 record-level: criterion 6 requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` to exit 0, Local-only. The window carries that exact command and gate (L4); the run's `Exit code: 0` (L23) and `Skip/failure check : 0 skipped, 0 failed` (L24) are outside the quoted range. `phase5-results/INDEX.md:16` (row 6) still marks the **matrix** family PENDING |

## 6. Byte-exactness traps

- **L1 and L3 are two separate 80-`=` rules.** They look identical, and two earlier reports quote them with only
  **79** `=` characters (see §7) — a silent one-byte loss on each. Both are exactly 80 here.
- **The label padding is computed, not visual.** Labels are space-padded to **column 25** and followed by `: `,
  so the colon lands at **column 26** on all nine lines — the 24-character `Snapshot manifest sha256` label is
  the tight case with exactly one space. Re-padding to another width rewrites every line; stripping the padding
  rewrites nine.
- **The value column starts at column 28**, not at an aligned tab stop; the file contains no tabs at all.
- **L9's digest is the *stable* manifest's.** Replacing it with the final manifest's `b3944c7e…` would be a
  plausible-looking edit that changes 64 characters and the meaning (the file was written before the final
  freeze).
- **L8 is the full 40-hex SHA with no `(short)` parenthetical**, unlike several other evidence headers that add
  one; adding or removing it changes bytes.
- **The title (L2) is 82 characters and lower-case after the colon** (`loader pipeline parity passes in required
  native parity mode`); title-casing it changes bytes.
- **The window stops before the blank L14 and before the uname line L13.** Quoting “the header” as L1–L13 adds
  the 137-B `Linux … #38-Ubuntu SMP …` line (and “L1–L14” adds a blank), so the exact range matters at the
  bottom edge.
- **The file is pure ASCII.** No em dash, curly quote or NBSP occurs anywhere, so char and byte counts are equal
  on every line; a report that shows a difference for this file is wrong.
- **The window starts at byte 0.** There is no preceding line whose terminator could be mistaken for the span
  start, and no leading blank, unlike most other quotes in this session; the block's first character is `=`.
- **`Command` is 7 letters while `Working directory` is 17**, yet both lines are 49 and 117 bytes long
  respectively only because of the padding — the visible text alone does not determine the length.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c6-l1-12-cn-s26.md` (43 L) | the same L1–12 window | ✅ its fenced block is byte-identical to live L1–L12 (**807 B**) |
| `work-p5-c6-l1-12-ci-s26.md` (143 L) | L1–L12 as a 12-row table | ⚠️ rows L1 and L3 quote the 80-`=` rules with only **79** `=` characters each, so ten rows match and the two rule rows are one byte short |
| `work-p5-c6-l1-24-cd-s26.md` (297 L) | L1–L24 as a 24-row table | ⚠️ same defect at L1 and L3 (79 `=` instead of 80); the other 22 rows match live bytes |
| `work-p5-c6-l1-24-facts-ba-s26.md` (34 L) | a block titled L1–L24 | ⚠️ the block is **not** L1–L24: it is 947 B and equals live **L15–L24** (the `FULL TEST OUTPUT` frame through the `Skip/failure check` line), so the quoted bytes do not belong to the declared range |
| `work-p5-c6-l1-24-bk-s26.md` (117 L) | L1–L24 block | ⚠️ display-prefixed (`NN|`): 1,957 B as shown; stripping the prefixes reproduces live L1–L24 (1,894 B) exactly |
| `work-p5-c6-l1-24-bd-s26.md`, `-bj-s26.md`, `-bp-s26.md`, `-bt-s26.md`, `-cb-s26.md`, `-cf-s26.md` | L1–L24 blocks | ✅ each byte-identical to live L1–L24 (1,894 B), so the overlap at L1–L12 agrees on every byte |
| `work-p5-c6-l1-9-be-s26.md`, `-bn-s26.md`, `-bo-s26.md`, `-bv-s26.md`, `-by-s26.md`, `-cd-s26.md` | L1–L9 blocks | ✅ each byte-identical to live L1–L9 (668 B) |
| `work-p5-c6-l1-9-br-s26.md` (98 L) | L1–L9 block | ⚠️ display-prefixed: 686 B as shown; stripping the prefix reproduces live L1–L9 (668 B) exactly |
| `work-p5-c6-l10-24-bb-s26.md`, `-bi-s26.md`, `-bm-s26.md`, `-bq-s26.md`, `-bu-s26.md` | L10–L24 blocks | ✅ each byte-identical to live L10–L24 (1,225 B), so the overlap at L10–L12 agrees |
| `work-p5-c6-l10-24-ce-s26.md` (109 L) | L10–L24 block | ⚠️ display-prefixed: 1,270 B as shown; stripping the prefix reproduces live L10–L24 (1,225 B) |
| `phase5-results/INDEX.md:16` (row 6) | loader contract evidence = `c6-loader-contract-USE_RUST{0,1}-…` (16), **PENDING** | ⚠️ observation only, no edit: that matrix family is still absent; this 1,895-B local file is the criterion-6 record that exists |
| `plans/phase5-exit-criteria.md:10` | criterion 6 text (command, exit 0, Local-only) | ✅ the window's command matches the criterion's proof, and the exit line is L23 outside the window |
| Snapshot and manifest | one final-s24 tree copy, listed once, 1,895 B / `f157e6541ede…`; no stable copy | ✅ `cmp`-identical, and the file's birth (07:15:00Z) explains both facts |

No record gives a different size or digest for the file. The defects found are in other records' text: two
reports lose one `=` on each of L1 and L3, one quotes L15–L24 under an L1–L24 title, and three display-prefixed
blocks are not byte-exact as shown.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -c`,
  `uname -n`, `grep PRETTY_NAME /etc/os-release`, `.venv/bin/python -V`,
  `.venv/bin/python -m pytest --version`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git merge-base --is-ancestor`, `git log`, plus a `.venv/bin/python` pass that byte-split the file
  (`split(b"\n")` → 25 parts, last empty), computed per-line chars/bytes/offsets and leading/trailing spaces,
  blank/tab/CR/non-ASCII censuses, parsed the final manifest for this path, and re-extracted the blocks and
  table rows of the prior c6 reports.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L1–L12
  (12 lines, 807 bytes, both 80-`=` rules intact); it was not retyped.
- No pytest, build, maturin invocation, benchmark or gate was run; the version probes above only print the
  interpreter's and pytest's own version strings, and the ancestor check only walks Git history.

Only `plans/work-p5-c6-l1-12-co-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-12-co-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:59Z; sizes, hashes, offsets and Git states are capture-time.*