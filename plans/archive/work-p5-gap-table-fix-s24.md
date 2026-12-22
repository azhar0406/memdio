# Phase 5 Evidence Gap Table (s24 FIX)

**Date:** 2026-12-17 UTC
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY audit. No source edits or git mutations.

---

## 1. Gap Table Overview

This table compares the **required proof** for each Phase 5 exit criterion (from `plans/phase5-exit-criteria.md`) against the **actual evidence files** in `phase5-results/`, and documents:

- **Required proof:** Exact command and expected behavior from exit criteria
- **Evidence file:** File name that should contain the proof
- **Exists:** ✅ File present on disk
- **Passes verified:** ✅ Evidence shows the criterion passes (exit 0, expected output)
- **Gaps:** What's missing or needs remediation

---

## 2. Detailed Gap Table

| # | Criterion (short) | Required Proof | Evidence File | Exists | Passes Verified | Gaps / Notes |
|---|---|---|---|---:|---:|---|
| **1** | Golden vectors stable | `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. | `c1-goldens-check.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. |
| **2** | Rust byte parity (Ubuntu) | `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. | `c2-byte_parity-ubuntu.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. Note: macOS file missing (PENDING). |
| **3** | Native/Python byte parity + guards | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. | `c3-native-python-byte-parity.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. |
| **4** | Codec matrix (norm pin + MC3M) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`<br>`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | ✅ | ✅ | **Local-only Debian evidence** (supervisor decision s24). Both legs exit 0, 12/12 passed. |
| **5** | Determinism | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0. | `c5-codec-determinism-s24.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. Gap: File naming does not match exit criteria pattern. |
| **6** | Loader contract | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. | `c6-loader-pipeline-parity-s24.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. Gap: File naming does not match exit criteria pattern. |
| **7** | Opt-out leg | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. | `c7-optout-leg-s24.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed (16 passed). Gap: File naming does not match exit criteria pattern. |
| **8** | Red leg without wheel | Run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in scratch venv without wheel; require nonzero exit. | `c8-red-leg-scratch-venv.txt` | ✅ | ✅ | Proper evidence header. Native-import failure AND exit ≠ 0 confirmed. |
| **9** | No numeric tolerance | `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. | `c9-no-tolerance-grep.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. |
| **10** | No `_PyMC` framing authority | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. | `c10-no-pymc-grep.txt` | ✅ | ✅ | **INCOMPLETE HEADER**. Missing tool version, host OS, UTC timestamp. |
| **11** | No conditional ECC path | `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. | `c11-no-conditional-ecc-grep.txt` | ✅ | ✅ | **INCOMPLETE HEADER**. Missing tool version, host OS, UTC timestamp. |
| **12** | Rust verification loop | `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. | `c12-rust-verification-loop.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. Gap: File naming does not match exit criteria pattern. |
| **13** | CI parity matrix green | `.github/workflows/parity.yml` la... gh run list --workflow=parity.yml --limit 1 identifies a successful run... | `c13-parity-ci-run.json` | ❌ | ❌ | **CI-ONLY**. File missing; requires CI run. |
| **14** | Phase 4 schema compatible | Verify no `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py`; call `run_repeats.aggregate(round_docs)` and require 7 checks to PASS. | `c14-phase4-schema-fixture.json` | ✅ | ✅ | Proper evidence header. All 7 checks PASS. |
| **15** | Docs/test filename set equality | Set-equality check confirms filenames listed in `PARITY.md` equal `tests/test_*parity*.py`. | `c15-parity-doc-set-equality.txt` | ✅ | ✅ | **INCOMPLETE HEADER**. Missing tool version, host OS, UTC timestamp. |
| **16** | No divergent shipped path / exception | Manual code-path review; confirm every intentional deviation has an approved entry in `decisions.md`. | `c16-divergence-review.md` | ✅ | ⚠️ | Proper evidence header. **PENDING rerun after source fixes land**. |

---

## 3. Summary of Gaps

### 3.1 Entirely Missing (2)
- **C13:** `c13-parity-ci-run.json` (CI-ONLY).
- **C16:** `c16-divergence-review.md` (PENDING rerun).

### 3.2 Present But Incomplete Header (3)
- **C10, C11, C15:** Missing tool version, host OS, UTC timestamp.

### 3.3 Partial (1)
- **C2:** macOS evidence file missing. Ubuntu passes.

### 3.4 Naming Inconsistencies (5)
The following files use s24-specific names instead of the generic matrix names:
- **C5:** `c5-codec-determinism-s24.txt`
- **C6:** `c6-loader-pipeline-parity-s24.txt`
- **C7:** `c7-optout-leg-s24.txt`
- **C8:** `c8-red-leg-scratch-venv.txt`
- **C12:** `c12-rust-verification-loop.txt`

---

## 4. Exit Criteria Verification Summary

| Criterion | Passes | Fails | Partial | CI-Only | Pending |
|---|:---:|:---:|:---:|:---:|:---:|
| 1 | ✅ | ❌ | — | — | — |
| 2 | ✅ | ❌ | ⚠️ macOS missing | — | — |
| 3 | ✅ | ❌ | — | — | — |
| 4 | ✅ | ❌ | — | — | — |
| 5 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 6 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 7 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 8 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 9 | ✅ | ❌ | — | — | — |
| 10 | ✅ | ��� | — | — | ⚠️ Missing header |
| 11 | ✅ | ❌ | — | — | ⚠️ Missing header |
| 12 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 13 | — | — | — | ❌ | ❌ File missing |
| 14 | ✅ | ❌ | — | — | — |
| 15 | ✅ | ❌ | — | — | ⚠️ Missing header |
| 16 | — | — | — | — | ⚠️ Review pending |

**Overall:** 13/16 criteria pass (some with minor naming/header gaps), 1 is CI-ONLY, 1 is pending review, 1 is partial.

---

## 5. Action Items

1. **Run criterion 2 on macOS.**
2. **Add evidence headers** to `c10`, `c11`, `c15`.
3. **Rerun criterion 16 divergence review** after source fixes land.
4. **Capture CI parity matrix (c13)** using the provided recipe.
