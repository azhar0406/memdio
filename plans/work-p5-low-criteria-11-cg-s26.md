# P5-LOW-CRITERIA-11-CG-S26 — criterion 11 exact text (`plans/phase5-exit-criteria.md`)

**Task:** print criterion 11's exact text from `plans/phase5-exit-criteria.md`, with its line number, and record it.
**Answer:** criterion 11 is on **line 15**; it is a **165-byte**, pure-ASCII line occupying byte offsets **2,379–2,543**
(its LF is byte 2,544; line 16 begins at 2,545).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence or fixture file was
edited; no Git-mutating command; no build, no test, no benchmark; no network call.
**Capture:** **2026-12-17T19:33Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`plans/phase5-exit-criteria.md` is the only criteria file. Two names are easy to confuse with it and both are
*different documents*: `plans/review-phase5-exit-criteria.md` (a 7,610-byte review of the criteria, sha
`1623a8f9…`) and the many `plans/work-p5-low-criteria-*` / `plans/work-p5-c11-*` reports that quote the criteria.
The criteria file's bytes are also present at **three** snapshot copies, each verified with `cmp` and `sha256sum` at
`3f72eb3b…6608df`:

- `phase5-results/source-snapshot-s24/tree/plans/phase5-exit-criteria.md`;
- `phase5-results/source-snapshot-final-s24/tree/plans/phase5-exit-criteria.md`;
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/phase5-exit-criteria.md`.

Both manifests list `plans/phase5-exit-criteria.md` at **6,116 B / `3f72eb3b…`** (stable-s24 captured `04:34:00Z`,
691 entries; final-s24 captured `07:51:12Z`, 1,542 entries, which also lists the nested stable copy). No file was
created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size | **6,116 bytes** |
| Lines | **29** (`wc -l` = 29; 29 LF; ends with a newline, so `splitlines()` = 29 too) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 | `50bd72dd2587f9d44bd993b86aa124d0` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`; last commit touching the path `c1ec536` (2026-12-13), current HEAD `e1b9066` does not modify it |
| birth / mtime / mode | `2026-12-16 13:26:51.747849228Z` / `2026-12-16 12:49:57.732389290Z` / `644` (mtime earlier than birth — the working copy was materialised with a preserved timestamp) |
| Tabs / CR | 0 / 0 (plain LF) |
| Empty lines | **4**: L2, L4, L21, L23 |
| Trailing whitespace | none on any line |
| Longest line | **1,346 B**, L18 (criterion 14) |
| Non-ASCII | present elsewhere in the file (em dashes, `×`, en dash, curly quotes) but **none on line 15** |
| Layout | L1 title; L3 intro paragraph; **L5–L20 = criteria 1–16, exactly one per line**; L22 `## May be deferred`; L24–L29 six deferred-scope bullets |

So the mapping is **criterion *n* → line *n* + 4**: criterion 1 on L5, criterion 11 on **L15**, criterion 16 on L20.

## 2. Criterion 11 — exact text, with line number

**Line number: 15.**

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

That is the complete line, byte for byte: no leading space, no trailing space, one LF terminator, and no markup added
or removed. Exactly one line in the file starts with `11.` (and with `11. **`), and the phrase
`No conditional ECC` occurs once — both at L15.

For orientation: L14 is criterion 10 (`10. **No \`_PyMC\` framing authority remains.** …`) and L16 is criterion 12
(`12. **Rust verification loop passes.** …`).

## 3. Measurements of line 15

| Measure | Value |
|---|---|
| Characters (`len`) | **165** |
| UTF-8 bytes (content, no LF) | **165** (pure ASCII ⇒ chars = bytes) |
| Byte offsets (0-based, inclusive) | **2,379 … 2,543** |
| Bytes including the terminator | **166** (LF at 2,544; L16 starts at 2,545) |
| Leading / trailing spaces | **0 / 0** |
| Non-ASCII code points | **0** |
| Markup inside the line | two bold spans, one inline code span around the command, and one single-quoted token inside that code span |

## 4. The criterion's proof, reproduced read-only

