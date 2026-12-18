# P5-C15-L1-41-RJ-S26 — all 41 lines (verbatim) of `c15-parity-doc-set-equality.txt`

**Task:** quote all 41 lines of `phase5-results/c15-parity-doc-set-equality.txt` verbatim.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. Neither recorded command was re-executed.
**Capture:** 2026-12-18T04:02Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c15 :N` = `phase5-results/c15-parity-doc-set-equality.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c15-parity-doc-set-equality.txt` is **41 lines / 2,342 bytes**, tracked and clean
(blob `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`), SHA-256
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`. It records two criterion-15
checks: a `PARITY.md`-versus-disk set-equality script (command 1) and a forbidden-wording grep
(command 2), each with its captured output and exit code, closing with a two-line verdict.

As a block the 41 lines are **2,341 bytes** at offsets **0–2,340**: **2,301 content bytes =
2,293 characters** plus **8** bytes of multi-byte excess (`∩` twice on L12/L29 and `—` twice
on L37/L40) plus **40** newlines. The file's 41st newline terminates L40/L41 and brings the file to
2,342 B; it is outside the block.

Traps preserved: **three empty lines (L26, L35, L39)**, **4-space indents on 25 lines** (L2–L16,
L19–L20, L22, L28–L33, L37) and **8-space indents on L17–L18** (the two `print`/`sys.exit`
lines of the `if` body), **four non-ASCII characters**, and **three long lines** (L28 282 B, L30
204 B, L29 187 B). No line has trailing
whitespace; there are no tabs and no CR bytes.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size | 2,342 B |
| Lines | 41 (`wc -l` = 41; final newline present; no CR) |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob at `HEAD` | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-16 18:45:20.384127561Z` |
| Own timestamp | `2026-12-16T18:45:12Z` (`c15 :25`), 8 s before the mtime |
| Snapshot | `manifest` entry: 2,342 B, same digest, origin `untracked` |
| Copies on disk | four, all byte-identical (`5d62a9689d47…`, 2,342 B each): the worktree file, `source-snapshot-final-s24/tree/`, `source-snapshot-s24/tree/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | whole file, L1–L41 |
| Byte offsets in file | 0–2,340 inclusive |
| Block bytes | **2,341** |
| Content bytes | 2,301 |
| Characters | 2,293 |
| Multi-byte excess | +8 (`∩` ×2 = +4; `—` ×2 = +4) |
| Newlines inside block | 40 |
| Check | 2,293 + 8 + 40 = 2,341 ✅ |
| File bytes incl. final terminator | 2,342 |

## 4. Per-line account (41 rows)

| Line | Chars | Bytes | Byte offsets | Lead | Trail | Note |
|---:|---:|---:|---|---:|---:|---|
| L1 | 70 | 70 | 0–69 | 0 | 0 |  |
| L2 | 25 | 25 | 71–95 | 4 | 0 | 4-space indent |
| L3 | 33 | 33 | 97–129 | 4 | 0 | 4-space indent |
| L4 | 28 | 28 | 131–158 | 4 | 0 | 4-space indent |
| L5 | 38 | 38 | 160–197 | 4 | 0 | 4-space indent |
| L6 | 65 | 65 | 199–263 | 4 | 0 | 4-space indent |
| L7 | 53 | 53 | 265–317 | 4 | 0 | 4-space indent |
| L8 | 87 | 87 | 319–405 | 4 | 0 | 4-space indent |
| L9 | 29 | 29 | 407–435 | 4 | 0 | 4-space indent |
| L10 | 34 | 34 | 437–470 | 4 | 0 | 4-space indent |
| L11 | 71 | 71 | 472–542 | 4 | 0 | 4-space indent |
| L12 | 57 | 59 | 544–602 | 4 | 0 | non-ASCII, 4-space indent |
| L13 | 69 | 69 | 604–672 | 4 | 0 | 4-space indent |
| L14 | 56 | 56 | 674–729 | 4 | 0 | 4-space indent |
| L15 | 59 | 59 | 731–789 | 4 | 0 | 4-space indent |
| L16 | 24 | 24 | 791–814 | 4 | 0 | 4-space indent |
| L17 | 35 | 35 | 816–850 | 8 | 0 | 8-space indent |
| L18 | 19 | 19 | 852–870 | 8 | 0 | 8-space indent |
| L19 | 31 | 31 | 872–902 | 4 | 0 | 4-space indent |
| L20 | 5 | 5 | 904–908 | 4 | 0 | 4-space indent |
| L21 | 42 | 42 | 910–951 | 0 | 0 |  |
| L22 | 55 | 55 | 953–1,007 | 4 | 0 | 4-space indent |
| L23 | 117 | 117 | 1,009–1,125 | 0 | 0 |  |
| L24 | 70 | 70 | 1,127–1,196 | 0 | 0 |  |
| L25 | 35 | 35 | 1,198–1,232 | 0 | 0 |  |
| L26 | 0 | 0 | 1,234–1,233 | 0 | 0 | empty |
| L27 | 20 | 20 | 1,235–1,254 | 0 | 0 |  |
| L28 | 282 | 282 | 1,256–1,537 | 4 | 0 | 4-space indent, long line |
| L29 | 185 | 187 | 1,539–1,725 | 4 | 0 | non-ASCII, 4-space indent, long line |
| L30 | 204 | 204 | 1,727–1,930 | 4 | 0 | 4-space indent, long line |
| L31 | 33 | 33 | 1,932–1,964 | 4 | 0 | 4-space indent |
| L32 | 38 | 38 | 1,966–2,003 | 4 | 0 | 4-space indent |
| L33 | 22 | 22 | 2,005–2,026 | 4 | 0 | 4-space indent |
| L34 | 14 | 14 | 2,028–2,041 | 0 | 0 |  |
| L35 | 0 | 0 | 2,043–2,042 | 0 | 0 | empty |
| L36 | 30 | 30 | 2,044–2,073 | 0 | 0 |  |
| L37 | 33 | 35 | 2,075–2,109 | 4 | 0 | non-ASCII, 4-space indent |
| L38 | 67 | 67 | 2,111–2,177 | 0 | 0 |  |
| L39 | 0 | 0 | 2,179–2,178 | 0 | 0 | empty |
| L40 | 87 | 89 | 2,180–2,268 | 0 | 0 | non-ASCII |
| L41 | 71 | 71 | 2,270–2,340 | 0 | 0 |  |

