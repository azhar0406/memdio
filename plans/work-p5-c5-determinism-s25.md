# WORK — P5 Criterion 5 determinism rerun (session 25, live read-only)

**Task:** rerun the criterion-5 determinism tests read-only and record output + exit.
**Mode:** READ-ONLY. No source, test, fixture, golden, evidence or plan file was edited except this report; no `cargo`, `maturin` or benchmark was run.
**When:** 2026-12-17T11:43:12Z → 2026-12-17T11:43:15Z (report written 11:45Z).
**Repo / branch / HEAD:** `/home/node/work/memdio`, `phase5-parity`, **`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)**.
**Host:** `a7yr9xquq7`, Linux 7.0.0-38-generic x86_64, Debian GNU/Linux 12 (bookworm).
**Interpreter / pytest:** `.venv/bin/python` = Python 3.11.2; pytest 9.2.0.

## 1. Criterion-5 definition (source of the command)

`plans/phase5-exit-criteria.md:9`:

> **5. Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**

## 2. Exact command run

From `/home/node/work/memdio` (venv interpreter, equivalent to the criterion's `pytest`):

```bash
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
```

Output captured to `/home/node/tmp/opencode/c5-determinism-s25.txt`; stdout+stderr combined.

## 3. Output (verbatim, complete)

```text
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
....                                                                     [100%]
4 passed in 2.41s
```

The only noise is an environment-level `pytest_asyncio` deprecation warning (also present in the s24 evidence run window); it is unrelated to determinism assertions.

## 4. Result

| Field | Value |
|---|---|
| Exit code | **0** |
| Tests passed | **4** |
| Failed | 0 |
| Skipped | **0** (explicitly required: `MEMDIO_PARITY_REQUIRE=1` turns a missing native extension into a hard failure, not a skip) |
| Duration | 2.41 s |
| UTC window | 2026-12-17T11:43:12Z – 11:43:15Z |
| HEAD | `e1b9066` |

Collected test ids (`pytest --collect-only -q`, read-only):

```text
tests/test_codec_determinism.py::test_ecc_reedsolo_equals_handrolled
tests/test_codec_determinism.py::test_codec_fresh_processes_have_identical_sha256
tests/test_codec_determinism.py::test_bench_ordering_matches_h1_goldens
tests/test_codec_determinism.py::test_native_ecc_matches_both_python_implementations
```

These cover the two properties the criterion names: **fresh-process hashes** and **seed/order goldens** (`test_bench_ordering_matches_h1_goldens`), plus ECC implementation equivalence.

## 5. Read-only evidence

- `git status --porcelain` diff before vs after the run: the only change is `?? plans/work-p5-c9-c10-c11-c15-recheck-s25.md`, a **concurrent** agent's new untracked plan file — not produced by this task.
- `tests/test_codec_determinism.py` sha256 `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` before and after; identical to both preserved snapshot copies (`phase5-results/source-snapshot-s24/tree/tests/…` and `source-snapshot-final-s24/tree/tests/…`).
- `tests/_parity_native.py` (`01aacb2c…`) and `tests/test_parity_native_locator.py` (`558a16bf…`) unchanged; test sources are clean in git.
- Pytest wrote only its ignored cache (`nodeids` under `.pytest_cache/`, which `.gitignore:59` excludes); no tracked or untracked project file was modified.

## 6. Relation to prior C5 evidence and review

| Record | Time | HEAD | Result |
|---|---|---|---|
| `phase5-results/c5-codec-determinism-s24.txt` | 06:50:49–52Z | `64fae9b` | 4 passed in 2.42 s, exit 0, PASS |
| `plans/review-p5-c5-evidence-s24.md` (APPROVED) | s24 | — | Reviewer independently reran with `-p no:cacheprovider`: exit 0, 4 passed |
| **this rerun** | **11:43:12–15Z** | **`e1b9066`** | **4 passed in 2.41 s, exit 0** |

- The determinism test file is byte-identical to the snapshot copy the s24 evidence was taken against, so the approved s24 C5 result carries forward unchanged to `e1b9066`; this run re-confirms it live.
- C5 remains a **local-only** criterion: this is a local Debian 12 run on host `a7yr9xquq7`, not CI evidence (criterion 13 covers CI).

## 7. Verdict

**C5-VERDICT=PASS (live rerun, read-only, HEAD `e1b9066`, 2026-12-17T11:43:15Z): 4 passed, 0 skipped, 0 failed, exit 0.** No files were edited by this task other than this report.

## 8. Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-determinism-s25.md` | created (this report) |
| `/home/node/tmp/opencode/c5-determinism-s25.txt` | scratch full output |
| `/home/node/tmp/opencode/c5-status-{before,after}.txt` | scratch git-status snapshots |