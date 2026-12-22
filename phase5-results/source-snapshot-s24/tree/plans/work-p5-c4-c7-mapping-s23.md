# P5 C4–C7 cell mapping — 16 matrix cells → evidence files, CI artifacts, extraction/validation (session 23)

**Task:** map every cell of the parity matrix to the expected c4/c5/c6/c7 evidence filenames and CI
artifacts, and give an exact, fail-closed extraction/validation checklist to run after a green run.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** READ-ONLY source. Inputs: `plans/phase5-ci-evidence-plan.md` (87 lines),
`plans/phase5-exit-criteria.md` (29 lines), `.github/workflows/parity.yml` (218 lines), plus
`plans/review-phase5-ci-workflow-s23.md` and `plans/work-p5-index-sync-s23.md` for cross-reference.
No workflow, plan or source file was edited; no git mutating command; no CI run triggered.
**This file is the only output.**

---

## 0. Matrix and cell identifiers

`parity.yml` L32-37: `os ∈ {ubuntu-latest, macos-latest}` × `python-version ∈ {3.11, 3.12, 3.13, 3.14}`
× `rust ∈ {"0", "1"}`, `fail-fast: false` → **16 jobs**, one `parity` job per cell. Job name (L29):
`${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`.

Cell IDs below are `C01`…`C16`, ordered OS-major, then Python ascending, then rust `0` before `1`.
They are an *address*, not a claim about the run: all 16 must be observed green in one run.

## 1. The 16 cells → job names, artifacts, evidence filenames

Naming rules (verbatim from `plans/phase5-ci-evidence-plan.md` §3, template
`c4-codec-matrix-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`):

- evidence filename uses **`py3NN`** (no dot) and the short OS (`ubuntu`, `macos`);
- artifact name uses the **raw matrix value** (`py3.NN`) and the full runner label (`ubuntu-latest`);
- c7 exists **only for `rust=0`** (8 files); c4/c5/c6 exist for every cell (16 each) → **56 files**.

