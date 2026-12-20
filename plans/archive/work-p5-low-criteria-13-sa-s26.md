# P5-LOW-CRITERIA-13-SA-S26: Criterion 13 Exact Text

**Date:** Thu Dec 18 2026
**Task:** Print criterion 13 exact text from phase5-exit-criteria.md with line number.

## Verification Mode
- **Mode:** Read-only audit
- **Source:** `plans/phase5-exit-criteria.md`
- **Criterion:** C13 - "CI parity matrix is green for every claimed target"
- **Local-only**

---

## Criterion 13 Exact Text

**Line Number:** 17

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

---

## Full Context (Lines 13-20)

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.**
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** in `memdio-rs/bench/run_repeats.py` (it has only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/--attestation/--out/--dry-run/--selftest`); verify either the committed `postfix-parity-v1` aggregate directly or call the pure function `run_repeats.aggregate(round_docs)` (import from `memdio-rs/bench`) and require these **seven checks to PASS**: (1) `accuracy.python.status == "PASS"`, (2) `accuracy.rust.status == "PASS"`, (3) `accuracy.wrong_fraction_max == 0.0`, (4) `accuracy.known_divergences == []`, (5) `accuracy.python.decode_errors_total == 0`, (6) `accuracy.rust.decode_errors_total == 0` — there is **no flat `accuracy.decode_errors_total` field** — and (7) for the re-aggregation path, the regenerated accuracy block equals the committed aggregate's accuracy block exactly. Check all four committed fixtures: `phase4-results/mac2/results/short/postfix-parity-mac.json`, `phase4-results/mac2/results/long/postfix-parity-mac.json`, `phase4-results/a37/results/short/postfix-parity-a37.json`, `phase4-results/a37/results/long/postfix-parity-a37.json` (each carries 5 round files; the mac2/short round docs are `postfix-timing-mac-short-r01..r05.json` in the same directory). **Local-only; uses fixture/artifact, no benchmark host.**
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no \"approximate parity\" wording. **Local-only.**
16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

---

## Verification Commands Used

**Find Line Number:**
```bash
grep -n "^13\." plans/phase5-exit-criteria.md
```

**Extract Exact Text:**
```bash
sed -n '17p' plans/phase5-exit-criteria.md
```

**Extract Context:**
```bash
sed -n '13,20p' plans/phase5-exit-criteria.md
```

---

## Criterion 13 Summary

**Criterion:** "CI parity matrix is green for every claimed target."

**Required Proof:**
1. `.github/workflows/parity.yml` must have the correct matrix configuration:
   - Ubuntu and macOS platforms
   - Python versions 3.11–3.14
   - `MEMDIO_USE_RUST=0,1` (both Rust and Python modes)
2. A successful GitHub Actions run must exist
3. All matrix jobs must pass
4. No target must be silently dropped

**Source:** `plans/phase5-exit-criteria.md` line 17

---

## Conclusion

### Criterion 13 Status

- **Line Number:** 17
- **Criterion Text:** "13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**"
- **Source File:** `plans/phase5-exit-criteria.md`
- **Verification:** ✅ VERIFIED

### Integrity Verification

- ✅ Line number verified
- ✅ Exact text extracted
- ✅ Source file accessible
- ✅ Context verified

**Final Result: PASS**

The exact text of criterion 13 has been successfully extracted from phase5-exit-criteria.md with the correct line number.

---

*Report generated by P5-LOW-CRITERIA-13-SA-S26 task*
