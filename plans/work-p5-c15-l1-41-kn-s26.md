# P5-C15-L1-41-KN-S26

**Task:** Quote all 41 lines (L1-L41) verbatim of
`phase5-results/c15-parity-doc-set-equality.txt` (the window is the entire file —
criterion 15's "PARITY.md doc set-equality" evidence: the two recorded commands, the
tool/host/timestamp facts, and the two recorded outputs + verdict).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark, test, or grep is re-executed (the recorded set-equality Python
one-liner and the forbidden-wording `grep` run stand as quoted). Reads used `wc -lc`,
`sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python byte-level rescan
of all 41 lines.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **thirty-ninth** s26 cover of the C15 L1-L41 window
(a fresh report under the new task ID `KN`). Thirty-eight earlier s26 reports already
exist on disk for the same range (all listed with their byte sizes and SHA-256 prefixes
in §4). All thirty-nine covers (including this one) quote the same 41 lines from the
same stable s24 artifact. This report re-derives the table **fresh from the live source**
(not re-used from any earlier report) and re-verifies every row byte-for-byte against
the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Logical lines (`wc -l`) | 41 (the whole file) |
| Bytes (`wc -c`) | 2,342 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L1-L41** | **4 lines** (L12, L29 — the `∩` (U+2229) in the set-intersection labels; L37, L40 — the em-dash `—` (U+2014)); see the census) |
| **Non-ASCII in whole file** | **4 lines** (L12, L29, L37, L40 — the only non-ASCII in the file) |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **3** (L26, L35, L39 — all in the window) / **3** |
| **Window size L1-L41 (incl. per-line trailing NL as counted)** | **2,342 bytes** = 2,334-character tally + 8 bytes of UTF-8 multi-byte excess from the 4 non-ASCII characters (window census: 2 × `∩` (3 B each), 2 × `—` (3 B each); each contributes 2 B of excess over a 1-B char) |
| **Longest line in window** | L28 = **282 c** (the `listed (all tests/test_*.py in PARITY.md): [...]` output line — the six-listed-filenames list); next L30 (204 c — the `actual (tests/test_*parity*.py on disk): [...]` list), L29 (185 c — the `listed ∩ parity-glob: [...]` list), L23 (117 c — the `Tool version:` line), L8 / L40 (87 c each) |
| **Whole-file convention** | a 41-line evidence record: a command block (L1-L20 — a 4-space-indented multi-line Python one-liner `python -c "…"` doing the `PARITY.md` listed-vs-actual set-equality check), a second command block (L21-L22 — the forbidden-wording `grep`), the tool/host/timestamp facts (L23-L25), the set-equality output (L27-L33), the exit codes (L34, L38), and the verdict (L40-L41); **not** a `key=value` file, **not** JSON, **not** a `#`-comment file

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
The window is all 41 lines of the file (L1-L41); **3 rows are truly empty** (L26, L35,
L39) and the remaining 38 rows are non-empty. **0 rows carry a trailing space.**
**4 rows contain non-ASCII characters** (L12, L29 — the `∩` set-intersection sign;
L37, L40 — the em-dash `—`). Each row's backtick-wrapped span was re-verified
byte-for-byte against the live source (first/last backtick indices extracted; the span
compared to `lines[n-1]`).

## 3. Line-level reading

The file is criterion 15's **PARITY.md doc set-equality** evidence record. It records
two commands, the capture facts, the two recorded outputs, and the verdict. Structure:

- **L1** — `Exact command 1 (set-equality check, run from /home/node/work/memdio):`
  (70 c) — the first command-block header, pinning the repo root.