| cell | os | py | rust | job name in `gh run view` | artifact (`if: always()`) | c4 | c5 | c6 | c7 |
|---|---|---|---|---|---:|---:|---:|---:|
| C01 | ubuntu-latest | 3.11 | 0 | `ubuntu-latest py3.11 rust=0` | `junit-ubuntu-latest-py3.11-rust0` | `c4-codec-matrix-USE_RUST0-py311-ubuntu.txt` | `c5-determinism-USE_RUST0-py311-ubuntu.txt` | `c6-loader-contract-USE_RUST0-py311-ubuntu.txt` | `c7-optout-leg-USE_RUST0-py311-ubuntu.txt` |
| C02 | ubuntu-latest | 3.11 | 1 | `ubuntu-latest py3.11 rust=1` | `junit-ubuntu-latest-py3.11-rust1` | `c4-codec-matrix-USE_RUST1-py311-ubuntu.txt` | `c5-determinism-USE_RUST1-py311-ubuntu.txt` | `c6-loader-contract-USE_RUST1-py311-ubuntu.txt` | — |
| C03 | ubuntu-latest | 3.12 | 0 | `ubuntu-latest py3.12 rust=0` | `junit-ubuntu-latest-py3.12-rust0` | `c4-codec-matrix-USE_RUST0-py312-ubuntu.txt` | `c5-determinism-USE_RUST0-py312-ubuntu.txt` | `c6-loader-contract-USE_RUST0-py312-ubuntu.txt` | `c7-optout-leg-USE_RUST0-py312-ubuntu.txt` |
| C04 | ubuntu-latest | 3.12 | 1 | `ubuntu-latest py3.12 rust=1` | `junit-ubuntu-latest-py3.12-rust1` | `c4-codec-matrix-USE_RUST1-py312-ubuntu.txt` | `c5-determinism-USE_RUST1-py312-ubuntu.txt` | `c6-loader-contract-USE_RUST1-py312-ubuntu.txt` | — |
| C05 | ubuntu-latest | 3.13 | 0 | `ubuntu-latest py3.13 rust=0` | `junit-ubuntu-latest-py3.13-rust0` | `c4-codec-matrix-USE_RUST0-py313-ubuntu.txt` | `c5-determinism-USE_RUST0-py313-ubuntu.txt` | `c6-loader-contract-USE_RUST0-py313-ubuntu.txt` | `c7-optout-leg-USE_RUST0-py313-ubuntu.txt` |
| C06 | ubuntu-latest | 3.13 | 1 | `ubuntu-latest py3.13 rust=1` | `junit-ubuntu-latest-py3.13-rust1` | `c4-codec-matrix-USE_RUST1-py313-ubuntu.txt` | `c5-determinism-USE_RUST1-py313-ubuntu.txt` | `c6-loader-contract-USE_RUST1-py313-ubuntu.txt` | — |
| C07 | ubuntu-latest | 3.14 | 0 | `ubuntu-latest py3.14 rust=0` | `junit-ubuntu-latest-py3.14-rust0` | `c4-codec-matrix-USE_RUST0-py314-ubuntu.txt` | `c5-determinism-USE_RUST0-py314-ubuntu.txt` | `c6-loader-contract-USE_RUST0-py314-ubuntu.txt` | `c7-optout-leg-USE_RUST0-py314-ubuntu.txt` |
| C08 | ubuntu-latest | 3.14 | 1 | `ubuntu-latest py3.14 rust=1` | `junit-ubuntu-latest-py3.14-rust1` | `c4-codec-matrix-USE_RUST1-py314-ubuntu.txt` | `c5-determinism-USE_RUST1-py314-ubuntu.txt` | `c6-loader-contract-USE_RUST1-py314-ubuntu.txt` | — |
| C09 | macos-latest | 3.11 | 0 | `macos-latest py3.11 rust=0` | `junit-macos-latest-py3.11-rust0` | `c4-codec-matrix-USE_RUST0-py311-macos.txt` | `c5-determinism-USE_RUST0-py311-macos.txt` | `c6-loader-contract-USE_RUST0-py311-macos.txt` | `c7-optout-leg-USE_RUST0-py311-macos.txt` |
| C10 | macos-latest | 3.11 | 1 | `macos-latest py3.11 rust=1` | `junit-macos-latest-py3.11-rust1` | `c4-codec-matrix-USE_RUST1-py311-macos.txt` | `c5-determinism-USE_RUST1-py311-macos.txt` | `c6-loader-contract-USE_RUST1-py311-macos.txt` | — |
| C11 | macos-latest | 3.12 | 0 | `macos-latest py3.12 rust=0` | `junit-macos-latest-py3.12-rust0` | `c4-codec-matrix-USE_RUST0-py312-macos.txt` | `c5-determinism-USE_RUST0-py312-macos.txt` | `c6-loader-contract-USE_RUST0-py312-macos.txt` | `c7-optout-leg-USE_RUST0-py312-macos.txt` |
| C12 | macos-latest | 3.12 | 1 | `macos-latest py3.12 rust=1` | `junit-macos-latest-py3.12-rust1` | `c4-codec-matrix-USE_RUST1-py312-macos.txt` | `c5-determinism-USE_RUST1-py312-macos.txt` | `c6-loader-contract-USE_RUST1-py312-macos.txt` | — |
| C13 | macos-latest | 3.13 | 0 | `macos-latest py3.13 rust=0` | `junit-macos-latest-py3.13-rust0` | `c4-codec-matrix-USE_RUST0-py313-macos.txt` | `c5-determinism-USE_RUST0-py313-macos.txt` | `c6-loader-contract-USE_RUST0-py313-macos.txt` | `c7-optout-leg-USE_RUST0-py313-macos.txt` |
| C14 | macos-latest | 3.13 | 1 | `macos-latest py3.13 rust=1` | `junit-macos-latest-py3.13-rust1` | `c4-codec-matrix-USE_RUST1-py313-macos.txt` | `c5-determinism-USE_RUST1-py313-macos.txt` | `c6-loader-contract-USE_RUST1-py313-macos.txt` | — |
| C15 | macos-latest | 3.14 | 0 | `macos-latest py3.14 rust=0` | `junit-macos-latest-py3.14-rust0` | `c4-codec-matrix-USE_RUST0-py314-macos.txt` | `c5-determinism-USE_RUST0-py314-macos.txt` | `c6-loader-contract-USE_RUST0-py314-macos.txt` | `c7-optout-leg-USE_RUST0-py314-macos.txt` |
| C16 | macos-latest | 3.14 | 1 | `macos-latest py3.14 rust=1` | `junit-macos-latest-py3.14-rust1` | `c4-codec-matrix-USE_RUST1-py314-macos.txt` | `c5-determinism-USE_RUST1-py314-macos.txt` | `c6-loader-contract-USE_RUST1-py314-macos.txt` | — |