Offsets tile the block exactly: each line starts one byte after the previous line's last byte, and each
of the three empty lines has an end offset one below its start (L26 1,234–1,233, L35
2,043–2,042, L39 2,179–2,178).

## 5. Verbatim block (L1–L41, no prefixes)

The block below is the file's own bytes; the newline that follows L41 in the file is outside it.

```text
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

## 6. Content walkthrough

- **L1** — `Exact command 1 (set-equality check, run from /home/node/work/memdio):`.
- **L2–L20** — command 1, a `python -c` one-liner whose source carries a **4-space indent on
  L2–L16 and L19–L20** and an **8-space indent on L17–L18** (the two `print`/`sys.exit`
  lines inside `if missing or extra:`). The script reads `PARITY.md`, extracts every
  `tests/test_*.py` name, filters to the `tests/test_*parity*.py` glob, globs the disk, and prints
  `listed`, `listed ∩ parity-glob`, `actual`, `missing` (actual minus listed) and `extra`
  (listed-parity minus actual), exiting 1 unless both are empty. L12 is the 4-space-indented
  `print('listed ∩ parity-glob: ...)` line containing the U+2229 intersection sign.
- **L21–L22** — command 2: `grep -niE 'approximate[[:space:]]+parity' PARITY.md`.
- **L23–L25** — provenance: Python 3.11.2 from `.venv`, `grep (GNU grep) 3.8`,
  `GNU bash 5.2.15(1)-release` on x86_64, Debian GNU/Linux 12 bookworm, kernel `7.0.0-38-generic`,
  and the stamp `2026-12-16T18:45:12Z`.
- **L26** — empty.
- **L27–L34** — the captured set-equality output: the six-name `listed` set (L28), the
  four-name parity-glob intersection (L29, also carrying U+2229), the four-name on-disk `actual` set
  (L30), `missing: []` (L31), `extra: []` (L32), `SET EQUALITY: PASS` (L33) and `Exit code 1: 0`
  (L34).
- **L35** — empty.
- **L36–L38** — the forbidden-wording output: `(no output — empty match set)` (L37, em
  dash) and `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)` (L38).
- **L39** — empty.
- **L40–L41** — the verdict, wrapped over two lines with an em dash on L40: filenames listed
  in `PARITY.md` equal the existing `tests/test_*parity*.py` files in both directions, and no
  `approximate parity` wording appears in `PARITY.md`.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :19` (criterion 15) | set-equality check that filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files, plus confirmation that no “approximate parity” wording appears; local-only | ✅ the two commands at L1–L22 implement exactly those two checks, and the recorded outputs and exit codes (L33–L34, L37–L38) report pass/no-match. Not re-executed |
| `PARITY.md` (14,688 B, sha `bc324e92e2c09970…`, tracked) | the four parity test names are listed | ✅ a plain read of `PARITY.md` finds `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` — the four names in L29/L30 — plus `test_codec_determinism.py` and `test_rust_dsp_cross_language.py`, which is consistent with L28's six-name `listed` set. This is an inspection of the current file, not a rerun of command 1, so it does not re-establish the recorded 2026-12-16 result |
| `INDEX :25` (row 15) | `c15-parity-doc-set-equality.txt`, **PRESENT, INCOMPLETE HEADER**; “Untracked; verify it includes both-direction comm output and forbidden-wording grep. Missing tool version/host/UTC header per plan S3.” | ⚠️ partly stale against the live bytes: the file **does** carry both-direction output (`missing` and `extra` lists at L31–L32), the forbidden-wording grep (L21–L22, L36–L38), and a tool/host/UTC header (L23–L25). The row was not re-scored here (read-only); reported as a register discrepancy, not corrected |
| `manifest` | snapshot membership | ✅ entry present: 2,342 B, same digest, origin `untracked` — i.e. untracked at the 2026-12-17T07:51:12Z capture and tracked now at `HEAD` (commit `e1b9066`, 2026-12-17T10:41:26Z) |
| `decisions.md` | any C15 ruling | ✅ a case-insensitive scan for `doc.set`, `docs set`, `set equality`, `doc set` returns no hit; no C15-specific user ruling is recorded there under those terms (bounded keyword claim, not a proof that no differently worded ruling exists) |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c15-l1-41-*.md` (148 files excluding this one) finds
**130 exact byte-identical reproductions** of the 2,341-byte block, **0** that need `N|` prefix
stripping, and **18** files that present the content without a single fenced block of the whole
window:

`gt`, `ii`, `in`, `it`, `kn`, `ko`, `mi`, `ml`, `mq`, `nb`, `nf`, `nm`, `nu`, `pb`, `pi`, `po`, `pu`,
`py` (all `work-p5-c15-l1-41-<suffix>-s26.md`).

All 130 fenced copies agree with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c15-l1-41-rj-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`). No cargo,
maturin, pytest or benchmark command was executed; neither recorded command was rerun, and the
`grep`/`python` text above is quoted, not executed. The only side effect is a best-effort
`memdio encode` attempt for session memory (reported in the task summary, not treated as evidence).
