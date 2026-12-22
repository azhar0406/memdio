# P5-C15-L1-41-SC-S26 — all 41 lines (verbatim) of `c15-parity-doc-set-equality.txt`

**Task:** quote all 41 lines of `phase5-results/c15-parity-doc-set-equality.txt` verbatim.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded set-equality and grep commands were **not** re-executed; two
live read-only greps/lists are cited as checks and are marked as such.
**Capture:** 2026-12-18T04:57Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c15 :N` = `phase5-results/c15-parity-doc-set-equality.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c15-parity-doc-set-equality.txt` is **41 lines / 2,342 bytes** (every line
newline-terminated), tracked and clean (blob `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`), SHA-256
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`. **Lines 1–41 are the entire file.**

Window content: the two exact commands (an embedded `python -c` set-equality program and the
forbidden-wording `grep`), a tool/host/UTC header, the captured set-equality output (listed sets, the
parity-glob intersection, the on-disk glob, the two empty difference sets, `SET EQUALITY: PASS`), both
exit codes, the empty forbidden-wording grep result and a two-line verdict.

Because the window is the whole file the block **is** the file's content, but it omits the single final
newline (byte offset 2,341), so the block is **2,341 bytes** at offsets **0–2,340** and the file
is one byte larger.

Block arithmetic: **2,301 content bytes = 2,293 characters** plus **8** bytes of multi-byte excess from
**4 non-ASCII characters** — two U+2229 intersection signs (L12 and L29) and two U+2014 em dashes
(L37 and L40), 2 bytes each — plus **40** newlines = **2,341**.

