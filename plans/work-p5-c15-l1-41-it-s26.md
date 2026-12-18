# P5-C15-L1-41-IT-S26

**Task:** Quote all 41 lines of `phase5-results/c15-parity-doc-set-equality.txt`
verbatim (the whole file is 41 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (no re-run of either recorded command).
Reads used `wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory
Python byte-level rescan of the L1-L41 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twenty-second** s26 cover of the C15 L1-L41 window
(a fresh report under the new task ID `IT`). Twenty-one earlier s26 reports already exist
on disk for the same range (`ex/-fl/-fw/-ga/-gj/-gn/-gr/-gt/-gz/-hg/-hm/-ho/-hv/-ia/-id/-if/-ig/-ii/-ik/-in/-iq`,
all listed with their byte sizes and SHA-256 prefixes in §4). All twenty-two covers
(including this one) quote the same L1-L41 from the same stable s24 artifact. This
report re-derives the table **fresh from the live source** (not re-used from any earlier
report) and re-verifies every row byte-for-byte against the live file.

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
| **Non-ASCII in window (whole file)** | **4 lines** (L12, L29, L37, L40) — census: 2× `∩` (U+2229 intersection, 3 bytes) on L12 + L29, 2× `—` (U+2014 em-dash, 3 bytes) on L37 + L40. Total 4 non-ASCII chars, 8 extra UTF-8 bytes. |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **3** (L26, L35, L39 — plain blank separator lines) |
| **Window size L1-41 (whole file)** | **2,342 bytes** (2,334-character tally + 8 bytes of UTF-8 multi-byte excess from the 2×3-byte `∩` and 2×3-byte `—` chars) |
| **Longest line** | L28 = **282 c** (the full 6-entry `listed (all tests/test_*.py in PARITY.md):` output line); next L30 (204 c), L29 (185 c), L23 (117 c) |
| **Convention** | plain-text two-command evidence record (exact command text, metadata, and captured outputs), **not** a `#`-comment file and **not** JSON |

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
rendered as `(empty line)`). The file carries 4 non-ASCII characters across L12 (`∩`),
L29 (`∩`), L37 (`—`), and L40 (`—`). Each row's backtick-wrapped span is re-verified
byte-for-byte against the live source (first/last backtick indices; the span compared to
`lines[n-1]`).

## 3. Line-level reading

The file is a **two-command evidence record** for criterion 15 (PARITY.md parity-test
documentation set-equality + forbidden-wording gate). Structure:

- **L1** — `Exact command 1 (set-equality check, run from /home/node/work/memdio):`
- **L2-L20** — the Python one-liner's exact text, quoted multi-line (opened with the
  leading `"` on L2 and closed by the trailing `"` on L20): imports
  `re, sys, glob, fnmatch, pathlib`; reads `PARITY.md`; `listed` = all
  `tests/test_*` names found in the markdown (L6); `actual` = the disk
  `glob('tests/test_*parity*.py')` (L7); `listed_parity` = `listed` filtered to the
  parity glob (L8); **`missing = actual - listed`** (L9); **`extra = listed_parity - actual`**
  (L10); prints all five sets (L11-L15, including `listed ∩ parity-glob` on L12); exits 1
  with `SET EQUALITY: FAIL` (L16-L18) and otherwise prints `SET EQUALITY: PASS` (L19).
- **L21** — `Exact command 2 (forbidden wording check):`
- **L22** — `    grep -niE 'approximate[[:space:]]+parity' PARITY.md`
- **L23** — tool versions: Python 3.11.2 (`.venv/bin/python`), GNU grep 3.8, GNU bash 5.2.15(1).
- **L24** — host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64.
- **L25** — UTC timestamp: 2026-12-16T18:45:12Z.
- **L26** — empty.
- **L27** — `Set-equality output:`
- **L28** — the recorded output line: `listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']` (6 names; 282 c — **longest line**).
- **L29** — `listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']` (4 names; the `∩` on L29 is non-ASCII).
- **L30** — `actual (...): [the same 4 parity-glob names in the same order]` (204 c).
- **L31-L32** — `missing (actual - listed): []` and `extra (listed_parity - actual): []`.
- **L33** — `    SET EQUALITY: PASS`
- **L34** — `Exit code 1: 0`
- **L35** — empty.
- **L36** — `Forbidden-wording grep output:`
- **L37** — `    (no output — empty match set)` (the `—` is non-ASCII).
- **L38** — `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`
- **L39** — empty.
- **L40** — `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` (`—` non-ASCII).
- **L41** — `files in both directions; no "approximate parity" wording in PARITY.md.`

