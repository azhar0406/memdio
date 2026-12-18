# P5-C15-L1-41-SP-S26 Verification Report

**Task:** Quote all 41 lines of `c15-parity-doc-set-equality.txt` verbatim.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Evidence Content
The entire content (41 lines) of `phase5-results/c15-parity-doc-set-equality.txt` is as follows:

```text
Exact command 1 (set-equality check, run from /home/node/work/memdio):
    .venv/bin/python -c "
    import re, sys, glob, fnmatch
    from pathlib import Path
    md = Path('PARITY.md').read_text()
    listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\\.py', md))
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

## Conclusion
All 41 lines of the C15 evidence file have been recorded verbatim.
