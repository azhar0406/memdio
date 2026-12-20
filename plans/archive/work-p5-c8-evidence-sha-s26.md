# P5 C8 EVIDENCE SHA256 (s26, read-only)

**Date:** 2026-12-17 (UTC 14:10) · **Branch:** `phase5-parity` @ HEAD `e1b9066`
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** Record sha256 of the two C8 evidence files.

---

## 1. Criterion 8

From `plans/phase5-exit-criteria.md` line 12:

> **8. Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**

The two C8 evidence files are `c8-native-green-run.txt` (successful native run) and `c8-red-leg-scratch-venv.txt` (red leg in scratch venv without the wheel).

## 2. Verified facts (2026-12-17, read-only)

| Check | `c8-native-green-run.txt` | `c8-red-leg-scratch-venv.txt` |
|---|---|---|
| Size | **1,212 bytes** | **35,134 bytes** |
| Lines | **11** | **634** |
| sha256 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| mtime | 2026-12-17 03:35 | 2026-12-17 03:45 |
| git log (last commit) | `dfdef82` (`wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) | `dfdef82` (same) |
| git status | clean (tracked, no modifications) | clean (tracked, no modifications) |

## 3. Content summary

- **Green leg** (`c8-native-green-run.txt`): verbatim capture of `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py`, UTC 2026-12-17T03:34:42Z. `81 passed in 38.12s`, `exit: 0`.
- **Red leg** (`c8-red-leg-scratch-venv.txt`): P5-C8-RERUN controlled red leg in `/tmp/opencode/p5-c8-rerun-venv` (scratch venv, no `memdio_rs` wheel), capture started 2026-12-17T03:44:22Z, HEAD `64fae9b`, working tree with pre-existing modifications (`scripts/phase5_verify.sh`, `tests/_parity_native.py`, `tests/test_native_python_byte_parity.py` — provenance noted in the file; live tree is now `e1b9066`). Negative control (flag unset) exits 0 with skip; paired green control (`repo .venv`) passes (`11 passed`); red legs (full and single test) exit 1 with `NativeExtensionRequired` / `compiled memdio_rs_native extension not found` / `ERROR at setup of test_zlib_stream_c0_c5`; end-of-file summary: `red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0`.

## 4. Bottom line

| File | sha256 |
|---|---|
| `phase5-results/c8-native-green-run.txt` | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| `phase5-results/c8-red-leg-scratch-venv.txt` | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |

Both tracked and clean at `dfdef82` (s24 freeze; captured at HEAD `64fae9b`). Criterion 8 evidence complete.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c8-evidence-sha-s26.md` (this file).*
