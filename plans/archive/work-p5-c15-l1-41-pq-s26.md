# P5-C15-L1-41-PQ-S26 — all 41 lines of `c15-parity-doc-set-equality.txt`, verbatim

**Task:** quote all 41 lines of `c15-parity-doc-set-equality.txt` verbatim.
**Answer:** the file is **exactly 41 newline-terminated lines**, so the whole file is quoted below: a
**2,341-byte** block at byte offsets **0–2,340**, made of **2,301 content bytes = 2,293 characters**
plus **40** newlines. The eight-byte gap comes from four non-ASCII characters (U+2229 `∩` on L12 and
L29, U+2014 `—` on L37 and L40), each 3 bytes instead of 1. The 41st newline sits at byte **2,341**,
making the file **2,342 B**. The content is the criterion-15 **PARITY.md / test-suite set-equality**
record: the two exact commands, the tool/host/UTC header, the full set-equality output (listed,
parity-glob, actual, missing, extra, `SET EQUALITY: PASS`, exit 0), the forbidden-wording grep
(empty, exit 1) and the PASS verdict.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded commands were **not** re-executed as commands; their values are quoted as a record and
recomputed read-only (the same regex/glob logic was replayed in-process over the live files).
**Capture:** **2026-12-18T02:34Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c15-parity-doc-set-equality.txt` (2,342 B /
41 lines). There is no `-s24`, `-final` or `-pre` variant of C15; the only neighbours are the prior
reports that reproduce it:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c15-parity-doc-set-equality.txt`** | **2,342 B / 41** | **the target**: the only C15 evidence file |
| `plans/work-p5-c15-l1-41-{ex,fl,fw,ga,gj,gn,gr,gz,hg,hm,ho,hv,ia,id,if,ig,ik,iq,iv,ja,je,jf,ji,jk,jo,jq,ju,ka,kd,kg,kh,ki,kj,kl,kr,ks,kw,ld,lf,lg,li,lj,lk,ll,lo,lp,lr,ls,lt,lv,ly,ma,mc,md,mg,mh,mm,ms,mt,mu,mv,mx,my,mz,nd,ng,nh,ni,nj,nn,no,nq,nr,ns,nt,nv,nw,ny,o,oq,os,ou,ow,oz,pa,pc,pd,pf,pg,ph,pj,pk,pl,pm}-s26.md` | 94 reports | earlier full-window reproductions, every fenced block **exact** at 2,341 B |

Both snapshot manifests list the path with the live size and digest (2,342 B, `5d62a968…`), labelled
`origin: untracked` because that field records capture-time tracking state, not Git truth; the file is
in fact **tracked and clean** at `dfdef82`. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size | **2,342 bytes** (`wc -c` = `stat` size) |
| Lines | **41** (`wc -l` = 41; 41 LF; L41 terminated; 0 CR) |
| SHA-256 | **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`** |
| MD5 | `62e03dbd7eb4a2488f489b300f186d7e` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-16 18:18:52.565051848Z` / `2026-12-16 18:45:20.384127561Z` / `644` |
| Charset | **four non-ASCII characters on four lines**: U+2229 `∩` at L12 char 18 and L29 char 11, U+2014 `—` at L37 char 15 and L40 char 14; everything else ASCII |
| Blanks | **three**: L26, L35, L39 (all zero-length) |
| Leading spaces | 14 lines at column 0; **25 lines with 4 spaces** (the command body and output rows); **2 lines with 8 spaces** (L17–L18, the `if` body) |
| Trailing spaces / tabs / CR | none / none / none |
| Longest line | **282 B (L28)**, the `listed (all tests/test_*.py in PARITY.md)` output; next L30 204 B, L29 187 B, L23 117 B |
| Layout | L1–L20 command 1 (label + 19-line Python script); L21–L22 command 2 (label + grep); L23–L25 tool/host/UTC header; L26 blank; L27–L34 set-equality output and exit; L35 blank; L36–L38 forbidden-wording output and exit; L39 blank; L40–L41 two-line verdict |

Arithmetic that closes: **2,301 content bytes = 2,293 characters + 8 non-ASCII bytes**, and
**2,301 + 40 = 2,341 B** for the block, plus the final LF at byte 2,341 = **2,342 B**.

## 2. All 41 lines, verbatim (byte-exact block)

Line numbers are 1 through 41; the block is the file's own bytes with no prefixes and no re-wrapping.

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

## 3. Line map

