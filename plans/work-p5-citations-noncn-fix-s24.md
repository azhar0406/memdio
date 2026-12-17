# Phase 5 non-cN citation audit, FIX (s24)

**Task:** fix the unmet headline example in `plans/work-p5-citations-noncn-s24.md` per
`plans/review-p5-citations-noncn-s24.md` (**CHANGES_REQUESTED**): add rows for the four named
PARITY test files (with existence) and `memdio-rs/tests/byte_parity.rs`, keeping every verified
marker and both directory listings.
**Mode:** READ-ONLY. No source edit, no git-mutating command, no benchmark. This is the only write.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.

**Supersedes:** only the table of the audited document. All verified rows are kept verbatim; the two
directory listings (§ "Directory Contents") are unchanged and were re-diffed live by the review.

---

## 1. Added rows (the headline example)

All five files exist on disk (checked with `test -f`, sizes/lines from `stat`/`wc -l`). Markers are
quoted verbatim from the cited file.

| Path / Item | Exists | Exit Code / Marker |
|---|---:|---|
| `tests/test_native_python_byte_parity.py` | ✅ (17,529 B, 436 lines) | `PARITY.md:149` lists it; `PARITY.md:182` `- MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py → exit 0`; `plans/phase5-exit-criteria.md:7` (criterion 3) and `:12` (criterion 8) `Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py exits 0.` |
| `tests/test_codec_parity_matrix.py` | ✅ (22,337 B, 526 lines) | `PARITY.md:151` lists it; `PARITY.md:183` `- MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py → exit 0`; `plans/phase5-exit-criteria.md:8` (criterion 4) `Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py exits 0.` |
| `tests/test_codec_determinism.py` | ✅ (7,668 B, 222 lines) | `PARITY.md:62` `Determinism is tested by tests/test_codec_determinism.py.`; `PARITY.md:150` lists it; `PARITY.md:184` `- MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py → exit 0`; `plans/phase5-exit-criteria.md:9` (criterion 5) |
| `tests/test_loader_pipeline_parity.py` | ✅ (18,049 B, 485 lines) | `PARITY.md:152` lists it; `PARITY.md:185` `- MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py → exit 0`; `plans/phase5-exit-criteria.md:10` (criterion 6) `Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py exits 0.` |
| `memdio-rs/tests/byte_parity.rs` | ✅ (22,600 B, 716 lines) | `plans/phase5-exit-criteria.md:13` (criterion 9) includes it in the grep file set; `decisions.md:162` quotes it in the verbatim criterion-9 file set (`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`) |

---

## 2. Kept rows (verbatim from the audited document)

| Path / Item | Exists | Exit Code / Marker |
|---|---:|---|
| `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest` | ❌ | N/A (flag list, not a path) |
| `.github/workflows/parity.yml` | ✅ | echo "red-leg pytest exit code: $rc" \| tee -a "$LOG_DIR/red-leg.log" |
| `PARITY.md` | ✅ | - `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` → exit 0 |
| `decisions.md` | ✅ | The exit-criterion-9 zero-tolerance grep runs on its verbatim file set only (`tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`). `tests/test_rust_dsp_cross_language.py` is OUT of criterion-9 scope entirely — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, and no allowlist filter is needed because the file is never scanned. Rationale: reviewer A2 finding 6. The scoping is implemented in scripts/phase5_verify.sh and stated in plans/phase5-exit-criteria.md. |
| `memdio-rs/bench` | ✅ | DIR (listing kept below) |
| `memdio-rs/bench/run_repeats.py` | ✅ | * **pure functions** (statistics, seeding, ordering, aggregation, exit-code |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | ✅ | "exit_code": 1 |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | ✅ | "exit_code": 1 |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | ✅ | "exit_code": 1 |
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | ✅ | "exit_code": 1 |
| `phase5-results/` | ✅ | DIR (listing kept below) |
| `plans/phase5-exit-criteria.md` | ✅ | 4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.** |
| `postfix-timing-mac-short-r01..r05.json` | ❌ | N/A (range, not a literal path) |
| `tests/test_*parity*.py` | ❌ | N/A (glob, not a literal path) |
| `tests/test_rust_dsp_cross_language.py` | ✅ | N/A (out of criterion-9 scope; see decisions row) |

**❌ legend (stated once):** ❌ marks flag lists, globs and `r01..r05` ranges, i.e. items that are not
literal paths; it is not a missing-file mark.

**Directory listings:** unchanged from the audited document (`memdio-rs/bench` 18 entries and
`phase5-results/` 45 entries), both diffed clean against live by the review.

**Gap-table note (from the review):** this audit covers the s24, fix and fix2 gap tables; all three
cite the same paths, so the result is unaffected.

*Read-only; no source edit, no git mutation, no benchmark.*