Failure mirror per cell (only exists in a failed run, `retention-days: 7`):
`parity-failure-<os>-py<ver>-rust<r>` containing `tests/parity_vectors/` + `pytest-logs/`.

## 2. What one per-cell artifact actually contains

`Upload test results and logs` (`if: always()`, L210-218) uploads, per cell:

```
junit.xml                       # pytest --junitxml=$PWD/junit.xml (workflow L118)
pytest-logs/golden-check.log    # gen_parity_goldens.py --check  (L92-97)
pytest-logs/rust-byte-parity.log# cargo test --locked --test byte_parity (L99-104)
pytest-logs/parity-pytest.log   # the 4-file pytest run (L106-119)
```

C01 only (the `if:` at L122 matches `ubuntu-latest` + `3.11` + `rust=0`) additionally has:

```
pytest-logs/red-leg-locator.log          red-leg-junit.xml
pytest-logs/red-leg.log                  red-leg-negative-control.log
pytest-logs/red-leg-positive-control.log
```

One pytest invocation feeds **all** of c3–c7 in a cell (L113-117):
`tests/test_native_python_byte_parity.py` (c3), `tests/test_codec_parity_matrix.py` (c4, and c7 when
rust=0), `tests/test_codec_determinism.py` (c5, and c7 when rust=0),
`tests/test_loader_pipeline_parity.py` (c6), with `MEMDIO_PARITY_REQUIRE=1` and
`MEMDIO_USE_RUST=${{ matrix.rust }}`.

## 3. Extraction procedure (fail-closed; run after a green run)

```bash
cd /home/node/work/memdio
gh auth status                                   # must be authenticated for artifacts/logs
RUN=$(gh run list --workflow=parity.yml --limit 1 --json databaseId,conclusion,headSha \
      --jq '.[0].databaseId')
SHA=$(gh run list --workflow=parity.yml --limit 1 --json headSha --jq '.[0].headSha')
CAND=<intended 40-char candidate SHA>            # must equal $SHA, else stop
gh run view "$RUN" --json conclusion,headSha,event,createdAt,url,jobs \
  > "phase5-results/c13-parity-ci-run.json"
WORK=/tmp/opencode/p5-$RUN
for cell in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16; do mkdir -p "$WORK/C$cell"; done
# artifact names are the 16 in §1 (py3.NN / ubuntu-latest|macos-latest / rust0|rust1):
gh run download "$RUN" -n junit-ubuntu-latest-py3.11-rust0 -D "$WORK/C01"
# ... one download per cell (a loop over the §1 artifact column; do not glob names)
```

The workflow does **not** write `phase5-results/ci/<run-id>/…` itself (the evidence plan §0/§1
assumed it would). Therefore extraction = download artifact → copy `junit.xml` and
`pytest-logs/*.log` into `phase5-results/ci/<run-id>/<cell>/` → derive the 56 c4–c7 files. Do this
within 7 days: both upload steps set `retention-days: 7` (L208, L218), while the evidence plan §0
requires 90 days. **That mismatch is open** (see §5, gap 3).

