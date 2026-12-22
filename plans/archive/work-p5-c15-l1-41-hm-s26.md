# P5-C15-L1-41-HM-S26 — All 41 lines (verbatim) of `c15-parity-doc-set-equality.txt`

**Task:** Quote all 41 lines of `phase5-results/c15-parity-doc-set-equality.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…0f3df`, tracked and clean (HEAD blob
`2adfcc8e…`). All 41 lines are quoted verbatim below. The file is the criterion-15 "doc-set equality"
evidence record: it proves that the `tests/test_*parity*.py` files referenced in `PARITY.md` exactly equal
the `tests/test_*parity*.py` files present on disk (a set-equality assertion, both directions empty), and
that no forbidden "approximate parity" wording appears in `PARITY.md`. The structure is: an **Exact command
1** block (lines 1–20) — a `.venv/bin/python -c "…"` one-liner that computes `listed ∩ parity-glob` and
`actual` and asserts `missing`/`extra` are both empty, ending in `SET EQUALITY: PASS` (lines 16–19); the
**Exact command 2** block (lines 21–22) — the `grep -niE 'approximate[[:space:]]+parity' PARITY.md`
forbidden-wording check; a tool-version/host/timestamp block (lines 23–25); a blank line (line 26); the
**Set-equality output** block (lines 27–34) showing `listed`, `listed ∩ parity-glob`, `actual`, empty
`missing`/`extra`, the `SET EQUALITY: PASS` result, and `Exit code 1: 0`; a blank line (line 35); the
**Forbidden-wording grep output** block (lines 36–38) — `(no output — empty match set)` and
`Exit code 2: 1`; a blank line (line 39); and the closing `Verdict: PASS` (lines 40–41). The window is
**not pure ASCII**: it carries the set-intersection sign ∩ (U+2229, shown `M-bM-`KM-^I` under `cat -A`) on
lines 12 and 29, and em dashes — (U+2014, shown `M-bM-^@M-^T`) on lines 37 and 40. No line carries trailing
whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size (bytes) | 2,342 |
| Lines (`wc -l`) | 41 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c15-parity-doc-set-equality.txt` | 41 |
| Bytes | `wc -c c15-parity-doc-set-equality.txt` | 2,342 |
| SHA-256 | `sha256sum c15-parity-doc-set-equality.txt` | `5d62a968…0f3df` |

## All 41 lines (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `Exact command 1 (set-equality check, run from /home/node/work/memdio):` |
| 2 | `    .venv/bin/python -c "` |
| 3 | `    import re, sys, glob, fnmatch` |
| 4 | `    from pathlib import Path` |
| 5 | `    md = Path('PARITY.md').read_text()` |
| 6 | `    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\\.py', md))` |
| 7 | `    actual = set(glob.glob('tests/test_*parity*.py'))` |
| 8 | `    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}` |
| 9 | `    missing = actual - listed` |
| 10 | `    extra = listed_parity - actual` |
| 11 | `    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))` |
| 12 | `    print('listed ∩ parity-glob:', sorted(listed_parity))` |
| 13 | `    print('actual (tests/test_*parity*.py on disk):', sorted(actual))` |
| 14 | `    print('missing (actual - listed):', sorted(missing))` |
| 15 | `    print('extra (listed_parity - actual):', sorted(extra))` |
| 16 | `    if missing or extra:` |
| 17 | `        print('SET EQUALITY: FAIL')` |
| 18 | `        sys.exit(1)` |
| 19 | `    print('SET EQUALITY: PASS')` |
| 20 | `    "` |
| 21 | `Exact command 2 (forbidden wording check):` |
| 22 | `    grep -niE 'approximate[[:space:]]+parity' PARITY.md` |
| 23 | `Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 24 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 25 | `UTC timestamp: 2026-12-16T18:45:12Z` |
| 26 | `` |
| 27 | `Set-equality output:` |
| 28 | `    listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']` |
| 29 | `    listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']` |
| 30 | `    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']` |
| 31 | `    missing (actual - listed): []` |
| 32 | `    extra (listed_parity - actual): []` |
| 33 | `    SET EQUALITY: PASS` |
| 34 | `Exit code 1: 0` |
| 35 | `` |
| 36 | `Forbidden-wording grep output:` |
| 37 | `    (no output — empty match set)` |
| 38 | `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` |
| 39 | `` |
| 40 | `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` |
| 41 | `files in both directions; no "approximate parity" wording in PARITY.md.` |

Raw verbatim (no prefix):

```
Exact command 1 (set-equality check, run from /home/node/work/memdio):
    .venv/bin/python -c "
    import re, sys, glob, fnmatch
    from pathlib import Path
    md = Path('PARITY.md').read_text()
    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))
    actual = set(glob.glob('tests/test_*parity*.py'))
    listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}
    missing = actual - listed
    extra = listed_parity - actual
    print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))
    print('listed ∩ parity-glob:', sorted(listed_parity))
    print('actual (tests/test_*parity*.py on disk):', sorted(actual))
    print('missing (actual - listed):', sorted(missing))
    print('extra (listed_parity - actual):', sorted(extra))
    if missing or extra:
        print('SET EQUALITY: FAIL')
        sys.exit(1)
    print('SET EQUALITY: PASS')
    "
Exact command 2 (forbidden wording check):
    grep -niE 'approximate[[:space:]]+parity' PARITY.md
Tool version: Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:12Z

Set-equality output:
    listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']
    listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
    actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
    missing (actual - listed): []
    extra (listed_parity - actual): []
    SET EQUALITY: PASS
Exit code 1: 0

Forbidden-wording grep output:
    (no output — empty match set)
Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)

Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py
files in both directions; no "approximate parity" wording in PARITY.md.
```
