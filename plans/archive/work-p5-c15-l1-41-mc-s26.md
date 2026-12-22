# P5-C15-L1-41-MC-S26 — all 41 lines of `c15-parity-doc-set-equality.txt`, verbatim

**Task:** quote all 41 lines (the whole file) verbatim of `phase5-results/c15-parity-doc-set-equality.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point and byte-offset inspection). No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark or network
run (the recorded command outputs quoted below are evidence text, not checks executed here).

**Capture:** 2026-12-18T00:56:05Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same whole file was quoted earlier as tasks
`-ex/fl/fw/ga/gj/gn/gr/gt/gz/hg/hm/ho/hv/ia/id/if/ig/ii/ik/in/iq/it/iv/ja/je/jf/ji/jk/jo/jq/ju/kd/kg/kh/ki/kj/kl/kn/ko/kr/ks/kw/ld/lf/lg/lj/lk/ll/lo/lp/lr/ls/lt/lv/ly/ma`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c15-parity-doc-set-equality.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **2,342 B** (whole file) |
| Lines | **41 lines** (`wc -l` = 41 = `splitlines()`; newline-terminated) — the whole file is quoted |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** |
| MD5 | `62e03dbd7eb4a2488f489b300f186d7e` |
| Git blob / commit / mtime / mode | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 12 non-ASCII bytes in the whole file (4 code points: U+2229 ∩ on L12/L29, U+2014 em dash on L37/L40); no trailing whitespace |
| Copies / variants | 4 byte-identical copies (the live file plus nested copies under `phase5-results/source-snapshot-s24/` and `phase5-results/source-snapshot-final-s24/`); no divergent variant |

## All 41 lines — verbatim (the file's own bytes, no line-number prefixes added)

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

## Byte-exact verification

A programmatic comparison of the quoted block against the source `splitlines()` confirms **all 41 lines
are byte-exact**, including the two exact commands and their 4/8-space indentation, the tool-version
and host-OS lines, the UTC timestamp, the `∩` set-intersection symbol (L12/L29), the empty lines L26/L35/L39,
the set-equality output with its six listed filenames, `SET EQUALITY: PASS` and `Exit code 1: 0`, the
forbidden-wording grep block with the em dash in `(no output — empty match set)` (L37) and `Exit code 2: 1`,
and the two-line `Verdict: PASS` (L40–L41, em dash on L40). Line count confirmed two ways: `wc -l` = 41
and `splitlines()` = 41 (newline-terminated). Content = 2,301 B (UTF-8, excluding the 41 LFs),
file = 2,342 B. The block is quoted verbatim with no added prefixes, so the quote is the file's exact text.

## Consistency with existing reports

- Identity (2,342 B / 41 lines / SHA `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` / MD5 `62e03dbd7eb4a2488f489b300f186d7e` / blob `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` / `dfdef82` /
  mtime 2026-12-16T18:45:20Z) matches the earlier whole-file reports
  `work-p5-c15-l1-41-ex/fl/fw/ga/gj/gn/gr/gt/gz/hg/hm/ho/hv/ia/id/if/ig/ii/ik/in/iq/it/iv/ja/je/jf/ji/jk/jo/jq/ju/kd/kg/kh/ki/kj/kl/kn/ko/kr/ks/kw/ld/lf/lg/lj/lk/ll/lo/lp/lr/ls/lt/lv/ly/ma-s26.md`, and the quoted content matches their verbatim blocks
  (both exact commands, tool versions, host OS, UTC timestamp, the set-equality output with `SET EQUALITY: PASS`
  and exit 0, the forbidden-wording grep with empty match set and exit 1, and `Verdict: PASS`). No conflicting
  quote found. Reports in this family that showed a non-byte-exact or prefixed block were not used as a
  template; the byte-exact JI report was used instead.
- The four on-disk copies are byte-identical (same SHA-256), so there is no filename/copy ambiguity; this
  report quotes the named live file. The recorded verdict is evidence text only — no criterion-status
  claim is made here and no command was re-executed.

No discrepancy found in the quoted bytes.

## Verdict

All 41 lines of `phase5-results/c15-parity-doc-set-equality.txt` are quoted verbatim above and verified
byte-exact (whole file, 2,301 B content / 2,342 B file). Source file: 41 lines / 2,342 B / SHA-256
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` (MD5 `62e03dbd7eb4a2488f489b300f186d7e`) / blob `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z.
This was a read-only quote and identity check — no test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-l1-41-mc-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
