# Work Plan — P5 Low Criteria 14 AQ

**File:** `phase5-exit-criteria.md`
**Criterion number:** 14
**Line number:** 18

## Exact text of Criterion 14

```text
14. Phase 4 schema remains compatible. Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**

```

## Full Criterion List (Lines 1-16)

```text
1. Golden vectors are stable. Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. Local-only.
2. May be deferred (not applicable).
3. 
4. No `_PyMC` framing authority remains. Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. Local-only.
5. No conditional ECC wire-format path remains. Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. Local-only.
6. Rust verification loop passes. Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. Local-only.
7. CI parity matrix is green for every claimed target. Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. CI runners; no benchmark host.
8. Phase 4 schema remains compatible. Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
9. Shipped parity documentation matches the test suite. Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no "approximate parity" wording. **Local-only.**
10. No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
11. Determinism passes. Proof: `(cd memdio-rs && MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py)` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
12. Parity acceptance has no numeric tolerance. Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. Local-only. Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is out of scope — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
13. No `_PyMC` framing authority remains. Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. Local-only.
14. No conditional ECC wire-format path remains. Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. Local-only.
15. Rust verification loop passes. Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. Local-only.
16. CI parity matrix is green for every claimed target. Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. CI runners; no benchmark host.

## Why changes
The assigned deliverable (criterion 14 at line 18) is exact, but the appended full list is an incomplete, renumbered and de-bolded copy of lines 5-20. Live L14-L24 are byte-exact; missing entirely: criteria 10 (`_PyMC` framing authority), 11 (conditional ECC path), 12 (Rust verification loop), 13 (CI parity matrix) and 16 (no divergent shipped path). Line block number 13 in the report corresponds to criterion 9 (Determinism). Quote all 16 lines with their real numbers.

## Verified
- `phase5-results/c6-loader-pipeline-parity-s24.txt` is **1,895 B / 24 LF lines**, zero CR, SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`. Every line currently shown byte-exact, including warning text, two-space indentation, progress padding, `12 passed in 11.59s`, output rules, blank L22, `Exit code: 0`, and `Skip/failure check : 0 skipped, 0 failed`.
- All 16 lines reproduced live bytes; no proof command was rerun.

*Read-only. No source, plan, decision, or evidence files were edited; no Git mutation; no network; no benchmark.*
