# P5-C8-RED-L1-60-EI-S26 — L1–60 of `c8-red-leg-scratch-venv.txt`, verbatim

**Task:** quote lines 1–60 verbatim of `c8-red-leg-scratch-venv.txt`.
**Answer:** lines 1–60 are the header of the criterion-8 red-leg record: the run timestamps and title,
the four recorded commands, the scratch-venv setup block, host/source/version metadata, the
isolation/locator probe, and the opening of RED LEG A up to the `ERRORS` banner. The quote is a
**4,764-byte** block at byte offsets **0–4,763**, made of **4,705 content bytes = 4,699 characters**
plus **59** newlines; L60's LF sits at byte **4,764** and L61 begins at **4,765**. The 6-byte
bytes/chars gap comes from **three** non-ASCII spots: the U+2014 em dash on L2 (bytes 31–33), two
U+00B7 middle dots on L19 (bytes 49–50 and 73–74), and the U+2014 em dash on L56 (bytes 10–12).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The scratch venv and the recorded pytest runs were **not** re-created or re-executed.
**Capture:** **2026-12-17T21:44Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c8-red-leg-scratch-venv.txt`. The same 35,134
bytes exist in every snapshot tree, all verified identical by `sha256sum`:

| Path | Role |
|---|---|
| **`phase5-results/c8-red-leg-scratch-venv.txt`** | **the target**: 634 lines, 35,134 B |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | stable-s24 copy, same SHA-256 |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | final-s24 copy, same SHA-256 |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | nested stable tree, same SHA-256 |

Both manifests list the artifact (path + snapshot_path pairs; stable-s24 twice, final-s24 four times).
The scratch paths recorded inside the file (`/tmp/opencode/p5-c8-rerun-repo`, `…-venv`, `…-home`) are
**gone**: `/tmp/opencode` exists but no `p5-c8-rerun-*` directory does, so the quoted setup cannot be
replayed from this record alone. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | **35,134 bytes** (`wc -c` = `stat` size) |
| Lines | **634** (`wc -l` = 634; 634 LF; L634 terminated; 0 CR) |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-16 18:48:21.578136201Z` / `2026-12-17 03:45:28.117095023Z` / `644` |
| Charset | three non-ASCII spots in the window: L2 U+2014 (bytes 31–33), L19 two U+00B7 (bytes 49–50, 73–74), L56 U+2014 (bytes 10–12); the rest is ASCII |
| Blanks | **L31** and **L54** inside the window (both 0 B) |
| Leading spaces | **2** on nine lines (L22–L25 and L39–L43); every other window line starts at column 0 |
| Trailing whitespace | **L39 ends with one space** (`  [0] `); no other window line has trailing whitespace; no tabs, no CR |
| Longest window line | **247 B (L15)**, the isolation-environment command |
| Layout | L1 run UTC; L2–L3 title/file; L4–L7 the four commands; L8–L16 scratch setup; L17–L30 host/source/versions; L31 blank; L32–L53 isolation/locator probe; L54 blank; L55–L60 RED LEG A banner and the start of the error output |

Arithmetic that closes: **4,705 content bytes = 4,699 characters + 6** (em dash +2, two middle dots
+1 each, em dash +2) and **4,705 + 59 newlines = 4,764 B** for the block; the file's remaining 574
lines and the final LF make up the rest of 35,134 B.

## 2. L1–60, verbatim (byte-exact block)

Line numbers are 1 through 60; the block is the file's own bytes with no prefixes and no re-wrapping.
It starts at byte 0 and does **not** include L60's LF at byte 4,764.

```text
#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)
# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)
# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt
# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# --- scratch venv setup ---
scratch repo            : /tmp/opencode/p5-c8-rerun-repo
scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)
scratch venv            : /tmp/opencode/p5-c8-rerun-venv
scratch HOME            : /tmp/opencode/p5-c8-rerun-home
setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo
setup exit              : 0 (venv rc=0, pip rc=0)
isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)
working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)
# --- host / source / tool versions ---
Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64
Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)
Source hashes (repo == scratch copy):
  tests/_parity_native.py                 sha256 01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa
  tests/test_native_python_byte_parity.py sha256 1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379
  memdio/core/ecc.py                      sha256 a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf
  pyproject.toml                          sha256 67d66590680aac0066e66882839460d1cb48f7de6976305a66ab6fac41887b4a
Python                  : 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]
Interpreter             : /tmp/opencode/p5-c8-rerun-venv/bin/python
pytest                  : 9.2.0
numpy                   : 2.4.6
reedsolo                : 1.7.0

================================================================================
ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel present)
================================================================================
cwd: /tmp/opencode/p5-c8-rerun-repo
sys.executable: /tmp/opencode/p5-c8-rerun-venv/bin/python
sys.prefix: /tmp/opencode/p5-c8-rerun-venv
sys.path:
  [0] 
  [1] /usr/lib/python311.zip
  [2] /usr/lib/python3.11
  [3] /usr/lib/python3.11/lib-dynload
  [4] /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages
repo-.venv/target-wheels entries on sys.path: []
PYTHONPATH: None
VIRTUAL_ENV: None
HOME: /tmp/opencode/p5-c8-rerun-home
PYTHONNOUSERSITE: 1
importlib.util.find_spec('memdio_rs_native') -> None
tests._parity_native.find_extension() -> None
load_native() raised NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified
locator-probe assertions: PASS
# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path; importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)

================================================================================
RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5
MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired
================================================================================
E                                                                        [100%]
==================================== ERRORS ====================================
```

