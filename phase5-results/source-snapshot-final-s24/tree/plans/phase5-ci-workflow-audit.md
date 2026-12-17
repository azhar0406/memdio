# Phase 5 CI workflow audit — criterion 13

Branch audited: `phase5-parity` (local HEAD `64fae9b`; remote head `8a16bad`).
Method: read the three workflow files, then GitHub REST API via `curl` (gh CLI absent;
repo `azhar0406/memdio` is public). Workflows were **not modified**.

## Criterion 13 (from plans/phase5-exit-criteria.md:17)

> **CI parity matrix is green for every claimed target.** Proof:
> `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 ×
> `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1`
> identifies a successful run with all matrix jobs successful; no target
> silently dropped. **CI runners; no benchmark host.**

Status: **NOT MET** — matrix is complete (16 cells), but the only run that
exists is red in all 16 cells, and the `Parity pytest` step therefore never ran.

## 1. Matrix completeness (`parity.yml:35-37`)

```yaml
os: [ubuntu-latest, macos-latest]
python-version: ["3.11", "3.12", "3.13", "3.14"]
rust: ["0", "1"]
fail-fast: false
```

2 × 4 × 2 = **16 cells**, exactly as criterion 13 requires. `fail-fast: false`
means one red cell cannot cancel the rest, so no cell can be silently dropped by
an early failure.

## 2. Job names (verified against the live run, not just the YAML)

`parity.yml:29` — `name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`
producing e.g. `ubuntu-latest py3.11 rust=0`. Confirmed from the API: 16 jobs,
names match the template and the expected set.

Job-name inventory of the other two workflows (as displayed in the UI):

| workflow | job id | display name |
|---|---|---|
| ci.yml | `test` | `test (3.11..3.13)` |
| rust.yml | `rust-test` | `cargo test (Python 3.x)` |
| rust.yml | `rust-wheel` | `build wheel (maturin, <os>, Python 3.x)` |

## 3. No target silently dropped — set proof

Expected vs reported cell names (computed from the run's jobs payload):

```
cells expected: 16   jobs reported: 16   unique: 16
missing: none        extra: none         duplicates: 0
```

Per-step rollup across the 16 jobs:

```
Set up job / checkout / Set up Python / Set up Rust      success 16
Install dependencies                                     success 16
Verify Python interpreter matches matrix                 success 16
Build wheel / Install wheel                              success 16
Golden vector check                                      failure 16
Parity pytest                                            skipped 16
Native-required gate (red leg)                           skipped 16
Upload artifacts on failure / Upload test results        success 16
```

So: every one of the 16 targets was actually provisioned (including the 3.14
cells and both OSes; the `python-guard` step enforces the minor), no cell was
dropped, cancelled or skipped — but the run is red, so criterion 13's "green"
clause is unmet.

## 4. Live evidence (gh absent → REST API)

### parity.yml — the only run that exists

```
GET /repos/azhar0406/memdio/actions/workflows/parity.yml/runs?per_page=3
total_count: 1
run 49016910869  name=Parity  branch=phase5-parity  sha=8a16bad
  event=push  status=completed  conclusion=failure
  created 2026-12-12T19:34:12Z  updated 2026-12-12T19:37:47Z
```

This is the end-to-end equivalent of `gh run list --workflow=parity.yml --limit 1`:

```bash
curl -s "https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?per_page=1" \
  | python3 -c 'import sys,json;r=json.load(sys.stdin)["workflow_runs"][0];print(r["id"],r["status"],r["conclusion"])'
