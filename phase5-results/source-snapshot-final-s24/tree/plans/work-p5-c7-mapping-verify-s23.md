# Phase 5 C7 mapping verification — session 23

**Date:** 2026-12-17 UTC (~04:06Z)
**Repo / branch / HEAD:** `/home/node/work/memdio` · `phase5-parity` · `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY on the repository. Only this report was written. No source, test, workflow, plan or
mapping file was edited; no Git-mutating command was run; no tests or benchmarks were executed (all
pytest calls used `--collect-only`); no network calls were made.
**Tools:** `.venv/bin/pytest` (pytest 9.2.0, Python 3.11.2), `Python 3.11.2`; `pytest` is not on the
bare PATH, so the commands below prepend `/home/node/work/memdio/.venv/bin` to PATH.

**Working-tree provenance note:** before testing, `git status --short` showed the shared working tree
has uncommitted modifications to `.github/workflows/parity.yml`, `tests/test_codec_determinism.py`,
`tests/test_loader_pipeline_parity.py`, and `tests/test_native_python_byte_parity.py`, and
`plans/work-p5-c4-c7-mapping-s23.md` is untracked. Results below are for the **current working tree**
unless explicitly labelled HEAD `64fae9b` (verified from a `git archive HEAD` extraction under
`/tmp/opencode/`).

## Criterion 7 and current workflow references

- `plans/phase5-exit-criteria.md:11` defines criterion 7 as:
  `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
  exits 0 (local-only).
- Current `.github/workflows/parity.yml` has one `parity` job over 16 matrix cells (`os` ubuntu/macos
  × Python 3.11–3.14 × `rust` 0/1; L27-37). Its only pytest step is `Parity pytest` (L106-119):
  `MEMDIO_PARITY_REQUIRE: "1"`, `MEMDIO_USE_RUST: ${{ matrix.rust }}`, and
  `pytest -q tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py -k "not test_c6_1mib" --junitxml="$PWD/junit.xml"`.
  Thus the `rust=0` half of the 16 cells runs the criterion-7 pair
  (`tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`) as part of the same
  four-file invocation. There is no separate c7 job/step or c7-only selector; the c7 mapping derives
  the 8 `rust=0` cells from `MEMDIO_USE_RUST=0`. This matches the mapping document §1/§2.

## Exact collect-only commands and output counts

### 1. Criterion 7 local command (current working tree)

```bash
PATH="/home/node/work/memdio/.venv/bin:$PATH" \
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 \
pytest --collect-only -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
```

Observed: exit 0, **16 tests collected in 0.03s**:

- `tests/test_codec_parity_matrix.py`: **12**
  `test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned`,
  `test_p_c04_c3_random`, `test_p_c05_c4_clean`, `test_p_c06_c4_corruption`,
  `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib`,
  `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`,
  `test_no_numeric_tolerance_predicates`
- `tests/test_codec_determinism.py`: **4**
  `test_ecc_reedsolo_equals_handrolled`, `test_codec_fresh_processes_have_identical_sha256`,
  `test_bench_ordering_matches_h1_goldens`, `test_native_ecc_matches_both_python_implementations`

This matches criterion 7's two-module opt-out leg and the c4/c5 module mapping (12 + 4 = 16); the
same pair is run for the 8 `rust=0` cells by the workflow.

### 2. Current workflow four-file invocation with the selector (current working tree)

```bash
PATH="/home/node/work/memdio/.venv/bin:$PATH" \
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 \
pytest --collect-only -q \
  tests/test_native_python_byte_parity.py \
  tests/test_codec_parity_matrix.py \
  tests/test_codec_determinism.py \
  tests/test_loader_pipeline_parity.py \
  -k "not test_c6_1mib"
```

Observed: exit 0, **39 tests collected in 0.05s**, per module:

| module | collected |
|---|---:|
| `tests/test_native_python_byte_parity.py` | 11 |
| `tests/test_codec_parity_matrix.py` | 12 |
| `tests/test_codec_determinism.py` | 4 |
| `tests/test_loader_pipeline_parity.py` | 12 |
| **total** | **39** |

Selector verification:

- Running the same four files **without** `-k "not test_c6_1mib"` also collected **39** tests
  (identical ID list).
- Running with `MEMDIO_USE_RUST=1` and the selector also collected **39** tests, with the **identical**
  39 IDs (module::name set) to `MEMDIO_USE_RUST=0`.
- Both 1 MiB test IDs are present in the collected set:
  `tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib` and
  `tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib`.
- No collected ID contains the substring `test_c6_1mib`; `-k "not test_c6_1mib"` therefore deselects
  **0** tests and is a no-op today. This confirms mapping §4.2 item 10 in the current tree.

