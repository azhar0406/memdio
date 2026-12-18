# P5-LOW-CRITERIA-11-CE-S26 — criterion 11 exact text (`plans/phase5-exit-criteria.md`)

**Task:** print criterion 11's exact text from `plans/phase5-exit-criteria.md` with its line number, and record it.
**Answer, up front:** criterion 11 is on **line 15**; the line is **165 bytes** (pure ASCII), starts at byte offset
**2,379** and ends at **2,543**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence or fixture file
was edited; no Git-mutating command; no build, no test, no benchmark; no network call.
**Capture:** **2026-12-17T19:23Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`plans/phase5-exit-criteria.md` is the **only** exit-criteria file in the repository: the only three paths in
`plans/` whose names contain `exit-criteria` are this file, a review of it
(`plans/review-phase5-exit-criteria.md`) and a report about its line numbering
(`plans/work-p5-exit-criteria-lines-d-s26.md`). The file's bytes also exist at **three** identical snapshot copies,
all verified with `cmp` and `sha256sum` at `3f72eb3b…6608df`:

- `phase5-results/source-snapshot-s24/tree/plans/phase5-exit-criteria.md` (stable-s24 tree);
- `phase5-results/source-snapshot-final-s24/tree/plans/phase5-exit-criteria.md` (final-s24 tree);
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans/phase5-exit-criteria.md`
  (the stable tree copied inside the final tree).

Both manifests list the path at **6,116 B / `3f72eb3b…`**; the final manifest additionally lists the nested stable
copy. No other file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size | **6,116 bytes** |
| Lines | **29** (`wc -l` = 29; 29 LF; ends with a newline, so `splitlines()` = 29 as well) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 | `50bd72dd2587f9d44bd993b86aa124d0` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| History | last commit touching this path: `c1ec536` (2026-12-13T01:03:25+05:30, “docs(phase5): exit criteria, plans, reviews, reports and …”); the current HEAD `e1b9066` does not modify it |
| birth / mtime / mode | `2026-12-16 13:26:51.747849228Z` / `2026-12-16 12:49:57.732389290Z` / `644` — the mtime is *earlier* than the birth time, i.e. the working copy was materialised with a preserved timestamp |
| Tabs / CR | 0 / 0 (plain LF) |
| Non-ASCII in the file | 9 code points in 6 distinct characters — 3 `—` (U+2014), 2 `×` (U+00D7), 1 `–` (U+2013), 1 `“`, 1 `”`, 1 `’` — **none of them on line 15**, which is pure ASCII |
| Empty lines | 4: **L2, L4, L21, L23** |
| Trailing whitespace | none on any line |
| Longest line | **1,346 B**, L18 (criterion 14) |
| Structure | L1 title `# Phase 5 Rust/Python parity exit criteria`; L2 blank; L3 intro paragraph; L4 blank; **L5–L20 = criteria 1–16, one per line**; L21 blank; L22 `## May be deferred`; L23 blank; L24–L29 six deferred-scope bullets |

The line-number mapping is therefore **criterion *n* → line *n* + 4** (criterion 1 on L5, criterion 11 on L15,
criterion 16 on L20).

## 2. Criterion 11 — exact text, with line number

**Line number: 15.**

Exact line content (byte-for-byte, no markup added and none removed):

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

L14 is criterion 10 (`10. **No \`_PyMC\` framing authority remains.** …`) and L16 is criterion 12
(`12. **Rust verification loop passes.** …`), so the line above is unambiguously the criterion-11 entry. Exactly
**one** line in the file starts with `11.` and with `11. **`, and the phrase `No conditional ECC` occurs **once**.

## 3. Measurements of line 15