## 3. Line map

- **L1** `#UTC 2026-12-17T03:44:22Z` — controlled run start `03:39:13Z`, setup+execution finished `03:44:23Z`.
- **L2** title: criterion 8 red-leg evidence, `P5-C8-RERUN` (contains the em dash).
- **L3** evidence-file path.
- **L4** red-leg command for the identified native-dependent test (`test_zlib_stream_c0_c5`).
- **L5** red-leg command for the whole criterion-8 test file.
- **L6** negative control with `MEMDIO_PARITY_REQUIRE` unset.
- **L7** paired green control / c3, using the repository `.venv`.
- **L8** `# --- scratch venv setup ---`; **L9–L16** scratch repo, contents, venv, HOME, setup command and exit, isolation environment (247-B L15), working directory.
- **L17** `# --- host / source / tool versions ---`.
- **L18** host OS and kernel; **L19** repository, branch and HEAD `64fae9be…`; **L20** the three-path dirty-tree list at capture; **L21** the source-hash label.
- **L22–L25** four `sha256` source hashes (tests/_parity_native.py, tests/test_native_python_byte_parity.py, memdio/core/ecc.py, pyproject.toml), indented 2 spaces.
- **L26–L30** Python 3.11.2, interpreter path, pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0.
- **L31** blank.
- **L32–L34** the isolation/locator-probe banner; **L35–L38** cwd, executable, prefix and `sys.path:`.
- **L39–L43** the five `sys.path` entries `[0]`–`[4]`, indented 2 spaces; **L39 is the line with a trailing space**.
- **L44–L52** the assertions: no repo `.venv`/target-wheels entries, `PYTHONPATH` None, `VIRTUAL_ENV` None, scratch HOME, `PYTHONNOUSERSITE` 1, `find_spec` None, `find_extension()` None, `load_native()` raises `NativeExtensionRequired`, probe PASS.
- **L53** `# locator_probe_rc=0` with the assertion recap.
- **L54** blank.
- **L55–L58** the RED LEG A banner block (separator, title, environment/expectation, separator).
- **L59** `E … [100%]`; **L60** the `ERRORS` separator line; the window ends as the traceback begins.

