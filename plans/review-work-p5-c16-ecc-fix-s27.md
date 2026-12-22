# Review — work-p5-c16-ecc-fix-s27 (C16 D3-ECC fallback fix)

**Date:** 2026-12-18 · **Reviewer:** session 29 · **HEAD:** `e1b9066` (fix uncommitted)
**Subject:** `plans/work-p5-c16-ecc-fix-s27.md` · **Verdict: APPROVED**

## 1. Claims reproduced live

| Claim | Verification | Result |
|---|---|---|
| diff `+198/-13` on `memdio_rs/__init__.py` only | `git diff --numstat memdio_rs/__init__.py` | `198 13 memdio_rs/__init__.py` ✅ |
| live sha `79db5302…` | `sha256sum memdio_rs/__init__.py` | `79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4` ✅ |
| evidence file hashes | `sha256sum` of probe/probe2/prefix/postfix/postfix2 | all five match the report (`52e91923…`, `97ae6d50…`, `3dfde52c…`, `e781e814…`, `95026bc4…`) ✅ |
| test file hash | `sha256sum tests/test_ecc_decode_contract.py` | `2c1127cc…` matches `work-p5-c16-ecc-tests-s27.md` ✅ |
| Rust + core sources untouched | `git diff --stat HEAD -- memdio-rs/src memdio/core` | empty ✅ (only `memdio-rs/README.md` is dirty, pre-existing) |
| native extension not rebuilt/changed | installed `.so` used as-is in probes; no build in this task | ✅ |

## 2. Contract review against PARITY.md S4/S7/N2

- **S4 (L31):** `_rs_encode`/`ecc_encode` untouched; encode outputs byte-equal to native at every probed length (probe postfix, §PLAIN table). ✅
- **S7 (L34):** live spot-check (`MEMDIO_USE_RUST` unset, fallback vs `memdio_rs_native`): 16-flip block → both restore the message; 17 flips → both raise `ValueError`; 33-byte raw input → both return one byte; 0/1/16/31/32-byte raw inputs → both `b""`. Probe2 postfix confirms byte-equal outputs for 1 data / 1 parity / 10 parity / 16 mixed, and identical deterministic miscorrection at 40 errors. ✅
- **N2 (L43):** block-splitting mirrors `ReedSolomonECC::decode` (`memdio-rs/src/lib.rs:160-198` read live): full block Err→raise; 33..254 partial Err→`block[:-32]` verbatim; `<=32` remainder dropped. `decode()` now mirrors `decode_bytes_with_header` (`lib.rs:541-557`, esp. `:553-554` `unwrap_or_else(|_| payload.to_vec())`). Exception text differs (`reed-solomon: too many errors…` vs `too many errors…`) but N2 states exception text is not wire format; class (`ValueError`) and stage match. ✅
- **Ruling:** `decisions.md` vote v1797581928 majority = option A (code fix), no new exception. This fix is route A. ✅

## 3. Test evidence

- `.venv/bin/python -m pytest -q tests/test_ecc_decode_contract.py` → **42 passed** (reproduced live).
- `tests/test_rust_extension.py test_cargo_build` fails on this Linux host because `maturin` is absent and the fallback RUSTFLAGS are macOS-only (`-l python3.14`). Reproduced: link failure inside cargo build-script compilation. The test never imports `memdio_rs/__init__.py` and compiles the untouched `memdio-rs/`, so it is environmental and pre-existing, not caused by this fix. The report discloses it exactly, with no assertion weakened.

## 4. Minor non-blocking notes (no change required)

- The report cites `memdio-rs/src/multichannel.rs` for `Gf::*` but `git status` shows that file clean; line numbers match the source read during review.
- Exception text differs from native (allowed by N2). If a future test asserts text, it must not.

## 5. Required changes

None.
