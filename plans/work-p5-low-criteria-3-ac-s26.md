# Phase 5 Criterion 3 Exact Text

**Date:** 2026-12-17
**Branch:** `phase5-parity`
**Task:** P5-LOW-CRITERIA-3-AC-S26
**Mode:** Read-only inventory; this file is the only file created.

## Criterion 3 Text

**Line Number:** 7

**Exact Text:**

```
3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**
```

---

## Context

This criterion is the third of 16 exit criteria for Phase 5 Rust/Python parity, from `plans/phase5-exit-criteria.md`.

### Full Criterion List (Lines 5-20)

```
5. Golden vectors are stable. Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
6. Rust byte parity passes. Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**
7. Python/native byte parity and authority/ECC guards pass. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**
8. Codec matrix, including exact signal normalization and MC3M framing, passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
9. Determinism passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
10. Loader contract passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
11. Opt-out/fallback leg preserves parity. Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
12. Native-required gate fails when native extension is absent. Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
13. Parity acceptance has no numeric tolerance. Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.**
14. No `_PyMC` framing authority remains. Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
15. No conditional ECC wire-format path remains. Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
16. Rust verification loop passes. Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
17. CI parity matrix is green for every claimed target. Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
18. Phase 4 schema remains compatible. Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
19. Shipped parity documentation matches the test suite. Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no "approximate parity" wording. **Local-only.**
20. No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

---

## File Information

| Property | Value |
|----------|-------|
| **File** | `plans/phase5-exit-criteria.md` |
| **Line Number** | 7 |
| **Criterion Number** | 3 |
| **Criterion Name** | Python/native byte parity and authority/ECC guards pass |
| **Proof Command** | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` |
| **Expected Exit Code** | 0 |
| **Scope** | Local-only |

---

## Methodology

- **Branch:** `phase5-parity`
- **Check date:** 2026-12-17
- **File checked:** `/home/node/work/memdio/plans/phase5-exit-criteria.md`
- **Tools used:** `read`
- **Scope:** Read-only inventory, no git mutations
- **Line extraction:** Manual reading and line number extraction

---

## References

- **File:** `/home/node/work/memdio/plans/phase5-exit-criteria.md`
- **Criterion:** 3
- **Line:** 7
- **Task:** P5-LOW-CRITERIA-3-AC-S26