## 4. Per-line measurements (L1–L60)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 105 | 105 | 0–104 | 0 | 0 |
| L2 | 69 | 71 | 106–176 | 0 | 0 |
| L3 | 59 | 59 | 178–236 | 0 | 0 |
| L4 | 193 | 193 | 238–430 | 0 | 0 |
| L5 | 179 | 179 | 432–610 | 0 | 0 |
| L6 | 156 | 156 | 612–767 | 0 | 0 |
| L7 | 151 | 151 | 769–919 | 0 | 0 |
| L8 | 28 | 28 | 921–948 | 0 | 0 |
| L9 | 56 | 56 | 950–1,005 | 0 | 0 |
| L10 | 133 | 133 | 1,007–1,139 | 0 | 0 |
| L11 | 56 | 56 | 1,141–1,196 | 0 | 0 |
| L12 | 56 | 56 | 1,198–1,253 | 0 | 0 |
| L13 | 155 | 155 | 1,255–1,409 | 0 | 0 |
| L14 | 49 | 49 | 1,411–1,459 | 0 | 0 |
| L15 | 247 | 247 | 1,461–1,707 | 0 | 0 |
| L16 | 154 | 154 | 1,709–1,862 | 0 | 0 |
| L17 | 39 | 39 | 1,864–1,902 | 0 | 0 |
| L18 | 118 | 118 | 1,904–2,021 | 0 | 0 |
| L19 | 119 | 121 | 2,023–2,143 | 0 | 0 |
| L20 | 206 | 206 | 2,145–2,350 | 0 | 0 |
| L21 | 37 | 37 | 2,352–2,388 | 0 | 0 |
| L22 | 113 | 113 | 2,390–2,502 | 2 | 0 |
| L23 | 113 | 113 | 2,504–2,616 | 2 | 0 |
| L24 | 113 | 113 | 2,618–2,730 | 2 | 0 |
| L25 | 113 | 113 | 2,732–2,844 | 2 | 0 |
| L26 | 75 | 75 | 2,846–2,920 | 0 | 0 |
| L27 | 67 | 67 | 2,922–2,988 | 0 | 0 |
| L28 | 31 | 31 | 2,990–3,020 | 0 | 0 |
| L29 | 31 | 31 | 3,022–3,052 | 0 | 0 |
| L30 | 31 | 31 | 3,054–3,084 | 0 | 0 |
| L31 | 0 | 0 | 3,086–3,086 | 0 | 0 |
| L32 | 80 | 80 | 3,087–3,166 | 0 | 0 |
| L33 | 87 | 87 | 3,168–3,254 | 0 | 0 |
| L34 | 80 | 80 | 3,256–3,335 | 0 | 0 |
| L35 | 35 | 35 | 3,337–3,371 | 0 | 0 |
| L36 | 57 | 57 | 3,373–3,429 | 0 | 0 |
| L37 | 42 | 42 | 3,431–3,472 | 0 | 0 |
| L38 | 9 | 9 | 3,474–3,482 | 0 | 0 |
| L39 | 6 | 6 | 3,484–3,489 | 2 | 1 |
| L40 | 28 | 28 | 3,491–3,518 | 2 | 0 |
| L41 | 25 | 25 | 3,520–3,544 | 2 | 0 |
| L42 | 37 | 37 | 3,546–3,582 | 2 | 0 |
| L43 | 65 | 65 | 3,584–3,648 | 2 | 0 |
| L44 | 48 | 48 | 3,650–3,697 | 0 | 0 |
| L45 | 16 | 16 | 3,699–3,714 | 0 | 0 |
| L46 | 17 | 17 | 3,716–3,732 | 0 | 0 |
| L47 | 36 | 36 | 3,734–3,769 | 0 | 0 |
| L48 | 19 | 19 | 3,771–3,789 | 0 | 0 |
| L49 | 52 | 52 | 3,791–3,842 | 0 | 0 |
| L50 | 45 | 45 | 3,844–3,888 | 0 | 0 |
| L51 | 178 | 178 | 3,890–4,067 | 0 | 0 |
| L52 | 30 | 30 | 4,069–4,098 | 0 | 0 |
| L53 | 169 | 169 | 4,100–4,268 | 0 | 0 |
| L54 | 0 | 0 | 4,270–4,270 | 0 | 0 |
| L55 | 80 | 80 | 4,271–4,350 | 0 | 0 |
| L56 | 68 | 70 | 4,352–4,421 | 0 | 0 |
| L57 | 99 | 99 | 4,423–4,521 | 0 | 0 |
| L58 | 80 | 80 | 4,523–4,602 | 0 | 0 |
| L59 | 79 | 79 | 4,604–4,682 | 0 | 0 |
| L60 | 80 | 80 | 4,684–4,763 | 0 | 0 |

Span **bytes 0–4,763 = 4,764 bytes**; the fenced block is the same **4,764 bytes**, made of
**4,705 content bytes = 4,699 characters** plus **59** newlines. L60 ends at byte 4,763; its LF sits
at **4,764**, and L61 begins at **4,765**. Three lines carry the byte/char gap: L2 (+2), L19 (+2) and
L56 (+2); every other line has equal counts. L39 alone has a trailing space.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L1 timestamps | ✅ record-level: run start `03:39:13Z`, header written `03:44:22Z`, finish `03:44:23Z`; the file's mtime is `03:45:28Z`, 65 s after the finish |
| L2–L3 criterion/file | ✅ criterion 8 is `plans/phase5-exit-criteria.md:12`; the path resolves to this file |
| L4–L7 commands | ✅ they use the scratch venv `/tmp/opencode/p5-c8-rerun-venv/bin/python` and the repository `.venv` for the green control; the scratch paths no longer exist, so they are quoted as recorded |
| L8–L16 setup | ✅ record-level: venv cleared, pytest/numpy/reedsolo installed, exit 0; `env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE` with scratch HOME; scratch tree absent now |
| L18–L19 host/repo | ✅ `uname -a` shows `Linux a7yr9xquq7 7.0.0-38-generic`; Debian 12; branch `phase5-parity`; `git merge-base --is-ancestor 64fae9be HEAD` exits 0 |
| L20 dirty tree | ⚠️ at capture three files were modified (`scripts/phase5_verify.sh`, `tests/_parity_native.py`, `tests/test_native_python_byte_parity.py`); they are clean now, so this is a capture-time state |
| L22–L25 source hashes | ✅ all four live files hash exactly as recorded (`01aacb2c…`, `1b7c3a75…`, `a13ee10e…`, `67d66590…`) |
| L26–L30 versions | ✅ live `.venv` reports Python **3.11.2**, pytest **9.2.0**, numpy **2.4.6**, reedsolo **1.7.0** |
| L32–L53 isolation probe | 🔒 record-level output of the scratch interpreter: empty repo-path entries, `PYTHONPATH: None`, `find_spec -> None`, `load_native()` raising `NativeExtensionRequired`, assertions PASS, rc 0 |
| L55–L60 RED LEG A | 🔒 the identified test is `test_zlib_stream_c0_c5`; the `E` line and the `ERRORS` banner open the traceback that continues below the window |
| Whole-file context | ✅ the file has 634 lines; later it records RED LEG B at L111 and the paired summaries at L515/L547, and `INDEX.md:18` (row 8) marks it PRESENT with native-import failure and non-zero exit |

