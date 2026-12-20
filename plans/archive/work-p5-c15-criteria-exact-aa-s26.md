# P5-C15-CRITERIA-EXACT-AA-S26 — criterion 15 quoted exactly from `phase5-exit-criteria.md`

**Task:** quote the exact text of criterion 15 from `plans/phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test run.
**Capture:** 2026-12-17T16:14:20Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Item | Value |
|---|---|
| **Criterion 15 location** | **`plans/phase5-exit-criteria.md:19`** (1-based; line 19 of 29) |
| Bytes on the line (excluding LF) | **241** |
| Characters | **237** (4 non-ASCII bytes — two 3-byte curly quotes) |
| Byte span in the file | offset **4,447** → **4,688** (exclusive of the terminating LF) |
| Trailing newline | yes (line 19 is the 19th of 29 `\n`-terminated lines) |

## 2. Exact text — `plans/phase5-exit-criteria.md:19` (verbatim, one line)

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

The quotation marks around `approximate parity` are **curly** (`“` U+201C, `”` U+201D), not ASCII
quotes — copying this line with straight quotes is a punctuation normalisation, not a verbatim copy.

## 3. Byte / character facts of line 19

| Property | Value |
|---|---|
| Byte length (excl. LF) | **241** |
| Character length | **237** |
| Non-ASCII code points | **2**: `“` U+201C at character index **192**, `”` U+201D at character index **211** (3 UTF-8 bytes each → 237 + 4 = 241) |
| Backticks | **4** = 2 pairs (`` `PARITY.md` ``, `` `tests/test_*parity*.py` ``) |
| Asterisks | **10** = 4 per bold span × 2 spans (`**Shipped … suite.**`, `**Local-only.**`) **+ 2** from the glob `*parity*` |
| Bold spans | **2** |
| Periods / semicolons / colons / commas | **6** / **1** / **1** / **0** |
| Whitespace-separated words | **28** |
| Tabs / CR | **0** / **0** |
| First / last characters | `1` / `.` (line ends `…run. **Local-only.**`) |

## 4. Structural decomposition (chars, sums exactly to 237; +4 non-ASCII bytes = 241)

| # | Segment | Chars | Text |
|---:|---|---:|---|
| 1 | Number + bold title (trailing space) | **61** | `15. **Shipped parity documentation matches the test suite.** ` |
| 2 | Proof lead-in | **57** | `Proof: a set-equality check confirms filenames listed in ` |
| 3 | Backticked first token (1 + 9 + 1) | **11** | `` `PARITY.md` `` |
| 4 | Requirement clause (leading space) | **92** | ` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording.` |
| 5 | Tag (leading space) | **16** | ` **Local-only.**` |
| | **Total characters** | **237** | + 4 UTF-8 expansion bytes = **241 bytes** ✅ |

The criterion states two checks and one scope tag:
1. **Set equality of filenames** — filenames listed in `PARITY.md` must equal the existing
   `tests/test_*parity*.py` files (the evidence script compares `actual - listed` and
   `listed_parity - actual` in both directions);
2. **No forbidden wording** — no “approximate parity” wording;
3. **`**Local-only.**`** — no CI runner or benchmark host is required.

## 5. Proof that line 19 *is* criterion 15 (neighbour context, numbered)

| Line | Bytes | Starts with | Criterion |
|---:|---:|---|---|
| 18 | 1,346 | `14. **Phase 4 schema remains compatible.** …` | criterion **14** |
| **19** | **241** | **`15. **Shipped parity documentation matches the test suite.** …`** | **criterion 15** |
| 20 | 237 | `16. **No divergent shipped path or unapproved exception remains.** …` | criterion **16** |

`grep -n '^15\.' plans/phase5-exit-criteria.md` returns **exactly one** hit: `19:`. Criterion lines
run 5 (criterion 1) … 20 (criterion 16), so line 19 is uniquely criterion 15.

## 6. File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size / lines | **6,116 B** / **29** (`wc -l -c`) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 | `50bd72dd2587f9d44bd993b86aa124d0` |
| Git blob at HEAD | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` (`git rev-parse HEAD:plans/phase5-exit-criteria.md`) |
| Git state | tracked, clean (`git status --porcelain` = 0 lines); last commit **`c1ec536`** 2026-12-13T01:03:25+05:30 |
| mtime / birth / mode | `2026-12-16 12:49:57.732389290Z` / `2026-12-16 13:26:51.747849228Z` / 644 |

Line 19 is unchanged since the criteria file was committed at `c1ec536` (same blob `b7e79fdb…`), so
the quote is not a working-tree-only artefact.

## 7. Criterion-15 evidence and live context (read-only spot checks)

| Item | Live value |
|---|---|
| Evidence file | `phase5-results/c15-parity-doc-set-equality.txt` — **2,342 B**, **41 lines**, SHA-256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, MD5 `62e03dbd7eb4a2488f489b300f186d7e`, tracked clean, last commit `dfdef82`, mtime `2026-12-16 18:45:20.384Z` |
| Evidence verdict (as recorded) | `SET EQUALITY: PASS`; `missing` and `extra` both `[]`; forbidden-wording grep `(no output — empty match set)`, `Exit code 2: 1 (grep no-match, expected…)` |
| `tests/test_*parity*.py` on disk (live `ls`) | **4** files: `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` |
| `PARITY.md` parity-file list (live grep) | the same **4** filenames at `PARITY.md:149–153` |
| `approximate|approx` occurrences in `PARITY.md` (live, case-insensitive) | **0** |

