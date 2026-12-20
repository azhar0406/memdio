# P5-C15-L25-41-BB-S26 — L25-41 of `c15-parity-doc-set-equality.txt`

**Task:** quote lines 25-41 verbatim of `phase5-results/c15-parity-doc-set-equality.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size / lines | 2,342 B / 41 lines |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |

## L25-41 (verbatim)

```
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

L26, L35, L39 are empty; output lines are indented 4 spaces. L29 contains `∩` (U+2229); L37 and L40 contain em dashes (`—`, U+2014). L40 is one wrapped verdict sentence. All lines end with a single LF.

## Result

L25-41 quoted above: the UTC timestamp, the set-equality output (6 listed, 4 parity-glob, 4 actual, no missing/extra, SET EQUALITY: PASS), exit codes 0 and 1 (grep no-match), and the final `Verdict: PASS` with its two-line explanation. Whole file: 2,342 B, 41 lines, SHA-256 `5d62a968…f3df`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-l25-41-bb-s26.md` | created (this report) |
