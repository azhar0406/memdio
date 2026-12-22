# P5-C13 Workflow Audit — FIX (s25)

**Objective:** Re-audit `.github/workflows/parity.yml` (217 lines) matrix, artifacts and steps
against the live workflow file, applying all five `CHANGES_REQUESTED` items from
`plans/review-work-p5-c13-workflow-audit-s25.md`.

**Status:** Read-only audit. No source, workflow, plan or evidence file was edited; no git
mutation, validator, test or benchmark was run. This report is the only write. It supersedes
`plans/work-p5-c13-workflow-audit-s25.md` where they differ.

**Capture:** 2026-12-17T12:59Z · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. All line and step-name citations below are
from the live `parity.yml` at this capture and drift if the workflow changes.

**Review item → resolution map**

| Required change | Where fixed |
|---|---|
| 1 — Positive-control env/phrasing incorrect (`MEMDIO_USE_RUST` is *unset*, not "not set to 0"); main interpreter; `1 passed` | §3.3 |
| 2 — Negative-control misdescribed; skip assertion omitted; collection-error guards in **both** blocks | §3.2 (and §3.1) |
| 3 — Primary red-leg positive assertion (exit 1 + three greps) and one-cell `if:` omitted | §3.1 |
| 4 — Native-absent `find_extension()` locator assertion omitted | §3.0 |
| 5 — Conclusion overstates red-leg coverage | §4 |

The review's minor suggestions are also adopted: step names and line numbers are cited throughout,
and `fail-fast: false` (L33) is recorded in §1.

## 1. Matrix Analysis (verified correct; unchanged)

The live `parity.yml` defines (`strategy.matrix`, L34–37):

| Dimension | Values |
| :--- | :--- |
| **OS** | `ubuntu-latest`, `macos-latest` |
| **Python Version** | `3.11`, `3.12`, `3.13`, `3.14` |
| **Rust** | `0`, `1` |

**Total Combinations:** 2 × 4 × 2 = **16**. `strategy.fail-fast: false` (L33) means a failure in
one cell does not cancel the others, so all 16 cells are intended to run. Correct (L33–37).

## 2. Artifact Uploads (verified correct; step/line citations added)

The workflow uses `actions/upload-artifact@v4` for both upload steps.

### 2.1 Failure Artifacts — step "Upload artifacts on failure" (L199–207)
- `if: failure()` (L200).
- **Name:** `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` (L203).
- **Paths:** `tests/parity_vectors/`, `pytest-logs/` (L204–206).
- **Retention:** 7 days (L207).

### 2.2 Result Artifacts — step "Upload test results and logs" (L209–217)
- `if: always()` (L210).
- **Name:** `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}` (L213).
- **Paths:** `junit.xml`, `pytest-logs/` (L214–216).
- **Retention:** 7 days (L217).

Both steps confirmed on `actions/upload-artifact@v4` (L201, L211).

## 3. Critical Path Steps — "Native-required gate (red leg)" (L120–197)

All four controls below live in the single step named **"Native-required gate (red leg)"** (L120).
The step's `if:` condition is `matrix.os == 'ubuntu-latest' && matrix.python-version == '3.11'
&& matrix.rust == '0'` (L121) — it runs in **one** matrix cell only (see §4). Within the step an
isolated native-free tree is built at `/tmp/parity-red-src` with a clean venv at
`/tmp/parity-empty` and `HOME=/tmp/parity-red-home` (L126–137).

### 3.0 First-mile locator assertion (L139–147)
Before any test, the step confirms the environment is genuinely native-free: with
`env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME"`, the isolated interpreter imports
`find_extension()` from `tests._parity_native`, prints it, and asserts `found is None` (L144–146).
Log: `red-leg-locator.log`. This establishes the "absent extension" precondition rather than
assuming it.

### 3.1 Primary red-leg positive control — expected native-required failure (L149–166)
This is the core red-leg check. The native-dependent test
`tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` is run in the **isolated**
red-leg venv with `MEMDIO_USE_RUST` unset and `MEMDIO_PARITY_REQUIRE=1` (L152–156). The step then
asserts (L161–164):
- pytest exit code is **1** (`test "$rc" -eq 1`, L161);
- log contains `NativeExtensionRequired` (L162);
- log contains `compiled memdio_rs_native extension not found` (L163);
- log contains `ERROR at setup of test_zlib_stream_c0_c5` (L164).

It further guards against collection failures with `! grep "ERROR collecting"` (L165) and
`! grep "ModuleNotFoundError"` (L166) in `red-leg.log`. This is a **positive red-leg** result:
the test must fail *at setup for the expected native-extension reason*, not be skipped or fail to
collect.

### 3.2 Negative control — flag-unset run skips cleanly (L168–182)
The same test is re-run with `MEMDIO_PARITY_REQUIRE` also unset
(`env -u PYTHONPATH -u MEMDIO_USE_RUST -u MEMDIO_PARITY_REQUIRE`, L170) in the isolated venv.
Its **defining** assertions are:
- the run **passes**, `test "$neg_rc" -eq 0` (L179); and
- the output contains a skip, `grep -qi "skipped"` (L180) — i.e., without the require flag the
  native-dependent test is cleanly skipped, not failed.

It also carries the same two collection-error guards as the positive block:
`! grep "ERROR collecting"` (L181) and `! grep "ModuleNotFoundError"` (L182) in
`red-leg-negative-control.log`. **Both** the primary red-leg block (L165–166) and the negative
control (L181–182) perform these guards; they are not exclusive to the negative control as the
original audit implied.

### 3.3 Native-present positive control (L184–197)
After `cd "$WORKSPACE"` (L185), the same test runs in the **main matrix interpreter** (`python
-m pytest`, not the isolated venv) with `env -u PYTHONPATH -u MEMDIO_USE_RUST HOME="$RED_HOME"
MEMDIO_PARITY_REQUIRE=1` (L187–189). Critically, `MEMDIO_USE_RUST` is **unset** via `env -u`
here — it is *not* set to a non-zero value such as `0`. The assertions are:
- pytest exit code is **0** (`test "$pos_rc" -eq 0`, L196); and
- `red-leg-positive-control.log` contains `1 passed` (`grep -q "1 passed"`, L197).

Thus the native-present path is confirmed working in the main interpreter while `MEMDIO_PARITY_REQUIRE=1`.

## 4. Conclusion

The live `.github/workflows/parity.yml` still defines the required 16-cell parity matrix
(`fail-fast: false`; L33–37), and both artifact steps are correctly named with matrix identifiers
with the expected paths and 7-day retention (L199–217). Those portions remain consistent with the
parity requirements.

**Scope qualification:** the "Native-required gate (red leg)" and all four controls in §3 run in
**only one matrix cell** — `ubuntu-latest / Python 3.11 / rust=0` (L121) — not across the full
16-cell matrix. The other 15 cells exercise the generic parity steps (build wheel, golden vectors,
cargo byte parity, parity pytest) but not the red-leg gate. Accordingly, "consistent with the
required parity matrix" is true for the matrix definition and artifact naming, but it must **not**
be read as claiming full-matrix red-leg coverage; that coverage is deliberately scoped to a single
cell. This audit is a read-only structural review — it does not assert that any workflow run
passed or that the red-leg controls executed successfully in CI.