| Claim on line 15 | Live read-only check |
|---|---|
| `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 | ✅ executed verbatim under `sh`: the inner `grep` matches nothing (exit 1, no output) and the negation yields **exit 0** |
| …so no conditional ECC import path remains | ✅ `memdio/core/encoder.py` (**297 lines / 11,060 B / sha `d5532650…aa40`**, tracked clean) imports ECC **unconditionally** in `_prepare_data` and `_extract_data` (`from memdio.core.ecc import ReedSolomonECC`), with the comments “Apply ECC unconditionally” and “Decode ECC unconditionally”; its only `except` clauses are `except ReedSolomonError` (L225) and `except zlib.error` (L230) |
| The word `ImportError` does not appear at all | ⚠️ it appears **once**, on L217, as prose inside a comment (“must fail loudly with a typed ImportError rather than silently”); `grep -n ImportError` therefore **matches** and a looser negated pattern would fail — the criterion's exact two-word phrase is what makes the proof hold |
| Recorded evidence for this criterion | ✅ `phase5-results/c11-no-conditional-ecc-grep.txt` (**399 B / 9 lines**, sha `8c002f6e…ad11e`) records the same command, `Exit code: 0 (expected: inverted grep found no matches)`, and empty output |
| “parity tests above pass” | 📄 record-based: the criterion defers to criteria 3–10; **no pytest was run** for this task |
| `Local-only` scope | ✅ the proof is a local grep; no CI runner or benchmark host is named |

## 5. Byte-exactness traps

- **Criterion number is not the line number.** Criterion 11 is at **L15**; line 11 holds criterion 7
  (`7. **Opt-out/fallback leg preserves parity.** …`). Using the criterion number as a line number gives the wrong
  criterion.
- **The bold markers are part of the text.** `**No conditional ECC wire-format path remains.**` and
  `**Local-only.**` carry eight `*` characters in total; stripping them drops the line from 165 to 157 bytes.
- **The leading `!` is the proof mechanism.** The bare `grep` exits **1** here; only the negation makes the criterion's
  “exits 0” true. Quoting the command without `!` inverts it.
- **The pattern is exactly `except ImportError`, in ASCII single quotes.** `ImportError` alone occurs once (L217, a
  comment), so a looser pattern matches; the single quotes are nested inside the inline code span and are not curly.
- **Punctuation and capitals matter:** `Proof:` with a capital `P`, `wire-format` hyphenated, `Local-only` with a
  capital `L`, and the semicolon in `exits 0; parity tests above pass.` followed by that clause's own period.
- **No trailing whitespace and no CR.** The line ends at `**Local-only.**`; the file's LF is its only terminator on
  this line, so any added space would change the byte count.
- **The line is ASCII although the file is not.** A whole-file ASCII assumption is false (the file has em dashes,
  `×`, an en dash and curly quotes in the intro and deferred bullets); a line-15 ASCII assumption is true.
- **Neighbouring lines look alike.** L14 also opens its bold claim with `No ` and also ends `**Local-only.**`, and L16
  is another long bold-marked criterion; select by line number and the `11. ` prefix, not by keyword.

## 6. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-low-criteria-11-ce-s26.md` (same task, earlier report) | line 15; 165 chars / 165 bytes; offsets 2,379–2,543; criterion *n* → line *n* + 4 | ✅ identical measurements |
| `work-p5-low-criteria-11-bb-s26.md`, `-bf-s26.md` | line 15; fenced block(s) of the criterion | ✅ every block in both files matches live L15 (165 B) |
| `work-p5-low-criteria-11-bg-s26.md` | line 15; one display block prefixed `15: ` and one exact block | ✅ exact block matches (165 B); the 169-byte variant is the same text plus a 4-byte display prefix; ⚠️ its prose names `e1b9066` as the last commit for the file, but the last commit touching this path is `c1ec536` |
| `work-p5-c11-criteria-exact-aa-s26.md` | line 15; 165 characters / 166 bytes with the newline | ✅ identical |
| `work-p5-c11-criteria-bytes-ad-s26.md` | line 15; 165 chars / 165 UTF-8 bytes; block with an explicit `15\|` display prefix | ✅ measurements identical; the prefix is stated in that report |
| `work-p5-exit-criteria-lines-d-s26.md` | criteria 1–16 line numbering in this file | ✅ criteria occupy L5–L20 |
| `phase5-results/INDEX.md:21` (row 11) | “No conditional ECC path” → `c11-no-conditional-ecc-grep.txt`, **PRESENT** | ✅ the evidence file exists and records exit 0 |
| `phase5-results/c11-no-conditional-ecc-grep.txt` | same command, exit 0, empty output | ✅ verified; its line 9 contains an em dash, so quoting that file needs a non-ASCII character |
| Snapshot copies and manifests | 6,116 B / `3f72eb3b…` | ✅ all three copies `cmp`-identical; both manifests agree |

No record lists a different line number or character count for criterion 11.

## 7. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, plus a `.venv/bin/python` pass that byte-split the file
  (`split(b"\n")` → 30 parts, last empty), computed the per-line offset table, scanned for non-ASCII, blank lines and
  trailing whitespace, checked the `11.` prefix census and read both manifests.
- The proof command was run exactly as written (negated grep → exit 0, empty output); the wider
  `grep -n ImportError` was run only to document the L217 comment. **No pytest, build, benchmark or gate was run.**
- The quoted line was read from the file's own bytes and compared for exact equality; it was not retyped.

Only `plans/work-p5-low-criteria-11-cg-s26.md` was written. No source, plan, review, decision, evidence or fixture
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-low-criteria-11-cg-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:33Z; sizes, hashes, offsets and Git states are capture-time.*