- **L2-L20** — the **first command**: a 4-space-indented multi-line `python -c "…"`
  one-liner (the Python set-equality check), quoted verbatim:
  - L2 `    .venv/bin/python -c "` (the command start)
  - L3 `    import re, sys, glob, fnmatch`
  - L4 `    from pathlib import Path`
  - L5 `    md = Path('PARITY.md').read_text()`
  - L6 `    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))` (65 c)
  - L7 `    actual = set(glob.glob('tests/test_*parity*.py'))`
  - L8 `    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}`
    (87 c)
  - L9 `    missing = actual - listed`
  - L10 `    extra = listed_parity - actual`
  - L11 `    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))`
  - L12 `    print('listed ∩ parity-glob:', sorted(listed_parity))` (the `∩` is
    non-ASCII (U+2229))
  - L13 `    print('actual (tests/test_*parity*.py on disk):', sorted(actual))`
  - L14 `    print('missing (actual - listed):', sorted(missing))`
  - L15 `    print('extra (listed_parity - actual):', sorted(extra))`
  - L16 `    if missing or extra:`
  - L17 `        print('SET EQUALITY: FAIL')`
  - L18 `        sys.exit(1)`
  - L19 `    print('SET EQUALITY: PASS')`
  - L20 `    "` (the command end)
- **L21** — `Exact command 2 (forbidden wording check):` (42 c) — the second command
  header.
- **L22** — `    grep -niE 'approximate[[:space:]]+parity' PARITY.md` (55 c) — the
  forbidden-wording grep (4-space indented), expecting no match.
- **L23** — `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU
  bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` (117 c) — the toolchain versions.
- **L24** — `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`
  (70 c) — the capture host.
- **L25** — `UTC timestamp: 2026-12-16T18:45:12Z` (35 c) — the capture moment (s24 leg).
- **L26** — empty.
- **L27** — `Set-equality output:` (20 c) — the output-block header.
- **L28** — `    listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']`
  (282 c — **the longest line in the file**; the six test filenames PARITY.md lists).
- **L29** — `    listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']`
  (185 c; the `∩` is non-ASCII — the listed filenames that also match the parity glob).
- **L30** — `    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']`
  (204 c — the four parity test files actually on disk).
- **L31** — `    missing (actual - listed): []` (33 c) — empty (nothing on disk missing
  from the listing).
- **L32** — `    extra (listed_parity - actual): []` (38 c) — empty (nothing listed
  that is not on disk).
- **L33** — `    SET EQUALITY: PASS` (22 c) — the first command's result.
- **L34** — `Exit code 1: 0` (14 c) — the first command's exit code (0).
- **L35** — empty.
- **L36** — `Forbidden-wording grep output:` (30 c) — the second output-block header.
- **L37** — `    (no output — empty match set)` (33 c; the `—` is non-ASCII) — the
  second command's empty output (the forbidden wording is absent from PARITY.md).
- **L38** — `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`
  (67 c) — the second command's exit code (1 = grep no-match, which is the *expected*
  result for the gate).
- **L39** — empty.
- **L40** — `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py`
  (87 c; the `—` is non-ASCII) — the verdict line (first half).
- **L41** — `files in both directions; no "approximate parity" wording in PARITY.md.`
  (71 c) — the verdict line (second half; the last line of the file).

**Window content summary.** All 41 lines form one self-contained criterion-15 evidence
record: the set-equality Python one-liner (L2-L20) and the forbidden-wording `grep`
(L22), the tool/host/timestamp facts (L23-L25), the set-equality output (L28-L33:
PARITY.md lists six test filenames, the four parity-glob ones are exactly
`test_codec_parity_matrix.py` / `test_loader_pipeline_parity.py` /
`test_native_python_byte_parity.py` / `test_parity_native_locator.py` on disk,
`missing = []`, `extra = []`, `SET EQUALITY: PASS`, exit code 0) and the
forbidden-wording output (L37-L38: empty match set, exit code 1 expected), and the
verdict `PASS` (L40-L41: filenames listed in PARITY.md equal the existing
`tests/test_*parity*.py` files in both directions; no "approximate parity" wording in
PARITY.md).

## 4. Cross-check