Traps preserved: **three empty lines** (L26, L35, L39) whose end offsets sit one below their starts,
**no trailing whitespace**, **indent levels 0, 4 and 8 spaces only** (the embedded program is
indented 4, its two nested `if` lines 8, and L20 holds the closing `"` at 4), and **four long lines**
(L28 282 B, L30 204 B, L29 187 B, L23 117 B).

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size | 2,342 B |
| Lines | 41 (`wc -l` = 41; final newline present; no CR, no tabs) |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob at `HEAD` | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-16 18:45:20.384127561Z` |
| Own stamp | `UTC timestamp: 2026-12-16T18:45:12Z` (`c15 :25`), 8 s before the mtime |
| Snapshot | `manifest` entry: 2,342 B, same digest, origin `untracked` |
| Copies on disk | four, all byte-identical (`5d62a9689d47…`, 2,342 B): worktree, `source-snapshot-final-s24/tree/`, `source-snapshot-s24/tree/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L1–L41 (**whole file**) |
| Byte offsets in file | 0–2,340 inclusive |
| Block bytes | **2,341** |
| Content bytes | 2,301 |
| Characters | 2,333 (2,293 content + 40 newlines) |
| Multi-byte excess | +8 (two U+2229, two U+2014) |
| Newlines inside block | 40 (the file's 41st newline, at 2,341, is outside) |
| Check | 2,293 + 8 + 40 = 2,341 ✅ |
| File bytes | 2,342 = block 2,341 + 1 final newline |

## 4. Per-line account (41 rows)

| Line | Chars | Bytes | Byte offsets | Note |
|---:|---:|---:|---|---|
| L1 | 70 | 70 | 0–69 | — |
| L2 | 25 | 25 | 71–95 | embedded source |
| L3 | 33 | 33 | 97–129 | embedded source |
| L4 | 28 | 28 | 131–158 | embedded source |
| L5 | 38 | 38 | 160–197 | embedded source |
| L6 | 65 | 65 | 199–263 | embedded source |
| L7 | 53 | 53 | 265–317 | embedded source |
| L8 | 87 | 87 | 319–405 | embedded source |
| L9 | 29 | 29 | 407–435 | embedded source |
| L10 | 34 | 34 | 437–470 | embedded source |
| L11 | 71 | 71 | 472–542 | embedded source |
| L12 | 57 | 59 | 544–602 | non-ASCII, embedded source |
| L13 | 69 | 69 | 604–672 | embedded source |
| L14 | 56 | 56 | 674–729 | embedded source |
| L15 | 59 | 59 | 731–789 | embedded source |
| L16 | 24 | 24 | 791–814 | embedded source |
| L17 | 35 | 35 | 816–850 | embedded source |
| L18 | 19 | 19 | 852–870 | embedded source |
| L19 | 31 | 31 | 872–902 | embedded source |
| L20 | 5 | 5 | 904–908 | closing quote, embedded source |
| L21 | 42 | 42 | 910–951 | — |
| L22 | 55 | 55 | 953–1,007 | — |
| L23 | 117 | 117 | 1,009–1,125 | — |
| L24 | 70 | 70 | 1,127–1,196 | — |
| L25 | 35 | 35 | 1,198–1,232 | — |
| L26 | 0 | 0 | 1,234–1,233 | empty |
| L27 | 20 | 20 | 1,235–1,254 | — |
| L28 | 282 | 282 | 1,256–1,537 | long line |
| L29 | 185 | 187 | 1,539–1,725 | non-ASCII, long line |
| L30 | 204 | 204 | 1,727–1,930 | long line |
| L31 | 33 | 33 | 1,932–1,964 | — |
| L32 | 38 | 38 | 1,966–2,003 | — |
| L33 | 22 | 22 | 2,005–2,026 | — |
| L34 | 14 | 14 | 2,028–2,041 | — |
| L35 | 0 | 0 | 2,043–2,042 | empty |
| L36 | 30 | 30 | 2,044–2,073 | — |
| L37 | 33 | 35 | 2,075–2,109 | non-ASCII |
| L38 | 67 | 67 | 2,111–2,177 | — |
| L39 | 0 | 0 | 2,179–2,178 | empty |
| L40 | 87 | 89 | 2,180–2,268 | non-ASCII |
| L41 | 71 | 71 | 2,270–2,340 | — |

Offsets tile the block exactly; L26, L35 and L39 are empty, so their end offsets are one below their
starts.

## 5. Verbatim block (L1–L41, no prefixes)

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
- **L2–L20** — the embedded `.venv/bin/python -c "` program: imports (L3), `PARITY.md` read
  (L5), the `listed` regex over `tests/test_[A-Za-z0-9_]+.py` (L6), the on-disk `actual` glob
  `tests/test_*parity*.py` (L7), the parity-glob filter (L8), the two difference sets (L9–L10),
  five print statements (L11–L15), and the `if missing or extra:` branch that prints
  `SET EQUALITY: FAIL`, exits 1, otherwise prints `SET EQUALITY: PASS` (L16–L19); L20 closes the
  quoted program with `    "`.
- **L21–L22** — `Exact command 2 (forbidden wording check):` and
  `grep -niE 'approximate[[:space:]]+parity' PARITY.md`.
- **L23** — tool versions: Python 3.11.2 (`.venv/bin/python`), GNU grep 3.8, bash
  5.2.15(1)-release (117 B).
- **L24** — host OS `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.
- **L25** — `UTC timestamp: 2026-12-16T18:45:12Z`.
- **L26** — empty.
- **L27–L33** — the captured set-equality output: `listed` (L28, 282 B — the longest
  line, holding every `tests/test_*.py` path named by `PARITY.md`), `listed ∩ parity-glob`
  (L29, 187 B, carrying a U+2229), `actual` (L30, 204 B), `missing (actual - listed): []` (L31),
  `extra (listed_parity - actual): []` (L32) and `SET EQUALITY: PASS` (L33).
- **L34** — `Exit code 1: 0`.
- **L35** — empty.
- **L36–L38** — the forbidden-wording result: the header (L36), `(no output — empty
  match set)` (L37, em dash) and `Exit code 2: 1 (grep no-match, expected for forbidden-wording
  gate)` (L38).
- **L39** — empty.
- **L40–L41** — the verdict, split over two lines: `Verdict: PASS — filenames listed in
  PARITY.md equal the existing tests/test_*parity*.py` / `files in both directions; no "approximate
  parity" wording in PARITY.md.`

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :19` (criterion 15) | set-equality between filenames listed in `PARITY.md` and the existing `tests/test_*parity*.py`; no “approximate parity” wording; local-only | ✅ live, read-only: `ls tests/test_*parity*.py` returns exactly the four files the record lists as `actual` (codec_parity_matrix, loader_pipeline_parity, native_python_byte_parity, parity_native_locator), and `grep -niE 'approximate[[:space:]]+parity' PARITY.md` returns **no match** (`grep -c approximate PARITY.md` = 0), corroborating L37 and L41. The full set-equality program was not re-run |
| `INDEX :25` (row 15) | “**PRESENT, INCOMPLETE HEADER** — Untracked; verify it includes both-direction comm output and forbidden-wording grep. Missing tool version/host/UTC header per plan S3.” | ⚠️ **stale on three points**: the file is now **tracked** (blob `2adfcc8e`, clean), it **does** contain the tool version (L23), host OS (L24) and UTC (L25) header lines, and it records **both** difference directions (L31 `missing`, L32 `extra`) plus the forbidden-wording grep (L36–L38). It uses a Python set difference rather than `comm`. Reported, not corrected (read-only) |
| L7–L8 glob and L30 `actual` | the on-disk parity test set | ✅ live glob returns the same four files in the same order as L30 |
| `manifest` | snapshot membership | ✅ entry present: 2,342 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| `decisions.md` | any C15 ruling or “approximate parity” wording | ✅ zero hits for `criterion 15` and for the word `c15`; exactly **one** `approximate parity` phrase, at `decisions.md:150`, inside a vote-reason sentence about H7/H8 byte parity — a decisions entry, **not** `PARITY.md`, so the forbidden-wording gate quoted at L37/L41 is unaffected (bounded keyword claim) |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c15-l1-41-*.md` (162 files excluding this one) finds
**144 exact byte-identical reproductions** of the 2,341-byte block, **0 display-prefixed**
reproductions and **18** files with no whole-window fenced block.

The 18 files without a whole-window fenced block are `gt`, `ii`, `in`, `it`, `kn`, `ko`, `mi`, `ml`,
`mq`, `nb`, `nf`, `nm`, `nu`, `pb`, `pi`, `po`, `pu`, `py` (all
`work-p5-c15-l1-41-<suffix>-s26.md`). All 144 exact copies agree with the live bytes, and no prefixed
copy exists to reconcile.

## 9. Read-only statement

This report is `plans/work-p5-c15-l1-41-sc-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`); the two
additional verifications were read-only `grep`/`ls` calls on `PARITY.md` and `tests/`. No pytest, cargo,
maturin or benchmark command was executed; the recorded commands were quoted, not repeated. The only
side effect is a best-effort `memdio encode` attempt for session memory (reported in the task summary,
not treated as evidence).