## 4. Validation checklist (all checks fail-closed)

### 4.1 Run level (criterion 13)

1. `conclusion == "success"`, `headSha == $CAND`, `event ∈ {push, pull_request, workflow_dispatch}`;
   run is the **latest** for the workflow at capture time (a newer pending/failed run must not be
   replaced by an older green one — review item 1).
2. `jobs` length == **16**, and the set of `name` values equals exactly the 16 strings in §1
   (set equality, both directions). Any extra/missing/renamed job = stop.
3. Every job `conclusion == "success"`.
4. Step conclusions per job: `Parity pytest` = success (all 16); `Golden vector check` = success;
   `Rust byte parity (cargo test --locked --test byte_parity)` = success;
   `Verify Python interpreter matches matrix` = success; `Build wheel`/`Install wheel` = success;
   `Native-required gate (red leg)` = success **only** for C01 and `skipped` for the other 15;
   `Upload artifacts on failure` = `skipped` in all 16 (a non-skipped one means something failed).

### 4.2 Per cell (×16)

5. Artifact `junit-<os>-py<ver>-rust<r>` downloads; it contains exactly `junit.xml` and the three
   `pytest-logs/*.log` names of §2 (C01 additionally the five red-leg files).
6. `junit.xml`: total `<testcase>` == **39**, zero `<failure>`, zero `<error>`, zero `<skipped>`.
   Per-module counts must equal: `tests/test_native_python_byte_parity.py` 11,
   `tests/test_codec_parity_matrix.py` 12, `tests/test_codec_determinism.py` 4,
   `tests/test_loader_pipeline_parity.py` 12 (measured collect-only at `64fae9b`).
   The same 39 test IDs (module::name) appear in every cell — compare the ID sets for equality.
7. `parity-pytest.log`: final summary line is `39 passed` with no `failed`, `error`, `xpassed`;
   the log must not contain `ERROR collecting` or `ModuleNotFoundError`.
8. `golden-check.log`: last line shows the check passed and exit 0 (no diff lines).
9. `rust-byte-parity.log`: `test result: ok` with 0 failed; the number of rust tests must be equal
   in all 8 ubuntu cells and equal in all 8 macOS cells (cross-OS equality of the count only).
10. **`-k "not test_c6_1mib"` is a no-op today** (verified: the real IDs are
    `test_zlib_stream_c6_1mib` and `test_p_c08_c6_1mib`; neither contains the substring
    `test_c6_1mib`), so both 1 MiB tests run in every cell and the counts above include them.
    Treat 39 as the pin; if a future edit makes the deselector effective, the pin changes to 37 and
    that change must be announced, never silently accepted.
11. Individual behavioural pins to look for in the loader test results (c6): the rust=1 cells and
    native-present rust=0 cells run `test_native_present_opt_in_selects_rust_and_frames_match`
    (must PASS, not SKIP — the wheel is installed in every cell); `test_non_opt_in_values_always_fallback`
    must PASS everywhere (it is the rust=0 contract).

### 4.3 Evidence files (56)

12. Every evidence file starts with a header block: exact command, tool versions
    (`python --version`, `cargo --version`, `rustc --version`), host OS, UTC timestamp, run id and
    cell id. The artifacts alone do not carry `python -VV`; record the run's `createdAt` and the
    matrix values from `gh` metadata, and mark the interpreter patch level "as provisioned by
    setup-python" (recommendation: add a `python -VV` echo step to the workflow later — not this task).
13. c4 file body = header + `pytest-logs/parity-pytest.log` verbatim + a `criteria:` stanza naming
    `tests/test_codec_parity_matrix.py`, its 12 passing tests, cell id, artifact name.
