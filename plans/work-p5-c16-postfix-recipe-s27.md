# C16 ECC Contract Test — Post-Land Readiness Recipe (s27)

**Date:** 2026-12-18 · **Mode:** READ-ONLY prep. No tests run, native wheel not built, no edits.
**Purpose:** Give the supervisor an exact verification recipe to run **after** both (a) the ECC fix in `memdio_rs/__init__.py` and (b) the new `tests/test_ecc_decode_contract.py` land (are committed).

## 0. Current state (verified read-only)

- `memdio_rs/__init__.py` carries an **uncommitted** diff that rewrites `ecc_decode` (`L311+`) to mirror the native RS decoder: adds `_rs_berlekamp_massey` (`L178`), `_rs_correct_errata` (`L221`), `_rs_decode_block` (`L256`). The committed version still does correction via CRC only.
- `memdio_rs_native` (Rust) already corrects: `lib.rs` `decode` loop `L160–191`, `ecc_decode_py` `L612–615` (raises `ValueError`).
- `tests/test_ecc_decode_contract.py` **does not exist yet** (the "in progress" new file). `tests/test_codec_parity_matrix.py` **exists** and already constrains the parity set.
- Golden book present: `tests/parity_vectors/codec_vectors.json` (46 vectors).

## 1. Post-land expected behavior (what the recipe asserts against)

**Pure-Python `memdio_rs.ecc_decode(data)`** (`__init__.py` `L311`, mirrors native `ReedSolomonECC::decode` `lib.rs` `L160–198`):
- Full block (exactly 255 B) → correct up to 16 symbol errors, keep 223-byte data prefix. Unrecoverable full block → **`ValueError`**.
- Trailing **partial** block `[33, 254]` B → correct if repairable, else strip the 32-byte parity suffix (keep `block[:-32]`), **success** (no raise).
- Trailing **remainder `<= 32`** B → **dropped** (the `while total - i > RS_NSYM` loop exits; `L338`). No parity carried.

**Native `rust.ecc_decode(data)`** (`ecc_decode_py` `lib.rs` `L612–615`): unrecoverable → **`ValueError`** (`pyo3::exceptions::PyValueError`).

**`memdio_rs.decode(signal)`** (`__init__.py` `L530`) mirrors Rust `decode_bytes_with_header` (`lib.rs` `L541–557`):
- **CRC checked first** (`__init__.py` `L543` / `lib.rs` `L550`): mismatch → `None`, **ECC never runs**.
- CRC passes → run `ecc_decode`; on failure **fall back to the raw parity-bearing payload** (`except Exception: compressed = payload`, `L546`) = Rust `L554` `unwrap_or_else`.
- Then `zlib` decompress → `None` on failure. Both sides identical.

## 2. Golden-book corruption vectors

`codec_vectors.json` `vectors[]` fields used: `RS_CORRUPTED`, `CORRECTED_EXPECTED`, `ERRORS`, `BLOB`, `MALFORMED`, `FRAMED`.
- **8 `RS_CORRUPTED` vectors:** payload 400 & 800 B × `ERRORS` ∈ {**1, 8, 16, 17**}.
  - `ERRORS <= 16` (1/8/16) → correctable; expect `== CORRECTED_EXPECTED` on all three implementations.
  - `ERRORS == 17` → uncorrectable; both `memdio_rs.ecc_decode` and `rust.ecc_decode` **raise**.
- **5 `MALFORMED` vectors:** bad magic / bad version / CRC flip / length overrun / truncated-12.

## 3. Exact pytest commands (run in order)

Bare contract run, all three legs:

```bash
# 1) pure-Python path only (native skipped via require_native gate)
MEMDIO_USE_RUST=0 python -m pytest -q tests/test_ecc_decode_contract.py

# 2) native path (built wheel present)
MEMDIO_USE_RUST=1 python -m pytest -q tests/test_ecc_decode_contract.py

# 3) default: both legs
python -m pytest -q tests/test_ecc_decode_contract.py
```

Native gate: the new test should use `tests._parity_native.require_native` (same as the matrix). It **skips cleanly** when the wheel is absent; set `MEMDIO_PARITY_REQUIRE=1` to turn "no wheel" into a hard failure (plan R5 intentional-red leg).

Full PARITY.md §5.2 cross-flagged gate (must exit 0):

```bash
MEMDIO_PARITY_REQUIRE=1 python -m pytest -q \
    tests/test_ecc_decode_contract.py tests/test_codec_parity_matrix.py

MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 python -m pytest -q \
    tests/test_ecc_decode_contract.py tests/test_codec_parity_matrix.py
```

Guard / golden (must exit 0):

```bash
# tolerance guard (from the matrix) — must stay green
MEMDIO_PARITY_REQUIRE=1 python -m pytest -q tests/test_codec_parity_matrix.py::test_no_numeric_tolerance_predicates

# golden book self-consistency
python memdio-rs/tests/gen_parity_goldens.py --check
```