## 6. Byte-exactness traps

- **Three non-ASCII spots add 6 bytes.** L2 em dash (3 B), L19 two middle dots (2 B each) and L56 em
  dash (3 B); normalising any of them changes both the byte total and the 4,699-character count.
- **L39 ends with a space.** `  [0] ` is 6 bytes: two leading spaces, `[0]`, one trailing space; `cat -A`
  shows it as `  [0] $`.
- **Two blank lines (L31, L54)** separate the metadata blocks; they are part of the 4,705 content bytes.
- **Nine lines are indented 2 spaces** (L22–L25 source hashes, L39–L43 `sys.path` entries); the other
  window lines start at column 0.
- **L15 is a 247-B single line**; re-wrapping the isolation environment breaks the line count.
- **The window starts at byte 0 and ends mid-traceback** at L60; the `ERRORS` banner is not the end of
  the evidence, and the next section (RED LEG B) starts at L111.
- **The commands embed absolute `/tmp/opencode/...` paths** that no longer exist; the text must stay
  exactly as recorded rather than be rewritten to current paths.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c8*.md` against joined L1–L60 finds **4 block reproductions**
— **3 exact** and **1 display-prefixed** (`N|` labels that strip back to the same 4,764 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c8-red-l1-60-de-s26.md` | L1–60 block | ✅ 4,764 B, byte-identical |
| `work-p5-c8-red-l1-60-dt-s26.md` | L1–60 block | ✅ 4,764 B |
| `work-p5-c8-red-l1-60-ee-s26.md` | L1–60 block | ✅ 4,764 B |
| `work-p5-c8-red-l1-60-dh-s26.md` | L1–60 block | ⚠️ display-prefixed `N|`: 4,935 B = 4,764 + 171 label overhead; strips to 4,764 B |
| `plans/phase5-exit-criteria.md:12` | criterion 8 | ✅ requires the scratch-venv run with `MEMDIO_PARITY_REQUIRE=1` and a nonzero exit |
| `phase5-results/INDEX.md:18` (row 8) | `c8-red-leg-scratch-venv.txt` **PRESENT**; native-import failure and exit ≠ 0; proper header | ✅ row names this file; the recorded header and later summaries satisfy it |
| Snapshot manifests and tree copies | all copies byte-identical | ✅ reproduced |

No checked record gives a different text, size or digest for L1–L60. The only deltas are the
presentation prefix in one report and the transient capture-time dirty-tree list.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `nl`, `sed -n`, `grep -n`,
  `cat -A`, `uname -a`, `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`,
  `.venv/bin/python -m pip show numpy reedsolo`, `git status --porcelain`, `git rev-parse`, `git log`,
  `git merge-base --is-ancestor`, plus a `.venv/bin/python` pass that split the file on `\n` (634
  parts), computed per-line chars/bytes/offsets/leading/trailing spaces for L1–L60, the blank/CR/tab/
  non-ASCII censuses, the three code-point locations, the source-hash comparisons, and extraction/
  re-comparison of every fenced block in `plans/*c8*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  60 lines (4,764 bytes); it was not retyped.
- No scratch venv, pytest run, build, benchmark or gate was executed.

Only `plans/work-p5-c8-red-l1-60-ei-s26.md` was written. No source, plan, decision, evidence, index
or fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l1-60-ei-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:40Z; sizes, hashes, offsets and Git states are capture-time.*