14. c5 file = header + the same log + stanza naming `tests/test_codec_determinism.py` (4 tests).
15. c6 file = header + the same log + stanza naming `tests/test_loader_pipeline_parity.py` (12 tests).
16. c7 file (rust=0 cells only) = header + pointer block naming the two rust=0 c4/c5 files of the
    same cell and the two modules (matrix + determinism); no duplicated log required.
17. Count check: `ls phase5-results/c4-* | wc -l` == 16, c5 == 16, c6 == 16, c7 == 8; the set of
    filenames equals §1 exactly (no extras, no variants such as `py3.11` in filenames).
18. Cross-cell consistency: the c4/c5/c6 stanza's test counts are identical in all 16 cells; any
    cell with a different count is not a green cell.

### 4.4 Red-leg cell (C01 / c8)

19. `red-leg.log` contains `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`,
    `ERROR at setup of test_zlib_stream_c0_c5`, and no `ERROR collecting` / `ModuleNotFoundError`;
    recorded exit code == 1.
20. `red-leg-negative-control.log` exit 0 with a `skipped` line; `red-leg-positive-control.log`
    exit 0 with `1 passed`; `red-leg-locator.log` shows `find_extension() -> None` in the isolated
    tree. These are the workflow's own assertions (L163-198); validate them from the artifact, not
    from the step's green tick alone.

### 4.5 Other criteria fed by the same artifacts (record only, not this task's gate)

- c1 ← `golden-check.log` (16 cells, identical content); c2 ← `rust-byte-parity.log` (per OS);
  c3 ← `test_native_python_byte_parity.py` part of `parity-pytest.log` — note the evidence plan says
  c3 is "USE_RUST=1 only", but with `MEMDIO_PARITY_REQUIRE=1` in every cell the native-required
  checks run in all 16; record all 16 or state the subset explicitly.

## 5. Gaps that must be closed before this checklist can be run

1. **No green run exists.** Latest observed parity run `49016910869` (SHA `8a16ba…`) failed: 16/16
   jobs red at *Golden vector check*, parity pytest skipped (review items 1–2). This mapping is the
   contract for the run that follows the fixes, not evidence of success.
2. **Native locator** (`tests/_parity_native.py`) does not search the setup-python interpreter's
   installed package; a wheel installed by `pip` in CI may be invisible to `find_extension()`
   (review item 2). If it is not fixed, c3/c4/c6 evidence cannot exist in any cell regardless of
   job colour.
3. **Retention mismatch:** workflow 7 days vs evidence plan 90 days; `if: always()` upload exists, so
   the fix is `retention-days: 90` (workflow change, owned elsewhere) or immediate extraction.
4. **No provenance step:** artifacts lack `python -VV` / wheel filename / `pip show memdio-rs`; the
   evidence header requirement (§4.3 item 12) can only be partially met from artifacts today.
5. **c4–c7 files are all absent** from `phase5-results/` today (directory listing confirms only
   c1–c3, c8–c15 exist; `plans/work-p5-index-sync-s23.md` already marks c4–c7 MISSING).
6. **`-k` deselector is ineffective** (§4.2 item 10) — decide whether the 1 MiB tests stay in the
   matrix (then keep 39 and delete the misleading filter) or are excluded (then fix the selector to
   `-k "not c6_1mib"` and re-pin 37).

## 6. Grounding

`parity.yml` L13 (matrix comment), L29 (job name), L32-37 (matrix), L52-97 (install/build/golden),
L99-104 (rust parity), L106-119 (single 4-file pytest + junitxml), L121-198 (red-leg cell),
L200-218 (two artifact uploads, retention 7). `plans/phase5-ci-evidence-plan.md` §1 rows 3-7, §3
naming block, §4 gaps. `plans/phase5-exit-criteria.md` criteria 3-8, 13, and "May be deferred"
(1 MiB signal-level). Test counts measured at `64fae9b` with `.venv` Python 3.11.2:
11/12/4/12 = 39 collected with the workflow's `-k` expression.
