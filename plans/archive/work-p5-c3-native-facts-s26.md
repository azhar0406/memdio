# P5 C3 — live check of the native-parity claims in `work-p5-c3-native-parity-s25.md`

**Task:** verify the C3 native-python byte-parity claims in
`plans/work-p5-c3-native-parity-s25.md` against live files, read-only.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark. `pytest` was **not** invoked — the run claims are checked
against the test source, the gate source, the s24 frozen evidence and the live artifact.
**Capture:** 2026-12-17T14:33–14:34Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`.

**Citations.** `tgt :N` = `plans/work-p5-c3-native-parity-s25.md`; `exit :N` =
`plans/phase5-exit-criteria.md`; `fin` = `phase5-results/c3-native-python-byte-parity-final-s24.txt`;
`tnp` = `tests/test_native_python_byte_parity.py`; `gate` = `tests/_parity_native.py`.

---

## 0. Bottom line

**The run claims are sound and the test inventory is exact: 11 test functions with the reported
names, the gate raises instead of skipping under `MEMDIO_PARITY_REQUIRE=1`, the native artifact is
present, and the "11 passed in 1.68s / exit 0" outcome agrees with the frozen s24 C3 evidence
("11 passed in 1.29s", `C3-VERDICT=PASS`).** Two defects were found, both in the report's context
and method sections: §4 points at the wrong s24 record (the file it cites does not mention native
parity at all), and §5 places `.pytest_cache` "inside `.venv`-related paths" when pytest's cachedir
is the repo root. The report also has no independent review and no timestamped capture of its own.

| Claim (`tgt`) | Live check | Result |
|---|---|---|
| Date 2026-12-17, branch `phase5-parity`, HEAD `e1b9066` | `git rev-parse` | **VERIFIED** (HEAD and branch exact; run-time identity is the report's statement) |
| Command `.venv/bin/pytest tests/test_native_python_byte_parity.py -v` with `MEMDIO_PARITY_REQUIRE=1` | `exit :7` = `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` | **VERIFIED** — same test file and flag as criterion 3; `-v` vs `-q` is a verbosity difference, not a semantic one |
| Exit code 0, wall time 1.68s | `tgt :14,:24–59`; `fin :68` ("11 passed in 1.29s"), `fin :73` (`C3-VERDICT=PASS`) | **VERIFIED** as reported; the s24 run is a different run (1.29s), same 11/11 result |
| 11 items collected, 11 passed | `tnp` contains exactly 11 `def test_…` functions | **VERIFIED** (11 defs at `:247–420`; file 17,529 B, sha `1b7c3a75…`) |
| Test names listed at `:27–40` and `:98–122` | `tnp :247,257,271,284,300,322,344,364,379,405,420` | **VERIFIED** — all 11 names match exactly (`test_zlib_stream_c0_c5`, `test_zlib_stream_c6_1mib`, `test_crc32_c0_c6`, `test_rs_blocks_three_way`, `test_ecc_reedsolo_equals_handrolled`, `test_header_surface_c0_c6`, `test_mem3_frame_three_way_text`, `test_mc3m_framing_and_slots`, `test_normalized_signal_three_way`, `test_r1_authority_register_rows_are_live`, `test_r1_pymc_is_never_a_format_authority`) |
| "`MEMDIO_PARITY_REQUIRE=1` does not skip on absence"; gate raises | `gate :15–19,66–81` | **VERIFIED** — `require_native()` raises `NativeExtensionRequired` and "never skips" when the flag is truthy; without the flag it skips via `pytest.skip` |
| Native artifact found at `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` | `ls -l` | **VERIFIED** (147 B, mtime 2026-12-17 07:47Z; hardlinked extension shim) |
| Environment: Python 3.11.2, pytest 9.2.0, pluggy 1.7.0, plugins anyio/asyncio | raw block `:88–95`; `.venv/bin/python --version` → 3.11.2 | **VERIFIED** (header values are internally consistent; the raw block is the only record of the exact run) |
| pytest-asyncio deprecation is informational, exit unaffected | raw block `:84–88`; C5 review records the same warning as non-fatal | **VERIFIED** (warning raised at `pytest_asyncio/plugin.py:306`, tests still pass) |
| §4 "s24 native parity evidence at `plans/work-p5-c1-snapshot-evidence-s24.md` records a green native-python run" | `grep -i native plans/work-p5-c1-snapshot-evidence-s24.md` → no match | **FALSE CITATION** — that file never mentions native parity; the real s24 record is `fin` (5,516 B, 11 passed 1.29s, C3-VERDICT=PASS) |
| §5 "pytest does not write to the source tree in `-v` mode (only `.pytest_cache` inside `.venv`-related paths)" | raw block `:93–94` (`cachedir: .pytest_cache`, `rootdir: /home/node/work/memdio`); `ls -d .pytest_cache` | **INACCURATE** — the cache is the repo-root `.pytest_cache`, not under `.venv`; it is git-ignored (`.gitignore:59`) so the no-write conclusion still holds |
| Report has a review | `ls plans/review*…c3-native*`; grep review bodies for the filename | **NONE** — this s25 report is unreviewed |
| Report has a timestamped capture | `phase5-results/c3-*` contains only the s24 files (5,516 / 2,919 / 4,562 B); no s25 capture | **GAP** — no UTC window, host header or saved stdout beyond the report's own verbatim block |

---

## 1. Test inventory (static)

`tests/test_native_python_byte_parity.py` defines exactly 11 tests, all top-level functions, in the
order the report lists them. There is nothing else in the file that pytest would collect (no
classes, no parametrisation), so "collected 11 items" is exactly the module's content and
"11/11 PASSED" is a complete, not partial, result. The two authority-register tests
(`test_r1_authority_register_rows_are_live`, `test_r1_pymc_is_never_a_format_authority`) and the
three cross-language equality tests the report highlights are present under those names.

The gate source confirms the report's strongest claim: `MEMDIO_PARITY_REQUIRE` is read by
`require_native()` (`gate :66–81`), and the module docstring states that when set, "`require_native()`
raises `NativeExtensionRequired` and never skips" (`gate :15–19`). The live artifact the gate looks
for exists, so the run could not have skipped on absence.

## 2. Agreement with the frozen s24 C3 evidence

`phase5-results/c3-native-python-byte-parity-final-s24.txt` (5,516 B, `C3-VERDICT=PASS` at `:73`)
records `11 passed in 1.29s` at frozen HEAD `64fae9b`. The s25 report records the same 11 tests
passing at `e1b9066` in 1.68s. The suite identity and the pass count are identical; only the
timing and HEAD differ, exactly as "this s25 run is a re-verification at the current HEAD" says.
This is the corroboration §4 was looking for, and it lives in `phase5-results/`, not in the C1
snapshot-evidence document the report cites.

## 3. Defects and gaps

1. **§4 mis-cites the s24 record.** `plans/work-p5-c1-snapshot-evidence-s24.md` contains no
   reference to native parity (case-insensitive grep: zero matches). The correct record is
   `phase5-results/c3-native-python-byte-parity-final-s24.txt`. The substance ("a green
   native-python run exists in s24") is true; the pointer is wrong.
2. **§5 cache-path slip.** "only `.pytest_cache` inside `.venv`-related paths" — the raw header two
   lines above it shows `rootdir: /home/node/work/memdio` and `cachedir: .pytest_cache`, and the
   directory exists at the repo root. It is ignored by `.gitignore:59` (`.pytest_cache/`), so the
   read-only conclusion survives.
3. **No independent review** of `work-p5-c3-native-parity-s25.md` exists (no `review-*c3-native*`
   file; no review body names it). The nearest C3 approvals (`review-p5-c3-final-evidence-s24.md`
   APPROVED 08:06:01, `review-p5-c3-rerun-s23.md` APPROVED 03:56:32) predate this s25 report.
4. **No timestamped capture.** Unlike the s24 C3 evidence, the s25 report has no `utc_start`,
   `utc_end`, host or saved-output file; its own verbatim block is the only record of the run.
5. **Cosmetic:** §0's code block splits the invocation so that `MEMDIO_PARITY_REQUIRE=1` appears on
   its own line below the pytest command; §5 shows the correct prefix form. A reader could copy
   the §0 block literally and run pytest without the flag.

## 4. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no `pytest`/`cargo`
invocation, no test, build or benchmark. Facts came from `stat`, `wc`, `sha256sum`, `sed`, `grep`,
`ls`, `.venv/bin/python --version` (version print only) and `git rev-parse`. Caveats: (a) the
run-time HEAD/branch claim is accepted from the report and the 11:47 session digest
(`status.md:1287`, which lists `p5-c3-native-parity` among the done results); (b) the actual test
execution is not re-run here, so the pass result rests on the report plus the s24 frozen evidence;
(c) the worktree is shared, so file mtimes are capture-bound.