| Measure | Value |
|---|---|
| Characters (`len`, Python) | **165** |
| UTF-8 bytes (content, excluding the LF) | **165** (pure ASCII, so chars = bytes) |
| Byte offsets (0-based, inclusive) | **2,379 … 2,543** |
| Bytes including its terminator | **166** (L15's LF is byte **2,544**; L16 starts at byte **2,545**) |
| Leading spaces / trailing spaces | **0 / 0** |
| Non-ASCII code points | **0** |
| Markup on the line | two bold spans (`**No conditional ECC wire-format path remains.**`, `**Local-only.**`), one inline code span around the whole proof command, one single-quoted token *inside* that code span (`'except ImportError'`) |

## 4. What the criterion says, and what reproduces read-only

The line has three parts: a bold claim (“No conditional ECC wire-format path remains.”), a bold-tagged proof
(`! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass.), and the bold scope tag
`**Local-only.**`.

| Claim in the line | Live read-only check |
|---|---|
| `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 | ✅ run verbatim under `sh`: the inner `grep` finds **no** match (exit 1, empty output) and the negation yields **exit 0** |
| …because no conditional ECC import path remains | ✅ `memdio/core/encoder.py` (297 lines / 11,060 B / sha `d5532650…aa40`, tracked clean) imports ECC **unconditionally** inside `_prepare_data` and `_extract_data` (`from memdio.core.ecc import ReedSolomonECC`), with comments “Apply ECC unconditionally” and “Decode ECC unconditionally”; its only `except` clauses are `except ReedSolomonError` and `except zlib.error` — no `except ImportError` guard |
| The word `ImportError` therefore does not appear | ⚠️ it appears **once**, on L217, as prose inside a comment (“must fail loudly with a typed ImportError rather than silently”); a looser grep such as `grep -n ImportError` **matches** (exit 0) and would invert the negated proof — the criterion's two-word pattern is what makes it pass |
| The recorded evidence for this criterion | ✅ `phase5-results/c11-no-conditional-ecc-grep.txt` (399 B / 9 lines, sha `8c002f6e…ad11e`, tracked clean) records the same command with `Exit code: 0 (expected: inverted grep found no matches)` and empty output |
| “parity tests above pass” (criteria 3–10) | 📄 record-based, not re-run: the criterion defers to the parity-test criteria above it; **no pytest was executed** for this task |
| The line's identity (file size/hash) is snapshot-stable | ✅ 6,116 B / `3f72eb3b…` matches both manifests and all three tree copies |
| `Local-only` scope | ✅ no CI or benchmark host is required by this criterion; its proof is a local grep |

## 5. Byte-exactness traps

- **Criterion number ≠ line number.** Criterion 11 sits on **L15** (offset +4, as all criteria 1–16 do). Quoting
  “line 11” — or taking the criterion number as the line number — lands on criterion 7 (`7. **Opt-out/fallback leg
  preserves parity.** …`).
- **Three markdown spans are part of the text.** The claim is wrapped in `**…**`, the command in backticks, and the
  scope tag is `**Local-only.**`. Stripping the asterisks or the backticks changes the byte count (165 → 157 for the
  asterisks alone) and loses the bold/scope semantics; several sibling “low-criteria” reports do exactly that for
  other criteria (see §6), so the trap is live in this repository.
- **The leading `!` is the proof.** The criterion asserts a *negated* grep: `! grep …` exits 0. Dropping the `!` (or
  claiming the grep “finds no match and exits 0”) inverts the mechanism — the bare grep exits **1** here.
- **The pattern is the exact two-word string `except ImportError`.** `ImportError` alone occurs once in the file
  (L217, a comment), so a broader pattern matches and the negated command would fail. The proof's strength is
  entirely in that exact phrase, which also distinguishes an `except ImportError:` guard from an unconditional
  import plus prose.
- **The single quotes are inside the backticks.** `'except ImportError'` uses ASCII single quotes and is nested
  inside the inline code span, which is itself inside a Markdown line; there is no `&#39;` escaping and no curly
  quote on this line.
- **Punctuation after the command is a semicolon, not a full stop:** `… exits 0; parity tests above pass.` The
  second clause keeps its own final period before ` **Local-only.**`.
- **Hyphens and capitals are load-bearing:** `wire-format`, `Local-only` (capital `L`), and `Proof:` (capital `P`).
- **No trailing space and no CR.** The line ends at byte `**Local-only.**` and this line's only terminator is the LF
  at byte 2,544. This is unlike evidence records that pad columns; here a “trailing space” would be a defect.
- **The line is pure ASCII even though the file is not.** The file carries nine non-ASCII code points (three em
  dashes, two `×`, an en dash and three curly quotes) in the intro and deferred bullets, so a whole-file ASCII assumption is wrong
  while a line-15 ASCII assumption is right.
- **Neighbouring criteria share the opening words.** L14 (criterion 10) also opens its bold claim with
  `No ` and is also a single line with a `**Local-only.**` tail; L16 (criterion 12) is similarly long and
  bold-marked. Select the line by its
  number and its `11. ` prefix, not by a keyword scan.

## 6. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-low-criteria-11-bb-s26.md` | criterion 11 on line 15; two fenced blocks | ✅ both blocks extracted and identical to live L15 (165 B each) |
| `work-p5-low-criteria-11-bf-s26.md` | criterion 11 on line 15; one fenced block | ✅ block identical (165 B) |
| `work-p5-low-criteria-11-bg-s26.md` | line 15; one display block prefixed `15: ` and one exact block | ✅ the exact block is byte-identical (165 B) and the prefixed one is the same text plus a 4-byte `15: ` display prefix; ⚠️ its prose names `e1b9066` as “last commit” for the file, but the last commit touching this path is `c1ec536` (e1b9066 is the current repository HEAD) |
| `work-p5-c11-criteria-exact-aa-s26.md` | criterion 11 on line 15; 165 characters / 166 bytes with the newline; no trailing whitespace | ✅ identical |
| `work-p5-c11-criteria-bytes-ad-s26.md` | line 15, 165 chars / 165 UTF-8 bytes; block shown with an explicit `15\|` display prefix | ✅ measurements identical; the 168-byte block is the 165-byte line plus that 3-byte display prefix, as the report itself states |
| `work-p5-exit-criteria-lines-d-s26.md` | criteria 1–16 line numbering for this file | ✅ consistent with criteria on L5–L20 |
| `work-p5-low-criteria-2-ch-s26.md`, `work-p5-low-criteria-16-bb-s26.md` | the same “exact text” task for criteria 2 and 16 | ⚠️ observation only: both quote the right line number but **strip the `**` bold markers and the backticks**, so their blocks are content-correct but not byte-identical (e.g. `2. Rust byte parity passes.` vs the live `2. **Rust byte parity passes.**`) — do not use them as byte references |
| `phase5-results/INDEX.md:21` (row 11) | “No conditional ECC path” → `c11-no-conditional-ecc-grep.txt` + pointer to c4, **PRESENT** | ✅ the evidence file exists and records exit 0; the row's wording is a summary, not the criterion text |
| `phase5-results/c11-no-conditional-ecc-grep.txt` | same command, exit 0, empty output | ✅ verified live; note that its line 9 contains an em dash (`(no output — empty match set)`), so quoting that file needs the non-ASCII character |
| `plans/review-phase5-exit-criteria.md` | a review of this criteria file | ✅ no conflicting criterion-11 text found |

No record states a different line number or a different character count for criterion 11; the two byte-level quotes
that do exist (aa, and the exact block in bg) agree with the live line.

## 7. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, plus a `.venv/bin/python` pass that byte-split the
  file (`split(b"\n")` → 30 parts, last empty), computed per-line lengths and offsets, scanned for non-ASCII,
  blank lines and trailing whitespace, checked the `11.` prefix census, and read both snapshot manifests.
- The proof command was executed exactly as written (`! grep -n 'except ImportError' memdio/core/encoder.py` → exit 0,
  empty output), and the wider `grep -n 'ImportError'` was run only to document the near-miss on L217. **No pytest,
  no build, no benchmark and no gate was run**; the criterion's “parity tests above pass” clause is quoted, not
  re-measured.
- The quoted line was read from the file's own bytes and compared for exact equality (165 chars = 165 bytes, offsets
  2,379–2,543, zero leading/trailing spaces); it was not retyped.

Only `plans/work-p5-low-criteria-11-ce-s26.md` was written. No source, plan, review, decision, evidence or fixture
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-low-criteria-11-ce-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:23Z; sizes, hashes, offsets and Git states are capture-time.*