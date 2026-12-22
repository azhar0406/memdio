# WORK — L1–60 verbatim of c8-red-leg-scratch-venv.txt (s26-FU)

**Task:** quote lines 1–60 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the pytest/venv output quoted below is evidence text, not checks executed here).

**Capture:** 2026-12-17T22:13:00Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-db/-de/-dh/-dt/-ee/-ei/-et`; the live source file is unchanged. (The adjacent L61–120 slice was also
quoted earlier as task `-dt`.)

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **35,134 B** |
| Lines | **634 lines** (`wc -l` = 634 = `splitlines()`; newline-terminated) — L1–60 is the 60-line head slice |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git blob / commit / mtime / mode | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` / `dfdef82` / 2026-12-17T03:45:28Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 25 non-ASCII bytes across the whole file (7 em dashes U+2014 = 21 B, 2 middle dots U+00B7 = 4 B); in this slice 10 non-ASCII bytes (em dash L2 = 3 B, two middle dots L19 = 4 B, em dash L56 = 3 B) |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies |

## L1–60 — verbatim (line number + `|` prefix added only for display)

```
1|#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)
2|# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)
3|# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt
4|# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
5|# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
6|# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
7|# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
8|# --- scratch venv setup ---
9|scratch repo            : /tmp/opencode/p5-c8-rerun-repo
10|scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)
11|scratch venv            : /tmp/opencode/p5-c8-rerun-venv
12|scratch HOME            : /tmp/opencode/p5-c8-rerun-home
13|setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo
14|setup exit              : 0 (venv rc=0, pip rc=0)
15|isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)
16|working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)
17|# --- host / source / tool versions ---
18|Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64
19|Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
20|Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)
21|Source hashes (repo == scratch copy):
22|  tests/_parity_native.py                 sha256 01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa
23|  tests/test_native_python_byte_parity.py sha256 1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379
24|  memdio/core/ecc.py                      sha256 a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf
25|  pyproject.toml                          sha256 67d66590680aac0066e66882839460d1cb48f7de6976305a66ab6fac41887b4a
26|Python                  : 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]
27|Interpreter             : /tmp/opencode/p5-c8-rerun-venv/bin/python
28|pytest                  : 9.2.0
29|numpy                   : 2.4.6
30|reedsolo                : 1.7.0
31|
32|================================================================================
33|ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel present)
34|================================================================================
35|cwd: /tmp/opencode/p5-c8-rerun-repo
36|sys.executable: /tmp/opencode/p5-c8-rerun-venv/bin/python
37|sys.prefix: /tmp/opencode/p5-c8-rerun-venv
38|sys.path:
39|  [0] 
40|  [1] /usr/lib/python311.zip
41|  [2] /usr/lib/python3.11
42|  [3] /usr/lib/python3.11/lib-dynload
43|  [4] /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages
44|repo-.venv/target-wheels entries on sys.path: []
45|PYTHONPATH: None
46|VIRTUAL_ENV: None
47|HOME: /tmp/opencode/p5-c8-rerun-home
48|PYTHONNOUSERSITE: 1
49|importlib.util.find_spec('memdio_rs_native') -> None
50|tests._parity_native.find_extension() -> None
51|load_native() raised NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified
52|locator-probe assertions: PASS
53|# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path; importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)
54|
55|================================================================================
56|RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5
57|MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired
58|================================================================================
59|E                                                                        [100%]
60|==================================== ERRORS ====================================
```

L1–60 content bytes (UTF-8, excluding LF) sum to **4,705 B**. Empty lines: L31 and L54. Lines
with 2 leading spaces: L22–L25 (the `Source hashes` entries) and L39–L43 (the `sys.path` entries);
all other lines are at column 0. L32/L34/L55/L58 are 80-character `=` separators and L60 is an
80-character `ERRORS` banner. The `|` prefixes are display-only additions. The em dashes (L2/L56) and
the two middle dots (L19) are preserved byte-exact.