**Window content summary.** The 41-line file records the two commands and their captured
outputs: command 1 is the Python set-equality check whose output (L28-L33) shows 6
`listed` names in `PARITY.md`, 4 names in `listed ∩ parity-glob`, 4 names on disk,
`missing = []`, `extra = []`, and `SET EQUALITY: PASS` (exit 0); command 2 is the
forbidden-wording grep whose output (L37-L38) is `(no output — empty match set)` with
exit code 1 (grep no-match — expected). The closing verdict (L40-L41) is
`Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
files in both directions; no "approximate parity" wording in PARITY.md.`

## 4. Cross-check

- **File identity**: 41 L / 2,342 B / `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`
  — tracked, clean, **NL-terminated**, 0 trailing-space lines, 3 empty lines (L26/L35/L39),
  4 non-ASCII chars (2× `∩` U+2229 + 2× `—` U+2014, on L12/L29/L37/L40). **0 drift** vs the
  live re-measure (minutes ago). This is the **twenty-second** s26 cover of C15 L1-L41
  (twenty-one earlier covers on disk).
- **Byte-exactness of the table**: all 41 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 2,342 B (the whole file; 2,334-character tally + 8 bytes of multi-byte UTF-8
  from the 2×3-byte `∩` and 2×3-byte `—`).
- **Window statistics**: 4 non-ASCII lines (L12, L29, L37, L40; census per §1), 0
  trailing-space lines, 3 truly-empty lines (L26, L35, L39); longest = L28 (282 c; next
  L30 204 c, L29 185 c, L23 117 c).
- **The L9 `missing` definition (quoted as-recorded)**: L9 computes `missing = actual - listed`
  where `listed` is the **full 6-file** set of *all* `tests/test_*.py` named in
  `PARITY.md` (not the 4-file `listed_parity` subset filtered to the parity glob). The
  PASS check on L16 uses this `missing`/`extra` pair. This is quoted as-recorded and is
  not re-litigated here (read-only); prior C15 covers document the same.
- **The two recorded outputs and both exit codes are quoted as-recorded and NOT
  re-executed** — this is a read-only quoting task (no re-run of the Python script,
  no re-run of `grep`).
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

## 5. Conclusion

`phase5-results/c15-parity-doc-set-equality.txt` is **41 logical lines / 2,342 B**,
SHA-256 **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`**, tracked,
clean, **NL-terminated**, plain-text two-command evidence record (0 trailing-space lines;
3 empty lines at L26/L35/L39; 4 non-ASCII chars — 2× `∩` U+2229 and 2× `—` U+2014 — on
L12/L29/L37/L40). All 41 lines are quoted byte-exact above (2,342 B whole file = 2,334
character tally + 8 bytes multi-byte). The file records: command 1 = the Python
set-equality check (outputs: 6 `listed`, 4 `listed ∩ parity-glob`, 4 `actual`,
`missing = []`, `extra = []`, `SET EQUALITY: PASS`, exit 0); command 2 = the
forbidden-wording grep (output: `(no output — empty match set)`, exit 1 — grep no-match,
expected); closing `Verdict: PASS`. The L9 `missing = actual - listed` scoping (against
the full 6-file `listed`) is quoted as-recorded, not re-litigated. **0 drift** vs the
live source and the twenty-one earlier s26 L1-L41 covers; no command was re-executed and
no PARITY.md / test file was re-read.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or recorded command re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python
byte-level rescan for non-ASCII / trailing-space / empty / length over the L1-L41
window) were used.*