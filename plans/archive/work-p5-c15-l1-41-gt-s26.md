# P5-C15-L1-41-GT-S26

**Task:** Quote all 41 lines of `phase5-results/c15-parity-doc-set-equality.txt`
verbatim (the whole file is 41 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed, and **no Python one-liner or grep is
re-run** (the recorded set-equality and forbidden-wording checks stand as quoted).
Reads used `wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory
Python byte-level rescan of the L1-L41 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **seventh** s26 cover of the C15 L1-L41 window (a
fresh report under the new task ID `GT`). Six earlier s26 reports already exist on disk
for the same range (`ex/-fl/-fw/-ga/-gj/-gn`, all listed with their byte sizes and
SHA-256 prefixes in §4). All seven covers (including this one) quote the same L1-L41
from the same stable s24 artifact. This report re-derives the table **fresh from the
live source** (not re-used from any earlier report) and re-verifies every row byte-for-byte
against the live file.

**Scope note (part of C15's recorded evidence, not a defect).** The file's own L9-L10
define `missing = actual - listed` and `extra = listed_parity - actual`; `listed` is the
**full** set of `tests/test_*.py` named in PARITY.md (all 6, L28), while
`listed_parity` is that set filtered by the `tests/test_*parity*.py` glob (4 files, L29).
The PASS gate (L16) tests both differences against these two, deliberately-narrower
operands, and the file's own L41 verdict scopes the equality to "in both directions" over
`listed_parity`. This is **not** re-litigated here (read-only); see the parent C15 window
report for the prior discussion of this scoping choice.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Logical lines (`wc -l`) | 41 |
| Bytes (`wc -c`) | 2,342 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file (= window)** | **4 lines** (L12, L29, L37, L40) — character census: 2× `∩` (U+2229, characters "intersection", at L12 char-col 19 / L29 char-col 12) and 2× `—` (U+2014 em-dash, at L37 char-col 16 / L40 char-col 15). Note: `∩` at char-col 19 in L12 = byte-col 21; `∩` at char-col 12 in L29 = byte-col 14; `—` at char-col 16 in L37 = byte-col 18; `—` at char-col 15 in L40 = byte-col 17 (each is a 3-byte character in UTF-8). |
| **Trailing-space lines (whole file = window)** | **0** |
| **Truly-empty lines (whole file = window)** | **3** (L26, L35, L39) |
| **Window size L1-41 (whole file, incl. per-line trailing NL as counted)** | **2,342 bytes** (the whole file; 2,334-character tally + 8 bytes of UTF-8 multi-byte excess, one extra byte per each of the 2× `∩` (U+2229) and 2× `—` (U+2014) glyphs at L12/L29/L37/L40) |
| **Longest line in window** | L28 = **282 c** (the `listed (all tests/test_*.py in PARITY.md):` output line, the 6-file set); next L30 (204 c), L29 (185 c), L23 (117 c) |
| **Whole-file convention** | a plain-text two-command evidence file: `Exact command 1` (the set-equality one-liner, L1-L20), `Exact command 2` (the forbidden-wording `grep`, L21-L22), the tool/host/UTC provenance block (L23-L25), a blank (L26), the set-equality output + exit code (L27-L34), a blank (L35), the forbidden-wording output + exit code (L36-L38), a blank (L39), and the closing two-line `Verdict: PASS — …` (L40-L41). No `#`-prefix, no JSON, no Markdown heading; prose + command + output blocks |

| **L1** | `Exact command 1 (set-equality check, run from /home/node/work/memdio):` |
| **L2** | `    .venv/bin/python -c "` |
| **L3** | `    import re, sys, glob, fnmatch` |
| **L4** | `    from pathlib import Path` |
| **L5** | `    md = Path('PARITY.md').read_text()` |
| **L6** | `    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))` |
| **L7** | `    actual = set(glob.glob('tests/test_*parity*.py'))` |
| **L8** | `    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}` |
| **L9** | `    missing = actual - listed` |
| **L10** | `    extra = listed_parity - actual` |
| **L11** | `    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))` |
| **L12** | `    print('listed ∩ parity-glob:', sorted(listed_parity))` |
| **L13** | `    print('actual (tests/test_*parity*.py on disk):', sorted(actual))` |
| **L14** | `    print('missing (actual - listed):', sorted(missing))` |
| **L15** | `    print('extra (listed_parity - actual):', sorted(extra))` |
| **L16** | `    if missing or extra:` |
| **L17** | `        print('SET EQUALITY: FAIL')` |
| **L18** | `        sys.exit(1)` |
| **L19** | `    print('SET EQUALITY: PASS')` |
| **L20** | `    "` |
| **L21** | `Exact command 2 (forbidden wording check):` |
| **L22** | `    grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| **L23** | `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| **L24** | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| **L25** | `UTC timestamp: 2026-12-16T18:45:12Z` |
| **L26** | (empty line) |
| **L27** | `Set-equality output:` |
| **L28** | `    listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']` |
| **L29** | `    listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']` |
| **L30** | `    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']` |
| **L31** | `    missing (actual - listed): []` |
| **L32** | `    extra (listed_parity - actual): []` |
| **L33** | `    SET EQUALITY: PASS` |
| **L34** | `Exit code 1: 0` |
| **L35** | (empty line) |
| **L36** | `Forbidden-wording grep output:` |
| **L37** | `    (no output — empty match set)` |
| **L38** | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| **L39** | (empty line) |
| **L40** | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` |
| **L41** | `files in both directions; no "approximate parity" wording in PARITY.md.` |

## 2. L1-L41, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is the entire file (41 lines); **3 rows are truly empty** (L26, L35, L39, each
rendered as `(empty line)`); the remaining 38 rows are non-empty. The file is
**not** pure ASCII: 4 lines (L12, L29, L37, L40) carry the intersection sign `∩` (U+2229)
or an em-dash `—` (U+2014). Each row's backtick-wrapped span is re-verified byte-for-byte
against the live source (first/last backtick indices; the span compared to `lines[n-1]`).

## 3. Line-level reading

The whole file is a **two-command evidence record** for criterion-15 (parity-doc
set-equality + no "approximate parity" wording), with the three-part structure
"commands / provenance / outputs + verdict":

- **L1** — `Exact command 1 (set-equality check, run from /home/node/work/memdio):` (70 c) — the header for command 1.
- **L2-L20** — the set-equality Python one-liner, quoted verbatim as a 4-space-indented
  block (19 lines): L2 opens the `-c "` argument; L3-L4 import `re, sys, glob, fnmatch`
  and `pathlib.Path`; L5 reads `PARITY.md`; L6 extracts every `tests/test_*.py` name via
  regex into `listed` (all — not just parity-named); L7 globs `tests/test_*parity*.py` on
  disk into `actual`; L8 filters `listed` by the parity glob into `listed_parity`; L9-L10
  compute `missing = actual - listed` and `extra = listed_parity - actual`; L11-L15
  `print` the five sorted sets (listed / listed∩parity-glob / actual / missing /
  extra); L16-L18 the FAIL branch (`SET EQUALITY: FAIL` + `sys.exit(1)`); L19 the
  `SET EQUALITY: PASS` print; L20 closes the `-c "` argument. (L12's `∩` is in the
  `print`-format string on L12; it is the first non-ASCII char in the file.)
- **L21** — `Exact command 2 (forbidden wording check):` (42 c).
- **L22** — the forbidden-wording command: `grep -niE 'approximate[[:space:]]+parity' PARITY.md` (55 c, 4-space indented) — case-insensitive ERE search for the phrase "approximate parity" (any run of whitespace between the two words) in `PARITY.md`.
- **L23** — `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` (117 c) — the toolchain versions.
- **L24** — `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (70 c).
- **L25** — `UTC timestamp: 2026-12-16T18:45:12Z` (35 c) — the capture time (16:45 UTC, s24 session window).
- **L26** — **(truly empty line)** — blank separator before the output block.
- **L27** — `Set-equality output:` (20 c) — the output-section header for command 1.
- **L28** — `    listed (all tests/test_*.py in PARITY.md): [ … 6 filenames … ]` (282 c — **longest line in window**) — the full 6-element `listed` set: `test_codec_determinism.py`, `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`, `test_rust_dsp_cross_language.py`.
- **L29** — `    listed ∩ parity-glob: [ … 4 filenames … ]` (185 c; carries the `∩`) — `listed_parity`, the 4 parity-named files (subset of the 6).
- **L30** — `    actual (tests/test_*parity*.py on disk): [ … same 4 filenames … ]` (204 c) — the on-disk glob result.
- **L31** — `    missing (actual - listed): []` (33 c) — **empty** (no parity test on disk is absent from the doc).
- **L32** — `    extra (listed_parity - actual): []` (38 c) — **empty** (no parity-named doc entry is missing on disk).
- **L33** — `    SET EQUALITY: PASS` (22 c) — command 1's result (both one-sided differences empty → PASS; exit would have been 0).
- **L34** — `Exit code 1: 0` (14 c) — command 1's exit: **0** (success).
- **L35** — **(truly empty line)** — blank separator.
- **L36** — `Forbidden-wording grep output:` (30 c) — the output-section header for command 2.
- **L37** — `    (no output — empty match set)` (33 c; carries the em-dash) — command 2's stdout was empty.
- **L38** — `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` (67 c) — command 2's exit: **1** (grep's "no match" exit; the expected/good outcome for the forbidden-wording gate).
- **L39** — **(truly empty line)** — blank separator.
- **L40** — `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` (87 c; em-dash at char-col 15) — the closing verdict line, part 1.
- **L41** — `files in both directions; no "approximate parity" wording in PARITY.md.` (71 c) — the closing verdict line, part 2 (completes the sentence started at L40).

**Window content summary.** L1-L41 records criterion-15's two checks: (1) the
set-equality check comparing the parity-named `tests/test_*.py` files named in
`PARITY.md` against the on-disk glob — **both one-sided differences empty → SET EQUALITY:
PASS, exit 0**; (2) the forbidden-wording grep for `"approximate parity"` (any whitespace
run between the words, case-insensitive) in `PARITY.md` — **no output, exit 1
(no-match), expected**. The closing two-line verdict (L40-L41) states both outcomes: the
doc-listed filenames equal the existing parity test files "in both directions" and
`PARITY.md` contains no "approximate parity" wording. The file's own L9 scoping (computing
`missing` against the **full** 6-file `listed` set, not the 4-file parity-filtered
subset) is quoted as-recorded and **not** re-litigated here (read-only).

## 4. Cross-check

- **File identity**: 41 L / 2,342 B / `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`
  — tracked, clean, **NL-terminated**, 0 trailing-space lines, 3 truly-empty lines (L26,
  L35, L39). **0 drift** vs the live re-measure (minutes ago). This is the **seventh**
  s26 cover of C15 L1-L41 (six earlier covers on disk).
- **Non-ASCII byte columns (re-verified live)**: L12 `∩` at char-col 19 → byte-col 21;
  L29 `∩` at char-col 12 → byte-col 14; L37 `—` at char-col 16 → byte-col 18; L40 `—` at
  char-col 15 → byte-col 17. (Each `∩`/`—` is a 3-byte UTF-8 sequence; the difference from
  the preceding char-column position is the cumulative byte length of the ASCII prefix.)
- **Byte-exactness of the table**: all 41 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 2,342 B (the whole file; 2,334-character tally + 8 bytes of UTF-8
  multi-byte excess).
- **Window statistics**: 4 non-ASCII lines (L12, L29, L37, L40: 2× `∩` + 2× `—`),
  0 trailing-space lines, 3 truly-empty lines (L26, L35, L39); longest = L28 (282 c),
  next L30 (204 c), L29 (185 c), L23 (117 c).
- **The two checks' exit semantics (as recorded, not re-run)**: command 1's Python
  one-liner exits 0 on `missing`/`extra` both empty (PASS) — recorded `Exit code 1: 0`
  (L34); command 2's grep exits 1 on **no match** (the desired outcome for a
  forbidden-wording gate) — recorded `Exit code 2: 1` (L38). These exit codes are quoted
  from the file verbatim; **no** command was re-executed in this session.
- **Document convention**: a plain-text two-command evidence file (header + indented
  command block + prose provenance + output blocks + two-line verdict), not a
  `#`-comment record, not JSON, not a Markdown document.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c15-l1-41-ex-s26.md` (3,711 B, `bf755ce9…`)
  - `work-p5-c15-l1-41-fl-s26.md` (2,754 B, `ce9f739e…`)
  - `work-p5-c15-l1-41-fw-s26.md` (3,711 B, `80ef6d25…`)
  - `work-p5-c15-l1-41-ga-s26.md` (17,734 B, `47cac679…`)
  - `work-p5-c15-l1-41-gj-s26.md` (2,754 B, `d1b07c6a…`)
  - `work-p5-c15-l1-41-gn-s26.md` (3,711 B, `29336516…`)

## 5. Conclusion

`phase5-results/c15-parity-doc-set-equality.txt` is **41 logical lines / 2,342 B**,
SHA-256 **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`**, tracked,
clean, **NL-terminated**, a plain-text two-command evidence file (0 trailing-space lines;
3 truly-empty lines at L26/L35/L39; 4 non-ASCII lines at L12/L29/L37/L40 carrying 2× `∩`
and 2× `—`). All 41 lines are quoted byte-exact above. The file records criterion-15:
(1) the set-equality one-liner (L2-L20) comparing parity-named `tests/test_*.py` files
named in `PARITY.md` (`listed_parity`, 4 files) against the on-disk glob (`actual`, 4
files) — `missing` and `extra` both empty → **SET EQUALITY: PASS, exit code 0** (L31-L34);
(2) the forbidden-wording `grep -niE 'approximate[[:space:]]+parity' PARITY.md` (L22) —
**no output, exit code 1 (no-match, expected)** (L37-L38); and the closing two-line
**`Verdict: PASS`** (L40-L41: list-on-PARITY.md parity filenames equal the existing
`tests/test_*parity*.py` files in both directions; no "approximate parity" wording). The
full 6-file `listed` set (L28, the 282-c longest line) and the tool/host/timestamp
provenance (L23-L25, Python 3.11.2 / GNU grep 3.8 / bash 5.2.15(1) / Debian 12 / 2026-12-16T18:45:12Z)
are quoted verbatim. The file's own L9 scoping detail (computing `missing` against the
full 6-file `listed` rather than the 4-file `listed_parity`) is quoted as-recorded and
not re-litigated (read-only). **0 drift** vs the live source and the six earlier s26
L1-L41 covers; neither command was re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or test re-executed (no Python one-liner, no
`grep -niE 'approximate[[:space:]]+parity' PARITY.md`). Only static reads (`wc -lc`,
`sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python byte-level rescan
for non-ASCII (incl. byte-column of `∩`/`—`) / trailing-space / empty / length over the
L1-L41 window) were used.*