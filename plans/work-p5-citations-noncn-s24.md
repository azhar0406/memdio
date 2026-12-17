# Phase 5 Non-cN Citation Audit (s24)

This document identifies all evidence paths cited in the exit criteria and gap table that are NOT standard "cN-token" evidence files.

| Path / Item | Exists | Exit Code / Marker |
|---|---:|---|
| `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest` | ❌ | N/A |
| `.github/workflows/parity.yml` | ✅ | echo "red-leg pytest exit code: $rc" | tee -a "$LOG_DIR/red-leg.log" |
| `PARITY.md` | ✅ | - `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` → exit 0 |
| `decisions.md` | ✅ | The exit-criterion-9 zero-tolerance grep runs on its verbatim file set only (`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`). `tests/test_rust_dsp_cross_language.py` is OUT of criterion-9 scope entirely — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, and no allowlist filter is needed because the file is never scanned. Rationale: reviewer A2 finding 6. The scoping is implemented in scripts/phase5_verify.sh and stated in plans/phase5-exit-criteria.md. |
| `memdio-rs/bench` | ✅ | DIR (List below) |
| `memdio-rs/bench/run_repeats.py` | ✅ | * **pure functions** (statistics, seeding, ordering, aggregation, exit-code |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | ✅ | "exit_code": 1 |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | ✅ | "exit_code": 1 |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | ✅ | "exit_code": 1 |
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | ✅ | "exit_code": 1 |
| `phase5-results/` | ✅ | DIR (List below) |
| `plans/phase5-exit-criteria.md` | ✅ | 4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.** |
| `postfix-timing-mac-short-r01..r05.json` | ❌ | N/A |
| `tests/test_*parity*.py` | ❌ | N/A |
| `tests/test_rust_dsp_cross_language.py` | ✅ | N/A |

## Directory Contents

### `memdio-rs/bench`
- __pycache__
- agent37_repeat_runner.sh
- benchmark.rs
- collect_attestation.py
- compose_parity.py
- mac_repeat_runner.sh
- results_to_claims.py
- run_bench.py
- run_repeats.py
- stats_reference.py
- test_compose_parity.py
- test_results_to_claims.py
- test_run_bench.py
- test_run_repeats.py
- test_stats_crosscheck.py
- test_stats_reference.py
- test_verify_manifest.py
- verify_manifest.py

### `phase5-results/`
- INDEX.md
- audit_index.py
- audit_index_fix.py
- c1-goldens-check-final-s24.txt
- c1-goldens-check-s24.txt
- c1-goldens-check.txt
- c10-no-pymc-grep.txt
- c11-no-conditional-ecc-grep.txt
- c12-raw-clippy.txt
- c12-raw-extra.txt
- c12-raw-final-s23
- c12-raw-final-s23-retry2
- c12-raw-final-s24
- c12-raw-final-s24-fix
- c12-raw-final-s24-fix2
- c12-raw-final-s24-toolchain-fix
- c12-raw-fmt.txt
- c12-raw-machete-deny.txt
- c12-raw-test.txt
- c12-raw-versions.txt
- c12-rust-verification-loop-pre-toolchain-fix-s24.txt
- c12-rust-verification-loop.txt
- c14-phase4-schema-fixture.json
- c15-parity-doc-set-equality.txt
- c16-divergence-review.md
- c2-byte-parity-final-s24.txt
- c2-byte-parity-s24.txt
- c2-byte_parity-ubuntu.txt
- c3-native-python-byte-parity-final-s24.txt
- c3-native-python-byte-parity-s24.txt
- c3-native-python-byte-parity.txt
- c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
- c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
- c5-codec-determinism-s24.txt
- c6-loader-pipeline-parity-s24.txt
- c7-optout-leg-s24.txt
- c8-native-green-run.txt
- c8-red-leg-scratch-venv.txt
- c9-no-tolerance-grep.txt
- local-evidence.md
- source-snapshot-final-s24
- source-snapshot-s24
- source-snapshot-s24-provenance-amendment-01.json
- source-snapshot-s24-provenance-amendment-01.sha256
- source-snapshot-s24-verify-v2.py