### 3. Committed HEAD `64fae9b` comparison (for provenance)

Extracted tracked HEAD without altering the repository:

```bash
mkdir -p /tmp/opencode/head-collect-64fae9b
git archive HEAD | tar -x -C /tmp/opencode/head-collect-64fae9b
cd /tmp/opencode/head-collect-64fae9b
PATH="/home/node/work/memdio/.venv/bin:$PATH" \
MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 \
pytest --collect-only -q \
  tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py \
  tests/test_codec_determinism.py tests/test_loader_pipeline_parity.py \
  -k "not test_c6_1mib"
```

Observed at HEAD `64fae9b`: exit 0, **38 tests collected** in 0.12s; per module **11 / 12 / 4 / 11**
(loader = 11). Without `-k` the result was also 38. The HEAD loader test file defines 11 `def test_`
functions; the current working tree defines 12 because it has the uncommitted addition
`test_native_present_opt_in_selects_rust_and_frames_match` (+111 uncommitted lines in
`tests/test_loader_pipeline_parity.py`).

## Mapping table / naming cross-check

Mechanical read-only check of `plans/work-p5-c4-c7-mapping-s23.md`:

- 16 cell rows, 16 unique cell IDs, 16 unique job names, 16 unique artifact names.
- c4 non-dash names: 16, all unique; c5: 16, all unique; c6: 16, all unique; c7: 8, all unique;
  all c7 rows are `rust=0`; total expected evidence names = **56** (16+16+16+8).
- Every table job/artifact/filename matches the current workflow's job-name template and artifact
  naming (`junit-<os>-py<ver>-rust<r>` with raw matrix values), and the mapping's evidence-name
  pattern (`py3NN`, short os; c7 `USE_RUST0` only). **0 naming mismatches found.**
- Current `phase5-results/` contains **0** `c4-*`/`c5-*`/`c6-*`/`c7-*` files (`phase5-results/c4-c7
  files: []`), consistent with mapping §5 gap 5.

## Mismatches / discrepancies found

1. **Count attribution to HEAD `64fae9b` is wrong in the mapping document.** Mapping §4.2 item 6 and
   §6 state the per-module counts **11 / 12 / 4 / 12 = 39** were “measured collect-only at `64fae9b`”.
   Actual collect-only from committed HEAD `64fae9b` (git archive) is **11 / 12 / 4 / 11 = 38**; the
   12th loader test is an uncommitted working-tree addition
   (`test_native_present_opt_in_selects_rust_and_frames_match`). Therefore:
   - **39 total / 12 loader / the stated 39-ID set** is valid for the **current working tree** and
     only for a candidate that commits the loader test change (and the uncommitted workflow changes).
   - At committed `64fae9b`, the expected workflow selector result is **38**, and loader is **11**.
   - The criterion-7 pair itself is unaffected: both HEAD and worktree collect **12 matrix + 4
     determinism = 16** tests.
2. **Selector mismatch: none.** `-k "not test_c6_1mib"` is confirmed a no-op on the actual IDs;
   both 1 MiB tests are collected and 39 is the current-worktree pin. Mapping §4.2 item 10 is
   correct. (If the selector were ever changed to match both IDs, the count would become 37; no
   change was made here.)
3. **Workflow provenance caveat:** current workflow line numbers/claims match the working-tree file
   (`Parity pytest` at L106-119, `-k "not test_c6_1mib"` at L117, `junit.xml` at L118, red-leg
   condition at L122, artifact/retention at L200-218, 16-job matrix at L27-37), but that workflow is
   itself uncommitted-modified. A CI run from committed `64fae9b` would not use these working-tree
   edits. Any evidence pin should name the actual committed candidate SHA, not `64fae9b`.
4. **Minor source-plan wording note:** `plans/phase5-ci-evidence-plan.md:27` contains the parenthetical
   “(16 total across criteria 4/5/6/7)”, which is inconsistent with its own naming summary
   (L57-60: 16 c4 + 16 c5 + 16 c6 + 8 c7 = 56). The mapping document's 56-file table/count is the
   internally consistent one; the source plan wording is stale/ambiguous.

## Bottom line

Current-worktree test mapping and selector semantics are **verified**: criterion 7 collects 16
(matrix 12 + determinism 4); workflow collects 39 (11/12/4/12); selector is a no-op; 1 MiB IDs are
present; c4–c7 table names/counts are correct (16/16/16/8, 56 total). The one material discrepancy is
the mapping document's claim that the 39/12-loader counts were measured at committed `64fae9b`:
committed HEAD actually yields 38/11-loader, and the extra loader test plus workflow changes are
uncommitted working-tree edits. Evidence/provenance must pin the eventual committed candidate SHA.