```

Jobs of that run: `GET /actions/runs/49016910869/jobs?per_page=100` →
16 jobs, all `conclusion=failure`, each failing **only** at `Golden vector check`.
Per-step failure names were taken from this payload because
`GET /actions/jobs/{id}/logs` returns **403** without a token (action logs are not
world-readable even on a public repo).

### Supporting runs at the same SHA `8a16bad`

| workflow | run | conclusion | jobs |
|---|---|---|---|
| ci.yml | 49016910833 | failure | 3/3 failed at `Ruff` (the F401s fixed in `plans/work-ruff-fix.md`, currently uncommitted) |
| rust.yml | 49016911088 | success | 12/12: 4 `cargo test` + 8 `build wheel` (ubuntu+macOS × 3.11–3.14) |

The rust.yml green run independently proves setup-python delivers 3.14 on both
OSes and that wheel builds/tag/link-invariant checks pass on all 8 wheel cells.

## 5. Root cause of the 16 red parity cells

`parity.yml:85-87` runs `python memdio-rs/tests/gen_parity_goldens.py --check`.
At SHA `8a16bad` that script's `check()` compared **byte-exact** regenerated
output against the committed files, including host-specific metadata.

Committed `tests/parity_vectors/codec_vectors.json` metadata:

```json
"platform": "macOS-27.2.1-arm64-arm-64bit-Mach-O",
"python_version": "3.14.6 (main, Jun 10 2026, ...) [Clang 21.0.0]",
"zlib_version": "1.2.12"
```

Those values are produced on the generating machine. Every CI cell (Ubuntu, and
macOS cells on a different Python patch) regenerates different metadata, so the
old byte-exact check fails *by construction* on all 16 cells — a workflow defect,
not a parity failure. The Rust-source half had the same issue via `rustfmt`
whitespace/trailing-comma differences between local rustfmt and runner rustfmt.

A fix already exists **uncommitted** in the working tree
(`memdio-rs/tests/gen_parity_goldens.py`, +45/−7): `stable_document()` compares
only `generator`/`signal_sidecar`/`signals_sha256` plus vectors/bench/signal_refs,
and `rust_tokens()` compares Rust token streams ignoring comments/whitespace.
Verified locally (Linux host, so cross-platform by construction):

```
$ uv run python memdio-rs/tests/gen_parity_goldens.py --check
--check OK: no drift        # exit 0
```

Because it is uncommitted and unpushed, CI would still fail identically on a
re-run. Note the trade-off to review: excluding `python_version`/`zlib_version`
from the golden contract stops the golden step from catching zlib-version byte
drift; the live parity tests (exact `==` Python vs Rust) still cover that, so the
relaxation is defensible, but it should be a reviewed decision rather than a
silent change.

## 6. Defects / gaps found

Blocking for criterion 13:

1. **No green parity run exists (0 of 1).** `Parity pytest` was skipped in all 16
   cells, so the parity matrix has never been demonstrated in CI.
2. **Golden-check design made the run unwinnable** (host metadata + rustfmt in a
   byte-exact diff): defect described in §5; fix written but uncommitted, so it
   is not in CI.
3. **Remote head is stale relative to the fix work.** Remote `phase5-parity` =
   `8a16bad`; local HEAD `64fae9b` (1 commit) plus uncommitted changes (ruff fix,
   golden-check fix). Nothing re-runs green until these are committed/pushed and
   the workflow is dispatched.

   Classification (items 1–3): **blocking, with qualification.** No green run and
   the old golden check block exit; commit/push the *reviewed* fix and verify on
   CI. The claim that every macOS cell necessarily differs in host metadata is
   plausible but was not established from inaccessible runner logs. The ruff fix
   is needed for `ci.yml`, not logically for parity.yml. Uncommitted fixes are not
   accepted as sufficient.

Non-blocking defects / observations (read-only; not edited):

4. **`ci.yml` coverage gap**: matrix is `ubuntu-latest` × `["3.11","3.12","3.13"]`
   — no 3.14 and no macOS, while `pyproject.toml` declares `requires-python =
   ">=3.11"` (open-ended) and parity.yml treats 3.14 as a supported target. The
   full test suite therefore never runs on 3.14 or macOS; only the parity subset
   does (when it runs at all).
   Classification: **non-blocking for criterion 13** (ci.yml is explicitly
   unchanged in source plan §3.2).
5. **`rust=0` fallback *is* asserted; the native opt-in case is not.**
   ~~Nothing asserts the loader actually chose the Python backend.~~
   **CORRECTED** (see the correction note below): `parity.yml:94-97` runs
   `tests/test_loader_pipeline_parity.py` in every cell, and
   `test_non_opt_in_values_always_fallback` (`:243-255`) explicitly asserts, in a
   subprocess, that `0` (and `unset`/`foo`) select `backend == "python-fallback"`
   and `using_rust() is False`; `test_framed_bytes_match_golden_for_every_case_and_payload`
   (`:303`) validates the framed bytes for that same subprocess case. So a loader
   that ignored `MEMDIO_USE_RUST=0` would fail these tests, not stay green
   (provided `Parity pytest` actually runs and succeeds; it was skipped in the
   only existing run).
   The remaining, narrower gap is on the **opt-in** side:
   `test_opt_in_values_use_native_when_available` (`:258-270`) permits fallback
   even when native is expected, so no test proves the loader actually *selected*
   Rust in a native-present opt-in case and validates the frame there. This is a
   source-plan P5-E evidence gap, not a criterion 13 failure.
   Classification (review §Classification): **incorrect as written; corrected**.
6. **`junit.xml` is uploaded but never produced** (`parity.yml:131-133`); no step
   passes `--junitxml`. `upload-artifact@v4` defaults to `if-no-files-found: warn`,
   so this is a warning, not a failure (confirmed: the step succeeded 16/16 even
   with pytest skipped).
   Classification: **non-blocking for criterion 13, but a source-plan artifact
   conformance gap** (configure `--junitxml` + captured logs, or document an
   authorized alternative).
7. **Red-leg gate is a weak assertion**: `test "$rc" -ne 0` (`parity.yml:114`)
   accepts any nonzero pytest exit, including a collection/import error unrelated
   to the missing native extension.
   Classification: **blocking for R5 / the Phase 5 gate** (a reproduced
   missing-`numpy` collection error gives exit 4 and passes this condition, so the
   gate is not proven), though it could satisfy the narrow green-job wording.
8. **No `concurrency:` group** on parity.yml (`push` + `pull_request` +
   `workflow_dispatch`), so duplicate runs can overlap; `pytest`/`pip` versions
   are unpinned, so a runner-side pytest upgrade can flip green→red with no repo
   change.
   Classification: **non-blocking hardening** (not required by criterion 13).
9. **rust.yml `cargo test` is Ubuntu-only** (4 python versions); only wheel builds
   cover macOS. Acceptable if intentional, but worth stating in the criterion.
   Classification: **non-blocking for literal criterion 13** (distinct from the
   source plan's required cargo step in parity jobs).
10. **Logs are not retrievable via public API** (403). Any future criterion proof
    that needs per-step logs requires a token; the jobs endpoint (step conclusions)
    does not.
    Classification: **non-blocking** if sufficient evidence is otherwise
    accessible (the 403 is an access limitation, not a test outcome).

## 7. What it takes to satisfy criterion 13

1. Commit and push `memdio-rs/tests/gen_parity_goldens.py` (stable-document +
   token comparison) and the two ruff-fixed test files.
2. Trigger `parity.yml` (`workflow_dispatch`) and confirm 16/16 jobs success,
   including `Parity pytest`.
3. Capture the equivalent of `gh run list --workflow=parity.yml --limit 1` via
   the REST API (as in §4) as evidence.
4. Optional hardening: add a native-present opt-in test that asserts the loader
   actually selected `rust` and validates the frame there (the rust=0 fallback is
   already covered, see §6 item 5); add 3.14/macOS to ci.yml; emit `junit.xml`
   (or captured logs) or drop the upload; add a `concurrency` group.
5. Make the red-leg gate prove the *reason* (missing native → `NativeExtensionRequired`),
   not any nonzero exit (see §6 item 7).

---

## Correction note (session 23)

This audit was reviewed in `plans/review-phase5-ci-workflow-s23.md`
(verdict: CHANGES_REQUESTED). Corrections applied here from that review:

- **Item 5 was factually overstated and is corrected** (§6 item 5): the existing
  per-cell loader subprocess tests (`test_non_opt_in_values_always_fallback`,
  `:243-255`) *do* assert rust=0 Python fallback, and the framed-byte test covers
  that subprocess. The remaining gap is only the native opt-in selection. The old
  recommendation ("assert the selected backend in `rust=0` cells") is replaced by
  the narrower opt-in recommendation.
- **Each item now carries the review's classification**: 1–3 blocking (with
  qualification), 4 non-blocking, 5 corrected, 6 non-blocking but artifact
  conformance gap, 7 blocking for R5, 8–10 non-blocking hardening.
- **Items 2 and 5 (source-plan conformance) in that review** are recorded as gaps,
  not criterion 13 failures: the parity job has no `cargo test --test byte_parity`
  step and produces no JUnit/diagnostic logs, and the CI native locator does not
  search the active interpreter's installed package (`tests/_parity_native.py:84-107`).
- **Scope caveat** (unchanged): a green criterion 13 alone is not Phase 5 exit;
  local criteria 1–12, 14–16 and remote-host gates remain open. Hosted macOS CI is
  not Mac Mini evidence.

## Reproduce this audit

```bash
curl -s "https://api.github.com/repos/azhar0406/memdio/actions/workflows/parity.yml/runs?per_page=1"
curl -s "https://api.github.com/repos/azhar0406/memdio/actions/runs/49016910869/jobs?per_page=100"
uv run python memdio-rs/tests/gen_parity_goldens.py --check
```

## Correction note (session 23, second pass)

Re-verification against the live tree confirmed the first-pass corrections are in
place and complete:

- **Item 5** (§6): residual text matches review item 4 — the subprocess assertions at
  `:243-255` are cited correctly; the remaining gap is limited to the native opt-in
  case. No further change.
- **Per-item classification** (§6 items 1–10): all match review §Classification of
  audit items (1–3 blocking with qualification; 4 non-blocking; 5 corrected; 6
  non-blocking artifact-conformance gap; 7 blocking for R5; 8–10 non-blocking
  hardening).
- **§7**: recommendation 4 already narrows the item-5 action to the opt-in case and
  adds the red-leg reason proof (item 7). No further change.
- **Correction note (session 23)** above references the review and records the
  source-plan conformance gaps (parity-job `cargo test --test byte_parity` absent;
  no JUnit/captured logs; native locator `tests/_parity_native.py:84-107` does not
  search the active interpreter's installed package).
- **Factual test citations re-checked in code:** `test_non_opt_in_values_always_fallback`
  is `tests/test_loader_pipeline_parity.py:243-255`; `test_opt_in_values_use_native_when_available`
  is `:258-270`; `test_framed_bytes_match_golden_for_every_case_and_payload` is `:303`.
