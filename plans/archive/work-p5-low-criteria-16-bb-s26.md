# Phase 5 Criterion 16 Exact Text

**Date:** 2026-12-17
**Branch:** `phase5-parity`
**Task:** P5-LOW-CRITERIA-16-BB-S26
**Mode:** Read-only inventory; this file is the only file created.

## Criterion 16 Text

**Line Number:** 20

**Exact Text:**

```
16. No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in decisions.md and is recorded in Phase 5 evidence. Local-only.
```

---

## Context

This criterion is the sixteenth of 16 exit criteria for Phase 5 Rust/Python parity, from `plans/phase5-exit-criteria.md`.

### Full Criterion List (Lines 5-20)

```
5. Golden vectors are stable. Proof: python memdio-rs/tests/gen_parity_goldens.py --check exits 0. Local-only.
6. Rust byte parity passes. Proof: (cd memdio-rs && cargo test --locked --test byte_parity) exits 0. Local-only.
7. Python/native byte parity and authority/ECC guards pass. Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py exits 0. Local-only.
8. Codec matrix, including exact signal normalization and MC3M framing, passes. Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py exits 0. Local-only.
9. Determinism passes. Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py exits 0, including fresh-process hashes and seed/order goldens. Local-only.
10. Loader contract passes. Proof: MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py exits 0. Local-only.
11. Opt-out/fallback leg preserves parity. Proof: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py exits 0. Local-only.
12. Native-required gate fails when native extension is absent. Proof: run MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. Local-only.
13. Parity acceptance has no numeric tolerance. Proof: ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs exits 0. Local-only.
14. No _PyMC framing authority remains. Proof: ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP' exits 0. Local-only.
15. No conditional ECC wire-format path remains. Proof: ! grep -n 'except ImportError' memdio/core/encoder.py exits 0; parity tests above pass. Local-only.
16. No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in decisions.md and is recorded in Phase 5 evidence. Local-only.
```

---

## File Information

| Property | Value |
|----------|-------|
| **File** | `plans/phase5-exit-criteria.md` |
| **Line Number** | 20 |
| **Criterion Number** | 16 |
| **Criterion Name** | No divergent shipped path or unapproved exception remains |
| **Proof Command** | Record manual code-path review and confirm deviations have approved entries in decisions.md |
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
- **Criterion:** 16
- **Line:** 20
- **Task:** P5-LOW-CRITERIA-16-BB-S26
