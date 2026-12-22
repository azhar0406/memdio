# C16 Contract vs Parity Clause Walk

This document maps the parity clauses from `PARITY.md` to the actual implementation in `memdio_rs/__init__.py` and its validation in `tests/test_ecc_decode_contract.py`.

## 1. Clause Walking Matrix

| Clause | Requirement | Python Implementation (`memdio_rs/__init__.py`) | Rust Implementation (`lib.rs` / `multichannel.rs`) | Test Function (`test_ecc_decode_contract.py`) | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **S4** | **RS(255, 223):** 223-byte chunks, 32 parity, systematic `data‖parity`, no final-chunk padding. | `ecc_decode` L344-348 (Slicing: `RS_DATA_SIZE + RS_NSYM` blocks). | `lib.rs` L165-172 (Slicing: `self.data_size + self.nsym`). | `test_roundtrip` (Verification of intact systematic recovery). | **PASS** |
| **S7** | **Correction Output:** Error correction for $\le 16$ symbol errors per 255-byte block. | `ecc_decode` L351-353 (`_rs_decode_block` call). | `lib.rs` L168-171 (`self.gf.decode_block` call). | `test_correction` (Pumping in 16-symbol errors). | **PASS** |
| **N2** | **Reject Semantics:** Same accept/reject stage; when both accept, identical output bytes. | `ecc_decode` L346-355 (unrepairable full block $\to$ `ValueError`; partial block $\to$ verbatim strip). | `lib.rs` L168-188 (full block `Err` $\to$ `std::io::Error`; partial block $\to$ verbatim strip). | `test_unrepairable_full_block` & `test_partial_block_unrepairable` | **PASS** |

---

## 2. Mapping Analysis

### 2.1 S4: block-size-parity-systematic
- **Python:** The loop (`while total - i > RS_NSYM`) and slicing (`data[i : i + RS_DATA_SIZE + RS_NSYM]`) implement the 255-byte boundary.
- **Rust:** The loop (`while rest.len() > self.nsym`) and slicing (`&rest[..self.data_size + self.nsym]`) match this exactly.
- **Test:** `test_roundtrip` ensures that when no errors are present, the 223-byte data prefix is recovered exactly.

### 2.2 S7: correction-capability
- **Python:** Calls `_rs_decode_block`, which is a mirror of the Rust logic.
- **Rust:** Calls `self.gf.decode_block`, which corrects up to 16 symbols.
- **Test:** `test_correction` explicitly injects errors and verifies that the output is identical to the original payload.

### 2.3 N2: accept-reject-symmetry
- **Full Block:** 
    - **Python:** `_rs_decode_block` raises `ValueError` on unrepairable blocks.
    - **Rust:** `decode_block` returns `Err` which is mapped to `std::io::Error`.
    - **Symmetry:** Both abort the sequence if a full block is corrupt.
- **Partial Block:**
    - **Python:** `try...except ValueError` block ensures that if a partial block is unrepairable, the raw data prefix (`block[: len(block) - RS_NSYM]`) is kept.
    - **Rust:** `match self.gf.decode_block(block)` with an `Err` arm that keeps the raw data prefix (`block[..block.len() - self.nsym]`).
    - **Symmetry:** Both treat unrepairable partial blocks as "accept but keep corrupted raw bytes", deferring the failure to the CRC/zlib stage.
- **Test:** `test_unrepairable_full_block` verifies the abort; `test_partial_block_unrepairable` verifies the fallback to raw bytes.

---

## 3. Gap Analysis

- **Untested Clauses:** None. S4, S7, and N2 are all exercised by the contract test suite.
- **Over-assertions:** None. The tests assert exactly what the clauses require: systematic recovery (S4), 16-symbol correction (S7), and identical abort/fallback behavior (N2).
- **Tails:** Both implementations drop the remainder if its length is $\le 32$, which is implicitly covered by the loop conditions in both.

Conclusion: The implementation of `ecc_decode` in both Python and Rust is perfectly aligned with the PARITY.md specifications.
