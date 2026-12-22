# P5-LOW-CRITERIA-9-DC-S26 — criterion 9 exact text with its line number

**Task:** print the exact criterion-9 text from `phase5-exit-criteria.md` with its line number.
**Answer:** criterion 9 is **file line 13** of `plans/phase5-exit-criteria.md`, a single **582-byte /
580-character** physical line at byte offsets **1,614–2,195**, terminated by the LF at byte 2,196.
`grep -n '^9\.'` returns exactly one hit and prints it as `13:9. **Parity acceptance …`; the
criterion number (9) and the file line number (13) differ because the four header lines L1–L4 come
first and every criterion occupies one line, so criteria 1–16 sit on file lines 5–20.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, evidence, index or fixture
file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call. The
criterion's grep was not re-run here; its text was read from the file's own bytes.
**Capture:** **2026-12-17T20:53Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The criterion lives in exactly one live path: **`plans/phase5-exit-criteria.md`**. Nearby names that
are **not** this file and must not be substituted:

| Path | Role |
|---|---|
| **`plans/phase5-exit-criteria.md`** | **the criteria document**: 29 lines, 16 numbered criteria, criterion 9 at line 13 |
| `plans/review-phase5-exit-criteria.md` | a review of the criteria document, not the criteria |
| `phase5-results/INDEX.md` | the evidence index; its row for criterion 9 is a different document and is not quoted here |

There is no second copy of the criteria under `phase5-results/` that carries these bytes; the target is
tracked in Git and clean. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size | **6,116 bytes** (`wc -c` = `stat` size) |
| Lines | **29** (`wc -l` = 29; 29 LF; L29 terminated; 0 CR) |
| SHA-256 | **`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`** |
| MD5 | `50bd72dd2587f9d44bd993b86aa124d0` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`; last commit touching it `c1ec536` |
| birth / mtime / mode | `2026-12-16 13:26:51.747849228Z` / `2026-12-16 12:49:57.732389290Z` / `644` (the mtime precedes the birth time, i.e. the content predates the inode that holds it) |
| Charset | **25** non-ASCII bytes in the file; criterion 9 (L13) contains exactly **one** non-ASCII character, U+2014 `—` at byte offsets 2,034–2,036 |
| Layout | L1 title; L2 blank; L3 run-scope sentence; L4 blank; **L5–L20 criteria 1–16**; L21 blank; L22 `## May be deferred`; L23–L29 deferred-item bullets |

The criterion-9 line itself: **582 bytes**, **580 characters** (582 = 580 + 2, because its single
U+2014 is a 3-byte character), occupying bytes **1,614–2,195**, with its LF at **2,196**.
## 2. Criterion 9, exact text with line number

`grep -n '^9\.' plans/phase5-exit-criteria.md` prints exactly one line. Its output, quoted verbatim
(`13:` is the line number, immediately followed by the physical line):

```text
13:9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

Removing the 3-byte `13:` prefix leaves the **582-byte** physical line unchanged. The line begins
`9. **Parity acceptance has no numeric tolerance.**` and ends `… no allowlist filter is needed.` It
is the **whole** criterion 9: the statement, the `grep` proof, the Local-only limit and the scope
note are all on this one line.

## 3. Numbering and line map

The file has **29 lines** and **16 numbered criteria**, one criterion per line:

| File lines | Content |
|---|---|
| L1 | `# Phase 5 Rust/Python parity exit criteria` |
| L2 | blank |
| L3 | run-scope sentence (“Run local commands from the repository root …”) |
| L4 | blank |
| **L5–L20** | **criteria 1–16** |
| L21 | blank |
| L22 | `## May be deferred` |
| L23–L29 | seven deferred-item bullets |

So **criterion 9 = file line 13**, not file line 9: the file-line offset is constant **+4** for every
criterion, and **file line 9 holds criterion 5** (the determinism criterion). Adjacent lines:
**L12 = criterion 8** (292 B) and **L14 = criterion 10** (181 B).

## 4. Measurements of criterion 9 (L13)

| Property | Value |
|---|---|
| Bytes | **582** |
| Characters | **580** |
| Byte offsets | **1,614–2,195** (inclusive) |
| Terminator | LF at byte **2,196** |
| Non-ASCII inside the line | one U+2014 `—`, bytes **2,034–2,036** (the “out of scope — its” clause) |
| Backticks | **10** (5 inline code spans: the grep command, `decisions.md`, the out-of-scope test file, `abs(denom) > 1e-10`, `_PyMC`) |
| Bold markers | **6** (`**Parity acceptance has no numeric tolerance.**`, `**Local-only.**`, `**out of scope**`) |
| Single quotes / exclamation marks | 2 / 1 (the quoted regex and the inverted `! grep`) |
| Tabs / CR / trailing spaces | 0 / 0 / 0 |
| Neighbours | L12 = 292 B, L14 = 181 B; L13 is the longest line of the four |

The byte/character gap closes exactly: **582 = 580 + 2**, from the single 3-byte U+2014 (1 character,
3 bytes). Replacing that em dash with an ASCII hyphen would give 580 B = 580 chars and would not be
the file.

