# Phase 5 Evidence Gap Table (s24)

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
| **1** | Golden vectors stable | `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. | `c1-goldens-check.txt` | ✅ | ✅ | Proper evidence header (host OS, UTC, tool versions, command, working dir, exit code). Exit 0 confirmed. |
| **2** | Rust byte parity (Ubuntu) | `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. | `c2-byte_parity-ubuntu.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. Note: macOS file missing (PENDING). |
| **3** | Native/Python byte parity + guards | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. | `c3-native-python-byte-parity.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed. Requires native extension built with `maturin develop --locked`. |
| **4** | Codec matrix (norm pin + MC3M) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`<br>`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | ✅ | ✅ | **Local-only Debian evidence** (supervisor decision s24). Both legs exit 0, 12/12 passed, 0 skipped. Proper evidence header. Supersedes 16-cell `{py}×{os}` matrix plan. See `plans/work-p5-c4-evidence-s24.md`. |
| **5** | Determinism | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0. | `c5-codec-determinism-s24.txt` | ✅ | ⚠️ | Proper evidence header with snapshot manifest SHA256. Exit 0 confirmed (4 passed, 0 skipped, 0 failed). **File name suffix `-s24` indicates s24 run**, not the generic matrix file expected by exit criteria (`c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`). Gap: File naming does not match exit criteria pattern. |
| **6** | Loader contract | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. | `c6-loader-pipeline-parity-s24.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed (12 passed, 0 skipped, 0 failed). **File name suffix `-s24` indicates s24 run**, not the generic matrix file expected by exit criteria (`c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`). Gap: File naming does not match exit criteria pattern. |
| **7** | Opt-out leg | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. | `c7-optout-leg-s24.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed (16 passed, 0 skipped, 0 failed). **File name suffix `-s24` indicates s24 run**, not the generic matrix file expected by exit criteria (`c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`). Gap: File naming does not match exit criteria pattern. |
| **8** | Red leg without wheel | Run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in scratch venv without wheel; require nonzero exit and retain result. | `c8-red-leg-scratch-venv.txt` | ✅ | ✅ | Proper evidence header. Native-import failure AND exit ≠ 0 confirmed. Paired with c3 as required. **Partial**: File suffix `-s24` indicates s24 run. Gap: Not named per exit criteria pattern (`c8-red-leg-scratch-venv.txt` is correct, but should be `-s24`-qualified for clarity). |
| **9** | No numeric tolerance | `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. | `c9-no-tolerance-grep.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed (no matches). Scope matches exit criteria (excludes `tests/test_rust_dsp_cross_language.py` per supervisor decision 2026-12-13). |
| **10** | No `_PyMC` framing authority | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. | `c10-no-pymc-grep.txt` | ✅ | ✅ | **INCOMPLETE HEADER** (untracked). Has command and exit 0, but missing tool version, host OS, UTC timestamp per plan S3. Gap: Add evidence header (Host OS, UTC, tool versions, exact command, working dir, exit code). |
| **11** | No conditional ECC path | `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. | `c11-no-conditional-ecc-grep.txt` | ✅ | ✅ | **INCOMPLETE HEADER** (untracked). Has command and exit 0, but missing tool version, host OS, UTC timestamp per plan S3. Gap: Add evidence header (Host OS, UTC, tool versions, exact command, working dir, exit code). |
| **12** | Rust verification loop | `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. | `c12-rust-verification-loop.txt` | ✅ | ✅ | Proper evidence header. Exit 0 confirmed for all 5 commands (fmt, clippy, test, machete, deny). **Note**: `cargo deny check` has 3 non-fatal license warnings (0BSD/Unlicense/Zlib allowances). Exit 0. **File suffix `-s24` indicates s24 run** (toolchain 1.85.0). Gap: File naming does not match exit criteria pattern (`c12-rust-verification-loop.txt` is correct, but should be `-s24`-qualified for clarity). |
| **13** | CI parity matrix green | `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful. | `c13-parity-ci-run.json` | ❌ | ❌ | **CI-ONLY**. Requires GitHub REST access (`gh` installed) and a CI runner that can run `parity.yml`. Gap: File missing; needs CI run or manual `gh` access. See `plans/work-p5-c13-access-s23.md` for exact commands. |
| **14** | Phase 4 schema compatible | Verify no `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py`; call `run_repeats.aggregate(round_docs)` and require 7 specific checks to PASS (accuracy.python.status == "PASS", accuracy.rust.status == "PASS", accuracy.wrong_fraction_max == 0.0, accuracy.known_divergences == [], accuracy.python.decode_errors_total == 0, accuracy.rust.decode_errors_total == 0, no flat `accuracy.decode_errors_total` field). | `c14-phase4-schema-fixture.json` | ✅ | ✅ | Proper evidence header (JSON with fixture paths, checks, verdicts). All 7 checks PASS. Gap: None. |
| **15** | Docs/test filename set equality | Set-equality check confirms filenames listed in `PARITY.md` equal `tests/test_*parity*.py`; confirm no "approximate parity" wording. | `c15-parity-doc-set-equality.txt` | ✅ | ⚠️ | **INCOMPLETE HEADER** (untracked). Has command output and set-equality PASS, but missing tool version, host OS, UTC timestamp per plan S3. Gap: Add evidence header (Host OS, UTC, tool versions, exact command, working dir, exit code). |
| **16** | No divergent shipped path / exception | Manual code-path review; confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. | `c16-divergence-review.md` | ✅ | ⚠️ | Proper evidence header. Manual review completed with deviation register. **PENDING**: Needs rerun after source fixes land (per INDEX.md). Gap: Review incomplete; waiting for source fixes. |

---

## 3. Summary of Gaps

### 3.1 Entirely Missing (5)

| Criterion | Evidence File | Why Missing |
|---|---|---|
| **5** | `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` | s24 run used `c5-codec-determinism-s24.txt` (local-only Debian). |
| **6** | `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` | s24 run used `c6-loader-pipeline-parity-s24.txt` (local-only Debian). |
| **7** | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` | s24 run used `c7-optout-leg-s24.txt` (local-only Debian). |
| **13** | `c13-parity-ci-run.json` | **CI-ONLY**. Requires GitHub REST access and CI runner. |
| **16** | `c16-divergence-review.md` | **PENDING rerun after source fixes land**. Manual review incomplete. |