The evidence file carries its own header (`:23–:25`: tool versions, host OS, `UTC timestamp:
2026-12-16T18:45:12Z`). `phase5-results/INDEX.md:25` still says "**PRESENT, INCOMPLETE HEADER** |
Untracked; … Missing tool version/host/UTC header per plan S3" — **stale** on both counts (the file is
tracked and the header is present). Observation only; no edit made.

## 8. Fidelity of other quotations of criterion 15 in the tree (observations only)

Source body `C` = criterion minus the `15. ` prefix = `**Shipped … **Local-only.**` (**233** chars).

| Document | Form | Verdict |
|---|---|---|
| `plans/work-p5-c1-criteria-quote-r-s26.md:44` | `19|` + the full line | **Byte-exact** — the complete criterion (including `15. `) is present verbatim, curly quotes intact. |
| `plans/work-p5-c15-file-ls-s26.md:13` | `> **15. Shipped … suite.** …` | **Bold re-scoped.** Machine test `body == "**" + crit[0:4] + crit[6:]` returns **True** (the opening `**` moved outside `15. ` and the closing `**` after `suite.`). Curly quotes preserved, `**Local-only.**` kept; not byte-identical because of the bold span. |
| `plans/work-p5-exit-citations-fix-s26.md:18` | `**Line 19 — Criterion 15.** **Shipped …**` | **Text-faithful.** Contains `C` exactly (curly quotes included); only the `15. ` number prefix is replaced by an editorial label. |
| `plans/work-p5-exit-citations-s26.md:56` | same shape as above | **Punctuation-normalised** — identical to `C` after replacing the two curly quotes with ASCII `"`; already flagged in `plans/review-work-p5-exit-citations-s26.md:7`. |
| `plans/work-p5-c15-approval-status-s26.md:31` | table cell `"**Shipped …**"` | **Text-faithful, 231/233 chars** — differs from `C` only at characters 188 and 211 (ASCII `"` instead of `“`/`”`); number prefix replaced by the table's label. |
| `plans/work-p5-c15-final-approval-s26.md:14–17` | wrapped quote `"**Shipped …**"` | **Text-faithful, 231/233 chars** — differs from `C` only at the same two positions (ASCII apostrophe `'` U+0027 instead of `“`/`”`). |
| `plans/work-p5-c15-files-s26.md:85` | "**Evidence requirement (from phase5-exit-criteria.md):**" then `> **15.** Shipped …` | **Imprecise quote** of the requirement: bold re-scoped (`**15.**`), straight quotes, and the trailing `**Local-only.**` omitted. Presented as "from" the criteria file, not labelled verbatim. |
| `plans/work-p5-c15-files-s26.md:153` | "Consider updating the exit criterion wording…" block | **Proposed rewording**, not a quotation (it inserts "that match … equal the existing files with that pattern"). Correctly introduced as an optional change. |

No claim here is that any of these is wrong about the requirement — only that byte-exactness varies.

## 9. Repo cross-references that cite criterion 15 at `:19`

| Source | Statement |
|---|---|
| `plans/phase5-ci-evidence-plan.md:38` | row `15` — "PARITY.md ↔ test-suite filename set equality, no \"approximate parity\""; evidence `c15-parity-doc-set-equality.txt` — "comm-join output (empty both directions) + grep for the forbidden wording (must be empty)"; **Local-only** |
| `plans/phase5-verify-script-map.md:73` | **S15** — "Shipped parity documentation matches the test suite"; set-equality + no forbidden wording; **UNCOVERED** — no doc/test-file set comparison in the verify script |
| `plans/review-work-p5-c10-c15-status-s25.md:62` | "The criterion at `plans/phase5-exit-criteria.md:19` requires filename set equality and no …" |
| `plans/review-work-p5-c10-c15-verify-s26.md:20` | "C15 criterion citation is `plans/phase5-exit-criteria.md:19`"; evidence 2,342 B / SHA `5d62a968…` / clean / `dfdef82` — corroborates §7 |
| `plans/work-p5-c10-c15-status-s25.md:51` | "Contract (`phase5-exit-criteria.md:19`): set-equality between filenames listed in `PARITY.md` and the …" |
| `plans/work-p5-c15-approval-status-s26.md:31,37` | criterion text and decision rows both cite `plans/phase5-exit-criteria.md:19` |
| `plans/work-p5-c1-criteria-quote-r-s26.md:58` | index row "11 | 7 — Opt-out/fallback leg | 19 | 15 — Shipped parity documentation" — same line number |

## 10. Scope and method

- Commands (all read-only): `nl -ba`, `sed -n`, `grep -n`, `grep -rn`, `grep -cniE`, `ls -l`,
  `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `git ls-files --error-unmatch -- …`,
  `git status --porcelain -- …`, `git log -1 -- …`, `git rev-parse HEAD:plans/phase5-exit-criteria.md`,
  plus byte/character splitting, UTF-8 code-point census, offset arithmetic and string-comparison
  tests with `.venv/bin/python`.
- Scope is the live worktree at HEAD `e1b9066`; no external archives or backups were consulted.
- No `pytest`, no `cargo`, no build, no benchmark, no network call; no evidence file was executed — the
  C15 evidence verdicts quoted in §7 are the file's own recorded values, and the only live C15-related
  actions were a `ls` of `tests/test_*parity*.py` and a `grep` over `PARITY.md`.

## 11. Read-only statement

Only this report was written (`plans/work-p5-c15-criteria-exact-aa-s26.md`). No source, evidence, plan or
INDEX file was edited; no Git-mutating command; `plans/phase5-exit-criteria.md` was read only.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:14:20Z; line number, offsets and sizes are capture-time.*