The slice is the header/setup/locator-probe portion and the opening of the first red-leg test run of
the C8 evidence: L1 the UTC capture comment; L2–L7 the criterion-8 red-leg header comment and the four
commands (red-leg identified test, red-leg whole file, negative control with the flag unset, and the
paired green control); L8–L16 the scratch-repo/venv setup block (`/tmp/opencode/p5-c8-rerun-*` paths,
setup command and exit 0, isolation environment, working directory); L17–L30 the host/source/tool
versions block (Debian 12 host, repository path/branch/HEAD `64fae9b`, the pre-existing working-tree
modification note, four 2-space-indented source sha256 hashes at L22–L25, Python 3.11.2, pytest 9.2.0,
numpy 2.4.6, reedsolo 1.7.0); L31 empty; L32–L53 the `ISOLATION / LOCATOR PROBE` section (80-char
banners at L32/L34, cwd/sys.executable/sys.prefix, the 2-space-indented `sys.path` entries at L39–L43,
env vars, `find_spec('memdio_rs_native') -> None`, `find_extension() -> None`, `load_native()` raising
`NativeExtensionRequired` at L51, `locator-probe assertions: PASS`, and the `locator_probe_rc=0`
comment); L54 empty; L55–L58 the `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5`
banner (em dash L56) with the `MEMDIO_PARITY_REQUIRE=1; native wheel absent` note; L59 the `E`
`[100%]` progress line; and L60 the 80-character `ERRORS` banner. L61–L634 are outside this slice and
are not quoted here. Paths under `/tmp/opencode/…` and host strings are quoted as recorded text only;
no venv, host or test operation was performed.

## Byte-exact verification

A programmatic diff of all 60 quoted lines against the source `splitlines()` confirms **L1–L60 are
byte-exact**, including the command lines (L4–L7), the scratch-venv setup (L8–L16), the source-hash
lines and their 2-space indentation (L22–L25), the 80-char banners (L32/L34/L55/L58/L60), the
2-space-indented `sys.path` entries (L39–L43), the `NativeExtensionRequired` message (L51), the
`locator_probe_rc=0` comment (L53), the `RED LEG A` header (L56), and the `E [100%]` line (L59).
Empty lines L31/L54 and all indentation are preserved. Line count confirmed two ways for the whole
file: `wc -l` = 634 and `splitlines()` = 634 (newline-terminated). Slice content = 4,705 B (10
non-ASCII bytes: em dash L2, two middle dots L19, em dash L56). All four copies are byte-identical
(whole file).

## Consistency with existing reports

- Identity (35,134 B / 634 lines / SHA `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` / MD5 `ad1792b568e52cf576ad74636e9439a5` / blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` / `dfdef82` /
  mtime 03:45:28Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-exist-s26.md:7`, `review-work-p5-c8-evidence-header-b-s26.md:8`,
  `review-work-p5-c8-evidence-header-s26.md:16`, `review-work-p5-c8-evidence-lines-f-s26.md:8`,
  `review-work-p5-c8-evidence-sha-s26.md:12`, and the earlier exact-range reports
  `work-p5-c8-red-l1-60-db/de/dh/dt/ee/ei/et-s26.md` (plus the `l61-120`, `l1-19` and `l200-250`
  companions).
- Quoted content matches prior line-level quotes of this head (commands, scratch-venv setup, locator
  probe with `NativeExtensionRequired`, RED LEG A banner) in those companions. No conflicting quote
  found.
- Context note: C8 red leg is the native-extension-absent (`NativeExtensionRequired`) evidence paired
  with a green control; the identified test's red leg ends in a pytest setup error, as expected. This
  report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–60 of `phase5-results/c8-red-leg-scratch-venv.txt` are quoted verbatim above and verified byte-exact
(60-line head slice, 4,705 B content; whole file 35,134 B / 634 lines). Source file: 634 lines /
35,134 B / SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` (MD5 `ad1792b568e52cf576ad74636e9439a5`) / blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`, tracked-clean at `dfdef82`, mtime
2026-12-17T03:45:28Z. This was a read-only quote and identity check — no test, build, benchmark,
network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l1-60-fu-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
