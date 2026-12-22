# WORK — P5 C13 artifact download checklist (session 24)

**Task:** exact artifact download checklist for the required C13 evidence, from `.github/workflows/parity.yml` and `plans/work-p5-c13-capture-acceptance-fix-s24.md` (A1-A14).
**Mode:** READ-ONLY. No GitHub query, no credential, no download, no edit of checked documents, no Git mutation.
**Date:** 2026-12-17 · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Workflow facts (observed in the local parity.yml)

| Item | Value |
|---|---|
| Workflow / job | `Parity` / id `parity` |
| Job display name | `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}` |
| Matrix | `os` {ubuntu-latest, macos-latest} × `python-version` {3.11, 3.12, 3.13, 3.14} × `rust` {0, 1} = **16** |
| Required artifact (always) | `Upload test results and logs` (`if: always()`): name `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`, paths `junit.xml` and `pytest-logs/`, `retention-days: 7` |
| Failure-only artifact | `Upload artifacts on failure` (`if: failure()`): name `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`, paths `tests/parity_vectors/` and `pytest-logs/`, `retention-days: 7` |
| JUnit producer | only the `Parity pytest` step: `--junitxml="$PWD/junit.xml"` |
| Red-leg JUnit | separate `pytest-logs/red-leg-junit.xml` in the red-leg step (Ubuntu py3.11 rust=0 only) |

This is the local copy; the capture must re-verify the workflow fetched at the selected run SHA (A4).

## 2. Pre-download gates (all must pass before any archive download)

1. **A1** an approved 40-hex `EXPECTED_HEAD_SHA`.
2. **A2** newest `parity.yml` run on `phase5-parity` is completed/success/push at that SHA, complete pagination, no older-run fallback.
3. **A3** jobs from `/actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs`: `total_count == len(jobs) == 16`, unique ids, all matching run id/attempt/SHA, all `completed`/`success`.
4. **A4** workflow-at-SHA contract matches §1.
5. **A7** artifact listing (`GET /actions/runs/<RUN_ID>/artifacts?per_page=100`, complete pagination): exactly one required `junit-*` per cell, no duplicates, `expired == false`, `expires_at` in the future, `workflow_run.id`/`head_sha`/`head_branch` match the run. `workflow_run.run_attempt` is **not** required (it does not exist). `ATTEMPT > 1` is a hard stop.
6. **A8** separately approved read-only `Actions: read` credential plus a successful safe probe of one archive and one raw job-log endpoint; otherwise Stage B is blocked.

After the listing, `N` = number of archives to fetch (16 required + any failure artifacts to inventory). Require API `remaining >= 25 + N` and `>= 20` (A11).

## 3. The 16 required artifacts

`<os>` ∈ {ubuntu-latest, macos-latest}, `<py>` ∈ {3.11, 3.12, 3.13, 3.14}, `<rust>` ∈ {0, 1}. Download each from its `archive_download_url` in the selected-run listing, one unique staging filename each, hash before extraction.

| # | Artifact name | Red-leg files expected |
|---:|---|---|
| 1 | `junit-ubuntu-latest-py3.11-rust0` | **yes** (the only cell with the red leg) |
| 2 | `junit-ubuntu-latest-py3.11-rust1` | no |
| 3 | `junit-ubuntu-latest-py3.12-rust0` | no |
| 4 | `junit-ubuntu-latest-py3.12-rust1` | no |
| 5 | `junit-ubuntu-latest-py3.13-rust0` | no |
| 6 | `junit-ubuntu-latest-py3.13-rust1` | no |
| 7 | `junit-ubuntu-latest-py3.14-rust0` | no |
| 8 | `junit-ubuntu-latest-py3.14-rust1` | no |
| 9 | `junit-macos-latest-py3.11-rust0` | no |
| 10 | `junit-macos-latest-py3.11-rust1` | no |
| 11 | `junit-macos-latest-py3.12-rust0` | no |
| 12 | `junit-macos-latest-py3.12-rust1` | no |
| 13 | `junit-macos-latest-py3.13-rust0` | no |
| 14 | `junit-macos-latest-py3.13-rust1` | no |
| 15 | `junit-macos-latest-py3.14-rust0` | no |
| 16 | `junit-macos-latest-py3.14-rust1` | no |

