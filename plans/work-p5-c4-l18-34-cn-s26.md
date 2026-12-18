# P5-C4-L18-34-CN-S26 — L18–34 of both C4 evidence files, verbatim

**Task:** quote lines 18–34 verbatim of **both** Criterion-4 evidence files —
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.
In each file the window is the tail of the captured pytest run (its short-summary tail, progress line, pass
summary, END frame, exit line and trailing blank) plus the whole hand-written result / required-test /
skip-policy annotation that follows.
**Answer:** each window is **17 lines**. A (USE_RUST=0) is **964 bytes** at offsets **1,853–2,816**;
B (USE_RUST=1) is **963 bytes** at offsets **1,853–2,815**. The two windows are byte-identical except for
**L21**, the wall-clock summary line, which is one character shorter in B (`9.34s` vs `14.66s`).
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, plan, review, decision,
index or fixture file was edited; no Git-mutating command; no build, benchmark or network call, and **no
pytest run** — neither codec-matrix leg was re-executed, and neither file was copied or moved.
**Capture:** **2026-12-17T19:52Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

"Both C4 evidence files" resolves to exactly the two live paths below, one per corpus leg:

- **A** — `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (opt-**out** leg, `MEMDIO_USE_RUST=0`);
- **B** — `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (opt-**in** leg, `MEMDIO_USE_RUST=1`).

No other live file carries either name. `find phase5-results -maxdepth 1 -iname '*c4*'` returns exactly these
two files; the large `plans/work-p5-c4-*` and `plans/review-work-p5-c4-*` families are reports *about* criterion
4 and these artifacts, and the `phase4-results/…` metrics named inside other fixtures are unrelated.

Snapshot binding is asymmetric and deliberate. Both files were **born at 04:35:34Z (A) and 04:35:51Z (B)**,
i.e. **after** the stable snapshot `phase5-results/source-snapshot-s24/manifest.json` was captured
(`2026-12-17T04:34:00Z`, 691 entries), so that manifest has no entry for them and its tree has no copy
(`ls` on `source-snapshot-s24/tree/phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` says
“No such file or directory”). The final snapshot (`…-final-s24/manifest.json`, captured `07:51:12Z`, 1,542
entries) lists each path **once**, and its tree holds exactly one copy of each, both `cmp`- and
`sha256sum`-identical to the live files:

- `phase5-results/source-snapshot-final-s24/tree/phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (2,818 B, `8787971e…`);
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (2,817 B, `8d94c63b…`).

The nested `source-snapshot-s24/tree/…` copy under the final tree does not exist either, because the stable
tree never had these files. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live, both legs)

| Property | A — `…USE_RUST0.txt` | B — `…USE_RUST1.txt` |
|---|---|---|
| Size | **2,818 bytes** | **2,817 bytes** |
| Lines | **34** (`wc -l` = 34; 34 LF; final newline present, **L34 is non-empty**) | **34** (same shape) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `46270b042a10f257a6221623ad6e6a1615c42d98` | tracked, clean; HEAD blob `0b56d602425c1a3d287835d11d46760c93f09717` |
| Last commit | `dfdef82` (`2026-12-17T08:28:07Z`, the s24 preservation commit) | same |
| birth / mtime / mode | `2026-12-17 04:35:34.063967138Z` / `2026-12-17 04:35:42.434967537Z` / `644` | `2026-12-17 04:35:51.347967962Z` / same / `644` |
| Charset | not pure ASCII: **6** code points `—` U+2014 on L1 (×2), L4, L11, L13, **L25**; 0 other non-ASCII | identical census |
| Tabs / CR / blanks / trailing spaces | 0 / 0 / **2** (L18, L24) / 0 | 0 / 0 / 2 (L18, L24) / 0 |
| Longest line | **429 B**, L17 (outside the window) | 429 B, L17 |
| A↔B difference | the two files differ on exactly **4** lines: L1 and L2 (leg label and file name), L8 (`USE_RUST=0` vs `=1`) and **L21** (wall time) | — |

The window is interior-plus-tail: L17 (above) is the second physical line of the pytest-asyncio deprecation
warning, L18 is the blank that pytest inserts before the warning's source line, and L34 is the file's last
line. Nothing outside L18–L34 is quoted here.

## 2. L18–34, verbatim (two byte-exact blocks)

**A — `…USE_RUST0.txt`, L18–L34.** The block begins with the **empty line L18**, so it starts with a newline.

```text

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 14.66s
--- END FULL OUTPUT ---
Exit code: 0

# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
# the string "skipped" does not appear anywhere in the run output.
# Required-test set (12 collected via --collect-only -q, all executed and passed):
#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

**B — `…USE_RUST1.txt`, L18–L34.** Same shape; only L21 differs.

```text

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 9.34s
--- END FULL OUTPUT ---
Exit code: 0

# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
# the string "skipped" does not appear anywhere in the run output.
# Required-test set (12 collected via --collect-only -q, all executed and passed):
#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

Both blocks are the files' own bytes with no line-number prefixes, no tab separators and no re-wrapping.

## 3. Line map (identical in both files except L21)

- **L18** — **empty line** (pytest's separator between the warning message on L16–L17 and its source line).
- **L19** — the warning's source line, **2-space indented**:
  `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (76 B).
- **L20** — pytest's progress line: `............` (12 dots) + 61 spaces + `[100%]` = **79** characters; no
  rule characters at all.
- **L21** — the pass summary: **A** `12 passed in 14.66s` (19 B), **B** `12 passed in 9.34s` (18 B). This is
  the only differing line in the window and the reason the files differ by one byte.
- **L22** — `--- END FULL OUTPUT ---` (23 B), the frame closing the captured stdout block.
- **L23** — `Exit code: 0` (12 B).
- **L24** — **empty line** separating the captured output from the annotation.
- **L25** — `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;`
  (90 characters / 92 bytes; the window's only non-ASCII character, one em dash, and its longest line).
- **L26** — `# the string "skipped" does not appear anywhere in the run output.` (66 B; ASCII double quotes).
- **L27** — `# Required-test set (12 collected via --collect-only -q, all executed and passed):` (82 B).
- **L28–L32** — the 12 test ids, each line starting `#   ` (hash + three spaces), wrapped by hand:
  L28 (80 B) holds three ids ending in `test_p_c03_c2_block_aligned,`; L29 (72 B) the next three ending in
  `test_p_c06_c4_corruption,`; L30 (80 B) three more ending in `test_p_c08_c6_1mib,`; L31 (76 B) two ending in
  `test_mem3_signal_normalization_pinned,`; L32 (40 B) the last one, `#   test_no_numeric_tolerance_predicates`,
  with **no trailing comma**.
- **L33–L34** — one sentence split across two lines: `# Skip-policy verdict: with 0 skips, the "fail the
  evidence if any required test is` (83 B) and `# skipped" rule does not trigger; this evidence file stands as
  PASS.` (68 B). The closing quote sits at the start of L34, so the pair cannot be re-wrapped per line.

Counts: **17 lines** = 2 blank (L18, L24) + 15 non-blank (1 source line, 1 progress line, 1 summary, 1 END
frame, 1 exit line, 10 annotation lines). Both files have **exactly 34 lines** in total, so the window is the
last 17.

## 4. Per-line measurements (both legs)

**A — `…USE_RUST0.txt`**

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L18 | 0 | 0 | 1,853–1,853 | 0 | 0 |
| L19 | 76 | 76 | 1,854–1,929 | 2 | 0 |
| L20 | 79 | 79 | 1,931–2,009 | 0 | 0 |
| L21 | 19 | 19 | 2,011–2,029 | 0 | 0 |
| L22 | 23 | 23 | 2,031–2,053 | 0 | 0 |
| L23 | 12 | 12 | 2,055–2,066 | 0 | 0 |
| L24 | 0 | 0 | 2,068–2,068 | 0 | 0 |
| L25 | 90 | 92 | 2,069–2,160 | 0 | 0 |
| L26 | 66 | 66 | 2,162–2,227 | 0 | 0 |
| L27 | 82 | 82 | 2,229–2,310 | 0 | 0 |
| L28 | 80 | 80 | 2,312–2,391 | 0 | 0 |
| L29 | 72 | 72 | 2,393–2,464 | 0 | 0 |
| L30 | 80 | 80 | 2,466–2,545 | 0 | 0 |
| L31 | 76 | 76 | 2,547–2,622 | 0 | 0 |
| L32 | 40 | 40 | 2,624–2,663 | 0 | 0 |
| L33 | 83 | 83 | 2,665–2,747 | 0 | 0 |
| L34 | 68 | 68 | 2,749–2,816 | 0 | 0 |

**B — `…USE_RUST1.txt`**

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L18 | 0 | 0 | 1,853–1,853 | 0 | 0 |
| L19 | 76 | 76 | 1,854–1,929 | 2 | 0 |
| L20 | 79 | 79 | 1,931–2,009 | 0 | 0 |
| L21 | 18 | 18 | 2,011–2,028 | 0 | 0 |
| L22 | 23 | 23 | 2,030–2,052 | 0 | 0 |
| L23 | 12 | 12 | 2,054–2,065 | 0 | 0 |
| L24 | 0 | 0 | 2,067–2,067 | 0 | 0 |
| L25 | 90 | 92 | 2,068–2,159 | 0 | 0 |
| L26 | 66 | 66 | 2,161–2,226 | 0 | 0 |
| L27 | 82 | 82 | 2,228–2,309 | 0 | 0 |
| L28 | 80 | 80 | 2,311–2,390 | 0 | 0 |
| L29 | 72 | 72 | 2,392–2,463 | 0 | 0 |
| L30 | 80 | 80 | 2,465–2,544 | 0 | 0 |
| L31 | 76 | 76 | 2,546–2,621 | 0 | 0 |
| L32 | 40 | 40 | 2,623–2,662 | 0 | 0 |
| L33 | 83 | 83 | 2,664–2,746 | 0 | 0 |
| L34 | 68 | 68 | 2,748–2,815 | 0 | 0 |

**A:** span bytes **1,853–2,816 = 964 bytes**; content **948 bytes / 946 characters** (the 2-byte em
dash on L25); the **16** terminators of L18–L33 give a fenced block of content + 16 newlines =
**964 bytes / 962 characters**, equal to the span. L17 ends at byte 1,851 with its LF at 1,852; **L18 is empty**, so its range is 1,853–1,853 (its LF is at 1,853) and the
first content byte is **1,854** (the two spaces of L19). L34 (non-empty) ends at 2,816, and its LF at **2,817**
is the file's last byte.

**B:** span bytes **1,853–2,815 = 963 bytes**; content **947 bytes / 945 characters**; block
**963 bytes / 961 characters**. L18 and L19 sit at the same offsets as in A; because L21 is one character shorter, every later line starts one byte earlier (L22 at 2,030
vs 2,031, …, L34 at 2,748–2,815, LF at 2,816).

Indentation is 0 on 16 lines and exactly **2 spaces on 1 line (L19)** in both files; there are no tabs and no
trailing whitespace anywhere in either window.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| `12 passed …` (L21) and 12 progress dots (L20) | ✅ `tests/test_codec_parity_matrix.py` defines exactly **12** `def test_` functions, and L20 is `12` dots + `61` spaces + `[100%]` = 79 chars — the count and the progress line agree |
| The 12 ids on L28–L32 are real tests | ✅ all 12 names exist verbatim as `def test_…` in `tests/test_codec_parity_matrix.py` (one definition each): `test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`, `test_p_c04_c3_random`, `test_p_c05_c4_clean`, `test_p_c06_c4_corruption`, `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib`, `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`, `test_no_numeric_tolerance_predicates` |
| L16 names `pytest_asyncio/plugin.py:306`, and L19 is that source line | ✅ the installed file's L306 is `        warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`; stripped of indentation it equals L19's text exactly, and that string occurs nowhere else in the file |
| The run output contains no skip (L25–L26) | ✅ no `skipped` token occurs anywhere in the captured block L15–L23; the only occurrences in the file are the annotation lines L25, L26 and L34 |
| Gate and command (L8, L14) | ✅ L8 is `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` (A; `=1` in B) and L14 states the gate; `MEMDIO_USE_RUST` is the documented opt-in of `memdio_rs/_loader.py` |
| Wall times `14.66s` (A) / `9.34s` (B) and `Exit code: 0` (L23) | 🔒 record-only: timings and an exit status are properties of runs made on 2026-12-17; **no pytest was re-run** for this task, and the two values must not be exchanged between legs |
| Criterion 4 fit (`plans/phase5-exit-criteria.md:8`) | 📄 record-level: criterion 4 (185 chars) requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` to exit 0, Local-only; L8 carries that command, L23 records exit 0, and the two legs are the opt-out and opt-in halves. `phase5-results/INDEX.md:14` (row 4) marks both files **PRESENT (local Debian py3.11)** |

## 6. Byte-exactness traps

- **Both windows start on an empty line.** L18 contributes only its LF; the blocks therefore begin with a
  newline and the span's nominal start (1,853) *is* that terminator, while the first content byte is 1,854.
  A “drop leading blank lines” pass deletes a whole line from each quote.
- **A blank line also sits inside the window (L24).** It separates the captured stdout from the annotation;
  removing it merges the END/exit frame with the `# Result` block.
- **The two legs are one byte apart and diverge mid-window.** Everything up to L20 is byte-identical, L21
  differs, and every offset after L21 shifts by one (L22: A 2,031 vs B 2,030; L34: A 2,749–2,816 vs B
  2,748–2,815). Offsets or spans copied from one leg are wrong for the other.
- **The two durations are the classic swap hazard.** `12 passed in 14.66s` belongs to **A (USE_RUST=0)** and
  `12 passed in 9.34s` to **B (USE_RUST=1)**; the shorter run is the opt-in leg.
- **L25 is not ASCII.** Its em dash (U+2014, 3 bytes) makes L25 90 characters but 92 bytes, and each window's
  character count two lower than its byte count.
- **The progress line is 79 characters, not 80.** L20 is `12` dots, then **61 spaces**, then `[100%]`; there
  are no `=` or `-` rule characters, and collapsing the padding to a single space changes 60 bytes.
- **L19 carries a 2-space indent** that pytest prints as the source echo; dedenting it changes the text.
- **L28–L32 use `#   ` (hash + three spaces)** and end each group with a comma except the last id on L32,
  which has none; the line breaks are the record's own wrap points, not a paragraph to reflow.
- **L33–L34 split one sentence at the quotation boundary** (`… required test is` / `skipped" rule …`), so the
  closing quote of `"skipped"` opens L34; re-wrapping joins text that the file keeps apart.
- **ASCII quotation marks are original bytes.** L26 and L33 use straight `"` around `skipped` and around the
  skip-policy phrase; there is no typographic substitution anywhere.
- **The window is the file's tail.** L34 is the last line, and both files end with a newline after it; the
  final LF (2,817 in A, 2,816 in B) is not part of the quoted block, and adding a second newline would alter
  both size and digest.
- **`Exit code: 0` is evidence text, not a shell status.** It sits inside the file as L23 with an exact
  `Exit code: ` prefix and an uppercase `E`.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c4-l11-20-bv-s26.md` (115 L) | L11–L20 table rows, L18 blank | ✅ all 9 non-blank rows (L11–L17, L19, L20) match live bytes; L18 is shown as *(empty line)* |
| `work-p5-c4-l15-24-bi-s26.md` (121 L) | L15–L24 as two tables (RUST0 then RUST1), L21 `14.66s` for A and `9.34s` for B | ✅ all 20 rows match, including the per-leg L21 split and both *(empty line)* rows for L18 and L24 |
| `work-p5-c4-evidence-mid-lines-ax-s26.md` (154 L), `work-p5-c4-l15-24-bv-s26.md` (55 L), `-by-s26.md` (55 L), `-cc-s26.md` (256 L), `-ce-s26.md` (55 L), `-ci-s26.md` (55 L) | L15–L24 fenced blocks | ✅ first block byte-identical to A L15–L24 (857 B), second to B (856 B); so the overlap at L18–L24 agrees on every byte |
| `work-p5-c4-l15-24-bm-s26.md`, `-bo-s26.md`, `-bs-s26.md` (38 L each) | L15–L24 fenced blocks | ⚠️ both blocks stop at `Exit code: 0`: 9 lines / 856 B (A) and 855 B (B), i.e. they drop the trailing blank **L24** and its newline (live: 10 lines / 857 and 856 B) |
| `work-p5-c4-l25-34-bt-s26.md` (123 L) | L25–L34 tables per leg | ✅ all 20 rows match live bytes (the em dash row carries an explanatory parenthetical outside the code span) |
| `work-p5-c4-l25-34-bp-s26.md` (40 L), `-bw-s26.md` (55 L), `-bz-s26.md` (120 L), `-ci-s26.md` (119 L), `-ce-s26.md` (55 L) | L25–L34 fenced blocks (748 B each) | ✅ byte-identical to live L25–L34 in both files (the annotation block is identical across legs) |
| `work-p5-c4-l25-34-cd-s26.md` (122 L), `work-p5-c4-l25-34-facts-az-s26.md` (110 L) | L25–L34 blocks with `NN|` prefixes, 778 B | ✅ stripping the `NN|` display prefix reproduces the 748-B live block exactly; as displayed they are not byte-exact |
| `work-p5-c4-l1-17-cn-s26.md` (145 L) | adjacent slice L1–L17, and “L18–L34 are outside this slice and are not quoted here” | ✅ display-prefixed (`NN|`, 1,894 B); stripping the prefixes reproduces live L1–L17 (1,852 B) exactly. No overlap with this window, so nothing to reconcile |
| `work-p5-c4-l15-24-cc-s26.md:22–24` | one final-s24 tree copy per file, manifest entry at the live size and digest; stable-s24 predates the files | ✅ reproduced: no stable copy or entry, one final copy each, `cmp`-identical, listed once at 2,818 / `8787971e…` and 2,817 / `8d94c63b…` |
| `phase5-results/INDEX.md:14` (row 4) | both files **PRESENT (local Debian py3.11)** | ✅ observation only, no edit: the two files exist and are the local pair |
| `plans/phase5-exit-criteria.md:8` | criterion 4 text (185 chars; Local-only; the pytest command must exit 0) | ✅ the window's L8 command matches the criterion and L23 records exit 0 |

No record gives a different size, digest or span for L18–L34; the only defect found in an overlapping quote is
the `bm`/`bo`/`bs` triple dropping L24 (one byte and one blank line per leg), which does not touch the bytes
this report quotes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -rn`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, plus a `.venv/bin/python` pass that
  byte-split both files (`split(b"\n")` → 35 parts, last empty), computed per-line chars/bytes/offsets and
  leading/trailing spaces, blank-line, tab, CR and non-ASCII censuses, the dot/space census of L20, the
  per-file `diff` of line numbers, comparisons of L19 with `pytest_asyncio/plugin.py:306`, a count of
  `def test_` definitions, a scan for `skipped` in the captured block, a parse of both manifests and `cmp`
  checks of the snapshot copies, and re-extraction of the blocks/tables of the prior C4 reports.
- Both quoted blocks were extracted from the files' own bytes and compared for exact equality with live
  L18–L34 (17 lines per leg; 964 B for A, 963 B for B, including the leading empty
  L18, the L24 blank and the L25 em dash); they were not retyped.
- No pytest, venv, wheel build, benchmark or gate was run; the recorded runs were not re-executed. The
  `pytest_asyncio` line comparison only read the installed file.

Only `plans/work-p5-c4-l18-34-cn-s26.md` was written. No source, test, evidence, plan, review, decision,
index or fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l18-34-cn-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:52Z; sizes, hashes, offsets and Git states are capture-time.*