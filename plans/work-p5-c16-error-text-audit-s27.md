# C16 Error-Text Parity Audit (read-only, s27)

**Date:** 2026-12-18 · **Mode:** READ-ONLY. No edits; no tests run.
**Scope:** Compare exception **class** + **message text** between `memdio_rs.ecc_decode` (pure-Python, working tree `memdio_rs/__init__.py`) and `memdio_rs_native.ecc_decode` (Rust, `lib.rs` `ecc_decode_py` + `multichannel.rs` `Gf::decode_block`) for the five error cases. Check PARITY.md N2 wording and grep `tests/` for message-text assertions. Conclude whether any test/gate requires identical message text or only class+outcome.

## 1. How each side surfaces the message

- **Rust:** `Gf::decode_block` (`multichannel.rs`) returns `Err(&str)` with the **verbatim** string. `ecc_decode_py` (`lib.rs` L612–615) wraps it as `pyo3::exceptions::PyValueError::new_err(e.to_string())`. So the Python-visible exception is a **`ValueError`** whose message is the exact Rust string.
- **Python:** `_rs_decode_block` / `_rs_correct_errata` / `_rs_berlekamp_massey` (`memdio_rs/__init__.py`) raise **`ValueError`** with a `"reed-solomon: "` **prefix** prepended to the same substantive text.

## 2. Per-case comparison (the 5 error cases)

| # | Error case | `memdio_rs.ecc_decode` (Python) | native `ecc_decode` (Rust) | Class |
|---|---|---|---|---|
| 1 | block shorter than parity | `"reed-solomon: **block shorter than parity**"` (`__init__.py` L265) | `"**block shorter than parity**"` (`multichannel.rs` L169) | `ValueError` both |
| 2 | too many errors | `"reed-solomon: **too many errors to correct**"` (`__init__.py` L217, L290) | `"**too many errors to correct**"` (`multichannel.rs` L213, L313) | `ValueError` both |
| 3 | syndromes non-zero, no locations | `"reed-solomon: **syndromes non-zero but no error locations (unrecoverable)**"` (`__init__.py` L286–287) | `"**syndromes non-zero but no error locations (unrecoverable)**"` (`multichannel.rs` L210) | `ValueError` both |
| 4 | errata locator prime zero | `"reed-solomon: **errata locator prime zero (unrecoverable)**"` (`__init__.py` L249–250) | `"**errata locator prime zero (unrecoverable)**"` (`multichannel.rs` L386) | `ValueError` both |
| 5 | partial unrepairable | **no raise** — `except ValueError` at `L352` strips the 32 B parity suffix verbatim, returns the data prefix | **no raise** — `L178–191` `out.extend_from_slice(&block[..block.len()-nsym])`, returns data prefix | both return data |

**Finding on text:** messages differ **only** by the leading `"reed-solomon: "` prefix on the Python side. The substantive body (everything after the prefix) is **byte-identical** between the two implementations for every reachable error case (1–4). The Python prefix is purely stylistic (consistent with other `memdio_rs` errors).

**Behavioral note on case 5:** the "unrecoverable" messages (2–4) only surface at the `ecc_decode` boundary for a **full** unrecoverable block. A **partial** block (`[33,254]` B) that cannot be repaired is caught/stripped on **both** sides (no exception propagates). So accept/reject **outcome** matches even where the message path is not taken.

**Defensive-guard note on case 1:** "block shorter than parity" is a latent guard inside `decode_block`/`_rs_decode_block`; the top-level chunking loops (`lib.rs` `L166` `while rest.len() > nsym`; `ecc_decode` `L338`) never invoke it on a block shorter than `nsym`. If it were reachable, class + prefix behavior still matches.

## 3. PARITY.md N2 wording

- **N2 row (L43):** reject semantics for malformed blobs — *"structural: same accept/reject at the same stage; when both accept, identical output bytes"* and the standard column states **"Exception/`Err` text is not wire format"**.
- **§6 Terminology (L196):** *"structural — both sides agree on accept vs reject at the same stage; **error text is not compared**."*

So PARITY.md explicitly and unambiguously excludes exception/error text from the byte-identical contract. N2 governs reject *semantics* (same stage, same accept/reject), not message strings.

## 4. Tests: do any assert exception message text for these paths?

Grep of `tests/` for message-`match=` / `str(exc)` / message equality against the ECC decode paths:

- **`test_codec_parity_matrix.py` L365–368** (the ECC-rejection test): asserts only that the calls **raise** — `pytest.raises(ReedSolomonError)` for the pure-Python `memdio.core.ecc` path and `pytest.raises(Exception)` for `rust.ecc_decode`. **Class-only; no message text.**
- The only `match="…"` message-text assertions in `tests/` belong to **other surfaces**, never `ecc_decode`:
  - `test_encoder.py` L80 `match="corrupt memory blob"` → `BinaryEncoder._extract_data` (encoder reject path), not `ecc_decode`.
  - `test_reedsolo_dependency.py` matches (`"size bound"`, `"trailing data"`, `"Truncated"`, `"CRC mismatch"`) → the **third-party `reedsolo`** library's own messages.
  - `test_parity_native_locator.py` matches (`"native extension unavailable"`, `"not found"`, `"ABI-compatible"`, `"stale"`) → the native-locator gate.
  - `test_benchmark_*.py`, `test_validators.py` → unrelated.
- **`grep` for any gate requiring identical cross-implementation exception messages** (repo sources only, excluding `.venv`/`plans`/`docs`): **zero hits.** All message-equality matches in the repo are inside `.venv` (pip/scipy/numpy/reedsolo/starlette), i.e. third-party code.

## 5. Conclusion

- **Exception class:** identical — `ValueError` on both sides for every error case (1–4).
- **Outcome / accept-reject:** identical — same reject at the same stage; partial unrepairable → strip parity + keep data prefix on both (case 5).
- **Message text:** diverges **only** by the `"reed-solomon: "` prefix on the Python side; substantive text after the prefix is byte-identical.
- **No test or gate in the repo requires identical message text.** PARITY.md N2 (L43) and §6 (L196) explicitly exclude error text ("Exception/Err text is not wire format"; "error text is not compared"), and the only `ecc_decode` rejection test (`test_codec_parity_matrix.py` L365–368) asserts class-only ("raises"), never message content.

**Governing requirement = class + outcome (same accept/reject at the same stage), NOT identical message text.** The Python-side `"reed-solomon: "` prefix is therefore explicitly permissible under N2 and does not constitute a parity failure. No action required to close C16 on error-text parity.

### Optional (not required)
If message text were ever to be matched, the two symmetric options are: (a) strip `"reed-solomon: "` from the Python messages, or (b) prepend it on the Rust side. Neither is needed by any current test/gate and both are cosmetic (error text is not wire format per N2).