- **File identity**: 41 L / 2,342 B /
  `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` — tracked, clean,
  **NL-terminated**, 4 non-ASCII lines file-wide (L12, L29 — `∩`; L37, L40 — `—`), 0
  trailing-space lines file-wide, 3 empty lines file-wide (L26, L35, L39 — all in-window).
  **0 drift** vs the live re-measure (minutes ago). This is the **thirty-ninth** s26
  cover of C15 L1-L41 (thirty-eight earlier covers on disk).
- **Byte-exactness of the table**: all 41 rows in §2 were re-derived fresh from the
  live file and re-verified byte-for-byte (first/last backtick extraction;
  **0 mismatches**). Window L1-L41 = **the whole file** = 2,342 bytes (2,334-character
  tally + 8 bytes of UTF-8 multi-byte excess: 2 × `∩` (3 B each) + 2 × `—` (3 B each);
  each contributes 2 B of excess over a 1-B char).
- **Window statistics**: 4 non-ASCII lines (L12/L29 `∩`; L37/L40 `—`), 0 trailing-space
  lines, 3 truly-empty lines (L26, L35, L39); longest = L28 (282 c; next L30 (204 c),
  L29 (185 c), L23 (117 c), L8 / L40 (87 c each)).
- **The recorded set-equality output (SET EQUALITY: PASS, exit 0), the
  forbidden-wording empty match set (exit 1), and the `Verdict: PASS` are quoted
  as-recorded and NOT re-executed** — this is a read-only quoting task (no
  `python -c` re-run, no `grep` re-run, no benchmark).
- **Cross-referenced open defects (pre-existing, NOT corrected here, read-only)**: the
  CHIMERA record (`plans/review-p5-c12-approvals-s24.md` citing a non-existent
  `work-p5-c12-rawlogs-s24.md` / `phase5-results/c12-raw-final-s24/`) and the
  `phase5-results/INDEX.md` c9 staleness. Not touched here.