- **L1** the label `Exact command 1 (set-equality check, run from /home/node/work/memdio):` (70 B).
- **L2–L20** the verbatim Python script: `python -c "` opener, imports (`re, sys, glob, fnmatch`, `Path`), the `PARITY.md` read, the `tests/test_[A-Za-z0-9_]+\.py` regex over it, the `tests/test_*parity*.py` glob, the parity-glob filter, `missing = actual - listed` and `extra = listed_parity - actual`, five `print` lines (one containing `∩`), the `if missing or extra:` guard that prints `SET EQUALITY: FAIL` and exits 1, the `SET EQUALITY: PASS` print, and the closing `"` on L20.
- **L21–L22** command 2: the label and `grep -niE 'approximate[[:space:]]+parity' PARITY.md`.
- **L23** tool versions: `Python 3.11.2 (.venv/bin/python); grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` (117 B).
- **L24** host: `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (70 B).
- **L25** `UTC timestamp: 2026-12-16T18:45:12Z` (35 B); **L26** blank.
- **L27–L33** the set-equality transcript: `listed` (6 files, L28), `listed ∩ parity-glob` (4, L29), `actual` (4, L30), `missing` `[]` (L31), `extra` `[]` (L32), `SET EQUALITY: PASS` (L33).
- **L34** `Exit code 1: 0`; **L35** blank.
- **L36–L38** `Forbidden-wording grep output:`, the empty-match line `(no output — empty match set)` with an em dash, and `Exit code 2: 1 (grep no-match, expected for forbidden-wording gate)`.
- **L39** blank.
- **L40–L41** the two-line `Verdict: PASS — filenames listed in PARITY.md equal the existing tests/test_*parity*.py` / `files in both directions; no "approximate parity" wording in PARITY.md.`

## 4. Per-line measurements (L1–L41)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 70 | 70 | 0–69 | 0 | 0 |
| L2 | 25 | 25 | 71–95 | 4 | 0 |
| L3 | 33 | 33 | 97–129 | 4 | 0 |
| L4 | 28 | 28 | 131–158 | 4 | 0 |
| L5 | 38 | 38 | 160–197 | 4 | 0 |
| L6 | 65 | 65 | 199–263 | 4 | 0 |
| L7 | 53 | 53 | 265–317 | 4 | 0 |
| L8 | 87 | 87 | 319–405 | 4 | 0 |
| L9 | 29 | 29 | 407–435 | 4 | 0 |
| L10 | 34 | 34 | 437–470 | 4 | 0 |
| L11 | 71 | 71 | 472–542 | 4 | 0 |
| L12 | 57 | 59 | 544–602 | 4 | 0 |
| L13 | 69 | 69 | 604–672 | 4 | 0 |
| L14 | 56 | 56 | 674–729 | 4 | 0 |
| L15 | 59 | 59 | 731–789 | 4 | 0 |
| L16 | 24 | 24 | 791–814 | 4 | 0 |
| L17 | 35 | 35 | 816–850 | 8 | 0 |
| L18 | 19 | 19 | 852–870 | 8 | 0 |
| L19 | 31 | 31 | 872–902 | 4 | 0 |
| L20 | 5 | 5 | 904–908 | 4 | 0 |
| L21 | 42 | 42 | 910–951 | 0 | 0 |
| L22 | 55 | 55 | 953–1,007 | 4 | 0 |
| L23 | 117 | 117 | 1,009–1,125 | 0 | 0 |
| L24 | 70 | 70 | 1,127–1,196 | 0 | 0 |
| L25 | 35 | 35 | 1,198–1,232 | 0 | 0 |
| L26 | 0 | 0 | 1,234–1,234 | 0 | 0 |
| L27 | 20 | 20 | 1,235–1,254 | 0 | 0 |
| L28 | 282 | 282 | 1,256–1,537 | 4 | 0 |
| L29 | 185 | 187 | 1,539–1,725 | 4 | 0 |
| L30 | 204 | 204 | 1,727–1,930 | 4 | 0 |
| L31 | 33 | 33 | 1,932–1,964 | 4 | 0 |
| L32 | 38 | 38 | 1,966–2,003 | 4 | 0 |
| L33 | 22 | 22 | 2,005–2,026 | 4 | 0 |
| L34 | 14 | 14 | 2,028–2,041 | 0 | 0 |
| L35 | 0 | 0 | 2,043–2,043 | 0 | 0 |
| L36 | 30 | 30 | 2,044–2,073 | 0 | 0 |
| L37 | 33 | 35 | 2,075–2,109 | 4 | 0 |
| L38 | 67 | 67 | 2,111–2,177 | 0 | 0 |
| L39 | 0 | 0 | 2,179–2,179 | 0 | 0 |
| L40 | 87 | 89 | 2,180–2,268 | 0 | 0 |
| L41 | 71 | 71 | 2,270–2,340 | 0 | 0 |

Span **bytes 0–2,340 = 2,341 bytes**; the fenced block is the same **2,341 bytes**, made of
**2,301 content bytes = 2,293 characters** plus **40** newlines. L41 ends at byte 2,340; its LF sits
at **2,341**, the file's last byte (hence 2,342 B). Only L12, L29 (U+2229) and L37, L40 (U+2014) have
different char and byte counts (+2 bytes each); every other line is pure ASCII. No line has trailing
whitespace; exactly three lines (L26, L35, L39) are empty.

## 5. What the file records, and what reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L1/L21 labels and the two commands | ✅ `plans/phase5-exit-criteria.md:19` is criterion 15, whose proof is exactly a set-equality check plus a forbidden-“approximate parity” confirmation |
| L2–L20 script logic | ✅ replayed in-process over the live tree: `re.findall(r'tests/test_[A-Za-z0-9_]+\.py', PARITY.md)` → 6 unique paths (15 textual occurrences), `glob.glob('tests/test_*parity*.py')` → 4 files, parity-glob filter → the same 4, `missing`/`extra` both empty, so `SET EQUALITY: PASS` and exit 0 |
| L22 grep | ✅ live `grep -niE 'approximate[[:space:]]+parity' PARITY.md` prints nothing and exits **1**, exactly as L37–L38 state |
| L23 Python | ✅ live `.venv/bin/python -VV` is `Python 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` |
| L23 grep | ✅ live `grep --version` first line is `grep (GNU grep) 3.8` |
| L23 bash | ✅ live `bash --version` first line is `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| L24 OS | ✅ `/etc/os-release` `PRETTY_NAME` is `Debian GNU/Linux 12 (bookworm)`; `uname -srm` is `Linux 7.0.0-38-generic x86_64` |
| L25 UTC | ✅ the file was written `2026-12-16 18:45:20.384Z` and born `18:18:52Z`; the recorded `18:45:12Z` sits inside that window |
| L28 `listed` set | ✅ `PARITY.md` mentions `tests/test_codec_determinism.py`, `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_native_python_byte_parity.py`, `tests/test_parity_native_locator.py`, `tests/test_rust_dsp_cross_language.py`; the quoted sorted list matches live output character for character |
| L29 `listed ∩ parity-glob` | ✅ the four `*parity*` names among them, sorted exactly as quoted |
| L30 `actual` | ✅ `tests/test_*parity*.py` on disk expands to the same four files; sorted output matches |
| L31–L33 missing/extra/PASS | ✅ both sets are empty, so the check passes; the criterion compares the parity subset, which is why the 6-file `listed` set legitimately differs from the 4-file `actual` set |
| L34 / L38 exits | ✅ command-1 exits 0 (no mismatch) and command-2 exits 1 (GNU grep’s no-match status), which the labels explain correctly |
| L37 / L40–L41 em dashes | ✅ both are U+2014; the verdict sentence names `PARITY.md` and both directions |
| `PARITY.md` itself | ✅ 14,688 B / 204 lines, sha256 `bc324e92…`, tracked clean; lines 149–153 list the parity tests and lines 182–186 show the `MEMDIO_PARITY_REQUIRE=1` runs |
| Snapshot coverage | ✅ both manifests carry `phase5-results/c15-parity-doc-set-equality.txt` at 2,342 B with sha `5d62a968…`, identical to the live file |
| INDEX row 15 | ⚠️ `phase5-results/INDEX.md:25` still says **PRESENT, INCOMPLETE HEADER** and **Untracked**, and claims the tool-version/host/UTC header is missing; the file *has* that header on L23–L25 and is tracked clean at `dfdef82` (the INDEX mtime is `04:36:25Z`, before the commit, and the s26 review `review-work-p5-c15-approval-status-s26.md` flags the same staleness) |