## 4. Expected parity set-equality (new test must NOT break PARITY.md)

The contract test's assertions must be **mutually consistent** with `test_codec_parity_matrix.py::test_p_c06_c4_corruption` (which compares `memdio.core.ecc.ReedSolomonECC` vs native). All **three** implementations (`memdio.core.ecc`, `memdio_rs`, native) must agree:

- Correctable vector: `memdio_rs.ecc_decode(v) == rust.ecc_decode(v) == CORRECTED_EXPECTED` (all byte-identical `==`).
- Uncorrectable (`ERRORS=17`): `memdio_rs.ecc_decode` **and** `rust.ecc_decode` both raise (same stage, same type).
- Malformed: `rust.decode(signal) is None` **and** `BinaryEncoder().decode(signal)` raises `(ValueError, DecodeError)` — same as `test_p_c06_c4_malformed_rejected`.

**Set-equality rule:** compare exact outputs or exact reject on both sides. Do **not** weaken to "one returns data, other raises" or accept/reject-only when the bytes are actually equal. A contract assertion that contradicts the matrix (e.g. asserting bare `ecc_decode` returns `None` where the matrix expects a `ValueError`) is a failure.

## 5. Naming note: `test_ecc_decode_contract.py` vs `test_*parity*.py`

- PARITY.md §5.2 exit list (`tests/test_native_python_byte_parity.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `test_loader_pipeline_parity.py`) does **not** include the contract test. It is a **contract** test, not a `*_parity*` matrix test.
- **Consequence:** `pytest -q tests/` collects it (matches `test_*.py`), but any CI/grep that enumerates only `test_*parity*.py` or the PARITY.md exit list will **miss it**. Either run it **explicitly** (as in §3) or add it to the PARITY.md §5.2 exit list / a `pytest "tests/test_*parity*.py"`-style glob **if that glob is the gate**.
- The tolerance guard `test_no_numeric_tolerance_predicates` (`test_codec_parity_matrix.py` `L493–526`) scans only its own file + 4 named siblings (`test_native_python_byte_parity.py`, `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `test_loader_pipeline_parity.py`) and `memdio-rs/tests/byte_parity.rs`. It does **not** scan the contract test → a tolerance predicate (`pytest.approx`, `np.isclose`, `max_diff <`, `1e-N`) in the contract test would go **undetected**. The contract test must avoid them manually (assert `==` and `pytest.raises` only).

## 6. Risks to check

**R1 — Fallback exception type (distinguish bare `ecc_decode` vs full `decode`):**
- Bare `ecc_decode` (both sides): unrecoverable full block → `ValueError`. Contract test must assert a **raise** here, **not** `None`.
- `decode(signal)` (both): returns `None` on unrecoverable (fallback-to-raw-payload → zlib fails). Do **not** assert a raise on `decode(signal)`.
- Partial unrecoverable (`[33,254]`, unrepairable): bare `ecc_decode` **returns data** (stripped parity), does **not** raise — matches Rust `lib.rs` `L191`. Only a **full** unrecoverable block raises. Keep these two cases separate in the contract test.

**R2 — Partial block `<= 32` boundary** (Rust `lib.rs` `L166` `while rest.len() > nsym`; pure-python `L338` `while total - i > RS_NSYM`, `RS_NSYM=32`):
- Trailing remainder **`<= 32` B → DROPPED** (not kept, not corrected). `33..254` → partial (correct/strip). `>= 255` → full.
- Contract test inputs must cover all three: length ≡ `0 mod 255` (no drop), ≡ `32` (drop exactly 32), ≡ `33` (partial). Assert pure-python `==` native byte-for-byte in each, and `==` golden where a vector exists.
- **Watch:** a remainder of exactly 32 must be dropped on **both** sides identically; 33 must be processed on **both**. A mismatch here is the most likely silent divergence.

**R3 — CRC-before-ECC ordering** (Rust `lib.rs` `L550` CRC before `L553` ECC; pure-python `L543` before `ecc_decode`):
- On CRC mismatch, `decode(signal)` returns `None` **without** running ECC on **either** side. Contract test: CRC-flip signal → both `decode(signal) is None`.
- **Bare `ecc_decode` has NO CRC check** (pure RS decode). Do **not** assume `ecc_decode` validates CRC; the CRC-before-ECC property lives only in the `decode()` / `decode_bytes_with_header()` path.
- After CRC passes, ECC runs and on failure falls back to raw payload (`rust L554` / pure-python `L546`), then zlib → `None`. Both sides identical.

## 7. One-line go / no-go

`test_ecc_decode_contract.py` green on all three legs **and** no regression in `test_codec_parity_matrix.py`, with the set-equality in §4 holding across `memdio.core.ecc` / `memdio_rs` / native ⇒ C16 contract satisfied.