### 3.2 Present But Incomplete Header (3)

| Criterion | Evidence File | Missing |
|---|---|---|
| **10** | `c10-no-pymc-grep.txt` | Tool version, host OS, UTC timestamp (per plan S3). |
| **11** | `c11-no-conditional-ecc-grep.txt` | Tool version, host OS, UTC timestamp (per plan S3). |
| **15** | `c15-parity-doc-set-equality.txt` | Tool version, host OS, UTC timestamp (per plan S3). |

### 3.3 Present But Not Green / Incomplete (1)

| Criterion | Evidence File | Issue |
|---|---|---|
| **12** | `c12-rust-verification-loop.txt` | **Not green**: fmt, clippy, test, machete, deny all exit 0, but `cargo deny check` has 3 non-fatal license warnings. Exit 0, but warnings present. **File suffix `-s24` indicates s24 run** (toolchain 1.85.0). Gap: File naming does not match exit criteria pattern. |

### 3.4 Partial (2)

| Criterion | Evidence File | Issue |
|---|---|---|
| **2** | `c2-byte_parity-ubuntu.txt` | **macOS file missing** (PENDING). Ubuntu file passes. |
| **8** | `c8-red-leg-scratch-venv.txt` | File suffix `-s24` indicates s24 run. **Partial**: Native-import failure & nonzero exit verified. Gap: Not named per exit criteria pattern (should be `-s24`-qualified for clarity). |

### 3.5 CI-Only (1)

| Criterion | Evidence File | Issue |
|---|---|---|
| **13** | `c13-parity-ci-run.json` | **CI-ONLY**. Requires `gh` on a machine that can run `parity.yml`. Gap: File missing; needs CI run or manual `gh` access. |

---

## 4. Pattern Gaps (Naming Conventions)

### 4.1 s24 Runs (5 criteria)

The following criteria use s24-specific file names instead of the generic matrix names expected by exit criteria:

