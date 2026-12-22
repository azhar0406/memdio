# P5-C8-GREEN-L1-11-CK-S26 — c8-native-green-run.txt, all 11 lines verbatim

**Capture cutoff: 2026-12-17 19:54:58Z** (identity re-measured and file dumped in the same second; the read-only
rule held — only this file was written, no source/plan/evidence edit, no Git mutation, no benchmark, no re-run).
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. File at capture — same frozen artifact as the CF pass (19:48:59Z)

`phase5-results/c8-native-green-run.txt`: **1,212 B** · **11 L** (`wc -l`) · sha
`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` · `git show HEAD:` blob = same sha
(**HEAD-identical**) · `git status --porcelain`-style: `git status --porcelain` empty → porcelain-clean · tracked ·
mtime **2026-12-17 03:35:21Z**, unchanged since creation.

## 2. All 11 lines, verbatim (`cat -n`, nothing elided)

```text
 1  #UTC 2026-12-17T03:34:42Z
 2  # CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py
 3  # --- successful native run (memdio_rs wheel installed) ---
 4  /home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
 5  The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
 6
 7    warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
 8  ........................................................................ [ 88%]
 9  .........                                                                [100%]
10  81 passed in 38.12s
11  # exit: 0
```

(Line 6 is genuinely empty; line 7 is indented two spaces exactly as shown; every line ends with LF, 11 LF bytes
total.)

## 3. Reading of the record

`:1` UTC capture stamp `03:34:42Z` (10 s before the file's 03:35:21Z mtime, consistent with pytest's 38.12 s run
finishing into file-write); `:2` the **full five-file command** — `test_native_python_byte_parity.py`,
`test_codec_determinism.py`, `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
`test_rust_dsp_cross_language.py` — run with `MEMDIO_PARITY_REQUIRE=1` against the venv with the `memdio_rs`
wheel installed (`:3`); `:4–7` the pytest-asyncio `PytestDeprecationWarning` block (configuration noise only,
repeats identically in the C6/C7 artifacts); `:8–9` 81 dots across two progress lines (72 + 9 = 81, matching
`:10`); `:10` **`81 passed in 38.12s`** — zero failures/skips implied by the bare "passed" line; `:11`
**`# exit: 0`**. This is the native-green leg: all five native-dependent suites green with Rust in use.

## 4. Verdict

**The file is reproduced verbatim in full (11/11 lines) at 19:54:58Z and remains the identical frozen artifact
verified at 19:48:59Z — 1,212 B, sha `49e12730…17fd057f`, tracked, porcelain-clean, HEAD-blob-identical.** The
record shows a clean five-suite green (`81 passed in 38.12s`, `# exit: 0`) with a complete UTC+command header;
caveat unchanged: this is recorded local evidence (criterion 13 CI still has zero green runs), and review state at
cutoff stood at 10 APPROVED / 9 CHANGES_REQUESTED. Census 19:52:25→cutoff: two reviews landed
(`review-work-p5-results-dir-count-b-s26.md`, `review-work-p5-c2-review-status-fix-s26.md`) — neither C8-scoped,
so C8's tally and newest-verdict position are unchanged.
