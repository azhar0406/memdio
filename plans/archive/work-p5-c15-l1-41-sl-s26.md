# P5-C15-L1-41-SL-S26 — All 41 lines (verbatim) of `c15-parity-doc-set-equality.txt`

**Task:** Quote all 41 lines of `phase5-results/c15-parity-doc-set-equality.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

**Capture time:** 2026-12-18T05:44:25Z UTC. At verify time the tracked changes were ` M memdio-issues.md`
and ` M status.md`, neither made by this task (concurrent agent / pre-existing; this read-only
task touched only the report file). The same whole file was quoted verbatim earlier as tasks
`-ex/fl/fw/ga/gj/gn/gr/gt/gz/hg/hm/ho/hv/ia/id/if/ig/ii/ik/in/iq/it/iv/ja/je/jf/ji/jk/jo/jq/ju/ka/kd/kg/kh/ki/kj/kl/kn/ko/kr/ks/kw/ld/lf/lg/li/lj/lk/ll/lo/lp/lr/ls/lt/lv/ly/ma/mc/md/mg/mh/mi/ml/mm/mq/ms/mt/mu/mv/mx/my/mz/nb/nd/nf/ng/nh/ni/nj/nm/nn/no/nq/nr/ns/nt/nu/nv/nw/ny/o/oq/os/ou/ow/oz/pa/pb/pc/pd/pf/pg/ph/pi/pj/pk/pl/pm/po/pq/pr/pt/pu/pv/px/py/pz/qc/qd/qf/qg/qh/qi/qj/qk/ql/qn/qo/qq/qr/qs/qt/qu/qv/qw/qy/rb/rc/rd/re/rf/rg/ri/rj/rk/rl/rm/rn/ro/rp/rq/rr/rs/rt/ru/rv/rx/ry/rz/sa/sb/sc/sd/se/sf/sg/sh/si/sj/sk/sm/sn`; the live source file is unchanged and the quoted bytes match theirs.

## Verdict

The file is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…0f3df`, tracked and clean (HEAD blob
`2adfcc8e…`). All 41 lines are quoted verbatim below. The record is the criterion-15 "document-set
equality" evidence: a Python one-liner that proves the set of `tests/test_*.py` filenames listed in
`PARITY.md` equals the set of `tests/test_*parity*.py` files actually on disk (both directions), plus a
grep proving the forbidden phrase `approximate parity` does not appear in `PARITY.md`. Every line
carries a 4-space indent (except the header lines, the blank lines, and the `Exit code`/`Verdict` lines).
The record covers: the header (line 1, `Exact command 1 (set-equality check, run from
/home/node/work/memdio)`); the set-equality Python command (lines 2–20, `import re, sys, glob, fnmatch`
through `Path('PARITY.md').read_text()`, the `listed`/`actual`/`listed_parity`/`missing`/`extra` set
computations, and the `if missing or extra:` guard that prints `SET EQUALITY: FAIL` + `sys.exit(1)` vs
`SET EQUALITY: PASS`); the second command header (line 21) and the forbidden-wording grep
(line 22, `grep -niE 'approximate[[:space:]]+parity' PARITY.md`); the tool-version line (line 23, Python
3.11.2, GNU grep 3.8, GNU bash 5.2.15); the host-OS line (line 24, Debian GNU/Linux 12 bookworm, Linux
7.0.0-38-generic); the UTC timestamp (line 25); a blank line (line 26); the `Set-equality output:` label
(line 27); the output block (lines 28–33, listing all six `tests/test_*.py` in PARITY.md, the
`∩`-separated parity-glob of four files, the four files on disk, empty `missing` and `extra`, and
`SET EQUALITY: PASS`); the exit-code line (line 34, `Exit code 1: 0`); a blank line (line 35); the
`Forbidden-wording grep output:` label (line 36); the empty-match line (line 37, carrying an em dash —
U+2014); the second exit-code line (line 38, `Exit code 2: 1 (grep no-match, expected for forbidden-wording
gate)`); a blank line (line 39); the closing verdict (line 40, carrying an em dash — U+2014, stating the
PARITY.md filenames equal the on-disk `tests/test_*parity*.py` in both directions); and its continuation
(line 41, noting no `approximate parity` wording). The window is **not pure ASCII**: it carries the set
intersection ∩ (U+2229, shown `M-bM-^HM-)` under `cat -A`) on lines 12 and 29 and em dashes (U+2014, shown
`M-bM-^@M-^T`) on lines 37 and 40. No line carries trailing whitespace.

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


## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-l1-41-sl-s26.md` | created (this report) |

No other workspace file was created or changed by this task.