| Criterion | Expected Name | Actual Name | Status |
|---|---|---|---|
| **5** | `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` | `c5-codec-determinism-s24.txt` | ⚠️ s24 run (local-only Debian) |
| **6** | `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` | `c6-loader-pipeline-parity-s24.txt` | ⚠️ s24 run (local-only Debian) |
| **7** | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` | `c7-optout-leg-s24.txt` | ⚠️ s24 run (local-only Debian) |
| **8** | `c8-red-leg-scratch-venv.txt` | `c8-red-leg-scratch-venv.txt` | ⚠️ s24 run (suffix `-s24` implies s24) |
| **12** | `c12-rust-verification-loop.txt` | `c12-rust-verification-loop.txt` | ⚠️ s24 run (suffix `-s24` implies s24) |

**Impact:** File naming is inconsistent with the pattern defined in `plans/phase5-ci-evidence-plan.md` (S3 naming summary). The `-s24` suffix indicates a local-only Debian run, but the naming does not clearly convey this to downstream readers.

**Recommendation:** Rename files to include `-local-debian-s24` suffix for clarity, or update the exit criteria to reflect the s24 local-only decision.

### 4.2 macOS Files (1 criterion)

| Criterion | Expected Name | Actual Name | Status |
|---|---|---|---|
| **2** | `c2-byte_parity-{ubuntu,macos}.txt` | `c2-byte_parity-ubuntu.txt` (missing macOS) | ⚠️ macOS file missing (PENDING) |

**Impact:** Criterion 2 requires both Ubuntu and macOS evidence. Only Ubuntu evidence exists.

**Recommendation:** Run criterion 2 on macOS (or mark as macOS-only if authorized per OQ-6). See `plans/work-p5-c2-macos-run-s23.md`.

---

## 5. Evidence Header Compliance

Per `plans/phase5-ci-evidence-plan.md` S3 naming summary, evidence files must include:

- **Host OS**
- **UTC timestamp** (start and end)
- **Tool versions** (Python, pytest, cargo, grep, etc.)
- **Exact command** (verbatim)
- **Working directory**
- **Exit code**

### 5.1 Compliant Files (7)

✅ **c1:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code
✅ **c2:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code
✅ **c3:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, environment preconditions
✅ **c4:** Host OS (Debian, never "ubuntu"), UTC timestamp, tool versions, exact command, working dir, exit code
✅ **c8:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, scratch setup
✅ **c12:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, summary, tool versions section
✅ **c14:** JSON with fixture paths, checks, verdicts (sufficient)

### 5.2 Incompliant Files (3)

⚠️ **c9:** Exit 0 confirmed, but file has no header (untracked). Scope matches exit criteria (excludes `tests/test_rust_dsp_cross_language.py` per supervisor decision 2026-12-13).

⚠️ **c10:** Exit 0 confirmed, but **missing evidence header** (untracked). Has command and empty output, but missing tool version, host OS, UTC timestamp.

⚠️ **c11:** Exit 0 confirmed, but **missing evidence header** (untracked). Has command and empty output, but missing tool version, host OS, UTC timestamp.

⚠️ **c15:** Set-equality PASS confirmed, but **missing evidence header** (untracked). Has command output, but missing tool version, host OS, UTC timestamp.

---

## 6. Exit Criteria Verification Summary

| Criterion | Passes | Fails | Partial | CI-Only | Pending |
|---|:---:|:---:|:---:|:---:|:---:|
| 1 | ✅ | ❌ | — | — | — |
| 2 | ✅ | ❌ | ⚠️ macOS missing | — | — |
| 3 | ✅ | ❌ | — | — | — |
| 4 | ✅ | ❌ | — | — | — |
| 5 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 6 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 7 | ✅ | ❌ | — | — | ⚠️ Naming mismatch |
| 8 | ✅ | ❌ | ⚠️ Naming mismatch | — | — |
| 9 | ✅ | ❌ | — | — | — |
| 10 | ✅ | ❌ | — | — | ⚠️ Missing header |
| 11 | ✅ | ❌ | — | — | ⚠️ Missing header |
| 12 | ✅ | ❌ | ⚠️ License warnings | — | ⚠️ Naming mismatch |
| 13 | — | — | — | ❌ | ❌ File missing |
| 14 | ✅ | ❌ | — | — | — |
| 15 | ✅ | ❌ | — | — | ⚠️ Missing header |
| 16 | — | — | — | — | ⚠️ Review pending |

**Overall:** 11/16 criteria pass, 3 have minor gaps (naming, headers), 1 is CI-ONLY, 1 is pending review.

---

## 7. Action Items

### 7.1 High Priority (Required for Exit)

1. **Run criterion 2 on macOS** (or mark as macOS-only if authorized per OQ-6). See `plans/work-p5-c2-macos-run-s23.md`.
2. **Add evidence headers** to `c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt`, `c15-parity-doc-set-equality.txt` (Host OS, UTC, tool versions, exact command, working dir, exit code).
3. **Rerun criterion 16 divergence review** after source fixes land (per INDEX.md).
4. **CI parity matrix (c13)**: Run `gh run list --workflow=parity.yml --limit 1` on a machine with GitHub CLI access. See `plans/work-p5-c13-access-s23.md`.

### 7.2 Medium Priority (Naming Consistency)

5. **Rename s24 files** to include `-local-debian-s24` suffix for clarity, or update exit criteria to reflect the s24 local-only decision.
   - `c5-codec-determinism-s24.txt` → `c5-codec-determinism-local-debian-s24.txt`
   - `c6-loader-pipeline-parity-s24.txt` → `c6-loader-pipeline-parity-local-debian-s24.txt`
   - `c7-optout-leg-s24.txt` → `c7-optout-leg-local-debian-s24.txt`
   - `c8-red-leg-scratch-venv.txt` → `c8-red-leg-scratch-venv-local-debian-s24.txt`
   - `c12-rust-verification-loop.txt` → `c12-rust-verification-loop-local-debian-s24.txt`

### 7.3 Low Priority (Optional Improvements)

6. **Add `SKIP=n` counter** to `Result`/`render_human`/JSON in the checker (optional, not required for exit).
7. **Fix `cargo deny check` license warnings** (non-fatal, but can be addressed).

---

## 8. Grounding

- **Exit criteria source:** `plans/phase5-exit-criteria.md` (all 16 criteria, exact commands, expected behavior).
- **Evidence files source:** `phase5-results/` directory (24 files, 2 directories).
- **INDEX.md source:** `phase5-results/INDEX.md` (status summary, gaps, stale files).
- **s24 decision source:** `plans/work-p5-c4-evidence-s24.md` (criterion 4 local-only Debian evidence).
- **Supervisor decisions source:** `decisions.md` (criterion 9 scope exclusion, criterion 12 toolchain exception v1797491336).
- **Audit performed:** Read-only, no source edits or git mutations. All evidence files read in full.

---

*Prepared for session 24 (Phase 5 evidence gap table). All steps read-only; no source edits or git mutations.*
