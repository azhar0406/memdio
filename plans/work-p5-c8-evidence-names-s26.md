# P5 C8 EVIDENCE NAMES (s26, read-only)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ HEAD `e1b9066` (files tracked at `dfdef82`)
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** List the C8 evidence file names and record sizes.

---

## 1. Criterion 8

From `plans/phase5-exit-criteria.md` line 12:

> **8. Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**

## 2. C8 evidence files (present in `phase5-results/`)

| File | Size (bytes) | Lines | sha256 | mtime | git status | git tracked |
|---|---|---|---|---|---|---|
| `phase5-results/c8-native-green-run.txt` | 1,212 B | 11 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | 2026-12-17 03:35 | clean | ✅ added in `dfdef82` |
| `phase5-results/c8-red-leg-scratch-venv.txt` | 35,134 B | 634 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | 2026-12-17 03:45 | clean | ✅ added in `dfdef82` |

Total: 2 files, 36,346 bytes, 645 lines.

## 3. Content summary

### `c8-native-green-run.txt` (11 lines, green leg — successful native run)
- Header/command: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py`
- UTC 2026-12-17T03:34:42Z · `81 passed in 38.12s` · `exit: 0`
- Comment: `--- successful native run (memdio_rs wheel installed) ---`

### `c8-red-leg-scratch-venv.txt` (634 lines, red leg — absent native extension)
- Header/command (red leg): `MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` (and the single-test variant `...::test_zlib_stream_c0_c5`)
- Setup: scratch repo `/tmp/opencode/p5-c8-rerun-repo` (no `.venv`/`memdio-rs/target`/`*.so`), scratch venv `/tmp/opencode/p5-c8-rerun-venv` (python3 -m venv --clear, pip install pytest numpy reedsolo)
- Environment isolation: `env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1`
- Scratch interpreter: Python 3.11.2, pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0
- Host: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
- Captured working tree: `M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py` (pre-existing at capture time, HEAD `64fae9b`)
- Tail (verdict block): `grep_PASS red-full.log :: NativeExtensionRequired`, `grep_PASS red-full.log :: compiled memdio_rs_native extension not found`, `grep_PASS red-full.log :: ERROR at setup of test_zlib_stream_c0_c5` (same PASS pattern for `red-single.log`); `grep_PASS neg.log :: skipped`; `grep_PASS green.log :: 11 passed`; `forbidden_ABSENT` for forbidden patterns across red-full/red-single/neg/green legs
- UTC header 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z)

The pair is the criterion-8 proof: red leg retains nonzero exit / extension-not-found evidence alongside the successful native green run.

## 4. Bottom line

- `c8-native-green-run.txt`: 1,212 B / 11 lines / sha256 `49e12730…`
- `c8-red-leg-scratch-venv.txt`: 35,134 B / 634 lines / sha256 `c2c29cfb…`
- Both tracked by git at `dfdef82`, clean, unchanged since 2026-12-17 03:35/03:45.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c8-evidence-names-s26.md` (this file).*