No extra `junit-*` name is allowed; `parity-failure-*` artifacts, if listed, are supplemental only.

## 4. Per-artifact content checklist (A9)

Extract each archive into a fresh empty `artifacts/<artifact-name>/` with safe ZIP rules (no traversal, absolute paths, symlinks, encryption, duplicates or preexisting targets).

| File | Required |
|---|---|
| `junit.xml` | XML root `testsuite`/`testsuites`; numeric `tests`, `failures`, `errors`, `skipped`; `tests > 0`, `failures == 0`, `errors == 0`, `tests - skipped - failures - errors > 0`; at least one executed testcase for each of `tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`; no testcase for `test_c6_1mib`; no failure/error child |
| `pytest-logs/golden-check.log` | contains `--check OK: no drift`; none of `DRIFT:`, `INVALID JSON:`, `INVALID RUST GOLDENS:`, `--check FAILED` |
| `pytest-logs/rust-byte-parity.log` | `test result: ok.` with `N passed; 0 failed`, `N >= 1`; no `FAILED` |
| `pytest-logs/parity-pytest.log` | pytest summary `N passed` (N > 0), no failed/error, N equals JUnit executed count, skipped (if shown) equals JUnit skipped |
| `pytest-logs/red-leg-locator.log` | cell 1 only: `isolated locator find_extension() -> None` |
| `pytest-logs/red-leg.log` | cell 1 only: `NativeExtensionRequired`, `compiled memdio_rs_native extension not found`, `ERROR at setup of test_zlib_stream_c0_c5`, `red-leg pytest exit code: 1`; no `ERROR collecting`, no `ModuleNotFoundError` |
| `pytest-logs/red-leg-junit.xml` | cell 1 only: parseable, `errors >= 1`, `failures == 0`, `tests >= 1`, error testcase for `test_zlib_stream_c0_c5` |
| `pytest-logs/red-leg-negative-control.log` | cell 1 only: `flag-unset control pytest exit code: 0`, `skipped`; no `ERROR collecting`, no `ModuleNotFoundError` |
| `pytest-logs/red-leg-positive-control.log` | cell 1 only: `native-present control pytest exit code: 0`, `1 passed` |

In the other 15 cells the five red-leg files must be **absent**. Accepting one non-empty log is insufficient: every file above must exist, be readable, be non-empty and pass its checks.

## 5. Raw job logs (not artifacts)

Exactly 16 non-empty raw logs from `GET /actions/jobs/<JOB_ID>/logs`, one per job id, bound to the selected attempt. A derived concatenation of `pytest-logs/` never counts; an HTML/login/error body is a failure. Save as `job-logs/<job>.log`, hash each.

## 6. Recording and post-download checks

For every archive, log file and extracted file record path, byte size and SHA-256 in `artifact-inventory.json`; archive hashes are taken before extraction, extracted hashes separately. Cross-check `requests.jsonl`/`response-sha256.json` entries, artifact IDs/names and job IDs/names. All downloads must finish before the earliest `expires_at`, and a pre-publication recheck must confirm the artifact IDs/names/expiries are unchanged (A13).

## 7. Stop conditions

Missing, expired, malformed, empty, failing or wrong-run artifact; a red-leg file in a non-red-leg cell or missing in cell 1; JUnit all-skipped; budget shortfall; probe failure; hash mismatch; or unchanged-artifact recheck failure → no publication.

## 8. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-artifact-checklist-s24.md` | This checklist (new) |
| `.github/workflows/parity.yml`, `plans/work-p5-c13-capture-acceptance-fix-s24.md` | Read only |

Read-only. No GitHub query, no credential, no download, no Git mutation.