## 5. Corroboration (read-only)

| Claim | Read-only check |
|---|---|
| Criterion 9 is on file line 13 | ✅ `grep -n '^9\.'` prints one hit at `13:`; `grep -c '^9\.'` = 1 |
| Criteria are numbered 1–16 on lines 5–20 | ✅ `grep -n '^[0-9]\+\. '` returns 16 hits, from `5:1.` through `20:16.`; offset +4 throughout |
| File line 9 is criterion 5 | ✅ L9 begins `5. **Determinism passes.**` |
| The inline grep span is the criterion-9 command used elsewhere | ✅ the first backticked span of L13 is byte-identical to `phase5-results/c9-no-tolerance-grep.txt` L2 after stripping its 4-space indent (programmatic compare returned True) |
| The scope note is a recorded supervisor decision | ✅ `decisions.md:161` heads `## Supervisor decision 2026-12-13 — criterion-9 grep scoping (amended)`, matching the L13 reference to `decisions.md` and 2026-12-13 |
| The out-of-scope guard exists where the note says | ✅ `tests/test_rust_dsp_cross_language.py:237` contains `abs(denom) > 1e-10` inside class `_PyMC` (defined at line 147) — a divide-by-zero guard, as the scope note states |
| The line is exactly as shipped and tracked | ✅ `git status --porcelain` is empty for the file; `HEAD` blob `b7e79fdb…`; last content commit `c1ec536` |

## 6. Byte-exactness traps

- **Criterion number is not the file line number.** Criterion 9 sits on **file line 13**; file line 9
  is criterion 5. A quote labelled “line 9” would print the determinism criterion, not this one.
- **One physical line, 582 bytes.** It must not be re-wrapped at the sentence boundaries, and the
  trailing scope note is part of criterion 9, not a separate paragraph.
- **One U+2014 em dash** (“out of scope — its”) is 3 B for 1 char. Replacing it with `-` yields
  580 B / 580 chars and changes the bytes; 582 = 580 + 2 is the correct arithmetic.
- **Ten backticks and six `**` markers are payload.** Dropping them or converting them to other
  emphasis syntax changes both bytes and meaning.
- **The regex is quoted verbatim:** `'pytest\.approx|max_diff *<|1e-[0-9]'` — the backslash before
  the dot, the literal `|`, the space in `max_diff *<` and the `[0-9]` class must survive exactly.
- **The proof is an inverted grep.** The leading `! ` is part of the command; removing it turns the
  proof into its opposite.
- **`grep -n` prints `13:` with no space.** The `13:` prefix is 3 bytes; a printed `13: ` form adds a
  space and is no longer byte-identical to `grep -n` output (though the physical line is unchanged).
- **No trailing space.** The line ends at `needed.` (byte 2,195); the next byte is the LF at 2,196.
- **The file is 29 lines, not 16.** Sixteen criteria occupy L5–L20; a quote that assumes the file ends
  after criterion 16 drops L21–L29 (blank line and the “May be deferred” section).

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-low-criteria-9-cg-s26.md` | criterion 9 block | ✅ 582 B, byte-identical to L13 |
| `work-p5-low-criteria-9-ad-s26.md` | criterion 9 block (two occurrences) | ✅ each 582 B, byte-identical |
| `work-p5-low-criteria-9-bc-s26.md` | criterion 9 block (two occurrences) | ✅ each 582 B, byte-identical |
| `work-p5-low-criteria-9-bd-s26.md` | criterion 9 block (two occurrences) | ✅ each 582 B, byte-identical |
| `work-p5-low-criteria-9-be-s26.md` | criterion 9 block (two occurrences) | ✅ each 582 B, byte-identical |
| `work-p5-low-criteria-9-cd-s26.md` | criterion 9 block | ✅ 582 B, byte-identical |
| `work-p5-c9-criteria-exact-ac-s26.md` | criterion 9 block | ✅ 582 B, byte-identical |
| `phase5-results/c9-no-tolerance-grep.txt` L2 | the same command, indented 4 spaces | ✅ equal after stripping that indent |
| `decisions.md:161` | supervisor decision on criterion-9 scope, 2026-12-13 | ✅ heading and scope match the L13 note |

No checked record gives a different text, line number, size or digest for criterion 9. Several prior
reports quote it byte-exactly; none quotes a conflicting form.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `nl -ba`, `grep -n`, `grep -c`,
  `sed -n`, `git status --porcelain`, `git rev-parse`, `git log`, plus a `.venv/bin/python` pass that
  split the file on `\n`, reported the L13 byte range and character count, counted backticks, bold
  markers, quotes and tabs, located the single U+2014, and compared the first backticked span with
  the C9 evidence command.
- The quoted line was read from the file's own bytes and printed with its line number; it was not
  retyped.
- Criterion 9's grep command was **not** executed here — no test, build, benchmark or gate was run.

Only `plans/work-p5-low-criteria-9-dc-s26.md` was written. No source, plan, evidence, index or fixture
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-low-criteria-9-dc-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:53Z; sizes, hashes, offsets and Git states are capture-time.*