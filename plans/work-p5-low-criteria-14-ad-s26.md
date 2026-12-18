# Phase 5 Criterion 14 Exact Text

**Date:** 2026-12-17
**Branch:** `phase5-parity`
**Task:** P5-LOW-CRITERIA-14-AD-S26
**Mode:** Read-only inventory; this file is the only file created.

## Criterion 14 Text

**Line Number:** 18

**Exact Text:**

```
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
```

---

## Context

This criterion is the fourteenth of 16 exit criteria for Phase 5 Rust/Python parity, from `plans/phase5-exit-criteria.md`.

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
14. Phase 4 schema remains compatible. Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
15. Shipped parity documentation matches the test suite. Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no "approximate parity" wording. **Local-only.**
16. No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

---

## File Information

| Property | Value |
|----------|-------|
| **File** | `plans/phase5-exit-criteria.md` |
| **Line Number** | 18 |
| **Criterion Number** | 14 |
| **Criterion Name** | Phase 4 schema remains compatible |
| **Proof Command** | Verify no `aggregate` CLI subcommand and run seven checks |
| **Scope** | Local-only; uses fixture/artifact, no benchmark host |

---

## Seven Checks Required

1. `accuracy.python.status == "PASS"`
2. `accuracy.rust.status == "PASS"`
3. `accuracy.wrong_fraction_max == 0.0`
4. `accuracy.known_divergences == []`
5. `accuracy.python.decode_errors_total == 0`
6. `accuracy.rust.decode_errors_total == 0`
7. Regenerated accuracy block equals committed aggregate's accuracy block exactly

---

## Committed Fixtures

- `phase4-results/mac2/results/short/postfix-parity-mac.json`
- `phase4-results/mac2/results/long/postfix-parity-mac.json`
- `phase4-results/a37/results/short/postfix-parity-a37.json`
- `phase4-results/a37/results/long/postfix-parity-a37.json`

Each fixture carries 5 round files.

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
- **Criterion:** 14
- **Line:** 18
- **Task:** P5-LOW-CRITERIA-14-AD-S26