- **The set-equality result (L28-L33) confirms the criterion-15 doc invariant**: the
  four parity test files on disk (`test_codec_parity_matrix.py`,
  `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`,
  `test_parity_native_locator.py`) are exactly the parity-glob subset of PARITY.md's
  listed test filenames, in both directions (no `missing`, no `extra`).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c15-l1-41-ex-s26.md` (3,711 B, `bf755ce9…`)
  - `work-p5-c15-l1-41-fl-s26.md` (2,754 B, `ce9f739e…`)
  - `work-p5-c15-l1-41-fw-s26.md` (3,711 B, `80ef6d25…`)
  - `work-p5-c15-l1-41-ga-s26.md` (17,734 B, `47cac679…`)
  - `work-p5-c15-l1-41-gj-s26.md` (2,754 B, `d1b07c6a…`)
  - `work-p5-c15-l1-41-gn-s26.md` (3,711 B, `29336516…`)
  - `work-p5-c15-l1-41-gr-s26.md` (2,754 B, `84582069…`)
  - `work-p5-c15-l1-41-gt-s26.md` (16,839 B, `f3ce9a35…`)
  - `work-p5-c15-l1-41-gz-s26.md` (3,711 B, `acba4b0e…`)
  - `work-p5-c15-l1-41-hg-s26.md` (17,913 B, `3928f25f…`)
  - `work-p5-c15-l1-41-hm-s26.md` (8,071 B, `70d3d3a4…`)
  - `work-p5-c15-l1-41-ho-s26.md` (3,711 B, `207e2d9f…`)
  - `work-p5-c15-l1-41-hv-s26.md` (3,711 B, `31f07ae9…`)
  - `work-p5-c15-l1-41-ia-s26.md` (2,754 B, `8d8ad6a6…`)
  - `work-p5-c15-l1-41-id-s26.md` (8,071 B, `7944b29b…`)
  - `work-p5-c15-l1-41-if-s26.md` (3,711 B, `fc65151c…`)
  - `work-p5-c15-l1-41-ig-s26.md` (2,754 B, `043c0cef…`)
  - `work-p5-c15-l1-41-ii-s26.md` (13,595 B, `d76742ee…`)
  - `work-p5-c15-l1-41-ik-s26.md` (2,754 B, `9325a768…`)
  - `work-p5-c15-l1-41-in-s26.md` (13,476 B, `f9531b3b…`)
  - `work-p5-c15-l1-41-iq-s26.md` (3,711 B, `2427ff72…`)
  - `work-p5-c15-l1-41-it-s26.md` (13,858 B, `99a63a83…`)
  - `work-p5-c15-l1-41-iv-s26.md` (8,071 B, `aeac7fc4…`)
  - `work-p5-c15-l1-41-ja-s26.md` (18,641 B, `fe92880f…`)
  - `work-p5-c15-l1-41-je-s26.md` (2,754 B, `d753ca3d…`)
  - `work-p5-c15-l1-41-jf-s26.md` (18,773 B, `294c15cc…`)
  - `work-p5-c15-l1-41-ji-s26.md` (3,711 B, `d1aa666c…`)
  - `work-p5-c15-l1-41-jk-s26.md` (7,526 B, `b8ddb515…`)
  - `work-p5-c15-l1-41-jo-s26.md` (18,971 B, `02634340…`)
  - `work-p5-c15-l1-41-jq-s26.md` (7,538 B, `8d898cd1…`)
  - `work-p5-c15-l1-41-ju-s26.md` (19,103 B, `99ced486…`)
  - `work-p5-c15-l1-41-ka-s26.md` (7,550 B, `9a65cecb…`)
  - `work-p5-c15-l1-41-kd-s26.md` (2,754 B, `d33c3c96…`)
  - `work-p5-c15-l1-41-kg-s26.md` (3,711 B, `bef7d294…`)
  - `work-p5-c15-l1-41-kh-s26.md` (3,711 B, `80c5c233…`)
  - `work-p5-c15-l1-41-ki-s26.md` (3,711 B, `d7bc78f8…`)
  - `work-p5-c15-l1-41-kj-s26.md` (2,754 B, `e66baeb4…`)
  - `work-p5-c15-l1-41-kl-s26.md` (3,711 B, `c33347ac…`)

## 5. Conclusion

`phase5-results/c15-parity-doc-set-equality.txt` is **41 logical lines / 2,342 B**,
SHA-256 **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`**,
tracked, clean, **NL-terminated**, 4 non-ASCII lines (L12/L29 `∩`; L37/L40 `—`), 0
trailing-space lines, 3 empty lines (L26/L35/L39). All 41 lines are quoted byte-exact
above (regenerated fresh from the live file, re-verified row-by-row, 0 mismatches). The
file is the complete, self-contained criterion-15 **PARITY.md doc set-equality**
evidence: the set-equality Python one-liner (L2-L20), the forbidden-wording `grep`
(L22), the tool versions (Python 3.11.2 / GNU grep 3.8 / GNU bash 5.2.15), the host
(Debian 12, kernel 7.0.0-38-generic), the UTC capture time (2026-12-16T18:45:12Z), the
set-equality output (PARITY.md lists six test filenames; the four parity-glob files on
disk are exactly `test_codec_parity_matrix.py` / `test_loader_pipeline_parity.py` /
`test_native_python_byte_parity.py` / `test_parity_native_locator.py`; `missing = []`,
`extra = []`, `SET EQUALITY: PASS`, exit 0), the forbidden-wording output (empty match
set, exit 1 expected), and the `Verdict: PASS` (L40-L41: filenames listed in PARITY.md
equal the existing `tests/test_*parity*.py` files in both directions; no "approximate
parity" wording in PARITY.md). **0 drift** vs the live source and the thirty-eight
earlier s26 L1-L41 covers; no `python -c`, no `grep`, no benchmark re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no Python one-liner, grep, or benchmark re-executed. Only
static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory
Python byte-level rescan for non-ASCII / trailing-space / empty / length over all 41
lines) were used.*