## 6. Byte-exactness traps

- **The window is the whole file**, but the fenced block excludes the final LF: block **2,341 B**,
  file **2,342 B**. Dropping the last newline or adding it inside the fence breaks the totals.
- **Four non-ASCII characters, three bytes each.** The two `∩` on L12 and L29 and the two `—` on L37
  and L40 account for all eight extra bytes; replacing them with `&`/`-` changes both totals.
- **Three blank lines (L26, L35, L39)** are content separators; collapsing them merges the header,
  set-equality and grep sections and changes the line count.
- **Indentation is mixed**: L2–L16, L19–L20, L22, L28–L33 and L37 carry 4 spaces, L17–L18 carry
  8, and the remaining 14 lines start at column 0.
  Re-indenting the script body is byte-visible even though Python would still parse it.
- **The 282-B L28 and 204-B L30 are single lines**; re-wrapping the Python list literals would
  change the byte and line counts.
- **L20 is just four spaces and a double quote** (`    "`); it closes the shell-quoted script and is
  easy to trim by accident.
- **L37's em dash** sits inside `(no output — empty match set)`, not in markup.
- **L40–L41 is a wrapped sentence**: the em dash and the split after `tests/test_*parity*.py` are
  literal bytes, not formatting.
- **No trailing whitespace, no tabs, no CR** anywhere; `cat -A` shows only `$` markers.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c15*.md` against the 41 joined lines finds **94 block
reproductions**, all **exact** (2,341 B each). Sixteen further l1-41 reports
(`gt`, `ii`, `in`, `it`, `kn`, `ko`, `mi`, `ml`, `mq`, `nb`, `nf`, `nm`, `nu`, `pb`, `pi`, `po`) render the
window as `| **Lnn** |` tables plus prose with no fenced byte block and are not counted:

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c15-l1-41-ex-s26.md` | all 41 lines | ✅ 2,341 B, byte-identical |
| `work-p5-c15-l1-41-fl-s26.md` | all 41 lines | ✅ 2,341 B (same content, shorter prose) |
| `work-p5-c15-l1-41-fw-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ga-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-gj-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-gn-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-gr-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-gz-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-hg-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-hm-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ho-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-hv-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ia-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-id-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-if-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ig-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ik-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-iq-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-iv-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ja-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-je-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-jf-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ji-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-jk-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-jo-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-jq-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ju-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ka-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-kd-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-kg-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-kh-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ki-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-kj-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-kl-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-kr-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ks-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-kw-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ld-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lf-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lg-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-li-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lj-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lk-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ll-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lo-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lp-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lr-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ls-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lt-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-lv-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ly-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ma-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mc-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-md-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mg-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mh-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mm-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ms-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mt-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mu-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mv-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mx-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-my-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-mz-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nd-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ng-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nh-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ni-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nj-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nn-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-no-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nq-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nr-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ns-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nt-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nv-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-nw-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ny-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-o-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-oq-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-os-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ou-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ow-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-oz-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pa-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pc-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pd-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pf-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pg-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-ph-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pj-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pk-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pl-s26.md` | all 41 lines | ✅ 2,341 B |
| `work-p5-c15-l1-41-pm-s26.md` | all 41 lines | ✅ 2,341 B |
| `plans/phase5-exit-criteria.md:19` | criterion 15 | ✅ same set-equality + forbidden-wording proof, `Local-only` |
| `plans/phase5-ci-evidence-plan.md:38,68` | C15 row and file name | ✅ names this file as the C15 evidence |
| `plans/review-work-p5-c15-evidence-header-b-s26.md` | header complete, tracked-clean | ✅ corroborates L23–L25 and the Git state |
| `plans/review-work-p5-c15-approval-status-s26.md` | INDEX row stale | ✅ same finding as §5 |
| Snapshot manifests | path present, 2,342 B, `5d62a968…` | ✅ both match the live file |
| Sibling C15 evidence | none on disk | ✅ this is the only `phase5-results/c15*` file |

No checked record gives a different text, size or digest for the 41 lines. The only stale artifact is
the INDEX row described above.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `grep -n`, `grep -c`,
  `sed -n`, `cat -n`, `cat -A`, `.venv/bin/python -VV`, `grep --version`, `bash --version`,
  `uname -srm`, `/etc/os-release`, `git status --porcelain`, `git rev-parse`, `git log`, plus a
  `.venv/bin/python` pass that split the file on `\n` (42 pieces), computed per-line
  chars/bytes/offsets/leading/trailing spaces for all 41 lines, the blank/CR/tab/non-ASCII censuses,
  the sums (2,301 + 40 = 2,341; 2,293 + 8 = 2,301), and replayed the set-equality and
  forbidden-wording logic over the live `PARITY.md` and `tests/` tree.
- The quoted block was extracted from the file's own bytes and compared for exact equality with all
  41 lines (2,341 bytes); it was not retyped.
- No pytest run, build, benchmark or gate was executed; `grep`, `python`, `bash`, the manifest reads
  and the snapshot reads are non-mutating.

Only `plans/work-p5-c15-l1-41-pq-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-l1-41-pq-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-18T02:34Z; sizes, hashes, offsets and Git states are capture-time.*
